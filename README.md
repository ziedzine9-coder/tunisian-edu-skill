# tunisian-edu · سكيل اللهجة التونسية للمحتوى التعليمي

A Claude skill for writing **natural Tunisian Arabic (الدارجة التونسية)** in educational content (lesson scripts, video captions, voiceover scripts, quizzes) and for checking a text for MSA words that should be Tunisian.

سكيل لـ Claude يكتب بدارجة تونسية طبيعية للدروس والفيديوهات التعليمية، ويراجع النصوص ويقترح البديل التونسي للكلمات الفصحى.

## What's inside

```
skills/tunisian-edu/
├── SKILL.md                     instructions Claude follows
├── references/
│   ├── style-guide.md           grammar, spelling and register rules
│   └── classroom-phrases.md     ready-made teacher phrases
├── scripts/
│   ├── check_tunisian.py        MSA → Tunisian checker (report, --fix, --json)
│   ├── lookup.py                English ↔ Tunisian sentence search, word frequencies
│   └── build_freq.py            rebuild the frequency list from Barcha
└── data/
    ├── msa2tn.tsv               hand-made MSA → Tunisian lexicon (add to it!)
    ├── edu_terms.txt            curriculum terms that are never flagged
    ├── tn_freq.tsv              80k Tunisian word counts (from Barcha)
    └── barcha_pairs.tsv         5.5k English ↔ Tunisian pairs (from Barcha)
```

## Install

**Claude Code** (as a plugin, straight from this repository):

```
/plugin marketplace add ziedzine9-coder/tunisian-edu-skill
/plugin install tunisian-edu@tunisian-edu
```

**claude.ai** (Settings → Capabilities → Skills → Upload): zip the `skills/tunisian-edu` folder and upload the zip.

**Any agent**: copy `skills/tunisian-edu` into your skills folder (for Claude Code: `~/.claude/skills/`).

## Use the checker on its own

```bash
python3 skills/tunisian-edu/scripts/check_tunisian.py lesson.txt
echo "لماذا يجب أن ننتبه؟" | python3 skills/tunisian-edu/scripts/check_tunisian.py - --fix
python3 skills/tunisian-edu/scripts/lookup.py "don't understand"
```

Python 3.8+ only, no dependencies.

## Contributing

Add rows to `data/msa2tn.tsv` (tab-separated: MSA, Tunisian alternatives separated by `|`, `strong` or `hint`, note) and terms to `data/edu_terms.txt`. Keep examples clean and suitable for children.

## Credits

Word counts and translation pairs come from [Barcha](https://github.com/wa3dbk/Barcha) by Waad Ben Kheder (MIT). See `NOTICE`.
