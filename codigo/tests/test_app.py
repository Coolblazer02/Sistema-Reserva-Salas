"""Pruebas aisladas. SQLite en memoria NO reemplaza la prueba final en MySQL/MariaDB."""
import sys
from datetime import datetime
from pathlib import Path

import pytest
from sqlalchemy import event

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import app as modulo
from models import Persona, Recurso, Reserva, db


@pytest.fixture()
def client(monkeypatch):
    monkeypatch.setattr(modulo, "ahora", lambda: datetime(2030, 4, 1, 10, 30))
    aplicacion = modulo.create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": "sqlite://"})
    with aplicacion.app_context():
        @event.listens_for(db.engine, "connect")
        def claves_foraneas(conexion, _):
            conexion.execute("PRAGMA foreign_keys=ON")
        db.create_all()
        db.session.add_all([Persona(nombre="Uno", email="uno@example.org"),
                            Persona(nombre="Dos", email="dos@example.org"),
                            Recurso(nombre="Recurso A", categoria="Tipo A"),
                            Recurso(nombre="Recurso B", categoria="Tipo B")])
        db.session.commit()
    with aplicacion.test_client() as c:
        yield c
    with aplicacion.app_context():
        db.session.remove()
        db.drop_all()


def reserva(**cambios):
    datos = dict(persona_id=1, recurso_id=1, fecha="2030-04-02", hora="09:00", motivo="Estudiar Python")
    return datos | cambios


def test_ciclo_completo(client):
    assert client.get("/").status_code == 200
    r = client.post("/api/reservas", json=reserva())
    assert r.status_code == 201
    rid = r.json["id"]
    assert client.get("/api/reservas?fecha=2030-04-02").json[0]["motivo"] == "Estudiar Python"
    resumen = client.get("/api/resumen?fecha=2030-04-02").json
    assert (resumen["total"], resumen["capacidad"], resumen["porcentaje"]) == (1, 18, 5.6)
    assert len(resumen["por_recurso"]) == 2
    assert client.delete(f"/api/reservas/{rid}").status_code == 204
    assert client.get("/api/resumen?fecha=2030-04-02").json["total"] == 0
    assert client.post("/api/reservas", json=reserva()).status_code == 201


def test_conflicto_recurso(client):
    assert client.post("/api/reservas", json=reserva()).status_code == 201
    assert client.post("/api/reservas", json=reserva(persona_id=2)).status_code == 409
    # El rollback permite guardar la próxima transacción válida.
    assert client.post("/api/reservas", json=reserva(persona_id=2, hora="10:00")).status_code == 201


def test_conflicto_persona(client):
    client.post("/api/reservas", json=reserva())
    assert client.post("/api/reservas", json=reserva(recurso_id=2)).status_code == 409


@pytest.mark.parametrize("cambios", [
    {"fecha": "2030-03-31"}, {"fecha": "2030-05-02"}, {"fecha": "2030-02-30"},
    {"fecha": None}, {"fecha": "20300402"}, {"hora": "09:30"}, {"hora": "17:00"},
    {"fecha": "2030-04-01", "hora": "10:00"}, {"motivo": "  "}, {"motivo": "x" * 201},
    {"persona_id": True}, {"persona_id": 1.5}, {"recurso_id": 0}, {"recurso_id": None},
])
def test_entradas_invalidas(client, cambios):
    assert client.post("/api/reservas", json=reserva(**cambios)).status_code == 400


def test_ids_inexistentes(client):
    assert client.post("/api/reservas", json=reserva(persona_id=999)).status_code == 404
    assert client.delete("/api/reservas/999").status_code == 404


def test_listar_personas(client):
    respuesta = client.get("/api/personas")

    assert respuesta.status_code == 200
    assert len(respuesta.json) == 2
    assert respuesta.json[0]["nombre"] == "Dos"
    assert respuesta.json[1]["nombre"] == "Uno"


def test_error_bd_personas(client, monkeypatch):
    from sqlalchemy.exc import OperationalError

    def simular_fallo(*args, **kwargs):
        raise OperationalError(
            "SELECT personas",
            {},
            Exception("Fallo simulado de conexión")
        )

    monkeypatch.setattr(db.session, "scalars", simular_fallo)

    respuesta = client.get("/api/personas")

    assert respuesta.status_code == 503
    assert respuesta.json["error"] == (
        "No se pudo acceder a la base de datos. Verifica el servicio."
    )


