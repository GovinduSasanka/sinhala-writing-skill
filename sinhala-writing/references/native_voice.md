# Native voice: making Sinhala read as if written in Sinhala first

Sources:
- `wiki/corpus_raw.md`: plain text of 14 Sinhala Wikipedia articles (Sri Lanka, Colombo, Sinhala New Year, Vesak, coconut, rice, tea, the internet, the Sinhala language, the moon, data transmission and others), fetched 2026-12-01 from si.wikipedia.org (main page "මුල් පිටුව" and its links). Licence CC BY-SA 4.0. Use it as a style reference only; never copy text from it into a product.
- `corpus_book.md` (private copy only, not published): a printed Sinhala AI how-to book used as the voice model for the guides.

## How to use the Wikipedia corpus

Wikipedia Sinhala is **written (literary) register** and the articles contain many typos. Do not copy its verb endings or spelling blindly.

| Take from Wikipedia | Do not take |
|---|---|
| Native word order: topic first, verb last, relative clause before the noun | Literary endings: වේ, ඇත, සමරනු ලැබේ, කළ හැකි ය, සමරති, පවතියි |
| Native nouns and collocations (ආහාර වේල, ඉවුම් පිහුම්, නිවාඩු දිනය, පොදුවේ, සාමාන්‍යයෙන්, විශේෂයෙන්, බොහෝ කලක සිට) | "යනු ... කි" definitions in body text (use "... කියන්නේ ... යි") |
| How Sinhala links ideas without English connectors: -න අතර, -නිසා, -ලා, -ත් ... -ත් | "සිදු කෙරේ / සිදු කරනු ලබයි" (in our register: "කරනවා") |
| Sri Lankan reference points (අවුරුද්ද, වෙසක්, පොළ, කිරිබත්, බත් සහ ව්‍යංජන, ත්‍රීවීල්, දුම්රිය) | Typos in the corpus, e.g. ආභාරය, ව්ශාල, කුළුඛඩු. When unsure, check spelling against `grammar.md` or use a simpler word |
| Sinhala words for concepts where a native word is common | Rare Sanskrit-heavy terms when an everyday word exists |

Rule of thumb: **native nouns, native word order, spoken verbs.** A reader should not be able to guess the English sentence behind the Sinhala one.

## Machine tells: measure, then fix

Count these per 1,000 words (`tools/check.py` reports most of them):

| Tell | Why it smells | Fix |
|---|---|---|
| Em dash (—) | Sinhala writers do not use it | ":" after a bold label, a full stop, or rewrite |
| "A හරි B හරි" for "or" | calque of English "either/or" | "A, B වගේ", "නැත්නම්", a plain list |
| "පුළුවන්" ending every other sentence | translated "you can" | imperative, "ලේසියි", "-ලා බලන්න", "බැරි නැහැ", "ඇති" |
| "විදිහට", "ඒක", "කියන එක", "තමයි" in every sentence | filler from translating "as", "it", "the fact that" | drop them |
| "**Label.** sentence" in every bullet | mechanical template rhythm | vary: a question, a short line, a label with colon |
| -කිරීම, සඳහා, සම්බන්ධයෙන්, ලබා දීම, අදාළ, ඵලදායී, ක්‍රියාවලිය | nominal English structure | everyday verb |
| No particles at all | flat, robotic tone | sparing නේද?, ඉතින්, හිතන්නකෝ, අපි බලමු, ඇත්තටම, -නේ |
| Headings that translate English titles ("හොඳට කරන්න පුළුවන් දේවල්") | translated feel | question or plain phrase ("AI එකෙන් මොනවද කරගන්නේ?") |

## Before and after (from our guides, accepted rewrites)

| Translated | Native |
|---|---|
| AI කියන්නේ “Artificial Intelligence” කියන නම කෙටියෙන් කියන විදිහ. | “Artificial Intelligence” කෙටියෙන් කියද්දී අපි කියන්නේ AI කියලා. නම ඇහුවාම ටිකක් බරපතළයි නේද? |
| ඒ ලොකු නම දැනට පැත්තකින් තියලා මෙහෙම හිතලා බලන්න. | දැනට නම පැත්තකින් තියලා මෙහෙම හිතන්නකෝ. |
| ඒ උත්තරය ගැන තවත් ප්‍රශ්නයක් අහන්න පුළුවන්. | උත්තරය කියවලා තවත් දෙයක් අහන්න හිතුණොත් අහන්න. |
| **ලියන්න** — ලියුම්, සුබපැතුම්, මැසේජ් ලියන්න. | **ලියුම් ලියාගන්න:** සුබපැතුමක්, මැසේජ් එකක්, අයදුම්පතක් වුණත් ලියලා දෙන්න කියන්න. |
| ### හරියට කරන්න බැරි දේවල් | ### හැබැයි මේ ටිකත් දැනගන්න |
| ## වැරදි මතවල ඇත්ත නැත්ත | ## අහලා තියෙන කතා ඇත්තද? |
| "ඒක තරුණ අයට විතරයි." | "ඕවා තරුණ අයට විතරයි." |
| ඔබවවත් ... කවදාවත් හම්බ වෙලා නැහැ. | ඔබව ... කවදාවත් හම්බ වෙලා නැහැනේ. |
| ෆෝන් එකේ දේවල් හරි සල්ලි හරි හොරකම් කරයි. | ෆෝන් එකේ දේවල්, සල්ලි එහෙම හොරකම් කරයි. |

## Limits
- Warmth particles: at most one or two per paragraph. Too many sounds like a teenager's chat.
- Local examples: only where the English already has an example. Swap the setting, never the fact.
- Keep the register fixed (SKILL.md section 1): spoken verbs, ඔබ in the body, ඔයා only inside prompts.
