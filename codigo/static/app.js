"use strict";
const $ = (id) => document.getElementById(id);
let consultaHorario = 0;
let consultaLista = 0;
let guardandoReserva = false;
let contextoHora = "";

function informar(texto, error = false) {
  $("mensaje").textContent = error ? "" : texto;
  $("error").textContent = error ? texto : "";
  if (error) $("error").focus();
}

// T8 - Integrante B: Manejo de errores AJAX.
async function api(url, opciones = {}) {
  let respuesta;

  try {
    respuesta = await fetch(url, opciones);
  } catch {
    throw new Error(
      "No hay conexión con Flask. Verifica el servidor e intenta de nuevo."
    );
  }

  // Una respuesta 204 no contiene datos.
  if (respuesta.status === 204) return null;

  let datos;

  // Controlar respuestas JSON inválidas.
  try {
    datos = await respuesta.json();
  } catch {
    throw new Error(
      `El servidor devolvió una respuesta inesperada (HTTP ${respuesta.status}).`
    );
  }

  // Controlar errores HTTP enviados por Flask.
  if (!respuesta.ok) {
    throw new Error(
      datos?.error || `No se pudo completar la solicitud (HTTP ${respuesta.status}).`
    );
  }

  return datos;
}

function enviar(url, datos) {
  return api(url, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(datos)});
}

async function cargarPersonas(seleccion = $("persona").value) {
  const personas = await api("/api/personas");
  $("persona").replaceChildren(new Option("Selecciona una persona", ""));
  for (const p of personas) $("persona").add(new Option(`${p.nombre} (${p.email})`, p.id));
  $("persona").value = seleccion;
}

function claveHorario() {
  return JSON.stringify([$("recurso").value, $("fecha").value]);
}

async function horarios({horaPreferida} = {}) {
  const turno = ++consultaHorario;
  const contexto = claveHorario();
  const selector = $("hora");
  const elegida = horaPreferida ?? (contexto === contextoHora ? selector.value : "");
  const recurso = $("recurso").value;
  const fecha = $("fecha").value;
  contextoHora = contexto;
  selector.disabled = true;
  $("crear-reserva").disabled = true;
  selector.replaceChildren(new Option("Selecciona recurso y fecha", ""));
  if (!recurso || !fecha) {
    $("ayuda-hora").textContent = "Selecciona un recurso y una fecha.";
    return;
  }

  // Mostrar la hora pendiente sin permitir usarla hasta verificarla.
  if (elegida) selector.add(new Option(`${elegida} — pendiente de verificar`, elegida, false, true));
  $("ayuda-hora").textContent = "Consultando horarios…";
  try {
    const params = new URLSearchParams({recurso_id: recurso, fecha});
    const bloques = await api(`/api/disponibilidad?${params}`);
    if (turno !== consultaHorario || contexto !== claveHorario()) return;
    selector.replaceChildren(new Option("Selecciona una hora disponible", ""));
    for (const b of bloques) {
      const opcion = new Option(`${b.hora} — ${b.estado}`, b.hora);
      opcion.disabled = !b.disponible;
      selector.add(opcion);
    }
    const hay = bloques.some((b) => b.disponible);
    const restaurar = elegida && bloques.some((b) => b.hora === elegida && b.disponible);
    selector.value = restaurar ? elegida : "";
    selector.disabled = !hay;
    $("crear-reserva").disabled = !hay || guardandoReserva;
    $("ayuda-hora").textContent = elegida && !restaurar
      ? "La hora anterior ya no está disponible. Consulta los bloques libres."
      : hay ? "Cada bloque dura una hora. La reserva se confirma al guardarla."
        : "No quedan bloques disponibles. Prueba otra fecha o recurso.";
  } catch (error) {
    if (turno === consultaHorario && contexto === claveHorario()) {
      $("ayuda-hora").textContent = `No se pudieron cargar los horarios. ${error.message} Usa Consultar horarios para reintentar.`;
    }
  }
}

