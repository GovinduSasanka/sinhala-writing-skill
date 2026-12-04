# -*- coding: utf-8 -*-
import json, urllib.request, urllib.parse, sys, re
UA = {'User-Agent': 'Mozilla/5.0 (compatible; research-script/1.0)'}
def get(params):
    u = 'https://si.wikipedia.org/w/api.php?' + urllib.parse.urlencode({**params, 'format': 'json', 'formatversion': 2})
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA)))
titles = [l.strip() for l in open('links.txt', encoding='utf-8') if l.strip() and not re.match(r'^\d', l)]
extra = ['කෘත්‍රිම බුද්ධිය', 'අන්තර්ජාලය', 'ජංගම දුරකථනය', 'ශ්‍රී ලංකාව', 'කොළඹ', 'සිංහල අලුත් අවුරුද්ද', 'වෙසක්', 'පොල්', 'බත්', 'තේ', 'කිරිබත්', 'පාසල', 'අ.පො.ස. සාමාන්‍ය පෙළ', 'පරිගණකය', 'ෆේස්බුක්', 'ගූගල්', 'සිංහල භාෂාව', 'ශ්‍රී ලංකා දුම්රිය', 'ත්‍රීරෝද රථය', 'ක්‍රිකට්', 'මහනුවර', 'ගාල්ල', 'වැසි', 'කෘෂිකර්මය', 'ව්‍යාපාරය', 'මුදල්', 'බැංකුව', 'ඊමේල්', 'වට්ස්ඇප්', 'රූපවාහිනිය']
out = open('corpus_raw.md', 'w', encoding='utf-8')
n = 0
for t in extra + titles:
    try:
        d = get({'action': 'query', 'prop': 'extracts', 'explaintext': 1, 'titles': t, 'redirects': 1})
        p = d['query']['pages'][0]
        txt = p.get('extract', '')
    except Exception as e:
        continue
    if len(txt) < 600: continue
    txt = re.sub(r'\n{3,}', '\n\n', txt)[:6000]
    out.write(f'\n\n## {p["title"]}\n\n{txt}\n'); n += 1
print(n, 'articles')
