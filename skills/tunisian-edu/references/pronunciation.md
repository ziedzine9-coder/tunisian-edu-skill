# Pronunciation for voiceover scripts (text-to-speech)

Arabic TTS voices learned Arabic from MSA, so they read Tunisian text with MSA vowels. A voiceover script can be nudged toward Tunisian with a few marks, but only where the rule is certain. These rules were checked by a Tunisian speaker on a real voiceover; follow them exactly.

## 1. Curriculum terms: MSA pronunciation, full harakat

Words the pupil meets in the textbook are pronounced as in MSA, with every vowel. Write them with full harakat so the voice does not shorten them:

الكُسُور · الكَسْر · البَسْط · المَقَام · رُبُع · نِصْف · العَدَد · المِسَاحَة · المُحِيط · الزَّاوِيَة · التَّبَخُّر · الفَاعِل

Do not reduce their article («الكسور», never «لكسور»).

## 2. Everyday words: Tunis dialect

- **No imala.** In the dialect of Tunis the long ā stays ā: كان (not كين), الجاي (not الجي), ساهلة (not سيهلة), بالكم (not بيلكم), علاش. Imala (ā → ē) belongs to other regions; use it only if the user asks for that region.
- **Initial consonant clusters** are fine and help: mark the first consonant with sukun when the dialect drops its vowel: عْلى، نْقَسْموها، كْليتْ، خْذينا، نِكْتْبو، قْسَمْناها.
- Keep the normal spelling of everything else (ردّو بالكم، توّا، برشا، موش، فمّا). Over-marking makes the voice worse.
- Do not write the article as لْ in everyday words; the voice already reduces it enough.

## 3. The letter ق is always a full /q/

Tunisians pronounce ق as a full qaf: قَطْعَة، قْطَع، قَدَّاش، نْقَسْموها. Some Arabic TTS voices have a Levantine accent and turn it into a glottal stop («إطعة», «أسموها»), which sounds Lebanese, not Tunisian. Put harakat on every word with ق in the voice script (قَطْعَة، القَطْعَة، قَدَّاش، نْقَسْمُوها); with full harakat the voice keeps the qaf. Prefer a voice whose accent is "modern standard".

## 4. On-screen text

Captions keep the normal spelling (no sukun, no extra harakat). The marked-up version is only for the voice.

## 5. Checking

No tool can judge the accent: let the user listen. Whisper transcription of the voice is a weak hint at best.

## 6. Corrections log (from a native speaker, newest last)

Each time the user flags a word that the voice says wrong, add one row here and apply it from then on. Never remove a row without the user asking.

| date | heard (wrong) | correct | rule |
|---|---|---|---|
| 2026-12-26 | كين، الجي، سيهلة | كان، الجاي، ساهلة | no imala in Tunis dialect |
| 2026-12-26 | لكسور | الكُسُور | curriculum terms in MSA with full harakat |
| 2026-12-26 | إطعة، أسموها | قَطْعَة، قْطَع، نْقَسْموها | ق is a full qaf: put harakat on every ق word |
