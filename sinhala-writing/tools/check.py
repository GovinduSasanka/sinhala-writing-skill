"""Sinhala text linter for the sinhala-writing skill.

usage: py -3 check.py <file> [--register formal|semi|story|chat]

Flags register mixing, broken ZWJ conjuncts, AI tells, repetition and
monotone sentence rhythm. Exit code 0 always; read the report.
"""
import re, sys, statistics, collections

SPOKEN_VERB = re.compile(r'\S+(නවා|න්නේ නැහැ|න්න ඕනේ|න්න පුළුවන්)(?=[\s.,!?"\']|$)|තියෙනවා|තියනවා|නැහැ|නෑ(?=[\s.,!?])|කියලා')
LIT_VERB = re.compile(r'(\S+(ති|මි|මු|හ|ේය|ාය|ෝය|ීය)|\S+ේ ය|\S+ා ය|\S+ෝ ය|වේ|ඇත|තිබේ|නොමැත|ලැබේ|ලදී|විය|කෙරේ|යුතු ය|යුතුය)(?=\s*[.!?](\s|$)|\s*$)', re.M)
QUOTE = re.compile(r'["“”\'‘’][^"“”\'‘’]*["“”\'‘’]')

TELLS = [
    (r'[—–]', 'em/en dash: Sinhala prose uses comma or full stop'),
    (r';', 'semicolon: rare in Sinhala prose'),
    (r'ඔබගේ', 'ඔබගේ: use ඔබේ'),
    (r'හරි\s\S+\sහරි', '"A හරි B හරි" calque of either/or'),
    (r'පුළුල් විදිහට හිනා|පුළුවන් තරම් පුළුල්', 'calque "smiled widely": කට පිරෙන්න හිනා වුණා'),
    (r'ජැස්මින්', 'jasmine: පිච්ච මල්'),
    (r'ගෙත්තම් කරපු කොණ්ඩ', 'braided hair: ගොතපු කොණ්ඩේ'),
    (r'ස්ටේෂම', 'ස්ටේෂන් එක'),
    (r'හදවතේ ගැඹුරින්|නිහඬ බවක් පැතිරුණා|අසිරිමත්', 'AI-poetic phrase'),
    (r'වෙත ලබා දෙ', '"වෙත ලබා දෙ" nominal style; prefer "ට දෙ"'),
    (r'සිදු කරනු ලැබ|කරනු ලැබේ|කරනු ලබයි', 'heavy passive; prefer active'),
    (r'බව\s+යැයි|යැයි\s+බව', 'double complementiser "බව යැයි": use one of them'),
]
SPOKEN_NARR_BAD = re.compile(r'(^|\s)(ඔහු|ඇය|ඇගේ|ඔහුගේ|ඔවුන්|ඔවුන්ගේ|කෙනෙකුගේ|කෙනෙකුට)(?=[\s.,!?]|$)')
NOMINAL = re.compile(r'\S+(කිරීම|වීම)(ට|ේ|ෙන්|ක්)?(?=[\s.,]|$)|සඳහා|සම්බන්ධයෙන්|ක්‍රියාවලිය')
PRON_START = re.compile(r'(^|[.!?]\s+)(එය|මෙය|ඔහු|ඇය|ඔබ)\s')


def sentences(t):
    return [s.strip() for s in re.split(r'(?<=[.!?])\s+|\n+', t) if len(s.split()) >= 2]


