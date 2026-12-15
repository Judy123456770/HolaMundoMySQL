
import sys
import os

sys.path.insert(0, os.path.abspath("src"))

from app import app


def test_pagina_inicio(monkeypatch):

    class CursorFalso:
        def execute(self, consulta):
            pass

        def fetchone(self):
            return ("Conexión exitosa con MySQL",)

        def close(self):
            pass

    class ConexionFalsa:
        def cursor(self):
            return CursorFalso()

        def close(self):
            pass

    monkeypatch.setattr(
        "app.conectar_bd",
        lambda: ConexionFalsa()
    )

    cliente = app.test_client()
    respuesta = cliente.get("/")

    assert respuesta.status_code == 200
    assert b"Hola Mundo" in respuesta.data
    assert b"MySQL" in respuesta.data
    assert b"Conexi\xc3\xb3n exitosa con MySQL" in respuesta.data
