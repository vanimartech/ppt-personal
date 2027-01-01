import contextlib
import io
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import deckcheck  # noqa: E402


def page(slides, title="Deck", lang="en", css="@media (prefers-reduced-motion: reduce) {}"):
    return f'<html lang="{lang}"><title>{title}</title><style>{css}</style><main>{slides}</main></html>'


def messages(html, level=None, mode="live"):
    return " ".join(f["message"] for f in deckcheck.judge(html, mode) if level in (None, f["level"]))


GOOD = "<section><h1>Repeat buyers pay for the first ad</h1></section>"


class DeckCheckTest(unittest.TestCase):
    def test_clean_deck(self):
        self.assertEqual(deckcheck.judge(page(GOOD)), [])

    def test_examples_are_clean(self):
        for path in (ROOT / "examples").glob("*.html"):
            self.assertEqual(deckcheck.judge(path.read_text(encoding="utf-8")), [], path.name)

    def test_template_is_reported_as_unfinished(self):
        html = (ROOT / "template" / "deck.html").read_text(encoding="utf-8")
        self.assertIn("Unfinished", messages(html, "FIX"))
        self.assertIn("placeholder", messages(html, "FIX"))

    def test_examples_use_the_template_engine(self):
        def engine(path):
            return path.read_text(encoding="utf-8").split("/* ENGINE.")[1]
        for path in (ROOT / "examples").glob("*.html"):
            self.assertEqual(engine(path), engine(ROOT / "template" / "deck.html"), path.name)

    def test_missing_basics(self):
        found = messages(page("<section><p>Hi</p><img src='a.png'></section>", title="", lang="", css=""), "FIX")
        for word in ("lang", "title", "h1 or h2", "alt", "reduced motion"):
            self.assertIn(word, found)

    def test_labels_in_two_languages(self):
        self.assertIn("label", messages(page("<section><h2>Thank you!</h2></section>")))
        self.assertIn("label", messages(page("<section><h2>市場分析</h2></section>")))

    def test_word_weight(self):
        self.assertEqual(deckcheck.weigh("don't stop at 3.5"), 4)
        self.assertEqual(deckcheck.weigh("排隊的人"), 2)

    def test_limit_depends_on_mode(self):
        html = page(f"<section><h1>Point</h1><p>{'word ' * 60}</p></section>")
        self.assertIn("Split", messages(html))
        self.assertNotIn("Split", messages(html, mode="read"))

    def test_remote_files(self):
        html = page(GOOD + "<img alt='' src='https://example.com/a.png'>", css="@import '//example.com/a.css';")
        self.assertEqual(messages(html).count("internet"), 2)

    def test_link_in_text_is_not_a_remote_file(self):
        self.assertNotIn("internet", messages(page("<section><h1>Point <a href='https://example.com'>x</a></h1></section>")))

    def test_repeated_layout(self):
        slide = "<section data-layout='cards'><h2>Point made</h2></section>"
        self.assertNotIn("in a row", messages(page(slide * 2)))
        self.assertIn("in a row", messages(page(slide * 3)))

    def test_exit_codes(self):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(deckcheck.main([str(ROOT / "examples" / "night-market.en.html")]), 0)
            self.assertEqual(deckcheck.main([str(ROOT / "template" / "deck.html")]), 1)
            self.assertEqual(deckcheck.main(["missing.html"]), 2)


if __name__ == "__main__":
    unittest.main()