def main():
    path = sys.argv[1]
    reg = None
    if '--register' in sys.argv:
        reg = sys.argv[sys.argv.index('--register') + 1]
    t = open(path, encoding='utf-8').read()
    out = []
    # 1. ZWJ conjuncts
    bad = re.findall(r'\S*[ක-ඹල-ෆ]්[රය](?!‍)\S*', t)  # ර්ය (repaya) is fine without ZWJ
    # words where virama + ර/ය is correct WITHOUT ZWJ (separate syllables)
    NOZWJ_OK = ('දුම්රිය', 'කම්රැ', 'සන්රෑ')
    bad = [w for w in bad if not any(ok in w for ok in NOZWJ_OK)]
    if bad:
        out.append(f'ZWJ: {len(bad)} conjunct(s) without U+200D, inspect (ප්‍ර/ක්‍ය need ZWJ; දුම්රිය-type words do not): ' + ', '.join(sorted(set(bad))[:12]))
    stray = re.findall(r'[​‌⁠﻿]', t)
    if stray:
        out.append(f'Invisible characters other than ZWJ: {len(stray)}')
    # 2. register mixing (outside quotes)
    narr = QUOTE.sub(' ', t)
    SPOK_OK = ('ැති', 'ඇති', 'ලාති', 'පති')  # නැති, ඇති, වෙන්නැති: spoken words ending in -ති
    lit_hits = [m.group(0) for m in LIT_VERB.finditer(narr) if not m.group(0).endswith(SPOK_OK)]
    sp = len(SPOKEN_VERB.findall(narr)); li = len(lit_hits)
    out.append(f'Register profile outside quotes: spoken-verb hits {sp}, literary-verb hits {li}')
    if reg == 'formal' and sp:
        hits = [m.group(0) for m in SPOKEN_VERB.finditer(narr)][:10]
        out.append('  FORMAL text has spoken verbs outside quotes: ' + ', '.join(hits))
    if reg in ('semi', 'story', 'chat') and li:
        hits = lit_hits[:10]
        out.append('  SPOKEN-register text has literary sentence endings: ' + ', '.join(hits) + ' (check: labels/legal lines may be fine)')
    if sp and li and min(sp, li) / max(sp, li) > 0.25:
        out.append('  Both registers present in narration: check for mixing')
    if reg in ('story', 'chat'):
        bad_p = [m.group(2) for m in SPOKEN_NARR_BAD.finditer(narr)]
        if bad_p:
            out.append(f'  Spoken narration uses written pronouns outside quotes ({len(bad_p)}): ' + ', '.join(sorted(set(bad_p))) + ' -> එයා/එයාගේ/එයාලා/කෙනෙක්ගේ or a name (ignore if the narration is deliberately formal)')
    # 3. tells
    for pat, msg in TELLS:
        n = len(re.findall(pat, t))
        if n: out.append(f'Tell x{n}: {msg}')
    words = max(1, len(t.split()))
    saha = len(re.findall(r'(^|\s)සහ(\s|$)', t))
    if saha * 100 / words > 1.0:
        out.append(f'"සහ" density {saha} in {words} words: chain with -ලා/-ගෙන/-මින් instead')
    nom = len(NOMINAL.findall(t))
    if reg != 'formal' and nom * 100 / words > 2.0:
        out.append(f'Nominal style: {nom} -කිරීම/-වීම/සඳහා forms in {words} words: use verbs')
    ps = len(PRON_START.findall(t))
    if ps >= 3:
        out.append(f'{ps} sentences start with එය/මෙය/ඔහු/ඇය/ඔබ: drop or vary')
    # 4. rhythm
    S = sentences(t)
    if len(S) >= 6:
        L = [len(s.split()) for s in S]
        mean = statistics.mean(L); sd = statistics.pstdev(L)
        cv = sd / mean if mean else 0
        out.append(f'Sentences {len(S)}, mean {mean:.1f} words, sd {sd:.1f}, variation {cv:.2f}')
        lim = {'story': 0.5, 'chat': 0.5, 'semi': 0.35}.get(reg)
        if lim and cv < lim:
            out.append(f'  Rhythm too even (variation < {lim}): mix long chained sentences with short ones')
        long = [s for s in S if len(s.split()) > 40]
        if long and reg == 'semi':
            out.append(f'  {len(long)} sentence(s) over 40 words in guide text')
    # 5. repetition: repeated 4-word sequences
    toks = re.findall(r'[඀-෿‍]+|[A-Za-z]+', t)
    grams = collections.Counter(tuple(toks[i:i + 5]) for i in range(len(toks) - 4))
    rep = [' '.join(g) for g, c in grams.items() if c >= 2]
    if rep:
        out.append(f'Repeated 5-word phrases (names/titles are fine; repeated claims are not) ({len(rep)}): ' + ' | '.join(rep[:6]) + '  (said twice?)')
    # 6. sentence openers repeated
    openers = collections.Counter(s.split()[0] for s in S if s.split())
    common = [f'{w} x{c}' for w, c in openers.most_common(3) if c >= 3 and len(S) >= 6]
    if common:
        out.append('Same sentence opener repeated: ' + ', '.join(common))
    print('\n'.join(out))


if __name__ == '__main__':
    main()