// El filtro solo se aplica al listado. Los errores del listado no borran los del formulario.
async function listar() {
  const turno = ++consultaLista;
  const filtro = $("filtro-recurso").value;
  const params = new URLSearchParams({fecha: $("fecha").value});
  const paramsLista = new URLSearchParams(params);
  if (filtro) paramsLista.set("recurso_id", filtro);

  // No dejar botones de una sala anterior mientras cambia el filtro.
  $("reservas").replaceChildren();
  $("por-recurso").replaceChildren();
  $("resumen").textContent = "";
  $("estado-lista").textContent = "Cargando reservas y resumen…";

  const [lista, resultadoResumen] = await Promise.allSettled([
    api(`/api/reservas?${paramsLista}`),
    api(`/api/resumen?${params}`)
  ]);
  if (turno !== consultaLista) return;

  const errores = [];
  if (lista.status === "rejected") errores.push(`No se pudo cargar la lista: ${lista.reason.message}`);
  if (resultadoResumen.status === "rejected") errores.push(`No se pudo cargar el resumen: ${resultadoResumen.reason.message}`);
  $("estado-lista").textContent = errores.join(" ");

  if (resultadoResumen.status === "fulfilled") {
    const resumen = resultadoResumen.value;
    $("resumen").textContent = `${resumen.fecha}: ${resumen.total} reservas de ${resumen.capacidad} bloques diarios (${resumen.porcentaje} %).`;
    for (const fila of resumen.por_recurso) {
      const li = document.createElement("li");
      li.textContent = `${fila.recurso}: ${fila.reservas} reservas`;
      $("por-recurso").append(li);
    }
  }

  if (lista.status !== "fulfilled") return;
  const reservas = lista.value;
  if (!reservas.length) {
    const li = document.createElement("li");
    li.textContent = filtro ? "No hay reservas para la sala seleccionada en esta fecha."
      : "No hay reservas para esta fecha.";
    $("reservas").append(li);
  }
  for (const r of reservas) {
    const li = document.createElement("li");
    const titulo = document.createElement("p");
    titulo.textContent = `#${r.id} · ${r.inicio.replace("T", " ")} · ${r.recurso} · ${r.persona}`;
    const detalle = document.createElement("p");
    detalle.textContent = r.motivo; // Trata los datos como texto, nunca como HTML.
    const boton = document.createElement("button");
    boton.type = "button";
    boton.textContent = `Cancelar reserva ${r.id}`;
    boton.addEventListener("click", async () => {
      if (!window.confirm(`¿Cancelar la reserva ${r.id}? Se eliminará y se liberará su hora.`)) return;
      boton.disabled = true;
      try {
        await api(`/api/reservas/${r.id}`, {method: "DELETE"});
        informar(`Reserva ${r.id} cancelada.`);
        await Promise.all([listar(), horarios()]);
        $("titulo-lista").focus();
      } catch (error) { informar(error.message, true); boton.disabled = false; }
    });
    li.append(titulo, detalle, boton);
    $("reservas").append(li);
  }
}

$("form-persona").addEventListener("submit", async (evento) => {
  evento.preventDefault();
  const boton = evento.submitter;
  boton.disabled = true;
  try {
    const p = await enviar("/api/personas", {nombre: $("nombre").value, email: $("email").value});
    await cargarPersonas(String(p.id));
    $("form-persona").reset();
    informar("Persona registrada y seleccionada en el paso 2.");
    $("persona").focus();
  } catch (error) { informar(error.message, true); }
  finally { boton.disabled = false; }
});

// T8: conservar el borrador si falla el envío o la consulta de horarios.
$("form-reserva").addEventListener("submit", async (evento) => {
  evento.preventDefault();
  const boton = $("crear-reserva");
  if (guardandoReserva || boton.disabled) return;

  const contexto = claveHorario();
  const datos = {
    persona_id: $("persona").value,
    recurso_id: $("recurso").value,
    fecha: $("fecha").value,
    hora: $("hora").value,
    motivo: $("motivo").value
  };
  let creada = false;
  guardandoReserva = true;
  boton.disabled = true;

  try {
    const r = await enviar("/api/reservas", datos);
    creada = true;
    informar(`Reserva ${r.id} creada. Revisa la lista del paso 3.`);
    if (contexto === claveHorario() && $("persona").value === datos.persona_id &&
        $("motivo").value === datos.motivo) $("motivo").value = "";
  } catch (error) {
    informar(error.message, true);
  } finally {
    guardandoReserva = false;
    const horaPreferida = contexto === claveHorario() ? (creada ? "" : datos.hora) : undefined;
    const refresco = horarios({horaPreferida});
    if (creada) await Promise.all([refresco, listar()]);
    else await refresco;
  }
});

$("recurso").addEventListener("change", () => horarios());
$("fecha").addEventListener("change", () => { horarios(); listar(); });
$("ver-horarios").addEventListener("click", () => horarios());
$("actualizar").addEventListener("click", () => listar());
$("filtro-recurso").addEventListener("change", () => listar());

async function iniciar() {
  const recursos = await api("/api/recursos");

  for (const r of recursos) {
    $("recurso").add(
      new Option(`${r.nombre} — ${r.categoria}`, r.id)
    );

    // Cargar las salas en el filtro del listado.
    $("filtro-recurso").add(
      new Option(`${r.nombre} — ${r.categoria}`, r.id)
    );
  }

  await Promise.all([cargarPersonas(), listar()]);
}

iniciar().catch((error) => informar(error.message, true));
