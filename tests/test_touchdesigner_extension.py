"""The TouchDesigner component's Python API, run against a stand-in for its OSC Out DAT."""

import json
import runpy
from pathlib import Path
from typing import Any

import pytest

BUILD = Path(__file__).parents[1] / "touchdesigner" / "build_example.py"


class FakeOscOut:
    def __init__(self) -> None:
        self.sent: list[tuple[str, list[Any]]] = []

    def sendOSC(self, address: str, args: list[Any]) -> None:
        self.sent.append((address, args))


class FakeComponent:
    def __init__(self) -> None:
        self.oscout = FakeOscOut()

    def op(self, name: str) -> FakeOscOut:
        assert name == "oscout"
        return self.oscout


@pytest.fixture
def component() -> tuple[Any, FakeOscOut]:
    namespace: dict[str, Any] = {}
    exec(runpy.run_path(str(BUILD))["EXTENSION"], namespace)
    owner = FakeComponent()
    return namespace["StreamTurboExt"](owner), owner.oscout


def test_set_sends_each_setting_to_its_address(component: tuple[Any, FakeOscOut]) -> None:
    ext, osc = component
    ext.Set(strength=0.5, temporal_coherence=False)
    ext.Set("/source/transport", "spout")
    assert osc.sent == [
        ("/streamturbo/strength", [0.5]),
        ("/streamturbo/temporal_coherence", [0]),
        ("/streamturbo/source/transport", ["spout"]),
    ]


def test_prompts_accepts_text_pairs_and_dicts(component: tuple[Any, FakeOscOut]) -> None:
    ext, osc = component
    ext.Prompts(["ice", ("fire", 0.5), {"text": "冰"}])
    address, [blend] = osc.sent[0]
    assert address == "/streamturbo/prompts"
    assert json.loads(blend) == [
        {"text": "ice", "weight": 1},
        {"text": "fire", "weight": 0.5},
        {"text": "冰", "weight": 1},
    ]


def test_prompt_presets_and_sync(component: tuple[Any, FakeOscOut]) -> None:
    ext, osc = component
    ext.Prompt("glass city")
    ext.RecallPreset("Glass")
    ext.SavePreset("Mine")
    ext.Sync()
    assert osc.sent == [
        ("/streamturbo/prompt", ["glass city"]),
        ("/streamturbo/preset/recall", ["Glass"]),
        ("/streamturbo/preset/save", ["Mine"]),
        ("/streamturbo/sync", []),
    ]
