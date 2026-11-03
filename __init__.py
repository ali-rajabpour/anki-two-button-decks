"""Two-Button Decks: show only Again and Good on the deck presets you choose."""

from __future__ import annotations

from aqt import gui_hooks, mw
from aqt.qt import QMenu, qconnect

AGAIN, HARD, GOOD, EASY = 1, 2, 3, 4


def _enabled_presets() -> set[int]:
    conf = mw.addonManager.getConfig(__name__) or {}
    return {int(i) for i in conf.get("presets", [])}


def _set_preset(preset_id: int, enabled: bool) -> None:
    conf = mw.addonManager.getConfig(__name__) or {}
    ids = {int(i) for i in conf.get("presets", [])}
    if enabled:
        ids.add(preset_id)
    else:
        ids.discard(preset_id)
    conf["presets"] = sorted(ids)
    mw.addonManager.writeConfig(__name__, conf)


def _preset(deck_id: int) -> dict | None:
    """Options preset of a deck, or None for filtered decks (they have no preset)."""
    conf = mw.col.decks.config_dict_for_deck_id(deck_id)
    return None if conf.get("dyn") else conf


def is_two_button(card) -> bool:
    # Cards in a filtered deck follow the preset of their home deck.
    preset = _preset(card.odid or card.did)
    return preset is not None and int(preset["id"]) in _enabled_presets()


def filter_buttons(buttons, reviewer, card):
    if not is_two_button(card):
        return buttons
    # Good keeps ease 3, so it stays the default button and Space still answers Good.
    return tuple(b for b in buttons if b[0] in (AGAIN, GOOD))


def block_hard_easy(ease_tuple, reviewer, card):
    proceed, ease = ease_tuple
    if proceed and ease in (HARD, EASY) and is_two_button(card):
        # Ignore the press rather than remapping it, so a stray 2 or 4 does nothing.
        return (False, ease)
    return ease_tuple


def add_menu_entry(menu: QMenu, deck_id: int) -> None:
    preset = _preset(deck_id)
    if preset is None:
        return
    preset_id = int(preset["id"])
    action = menu.addAction(f'Two-button mode for preset "{preset["name"]}"')
    action.setCheckable(True)
    action.setChecked(preset_id in _enabled_presets())
    qconnect(action.toggled, lambda on: _set_preset(preset_id, on))


gui_hooks.reviewer_will_init_answer_buttons.append(filter_buttons)
gui_hooks.reviewer_will_answer_card.append(block_hard_easy)
gui_hooks.deck_browser_will_show_options_menu.append(add_menu_entry)
