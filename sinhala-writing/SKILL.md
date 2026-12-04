---
name: sinhala-writing
description: Write, translate, edit and review Sinhala (සිංහල) that reads as if a real Sri Lankan person wrote it, in any register - stories, novels and children's books, dialogue, news and reports, formal letters and essays, how-to guides, ebooks, ads, captions, social posts and UI text. Covers register choice (formal written vs spoken), grammar and agreement, spelling and Unicode, native idiom, dialogue, and removing the tells that make Sinhala look AI-written or translated. Use whenever producing, translating or checking any Sinhala text.
---

# Sinhala writing skill

Goal: a native Sri Lankan reader cannot tell the text was written by an AI or translated from English. Correct grammar is necessary but not enough: the text must have a human voice, native word order, native idiom and the right register, held consistently.

Read this file fully. Then read the reference file for your register (section 1) before writing. Other references are for lookups.

| Reference | What it is |
|---|---|
| `references/register_formal.md` | formal written Sinhala: news, reports, essays, letters, formal narration; agreement, reporting patterns |
| `references/register_fiction.md` | stories, novels, children's books, dialogue: narration voices, how people talk, idioms |
| `references/register_guides.md` | semi-spoken written Sinhala for how-to guides, ebooks, ads, UI; English-term list |
| `references/grammar_book.md` | rules from the grammar book වියරණ විවරණ (alphabet, spelling, sandhi, agreement, cases) |
| `references/grammar.md` | grammar notes: diglossia, cases, postpositions, verbs, questions, Unicode |
| `references/native_voice.md` | native-voice rewrite pass for guide text |
| `references/exemplars.md` | short real passages per register (news, narration, dialogue, suspense) with notes on what to imitate. Read the one for your register before every draft |
| `references/wiki/corpus_raw.md` | real Sinhala text to imitate (Sinhala Wikipedia articles, CC BY-SA). The private copy of this skill also has `corpus_book.md`, a transcribed printed how-to book; it is not published for copyright reasons, so skip any step that names it |
| `tools/check.py` | automatic linter: register mixing, ZWJ, AI tells |

## 1. First decide the register, then never leave it

Sinhala is diglossic: written (ලිඛිත) and spoken (කථන) Sinhala differ in verbs, pronouns, particles and vocabulary. Mixing them inside one stretch of narration is the most common AI error and native readers notice it at once.

| # | Register | Verbs look like | Use for | Read |
|---|---|---|---|---|
| 1 | Formal written | කරයි, කරති, කළේ ය, ගියා ය, වේ, ඇත, බව පැවසීය | news, reports, essays, official letters, encyclopedic text, notices, literary narration | register_formal.md |
| 2 | Semi-spoken written | කරනවා, කරන්න පුළුවන්, ඕනේ, නැහැ + standard spelling | how-to guides, ebooks, ads, captions, explainer posts, UI | register_guides.md |
| 3 | Spoken narration + dialogue | ගියා, කිව්වා, හිතුණා, නෑ, මං, -නේ, -කො | modern stories, diaries, blogs, first-person posts, scripts | register_fiction.md |
| 4 | Pure dialogue / chat | everything spoken, elliptical | dialogue lines, WhatsApp/Facebook chat, comments | register_fiction.md section 3 |

Rules:
- One register per text. Exceptions that are normal in Sinhala and expected: (a) direct quotes inside formal news stay in the speaker's spoken Sinhala; (b) dialogue inside a formal-narration novel is spoken. Keep the boundary clean: the narration around a quote does not drift.
- If the brief does not say, choose by genre (table). Stories and how-to text default to spoken forms; news and reports to formal.
- Spoken narration (register 3) never uses the written pronouns and forms ඔහු, ඇය, ඇගේ, ඔහුගේ, කෙනෙකුගේ, ඔවුන්, ය/යි endings. Use එයා, එයාගේ, එයාලා, කෙනෙක්ගේ, or the person's name or title (ඒ අංකල්, අර නෝනා, අක්කා). Formal narration (register 1 fiction) uses ඔහු/ඇය consistently.
- Address the reader: register 1 uses ඔබ with formal verbs or no address; register 2 uses ඔබ (or ඔයා for a young, casual brand) with spoken verbs; register 3/4 uses what the characters would use.