def test_personas_y_normalizacion(client):
    p = client.post("/api/personas", json={"nombre": "  Ana  ", "email": " ANA@EXAMPLE.ORG "})
    assert p.status_code == 201
    assert (p.json["nombre"], p.json["email"]) == ("Ana", "ana@example.org")
    assert client.post("/api/personas", json={"nombre": "Ana", "email": "ana@example.org"}).status_code == 409
    assert client.post("/api/personas", json={"nombre": "Ana", "email": "correo"}).status_code == 400


def test_json_malformado(client):
    assert client.post("/api/personas", data="{", content_type="application/json").status_code == 400
    assert client.post("/api/personas", json=[]).status_code == 400
    assert client.post("/api/personas", data="nombre=Ana").status_code == 400


def test_disponibilidad_y_filtro(client):
    client.post("/api/reservas", json=reserva())
    bloques = client.get("/api/disponibilidad?fecha=2030-04-02&recurso_id=1").json
    assert len(bloques) == 9
    assert next(b for b in bloques if b["hora"] == "09:00")["estado"] == "Ocupado"
    assert client.get("/api/reservas?fecha=2030-04-02&recurso_id=2").json == []
    hoy = client.get("/api/disponibilidad?fecha=2030-04-01&recurso_id=1").json
    assert hoy[0]["estado"] == "Pasó"
    assert client.get("/api/disponibilidad?fecha=2030-04-02&recurso_id=999").status_code == 404


def test_cancelacion_pasada(client):
    with client.application.app_context():
        r = Reserva(persona_id=1, recurso_id=1, inicio=datetime(2030, 4, 1, 8), motivo="Clase previa")
        db.session.add(r)
        db.session.commit()
        rid = r.id
    assert client.delete(f"/api/reservas/{rid}").status_code == 400


def test_claves_foraneas_y_tres_tablas(client):
    from sqlalchemy import inspect
    from sqlalchemy.exc import IntegrityError
    with client.application.app_context():
        assert set(inspect(db.engine).get_table_names()) == {"personas", "recursos", "reservas"}
        db.session.add(Reserva(persona_id=999, recurso_id=1, inicio=datetime(2030, 4, 2, 8), motivo="Prueba FK"))
        with pytest.raises(IntegrityError):
            db.session.commit()
        db.session.rollback()

#esta parte es para probar la disponibilidad de los bloques de tiempo para un recurso específico en una fecha determinada. Se espera que todos los bloques estén disponibles y que la respuesta tenga el formato correcto.
def test_disponibilidad_bloques_exactos(client):
    respuesta = client.get(
        "/api/disponibilidad?fecha=2030-04-02&recurso_id=1"
    )

    assert respuesta.status_code == 200

    bloques = respuesta.json

    horas_esperadas = [
        f"{hora:02d}:00" for hora in range(8, 17)
    ]

    assert len(bloques) == 9
    assert [b["hora"] for b in bloques] == horas_esperadas
    assert all(b["disponible"] is True for b in bloques)
    assert all(b["estado"] == "Disponible" for b in bloques)

#esta prueba verifica que la API de disponibilidad limite correctamente las fechas de reserva a un rango permitido. Se espera que una fecha dentro del límite sea aceptada y que una fecha fuera del límite sea rechazada con un mensaje de error adecuado.

def test_disponibilidad_limite_fecha(client):
    permitida = client.get(
        "/api/disponibilidad?fecha=2030-05-01&recurso_id=1"
    )

    rechazada = client.get(
        "/api/disponibilidad?fecha=2030-05-02&recurso_id=1"
    )

    assert permitida.status_code == 200
    assert len(permitida.json) == 9

    assert rechazada.status_code == 400
    assert "30 días" in rechazada.json["error"]

#esta prueba verifica que después de cancelar una reserva, el bloque de tiempo correspondiente vuelva a estar disponible. Se crea una reserva, se comprueba que el bloque está ocupado, se cancela la reserva y luego se verifica que el bloque esté disponible nuevamente.

