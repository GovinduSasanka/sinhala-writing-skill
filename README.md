# Sinhala Writing Skill (සිංහල ලිවීම)

An [Agent Skill](https://docs.claude.com/en/docs/claude-code/skills) that helps Claude (and other AI coding agents) write, translate, edit and review **Sinhala that reads as if a real Sri Lankan wrote it**: not stiff, not translated, and not obviously AI-generated.

Fluent AI Sinhala is usually grammatical, but native readers still spot it straight away. It mixes the formal and spoken registers, follows English word order, uses calques like "A හරි B හරි" for "either/or", relies on em dashes, says "ඔබගේ" everywhere, and every sentence has the same rhythm. This skill gives the model the rules, examples and a linter it needs to avoid those tells.

## What it covers

- **Choosing a register and keeping to it.** Sinhala is diglossic: written (ලිඛිත) and spoken (කථන) Sinhala differ in verbs, pronouns and particles. The skill defines four registers and when to use each one:

| # | Register | Verbs look like | Use for |
|---|---|---|---|
| 1 | Formal written | කරයි, කළේ ය, වේ, ඇත | news, reports, essays, official letters |
| 2 | Semi-spoken written | කරනවා, කරන්න පුළුවන්, ඕනේ, නැහැ | how-to guides, ebooks, ads, captions, UI text |
| 3 | Spoken narration + dialogue | ගියා, කිව්වා, නෑ, මං, -නේ | modern stories, diaries, blogs, scripts |
| 4 | Pure dialogue / chat | everything spoken | dialogue lines, WhatsApp/Facebook chat |

- **Writing in Sinhala, not translating:** plan in notes, then write each paragraph the way a Sri Lankan writer would.
- **The AI tells, from blind native-judge tests:**
  - saying things twice
  - text that is too even and too polished
  - over-explaining
  - invented flourishes
  - calques
  - words from the wrong register
- **Grammar:**
  - agreement in formal Sinhala
  - cases and postpositions
  - the focus forms (-න්නේ) and the question particles ද and නේද
  - spelling (ණ/න, ළ/ල, ශ/ෂ/ස)
  - Unicode ZWJ conjuncts (ප්‍ර, ක්‍ර, ශ්‍රී)
- **English tech terms the Sri Lankan way:** `App එක`, `Settings වලට`, `Copy කරන්න`, with a term list.
- **Fiction and dialogue:** kinship terms, pronouns by relationship, narrator voice, native idioms.
- **A linter**, `tools/check.py`, that flags register mixing, broken conjuncts, AI tells, repetition and a monotone sentence rhythm.

## Install

### Claude Code

Copy the `sinhala-writing` folder into your skills folder:

```bash
# all projects (personal skill)
git clone https://github.com/GovinduSasanka/sinhala-writing-skill.git
cp -r sinhala-writing-skill/sinhala-writing ~/.claude/skills/

# or one project only
cp -r sinhala-writing-skill/sinhala-writing <your-project>/.claude/skills/
```

On Windows (PowerShell):

```powershell
git clone https://github.com/GovinduSasanka/sinhala-writing-skill.git
Copy-Item -Recurse sinhala-writing-skill\sinhala-writing $HOME\.claude\skills\
```

Claude loads the skill automatically whenever you ask for Sinhala text. You can also call it directly with `/sinhala-writing`.

### Claude.ai / Claude apps

Zip the `sinhala-writing` folder and upload it under **Settings → Capabilities → Skills**.

### Other agents

`SKILL.md` is plain Markdown. Any agent that can read files can use it: point it at `sinhala-writing/SKILL.md` and tell it to read the reference file for the register it is writing in.

## Usage

Just ask in normal words:

> Translate this product guide into Sinhala for Sri Lankan adults.
>
> ලංකාවේ ගමක ඉන්න පුංචි කෙල්ලෙක් ගැන කෙටි කතාවක් ලියන්න.
>
> Review this Sinhala Facebook ad. Does it sound AI-written?

The skill picks the register, writes in Sinhala from notes rather than translating sentence by sentence, then runs a self-edit and a checklist.

### The linter

```bash
python sinhala-writing/tools/check.py <file> --register formal|semi|story|chat
```

Example ([`examples/before.md`](examples/before.md), an AI-style line):

```
ඔබගේ ෆෝන් එකේ App එක Open කරන්න — ඊට පස්සේ Settings වලට යන්න. මෙය ඉතා පහසු වේ.
ඔබට ChatGPT හරි Gemini හරි පාවිච්චි කරන්න පුළුවන්.
```

```
Register profile outside quotes: spoken-verb hits 1, literary-verb hits 1
  SPOKEN-register text has literary sentence endings: වේ (check: labels/legal lines may be fine)
  Both registers present in narration: check for mixing
Tell x1: em/en dash: Sinhala prose uses comma or full stop
Tell x1: ඔබගේ: use ඔබේ
Tell x1: "A හරි B හරි" calque of either/or
```

After the fix ([`examples/after.md`](examples/after.md)) the linter flags nothing:

```
ෆෝන් එකේ App එක Open කරලා Settings වලට යන්න. හරිම ලේසියි.
ChatGPT, Gemini වගේ ඕනෑම එකක් පාවිච්චි කරන්න.
```

The linter needs only Python 3 and the standard library.

## Files

```
sinhala-writing/
├── SKILL.md                     main instructions: registers, AI tells, grammar, workflow, checklist
├── references/
│   ├── register_formal.md       formal written Sinhala: news, reports, letters, agreement
│   ├── register_guides.md       semi-spoken Sinhala for guides, ebooks, ads, UI; English-term list
│   ├── register_fiction.md      stories, children's books, dialogue, idioms
│   ├── grammar.md               diglossia, cases, postpositions, verbs, questions, Unicode
│   ├── grammar_book.md          notes on alphabet, spelling, sandhi and agreement (from a Sinhala grammar textbook)
│   ├── native_voice.md          a rewrite pass that makes translated text sound native
│   ├── exemplars.md             what to imitate in real news, narration and dialogue
│   └── wiki/
│       ├── corpus_raw.md        plain text of Sinhala Wikipedia articles (style reference, CC BY-SA 4.0)
│       ├── fetch.py             script that rebuilds the corpus from si.wikipedia.org
│       └── links.txt            article list used by fetch.py
└── tools/
    └── check.py                 the linter
examples/                        before/after sample for the linter
```

## How it was built

The skill grew out of producing a series of Sinhala AI how-to guides and was then extended to every register. The rules come from:

- a Sinhala grammar textbook (agreement, spelling, sandhi)
- Sinhala Wikipedia (native nouns, collocations and word order)
- real Sinhala news and online fiction, studied for sentence moves
- a transcribed printed Sinhala how-to book, used as the model for the semi-spoken register
- several rounds of **blind tests**, where a native-level judge compared AI drafts with human Sinhala written for the same brief. Section 3 of `SKILL.md` lists what gave the AI drafts away.

**What is not in this public repo:** the transcribed printed book (`corpus_book.md`) and the verbatim news and fiction passages from `exemplars.md`. They are other people's copyrighted text. The analysis notes are kept, and the skill works without them.

## Limits

- The skill makes AI Sinhala much better, but it is not a native speaker. For anything you publish or sell, have a Sri Lankan reader read it aloud before it goes out.
- Spelling in Sinhala Wikipedia text is not always right. The corpus is for style only; check spelling against `grammar_book.md`.
- Step 6 of the workflow suggests a second-model editing pass (for example with Codex). It is optional; skip it if you don't have another model.

## Contributing

Corrections from native speakers are very welcome. This is the most useful kind of contribution:

1. Open an issue with the Sinhala text the skill produced, what a native writer would say instead, and why (register, calque, wrong word, rhythm).
2. Or send a pull request that adds the pair to the right table: calques in `SKILL.md` section 5, guide terms in `register_guides.md`, idioms in `register_fiction.md`.
3. If you add a pattern to `tools/check.py`, include a short sample that triggers it.

Please don't add long passages copied from books, news sites or other people's stories. Short examples you wrote yourself are best.

## Licence

- Everything in this repo except the Wikipedia corpus: [MIT](LICENSE).
- `sinhala-writing/references/wiki/corpus_raw.md`: text from [Sinhala Wikipedia](https://si.wikipedia.org), licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). See [`references/wiki/LICENSE.md`](sinhala-writing/references/wiki/LICENSE.md).