## 2. Write in Sinhala; do not translate sentences

When the input is English (a brief, a source text), do this:
1. Read the whole input and list the facts or story beats as short notes.
2. Close the English. Write each paragraph from the notes the way a Sri Lankan writer would tell it: topic first, verb last, Sinhala connectors, Sinhala images.
3. Keep every fact, name and number. Do NOT add facts, jokes, song lines, morals, summaries, extra scenes or explanations that the input does not have. Do NOT drop facts.
4. Use the full length asked for (within about 10%). AI drafts tend to come out 20-30% short because they compress. Do this: split the brief into 4-8 beats, give each beat a word budget that adds up to the target, and write each beat to its budget as a scene (what is seen, said, thought), not a summary. Count words at the end; if short, expand the thinnest beat with a concrete moment or a line of talk that the brief implies, never with a new fact or a moral.
5. For news and guides keep the brief's order. For stories, do not walk through the brief as a list of facts: tell it as lived moments. Interleave action, what the narrator notices and thinks, and dialogue; let a line of dialogue carry a fact instead of narrating it.
6. Test each sentence: could a reader guess the English sentence behind it? If yes, rewrite it.

## 3. What gives Sinhala away as AI-written (blind native-judge findings)

These came from blind tests where a native-level judge compared AI drafts with real human Sinhala on the same brief. Fluent AI text was still caught 75-95% of the time, mostly for these reasons, not for grammar:

1. **Saying it twice.** Restating a fact already given, summarising a quote before giving it, a closing sentence that repeats the paragraph. Humans state a fact once and move on.
2. **Too even, too polished.** Every sentence the same length, every bullet the same shape, every paragraph tidy. Human Sinhala varies: a long flowing sentence chained with -ලා/-ගෙන/-ද්දි, then a short one, then a fragment. Do not make every line a neat 8-12-word sentence.
3. **Over-explaining.** Adding "that is", "in other words", "which means", little clarifications nobody asked for. Trust the reader.
4. **Invented flourishes.** Made-up song lyrics, extra jokes, a punchline, a moral, a final "hint" scene. Write what the brief has, then stop where a human would stop.
5. **Translated phrases (calques).** "smiled widely" → පුළුල් විදිහට හිනා වුණා (wrong; native: කට පිරෙන්න හිනා වුණා); "overnight rate" → එක් රැයකට අදාළ (wrong; native: එක්දින). See section 5.
6. **Wrong register words.** A literary word in a spoken narrator's mouth (ගයමින්, උණුසුම් සුළඟ, ඔහු for a casual narrator), or a spoken word in a news report (ගොඩක්, හරියට).
7. **Nominal style.** -කිරීම, -වීම, සඳහා, සම්බන්ධයෙන්, ලබා දීම, ක්‍රියාවලිය where a verb would do: "AI එකේ ඉගෙනීමට පදනම වෙන්නේ" → "AI එක ඉගෙන ගන්නේ මේවායින්".
8. **Pronoun chains.** එය / මෙය / ඔහු / ඇය starting sentence after sentence; ඔබ before every verb. Drop the pronoun, repeat the noun, or use a title (අධිපතිවරයා).
9. **Wrong local detail.** jasmine → ජැස්මින් (Sri Lankans say පිච්ච මල්), braided → ගෙත්තම් (wrong; ගොතපු), "blouse" in a Tamil girl's outfit → හැට්ටේ. Use the word a Sri Lankan uses for the thing.
10. **Punctuation tells.** Em dashes (—), semicolons, English-style colons in prose, "A හරි B හරි" for "or". Sinhala uses commas, full stops, question marks and quotes.
11. **Stacked modifiers.** One noun carrying three relative clauses ("කේත්මගේ ඥාති අයියගේ තාත්තා ළඟ තියෙන කෑම්ප් එකක ඩියුටි කරන ගමන් හොයලා දුන්න බෝඩිමේ අයිතිකාරයා"). Split into two or three sentences: "බෝඩිම හොයලා දුන්නේ කේත්මගේ කසින්ගේ තාත්තා. එයා මේ ළඟ කෑම්ප් එකක ඩියුටි."
12. **Unclear references.** "ඒ දෙන්නා" twice in a row meaning different people, "ඔහු" when two men are present. Name them or use the kinship term.
13. **Explaining the joke.** Ending a funny line with නිසා / කියලා explanation ("... ඉදල නිසා"). Humour lands on the image: "ඊළඟ පාර එන්නෙ අම්මගෙ කටහඬ නෙවෙයි, කොසුමිට."
14. **Imprecise technical words.** forecast = පුරෝකථනය (not අනුමානය = guess), estimate = ඇස්තමේන්තුව, outlook = දැක්ම, policy rate = ප්‍රතිපත්ති පොලී අනුපාතිකය, inflation = උද්ධමනය, autobiography = ස්වයං චරිතාපදානය. In formal text use the term a Sri Lankan newspaper uses; if unsure, use the plainer exact word, not a near-synonym.