def test_disponibilidad_despues_de_cancelar(client):
    url = "/api/disponibilidad?fecha=2030-04-02&recurso_id=1"

    # Crear una reserva.
    respuesta = client.post("/api/reservas", json=reserva())
    assert respuesta.status_code == 201

    reserva_id = respuesta.json["id"]

    # Comprobar que el horario está ocupado.
    antes = client.get(url)
    assert antes.status_code == 200

    bloque = next(b for b in antes.json if b["hora"] == "09:00")

    assert bloque["estado"] == "Ocupado"
    assert bloque["disponible"] is False

    # Cancelar la reserva.
    cancelacion = client.delete(f"/api/reservas/{reserva_id}")
    assert cancelacion.status_code == 204

    # Comprobar que el horario vuelve a estar disponible.
    despues = client.get(url)
    assert despues.status_code == 200

    bloque = next(b for b in despues.json if b["hora"] == "09:00")

    assert bloque["estado"] == "Disponible"
    assert bloque["disponible"] is True

#esta prueba verifica que la disponibilidad de los recursos sea independiente entre diferentes salas. Se crea una reserva en una sala y luego se consulta la disponibilidad de ambas salas para la misma fecha, asegurándose de que la sala con la reserva esté ocupada y la otra sala permanezca disponible.

def test_disponibilidad_independiente_por_sala(client):
    # Crear una reserva en la sala 1.
    respuesta = client.post("/api/reservas", json=reserva())
    assert respuesta.status_code == 201

    # Consultar ambas salas para la misma fecha.
    sala1 = client.get(
        "/api/disponibilidad?fecha=2030-04-02&recurso_id=1"
    )

    sala2 = client.get(
        "/api/disponibilidad?fecha=2030-04-02&recurso_id=2"
    )

    assert sala1.status_code == 200
    assert sala2.status_code == 200

    bloque1 = next(b for b in sala1.json if b["hora"] == "09:00")
    bloque2 = next(b for b in sala2.json if b["hora"] == "09:00")

    # La sala 1 debe estar ocupada.
    assert bloque1["estado"] == "Ocupado"
    assert bloque1["disponible"] is False

    # La sala 2 debe permanecer disponible.
    assert bloque2["estado"] == "Disponible"
    assert bloque2["disponible"] is True


# T6 - Integrante C: pruebas adicionales de reservas.

def test_sala_inexistente(client):
    respuesta = client.post(
        "/api/reservas",
        json=reserva(recurso_id=999)
    )
    assert respuesta.status_code == 404


def test_conflictos_no_agregan_reservas(client):
    assert client.post(
        "/api/reservas", json=reserva()
    ).status_code == 201

    assert client.post(
        "/api/reservas",
        json=reserva(persona_id=2)
    ).status_code == 409

    assert client.post(
        "/api/reservas",
        json=reserva(recurso_id=2)
    ).status_code == 409

    respuesta = client.get(
        "/api/reservas?fecha=2030-04-02"
    )
    assert respuesta.status_code == 200
    assert len(respuesta.json) == 1


def test_reservas_en_dias_diferentes(client):
    assert client.post(
        "/api/reservas", json=reserva()
    ).status_code == 201

    assert client.post(
        "/api/reservas",
        json=reserva(fecha="2030-04-03")
    ).status_code == 201


    # T10 - Integrante C: pruebas del resumen diario.

def test_resumen_sin_reservas(client):
    respuesta = client.get(
        "/api/resumen?fecha=2030-04-02"
    )
    assert respuesta.status_code == 200

    resumen = respuesta.json
    assert resumen["total"] == 0
    assert resumen["capacidad"] == 18
    assert resumen["porcentaje"] == 0
    assert all(
        fila["reservas"] == 0
        for fila in resumen["por_recurso"]
    )


def test_resumen_por_recurso(client):
    assert client.post(
        "/api/reservas", json=reserva()
    ).status_code == 201

    assert client.post(
        "/api/reservas",
        json=reserva(persona_id=2, recurso_id=2)
    ).status_code == 201

    respuesta = client.get(
        "/api/resumen?fecha=2030-04-02"
    )
    assert respuesta.status_code == 200

    resumen = respuesta.json
    assert resumen["total"] == 2
    assert resumen["capacidad"] == 18
    assert resumen["porcentaje"] == 11.1

    conteos = {
        fila["recurso"]: fila["reservas"]
        for fila in resumen["por_recurso"]
    }
    assert conteos == {"Recurso A": 1, "Recurso B": 1}


def test_resumen_fecha_invalida(client):
    respuesta = client.get(
        "/api/resumen?fecha=incorrecta"
    )
    assert respuesta.status_code == 400

    respuesta = client.get("/api/resumen")
    assert respuesta.status_code == 400
