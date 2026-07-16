#!/usr/bin/env python3
"""Helper: generate N3 vocab JSON from tuple data.
Tuple fields (by index):
0:id 1:kanji 2:kana 3:romaji 4:th 5:en 6:pos 7:cat
8:tags(list) 9:emoji 10:kanji_refs(list)
11:word_ja 12:word_kana 13:word_th 14:word_en
15:phrase_ja 16:phrase_kana 17:phrase_th 18:phrase_en
19:ss_ja 20:ss_kana 21:ss_th 22:ss_en
23:cs_ja 24:cs_kana 25:cs_th 26:cs_en
27:ex1_ja 28:ex1_kana 29:ex1_th 30:ex1_en
"""
import json, os
OUT = "/Users/nick/2_SideProjects/niko-flash/data/n3"

def entry(d):
    return {
        "id": d[0], "jlptLevel": "N3", "kanji": d[1], "kana": d[2], "romaji": d[3],
        "meaningTh": d[4], "meaningEn": d[5], "partOfSpeech": d[6], "category": d[7], "tags": d[8],
        "hamburger": {
            "word": {"ja": d[11], "kana": d[12], "th": d[13], "en": d[14]},
            "phrase": {"ja": d[15], "kana": d[16], "th": d[17], "en": d[18]},
            "simpleSentence": {"ja": d[19], "kana": d[20], "th": d[21], "en": d[22]},
            "contextSentence": {"ja": d[23], "kana": d[24], "th": d[25], "en": d[26]},
        },
        "audioUrl": d[2], "emoji": d[9], "source": "generated",
        "wordEn": d[5], "japaneseEquivalent": d[1],
        "examples": [{"ja": d[27], "kana": d[28], "th": d[29], "en": d[30],
                     "vocabularyBreakdown": [], "grammarNotes": None}],
        "kanjiRefs": d[10]
    }

def wf(name, tuples):
    entries = [entry(t) for t in tuples]
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)
    print(f"  -> {name}: {len(entries)} words")

print("Helper loaded")