15. **Polished quotes.** Real people, officials included, do not speak in clean written sentences. A quote that is perfectly ordered, with no repetition and no English word, looks invented. Keep what the source gives; when you must write speech, let it restart and repeat itself ("ඒක තමයි ප්‍රශ්නේ. ඒක තමයි අපි කියන්නේ."), use English words in Sinhala script (සිස්ටම් එක, රිපෝට් එක, ඩොක්ටර්ලා), and spoken forms (තියෙනවා, නැහැ, කියලා).
16. **One paragraph shape repeated.** Every news paragraph = content + බව + speaker + reporting verb, or every story paragraph = action + feeling + line of talk. Vary it: some paragraphs are only a quote, some open with the speaker (Pattern C), some have no attribution at all because the speaker is clear, some are one sentence.
17. **Double complementiser.** Never "... බව යැයි" or "... යැයි බව": use one ("ඉහළ යනු ඇති බව පැවසීය" or "ඉහළ යනු ඇතැයි පැවසීය"). Never "කරනු ලැබූ X" when X is the doer ("ප්‍රතිකාර කළ වෛද්‍යවරයා", not "ප්‍රතිකාර කරනු ලැබූ වෛද්‍යවරයා").
18. **Tidy dialogue.** AI characters answer exactly the question asked, in full sentences, each in turn. Real Sinhala dialogue has sounds and fragments (ම්හුක්, හ්ම්ම්, අහ්, ආ?, චික්, හුකුන් හුකුන්, යෝහ්), interruptions, someone ignoring the question, a jibe, a grumble the narrator adds ("අනේ මන්දා මේ මනුස්සයට"), and the same nag said twice by a mother.
19. **The over-careful narrator.** A human narrator makes asides, half-jokes and quick judgements ("ඉතින් මොකද කරන්නේ", "ඒක වෙනම කතාවක්", "අපේ ගෙදර හැටි ඔහොමයි") and sometimes skips a step. An AI narrator explains each step and never has an opinion. Give the narrator one or two opinions per scene.

20. **Explaining why.** The single strongest tell left in the best AI drafts: the narrator explains the reason for every small thing: why they looked, why they laughed, how they guessed who someone was ("... කියලා මට හිතුණේ එයා ... නැවතුණු හැටියට"), or defends a choice nobody questioned ("නැත්තං ... බැරිකමකට නෙවෙයි"). Humans show the action and move on. After drafting, find every නිසා / හින්දා / හැටියට / කියලා හිතුණා / මොකද that justifies a small action and delete the justification. Keep a reason only when the brief gives it.
22. **Invented idioms and half-remembered phrases.** A phrase that sounds Sinhala but is not a real expression ("පාත් එකක් ඇදලා", "ඇඟට දැනෙන වෙලාවක්", "හිත හුරු කරගන්න" for eyes getting used to letters) or a mangled name (උතුරු දේවි for the train උත්තර දේවී) is the fastest way to be caught. If you are not sure an expression exists, use plain words ("අත දික් කරලා එලාම් එක නිවලා දැම්මා"). Prefer a plain correct sentence over a colourful doubtful one.
21. **Feelings named in writing-style words.** "යාපනේටම ආවේණික සුවඳ", "අමුතු සතුටක් දැනුණා" in a casual narrator's mouth. Say it the way people talk: "යාපනේ හුළඟේ හැටි", "මට හිනා ගියා".

