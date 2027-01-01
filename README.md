# ppt-personal

Slides that look like your subject, not like everyone else's AI deck. One HTML file, plays in any browser, works offline.

Created and maintained by [vanimartech](https://github.com/vanimartech).

[繁體中文說明](README.zh-TW.md)

![Four slides from the night market example deck](assets/preview.svg)

## The problem

You ask for a presentation and get a purple gradient, three rounded cards and a slide called "Overview". It would fit any company, so it fits none.

## What it does

- Settles colors, type, layouts and motion on a one-page style card before drawing a slide
- Shows three different covers with your real title, so you choose by looking
- Writes headlines that make the argument when read alone
- Builds a deck with motion, full screen, touch control and text you can edit in the browser
- Finds text that leaves the slide or covers other text
- Handles English and Chinese, with line break rules for both

## Quick start

Download the repository and open `examples/night-market.en.html` in a browser. Press the arrow keys.

Start your own from `template/deck.html`, then check it:

```bash
python scripts/deckcheck.py my-deck.html --mode live
```

Python 3.9 or later. Nothing to install.

## Use it as an agent skill

Copy this folder into the skills directory of any agent that reads `SKILL.md` files, then ask: "Use ppt-personal to turn these notes into an eight-slide pitch."

No agent? Paste these into any AI chat, one at a time:

1. "Here are slides I like. Measure what they share: colors, type sizes, margins, where things sit. Do not design anything yet."
2. "Write a style card from that: five HEX colors, two fonts with sizes, six layouts, one kind of motion, and one visual idea that only fits my subject."
3. "Make three very different covers as HTML with my real title. I will pick one."
4. "Use the one I picked. List the headlines first, each a full sentence. After I agree, build the deck as one HTML file, one point per slide."

## Controls

| Key | Does |
| --- | --- |
| Arrows, space, tap, swipe | Move between slides |
| F | Full screen |
| E, then Esc | Edit text |
| Ctrl+S or Cmd+S | Download the edited deck |
| C | Layout check |

## Tests

```bash
python -m unittest discover tests
```

## Limits

It makes HTML, not `.pptx`. Printing to PDF drops the motion. Fonts come from the computer that plays the deck, so check the layout there before you go on stage. The checker counts and measures. It cannot tell whether a slide is beautiful or true.

## Originality

The code, text, template and example decks were written for this project. No third-party code, font, picture or template is bundled.

## License

MIT. See [LICENSE](LICENSE).
