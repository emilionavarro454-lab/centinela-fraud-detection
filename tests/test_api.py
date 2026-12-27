"""Pruebas de la API: arranque, predicción de ejemplo y validación de entrada."""

import json
import sys
from pathlib import Path

import pytest

API = Path(__file__).resolve().parents[1] / "outputs" / "api"
sys.path.insert(0, str(API))

from app import Solicitud, predecir, salud  # noqa: E402

EJEMPLO = json.loads((API / "ejemplo_solicitud.json").read_text(encoding="utf-8"))


def test_salud():
    assert salud()["estado"] == "operativo"


def test_prediccion_de_ejemplo():
    r = predecir(Solicitud(**EJEMPLO))
    assert 0 <= r["probabilidad_fraude"] <= 1
    assert r["decision"] in {"REVISION_MANUAL", "APROBACION"}
    assert len(r["factores_principales"]) == 3


def test_rechaza_campos_desconocidos():
    with pytest.raises(ValueError):
        Solicitud(**EJEMPLO, campo_inventado=1)