## 4. Native grammar and rhythm, all registers

1. **SOV and modifier-first.** The verb ends the clause; relative clauses and adjectives come before the noun: "අම්මා ඊයේ රෑ අයන් කරලා තිබ්බ යුනිෆෝම් එක".
2. **Focus construction** for emphasis and questions: "මට මුලින්ම දැනුණේ ඒ හුළඟ", "ඒක වැඩ කරන්නේ කොහොමද?", formal "මහ බැංකුව එසේ කළේ ඇයි?" Use it where English uses stress or "it was ... that".
3. **Chain clauses** with -ලා / -ගෙන / -මින් (formal) / -ද්දි / -කොට / -න ගමන් / -න අතර (formal) instead of "and ... and" (සහ). "සහ" more than twice a paragraph is a tell.
4. **Postpositions by animacy.** People: -ට, -ගේ, -ගෙන්, -එක්ක/සමඟ; things: -ට, -ේ/එකේ, -ෙන්/එකෙන්. "යාළුවාගෙන් අහන්න", "ෆෝන් එකේ".
5. **Particles carry tone** in registers 2-4: නේ, නේද, ද, කො, ඉතින්, අනේ, හැබැයි, -ත්, -ම. One or two per paragraph in register 2; freely in dialogue. None of them in register 1.
6. **Quotes**: the quote, then කියලා (spoken) / යැයි or බව (formal): "'හරි' කියලා කිව්වා", "'...' යැයි ඔහු කියා සිටියේ ය".
7. **Formal agreement** (register 1 only): verb agrees with the subject in person, number and, for singular past participial verbs, gender (ගියේ ය / ගියා ය / ගියෝ ය). Tables: `register_formal.md` section 1, `grammar_book.md`.
8. **Spoken has no agreement** (registers 2-4): one verb form for every subject ("අපි යනවා", "එයා යනවා"). Never put -මි/-ති/-යි/-ය endings on a spoken sentence.
9. **Numbers**: Western digits, counter attached: "විනාඩි 5ක්", "රුපියල් 1,000ක්", "සියයට 9" (formal running text) or "9%ක්". Dates: "නොවැම්බර් 19 වැනිදා", "පසුගිය 20 වැනිදා".
10. **Unicode**: keep ZWJ (U+200D) in ප්‍ර, ක්‍ර, ශ්‍රී, ව්‍ය, ත්‍ය, ද්‍ය etc. English loanwords with tr/pr/kr/br clusters need it too: ට්‍රේන් එක, බාත්‍රූම් එක, ප්‍රින්ට් එක, ක්‍රිකට්. Only words whose parts are separate syllables go without it (දුම්රිය); repaya ර්ය (ආචාර්ය, කාර්යය) is fine either way. Never remove ZWJ. Run `tools/check.py`.

## 5. Calques and wrong words (fix list)

