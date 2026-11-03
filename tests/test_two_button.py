import importlib.util
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("two_button_decks", ROOT / "__init__.py")
addon = importlib.util.module_from_spec(spec)
spec.loader.exec_module(addon)

FOUR = ((1, "Again"), (2, "Hard"), (3, "Good"), (4, "Easy"))
# deck id -> deck options; 30 is a filtered deck
DECKS = {10: {"id": 1, "name": "Pass/Fail"}, 20: {"id": 2, "name": "Default"}, 30: {"dyn": 1}}


class FakeAddonManager:
    def __init__(self, presets):
        self.conf = {"presets": presets}

    def getConfig(self, module):
        return dict(self.conf)

    def writeConfig(self, module, conf):
        self.conf = conf


@pytest.fixture
def mw(monkeypatch):
    fake = SimpleNamespace(
        addonManager=FakeAddonManager([1]),
        col=SimpleNamespace(decks=SimpleNamespace(config_dict_for_deck_id=DECKS.__getitem__)),
    )
    monkeypatch.setattr(addon, "mw", fake)
    return fake


def card(did, odid=0):
    return SimpleNamespace(did=did, odid=odid)


def test_filter_buttons(mw):
    assert addon.filter_buttons(FOUR, None, card(10)) == ((1, "Again"), (3, "Good"))
    assert addon.filter_buttons(FOUR, None, card(20)) == FOUR
    # filtered deck: home deck's preset decides
    assert addon.filter_buttons(FOUR, None, card(30, odid=10)) == ((1, "Again"), (3, "Good"))
    assert addon.filter_buttons(FOUR, None, card(30, odid=20)) == FOUR


def test_block_hard_easy(mw):
    for ease in (2, 4):
        assert addon.block_hard_easy((True, ease), None, card(10)) == (False, ease)
        assert addon.block_hard_easy((True, ease), None, card(20)) == (True, ease)
    for ease in (1, 3):
        assert addon.block_hard_easy((True, ease), None, card(10)) == (True, ease)
    # an earlier hook's veto is preserved
    assert addon.block_hard_easy((False, 3), None, card(10)) == (False, 3)


def test_toggle_preset(mw):
    addon._set_preset(2, True)
    assert mw.addonManager.conf["presets"] == [1, 2]
    addon._set_preset(1, False)
    assert mw.addonManager.conf["presets"] == [2]
    assert addon.filter_buttons(FOUR, None, card(10)) == FOUR


def test_menu_entry(mw):
    class Action:
        def __init__(self, text):
            self.text, self.checked = text, False
            self.toggled = SimpleNamespace(connect=lambda fn: setattr(self, "slot", fn))

        def setCheckable(self, _):
            pass

        def setChecked(self, v):
            self.checked = v

    class Menu:
        actions = []

        def addAction(self, text):
            self.actions.append(Action(text))
            return self.actions[-1]

    menu = Menu()
    addon.add_menu_entry(menu, 30)  # filtered deck: no entry
    assert menu.actions == []
    addon.add_menu_entry(menu, 10)
    (action,) = menu.actions
    assert action.text == 'Two-button mode for preset "Pass/Fail"' and action.checked
    action.slot(False)
    assert mw.addonManager.conf["presets"] == []
