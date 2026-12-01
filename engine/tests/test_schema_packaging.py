"""Schema packaging tests (decision D4).

The JSON schemas live inside the package (``pnata_engine/schema``) so that a
normal, non-editable install can find them. These tests check that the schemas
are reachable as package resources and that ``scene_v3`` loads them that way.

Note: pytest normally runs against an editable install, so these tests alone
cannot prove that a non-editable install works. That proof comes from the
``packaging`` job in ``.github/workflows/engine-tests.yml``.
"""
import json
from importlib import resources

import pytest
from jsonschema import Draft202012Validator

from pnata_engine import scene_v3
from pnata_engine.scene_v3 import SceneV3Error

SCHEMA_NAMES = (
    "scene-project-v0.2.schema.json",
    "scene-project-v0.3.schema.json",
)


@pytest.mark.parametrize("name", SCHEMA_NAMES)
def test_schema_is_a_package_resource(name):
    resource = resources.files("pnata_engine") / "schema" / name
    assert resource.is_file()
    schema = json.loads(resource.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)


def test_scene_v3_loads_schema_from_package_resource():
    schema = scene_v3._load_schema()
    assert schema["$id"].endswith("scene-project-v0.3.schema.json")


def test_missing_schema_gives_a_clear_error(monkeypatch):
    monkeypatch.setattr(scene_v3, "_SCHEMA_NAME", "does-not-exist.schema.json")
    with pytest.raises(SceneV3Error, match="Cannot load packaged schema"):
        scene_v3._load_schema()