| Avoid | Use | Note |
|---|---|---|
| පුළුල් විදිහට / පුළුවන් තරම් හිනා වුණා | කට පිරෙන්න හිනා වුණා, කට පුරා හිනා වුණා | "smiled widely" |
| ජැස්මින් මල් | පිච්ච මල් | jasmine |
| ගෙත්තම් කරපු කොණ්ඩේ | ගොතපු කොණ්ඩේ, කොණ්ඩ කරල | braided hair |
| බ්ලවුසය (Tamil/village girl) | හැට්ටේ | blouse |
| ඔයා හරිම කරදරයක් (to a sibling) | තමුසෙත් මාර වදයක් / මාර කරදරයක් අප්පා | "you're a pain" |
| ම්ම් ගාන එක නවත්තලා නැගිටින්න | ම්ම් ගාන්නෙ නැතුව නැගිටිනවා | sibling nagging uses -නවා imperative |
| එන්න සැලැස්සුවොත් | ඔතනට ගෙන්නගන්නෙ නැතුව ... | parent's threat |
| නැගිට්ටවගත්තා (meaning "got forced up") | නැගිට්ටුණා | involitive |
| එක් රැයකට අදාළ අනුපාතිකය | එක්දින ප්‍රතිපත්ති පොලී අනුපාතිකය | overnight rate |
| ආර්ථික අපේක්ෂාවන් (outlook) | ආර්ථික දැක්ම, ඉදිරි ආර්ථික දැක්ම | outlook |
| උපත් හා මරණ ලියාපදිංචි කිරීමේ පනත | උප්පැන්න හා මරණ ලියාපදිංචි කිරීමේ පනත | official name |
| හූ කියාගෙන (= singing) | කියාගෙන, මහ හයියෙන් කියාගෙන, ගුමු ගුමු ගාගෙන | හූ කියනවා = shout "hoo"/boo |
| ගායනා කරනවා (friends' talk) | කියනවා ("මොන සින්දුවද බං ඔය කියන්නේ") | register |
| කෑම මේසේ ළඟ කාගෙන ඉන්නවා | කෑම කනවා | |
| ලිෆ්ට් එක ඕන නෑ කිව්වේ | එපා කිව්වේ | calque "didn't want the lift" |
| ගෙදර දී, අන්තිමට, ගොඩක්, දැනටමත් (in formal narration) | නිවසේදී, අවසන් වරට, බොහෝ, මේ වන විටත් | register leak |
| ප්‍රවේශමෙන් සලකා බැලීමෙන් | මනාව සලකා බැලීමෙන් | carefully considered |
| ස්ටේෂම | ස්ටේෂන් එක, දුම්රිය ස්ථානය | |
| දෙමළ උච්චාරණයෙන් හැඩවුණු සිංහලෙන් | දෙමළ හුරුවක් තිබුණු සිංහලෙන් / දෙමළ ඇක්සන්ට් එකකින් | |
| ගයමින් (casual narrator) | කිය කියා, කියාගෙන | register |
| උණුසුම් සුළඟ (casual narrator) | උණුහුම් හුළඟ | register |
| දත්ත ගිල දැමීම | දත්ත කවනවා / දත්ත දෙනවා (label: දත්ත ලබා දීම is fine in a heading) | |
| වැඩ කරන්න (= act as) | වගේ ඉන්න / විදිහට කතා කරන්න | |
| ආයෙත් උත්සාහ කරන්න | ආයෙත් කරලා බලන්න | try again |
| ප්‍රශ්න පහක් දක්වා | ප්‍රශ්න පහක් විතර | up to |
| සංසන්දනය කරන්න (spoken) | සසඳලා බලන්න | |
| ඔබගේ | ඔබේ | |

More pairs: `register_guides.md` sections 5 and 9, `register_fiction.md` section 2.

## 6. Register quick sheets

**Formal (1).** Verb last and agreeing; reported content first, then බව / යැයි, then speaker and reporting verb; rotate පැවසීය / සඳහන් කළේ ය / පෙන්වා දුන්නේ ය / කියා සිටියේ ය; connectors ඒ අනුව, මේ අතර, කෙසේ වෙතත්; full title + name first, office + වරයා later; quotes verbatim in spoken Sinhala. Do not translate English news structure ("X said that ..."): write "... බව X පැවසීය".

**Semi-spoken (2).** ඔබ + spoken verbs; UI words in Latin script with Sinhala suffix ("Settings වලට ගිහින්"); gloss once; short paragraphs; labels **ඉඟිය:** / **මතක තියාගන්න:** / **පරිස්සමින්:**; vary bullet shapes; one or two particles a paragraph. Full sheet: `register_guides.md`.

**Story (3).** Pick the narration voice (spoken first person is the modern default) and hold it; focus sentences; long chained sentences mixed with short ones; inner comments ("අනේ මන්දා", "හැබැයි ඉතින්"); concrete Sri Lankan sensory detail; English loans in Sinhala script (ට්‍රේන් එක, බෝඩිම, කැම්පස් එක); 1-3 native idioms a scene; end on an image or a line of talk. Full sheet: `register_fiction.md`.

**Dialogue (4).** Kinship terms instead of names (අම්මේ, අක්කේ, මල්ලී, පුතේ); pronouns by relationship (friends උඹ/මං/බං; siblings in a fight තමුසෙ; to elders ඔයා or the kinship term); particles (නේ, කො, ද, හලෝ, අප්පා, අයියෝ); elliptical short lines; mothers repeat and nag, fathers are brief; no tag on every line.

## 7. Workflow

1. Pick the register (section 1). Read its reference file and its passage in `references/exemplars.md`.
2. Plan in notes (section 2). For stories, decide narrator, voice, names, setting details first, and how each fact of the brief will be shown (a moment, a thought, a line of dialogue).
3. Draft in one pass in Sinhala.
4. Self-edit against section 3 (AI tells) and the checklist below. Cut any sentence that repeats an earlier one. Break the rhythm where it is too even.
4b. Humanise pass (do it on purpose, it is what blind judges look for): (a) make at least one paragraph much shorter or longer than the rest; (b) in stories, add one narrator aside or opinion per scene and one sound or fragment to the dialogue; (c) in news, quotes must sound transcribed, not composed: the speaker restarts a sentence, repeats the key point ("ඒක තමයි ප්‍රශ්නේ"), uses one or two English words in Sinhala script (සිස්ටම් එක, මෙඩිකල් ඔෆිසර්, රිපෝට් එක), and does not cover the facts in neat order; also leave one paragraph without a reporting verb; (d) in guides, add one personal "මම නම්..." or "බොහෝ දෙනා කරන වැරැද්ද" remark if the register allows. Do not add facts.
5. Run the linter: `py -3 tools/check.py <file> --register formal|semi|story|chat` (from this skill folder) and fix what it flags.
6. If you are a Claude model (Sonnet, Opus, Haiku), this step is required for any text longer than a few lines, because blind tests showed Claude drafts carry invented idioms and wrong verb constructions that the skill alone does not remove. Run a native-editor pass with Codex (GPT models are currently stronger in Sinhala). If Codex is not installed, skip it and tell the user the text has not had a native-editor pass:
   `codex exec --skip-git-repo-check -s read-only - < prompt.txt` where prompt.txt contains: "You are a native Sri Lankan Sinhala editor. Register: <register>. Keep every fact, name, number and the order. Improve only naturalness, idiom, grammar and register consistency. Replace invented or doubtful idioms with plain correct Sinhala. Remove repetition and AI tells. Do not add facts. Keep the length within about 10% of the draft: do not shorten it, do not pad it. Return the corrected Sinhala text only." followed by the text. Then re-check the result against this skill (the editor can push toward literary forms in a spoken text; reject that).
7. Final read aloud in your head: does it sound like a Sri Lankan person speaking or writing? Rewrite anything stiff.

## 8. Checklist

1. One register throughout? Quotes and dialogue are the only exceptions, and the boundary is clean?
2. Formal: every verb agrees and ends its clause? No spoken word in the narration? Spoken: no -මි/-ති/-යි/-ය endings, no වේ/ඇත/නොමැත?
3. Nothing said twice? No added facts, jokes, morals or summaries? Nothing dropped?
4. Sentence lengths varied? Bullets and paragraphs not all the same shape?
5. No calques (section 5)? Every local object named the way a Sri Lankan names it?
6. Pronouns not repeated at sentence starts? Nominal -කිරීම/සඳහා chains turned into verbs?
7. Postpositions right for people vs things? Focus forms with question words?
8. Particles: none in formal; natural amount in spoken; dialogue uses kinship terms and the right pronoun?
9. Numbers, dates, money in Sri Lankan format? Names realistic for the setting?
10. Spelling: ණ/න, ළ/ල, ශ/ෂ/ස checked against `grammar_book.md`; one spelling per word through the document; ZWJ intact (`tools/check.py`)?
11. No em dashes, semicolons, emojis (unless asked)?
12. Quotes rough enough to be real? Paragraph shapes varied? No "බව යැයි"?
13. Stories: no justification of small actions (tell 20); narrator has opinions and asides; dialogue has sounds, fragments, interruptions; spoken narration has no ඔහු/ඇය/ඇගේ/කෙනෙකුගේ?
14. Length within 10% of the target (count it)?
15. Would a Sri Lankan reader believe a Sri Lankan wrote it?
