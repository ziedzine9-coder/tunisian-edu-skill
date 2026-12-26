---
name: tunisian-edu
description: Write natural Tunisian Arabic dialect (الدارجة التونسية / Derja / Tounsi) for educational content - lesson scripts, on-screen text and voiceover scripts for videos, quizzes, explanations for pupils - and check a text for MSA (fusha) words that should be Tunisian. Keeps curriculum terms as they are taught in Tunisian schools. Use whenever the user wants something written "بالتونسي", "بالدارجة", "en tunisien", "in Tunisian dialect", or asks to convert MSA or French text to Tunisian, including when it feeds a video skill (manim-lessons, video-explainer, lesson-pdf-to-video, animation-studio).
---

# Tunisian dialect for educational content

Goal: text that sounds like a good Tunisian teacher talking to pupils. Not MSA with a few dialect words, not Egyptian or Levantine, and not a caricature. The reference is the dialect of Tunis, understood across the country.

The skill ships three tools (run them with `python3 -I`, from any folder):

| tool | what it does |
|---|---|
| `scripts/check_tunisian.py <file or ->` | flags MSA words, suggests Tunisian ones with their count in a 2-million-line Tunisian corpus, gives a score; `--fix` applies the safe replacements; `--json` for scripts |
| `scripts/lookup.py <english or tunisian>` | finds real English↔Tunisian sentence pairs ("how do you say…"); `--freq w1 w2` shows how often words are used |
| `scripts/build_freq.py <barcha clone>` | rebuilds the frequency list from the Barcha corpus |

`<skill-dir>` below is the folder of this SKILL.md.

## When to use Tunisian, and when not

- **Lessons and educational explainers** (maths, science, language, revision): Tunisian dialect, with curriculum terms in MSA. This skill.
- **Historical stories, legends, novels and narrated tales** (e.g. Elissa and Carthage, Hannibal, religious history): **Modern Standard Arabic**, not Tunisian. Do not run the Tunisian checker on them.

This is the user's standing choice; follow it unless they ask otherwise for a specific video.

## Workflow

1. **Pin down the audience.** Grade or age, subject, and where the text goes (on-screen captions need short lines; a voiceover can be longer). Ask once if it is not clear.
2. **Write directly in Tunisian.** Do not write MSA and translate it: the sentence structure gives it away. Follow `references/style-guide.md` (grammar and spelling) and use the teacher phrases in `references/classroom-phrases.md`.
3. **Keep the school terms.** Words a pupil will meet in the textbook and the exam stay as taught: البسط، المقام، التبخّر، الفاعل… (list in `data/edu_terms.txt`; add the lesson's own terms there). For subjects taught in French (maths and sciences from the collège onwards), keep the French term and explain it in Tunisian: «الـ fraction، يعني الكسر».
4. **Check it.**
   ```bash
   python3 -I <skill-dir>/scripts/check_tunisian.py script.txt
   ```
   Fix every ✗ by rewriting the sentence, not only swapping the word: `--fix` swaps words mechanically and can break agreement (جزء من حاجة كاملة). Read each ? by hand. A word "not found in the corpus" is often a typo or a formal word: rethink it. Aim for a score of 95 or more.
5. **Read it aloud in your head.** If a Tunisian parent would not say it that way at home, rewrite it.

## Core rules (the full guide is in references/style-guide.md)

- Negation wraps the verb: ما فهمتش، ما فمّاش، موش صعيب. Never «لا أفهم».
- Future and purpose: باش. «باش نتعلّمو اليوم…»، «باش تفهم».
- Questions: شنوّة، علاش، وقتاش، وين، كيفاش، قدّاش، شكون. No هل.
- First person plural ends in -و: نحسبو، نشوفو، نبداو.
- "There is": فمّا / ما فمّاش. "Now": توّا. "A lot / very": برشا، ياسر. "Only": برك. "Also": زادة. "Must": يلزم.
- Possession with متاع: «الكرّاس متاعك».
- إنتِ is used for both a boy and a girl; إنتوما for a group.
- Write ڨ for the Tunisian /g/ sound in dialect words (ڨال in rural speech, but ڨدّاش is not a word: قدّاش). When unsure, use the spelling with the higher corpus count: `lookup.py --freq`.
- Use Arabic script, not Arabizi (3, 7, 9), unless the user asks.
- Keep it clean and kind: the corpus contains everyday social-media language; never copy insults, politics or names of real people from it into lessons.

## Example

MSA draft: «لماذا يجب أن ننتبه إلى المقام؟ لأنه يخبرنا إلى كم جزءا قسمنا الشيء.»

Tunisian: «علاش يلزمنا نردّو بالنا للمقام؟ خاطر هو اللي يقلّنا قدّاش من جزء قسمنا الحاجة.»

## With video skills

Write and check the script here first, then hand the checked text to the video skill (manim-lessons, video-explainer, lesson-pdf-to-video, animation-studio, hyperframes-video). On-screen lines: 6 to 10 words each. Text-to-speech voices read Tunisian with MSA vowels. For a voiceover script, follow `references/pronunciation.md`: curriculum terms with full MSA harakat, everyday words in Tunis dialect with no imala, sukun only on certain initial clusters. Captions keep the normal spelling. The user's ear is the judge; a human recording remains the most faithful option. When the user says a word was pronounced wrong, fix it in the script, add a row to the corrections log at the end of `references/pronunciation.md` (and a general rule if it is one), and apply every logged correction to all later scripts.

## Data and credit

`data/tn_freq.tsv` (word counts) and `data/barcha_pairs.tsv` (English↔Tunisian pairs) are derived from **Barcha** by Waad Ben Kheder, MIT licence: https://github.com/wa3dbk/Barcha. `data/msa2tn.tsv` is the hand-made MSA→Tunisian lexicon used by the checker: add rows to it as you meet new words (tab-separated: MSA, alternatives separated by |, strong or hint, note).
