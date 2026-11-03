# Two-Button Decks

An Anki desktop add-on that hides the **Hard** and **Easy** buttons on the decks you choose, leaving only **Again** and **Good**. The Hard and Easy keys (2 and 4 by default) are blocked on those decks too, so a stray keypress does nothing.

## Why

With FSRS, many people grade pass/fail: Again when you forgot, Good when you remembered. Hard and Easy are easy to misuse (pressing Hard on a card you actually recalled, for example) and that feeds noise into FSRS. This add-on removes the temptation on the decks where you want pass/fail, and leaves your other decks alone.

## Install

- **AnkiWeb**: Tools > Add-ons > Get Add-ons, then enter code `768392866` and restart Anki. Listing: <https://ankiweb.net/shared/info/768392866>
- **From file**: download `two-button-decks.ankiaddon` from the [latest release](https://github.com/ali-rajabpour/anki-two-button-decks/releases/latest), then Tools > Add-ons > Install from file. Restart Anki.

Requires Anki 23.10 or later (the version that brought FSRS and the v3-only scheduler). Developed against 26.09.

## Usage

On the main deck list, click the gear next to a deck and tick **Two-button mode for preset "..."**.

The setting belongs to the deck's **options preset**, not the single deck, so every deck sharing that preset switches together. To use two-button mode on only some decks, give those decks their own preset in Deck Options.

While reviewing an enabled deck:

- Only Again and Good are shown.
- Good stays the default button, so Space and Enter still answer Good. 1 and 3 work as usual.
- 2 and 4 are ignored. They are not converted to Good.

**Filtered decks** have no preset of their own, so the menu entry does not appear on them. A card studied in a filtered deck follows the setting of its home deck's preset.

The list of enabled presets is stored in the add-on's own config (Tools > Add-ons > Two-Button Decks > Config). Anki's deck options are not modified.

## Limitations

- Desktop only. AnkiDroid, AnkiMobile and AnkiWeb do not run add-ons and still show all four buttons. Grade pass/fail by habit there.
- Answers given through other add-ons or tools that bypass the desktop reviewer are not blocked.

## Development

```sh
python3 -m venv .venv
.venv/bin/pip install "aqt==26.9.3" pytest
.venv/bin/python -m pytest -q tests
./build.sh   # writes dist/two-button-decks.ankiaddon
```

## License

MIT, see [LICENSE](LICENSE).
