---
name: ppt-personal
description: Designs an animated slide deck with its own look as one HTML file that plays in any browser, offline. Settles the style first, shows three covers to pick from, then builds and checks every slide. Use when someone asks for a presentation, pitch, talk, lecture or report deck, wants old slides to look better, or complains that AI slides all look the same. Also for Traditional Chinese requests such as 做簡報、投影片、提案簡報、簡報不要有 AI 味.
license: MIT
compatibility: The deck needs only a modern browser. The optional checker needs Python 3.9 or later, standard library only. No network access needed.
metadata:
  author: vanimartech
  version: "1.0.0"
---

# ppt-personal

Created by vanimartech.

A deck looks generic when the first slide is drawn before anyone decides how the deck should look. This skill makes that decision first, on paper, and lets the user choose with their eyes.

If the user needs an editable `.pptx`, say that this skill makes HTML and use a PowerPoint tool instead. The brief and style card below still help.

## 1. Brief

Find out four things. Take them from the conversation when they are already there, and ask for the rest in one message.

- **Who** is in the room, and what should they do afterwards?
- **Live or read?** Live decks are spoken over: up to 35 words a slide. Read decks travel alone: up to 110.
- **How long?** With no answer, plan about one slide per minute for live.
- **What material exists?** Text, numbers, pictures, brand rules.

If something small is missing, assume, say so, and go on. Stop only when there is no subject.

## 2. Taste

Ask for two to five pictures of slides, posters or pages the user likes. Without pictures, look inside the subject: its tools, materials, signs, packaging, light, decade.

Write down what the pictures have in common as measurements, not moods. "Calm and premium" cannot be built. "One dark color on 80% of the area, headline a fifth of the slide height, everything hangs from the left edge" can.

Learn the rules behind a picture. Do not copy its logo, photographs, illustrations, wording or exact layout.

## 3. Style card

Write this in the chat before any HTML:

| Line | Write |
| --- | --- |
| Colors | Paper, ink, base, signal and one extra, as HEX. Signal has one meaning in the whole deck |
| Type | Headline and text fonts, weights, sizes in units |
| Layouts | One line each for cover, statement, comparison, number, steps and close |
| Motion | One way of arriving, with its speed |
| Keepsake | One visual idea that only fits this subject and returns on every slide |

Test the card: swap the subject for another company. If nothing on the card has to change, it is not finished.

## 4. Three covers

Build three covers with the real title. Make them differ in background, type and composition, not just color:

- one that is safest to read
- one that is louder than the user would dare
- one that grows out of the subject

Show them, recommend one, and wait for the choice. Skip the wait if the user set a brand style, asked for the finished deck in one go, or told you not to ask.

## 5. Story before slides

List the headlines alone. Each is a sentence that claims something. "Repeat buyers pay for the first ad" is a headline, "Market analysis" is a folder name. Read the list aloud: it should make the argument without the slides.

- One point per slide. If it does not fit, make two slides. Never shrink the type.
- Use only numbers, quotes and cases the user gave or you verified, with the source on the slide. Otherwise write `TODO: what is missing`.
- End on what the audience should do, not on a thank you.

## 6. Build

Copy `template/deck.html`. Fill in `:root` from the style card, then write layouts in part 3 of the style block. Leave the engine alone. Look at `examples/` for a finished deck.

- Every length is `calc(N * var(--u))`. One unit is 1% of the slide width, and a slide is 100 by 56.25 units.
- Text is at least 1.25 units, body about 2, headlines 4.5 or more.
- Each slide is a `<section>` with a `data-layout` name and one `h1` or `h2`.
- `data-in` makes an element arrive, in HTML order. Use it on up to eight elements, so the speaker never waits.
- `data-bleed` marks decoration that leaves the slide on purpose.
- Embed pictures as `data:` addresses, with `alt` text.
- Put all colors in `:root`.

Keep away from habits that give a deck away: purple gradients, glass cards, glow, emoji bullets, three rounded boxes on every slide, everything centered, icons that mean nothing, charts without data.

### Chinese, Japanese and Korean text

- Set `lang` correctly, for example `zh-Hant-TW`. It decides which glyphs appear.
- Name a font from each system, such as `"PingFang TC", "Microsoft JhengHei"`.
- Break headlines by hand with `<br>` at a pause. Never leave one character or a punctuation mark alone on a line.
- Use line height 1.15 to 1.3 for headlines and 1.5 to 1.7 for text. Do not use italics.
- Write in the local wording of the audience, not a converted script.

## 7. Check

1. `python scripts/deckcheck.py deck.html --mode live`. Clear every `FIX`. Explain or fix each `REVIEW`.
2. Open `deck.html?check` in a browser. Text outside the slide or on top of other text gets a pink outline, and the list goes to the console and to `data-check` on `<html>`. Pressing C does the same.
3. Take a picture of every slide at 1280 x 720 (`deck.html#3` opens slide 3) after the motion ends, and look at each one. Then one at phone size.
4. Look for what scripts miss: weak contrast, lonely words, three similar slides in a row.

If you cannot take pictures, say that the slides were not checked by eye.

## 8. Hand over

Give the file, the style in one sentence, and the list of assumptions and `TODO`s. Add the controls:

| Key | Does |
| --- | --- |
| Arrows, space, tap, swipe | Move. Tapping the left third goes back |
| F | Full screen |
| E, then Esc | Edit the text on the slide |
| Ctrl+S or Cmd+S | Download the edited deck |
| C | Layout check |

Printing to PDF gives one slide per page, without motion. Fonts differ between computers, so run the check again on the one used on stage. Ask before putting a deck online.
