#!/usr/bin/env python3
"""Generate N3 vocabulary words — part 1 of 4"""
import json, os

OUT = "/Users/nick/2_SideProjects/niko-flash/data/n3"

def L(ja, kana, th, en): return {"ja": ja, "kana": kana, "th": th, "en": en}
def E(ja, kana, th, en): return {"ja": ja, "kana": kana, "th": th, "en": en,
                                 "vocabularyBreakdown": [], "grammarNotes": None}

def entry(eid, kanji, kana, romaji, th, en, pos, cat, tags,
           w, p, ss, cs, ex, kr, em):
    return {
        "id": eid, "jlptLevel": "N3", "kanji": kanji, "kana": kana, "romaji": romaji,
        "meaningTh": th, "meaningEn": en, "partOfSpeech": pos, "category": cat, "tags": tags,
        "hamburger": {"word": w, "phrase": p, "simpleSentence": ss, "contextSentence": cs},
        "audioUrl": kana, "emoji": em, "source": "generated",
        "wordEn": en, "japaneseEquivalent": kanji, "examples": ex, "kanjiRefs": kr
    }

def wf(name, entries):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)
    print(f"  -> {name}")

# ========== 200-home.json ==========
wf("200-home.json", [
    entry("n3-kagu","家具","かぐ","kagu","เฟอร์นิเจอร์","furniture","noun",
          "home",["furniture","interior"],
          L("家具","かぐ","เฟอร์นิเจอร์","furniture"),
          L("家具を買う","かぐをかう","ซื้อเฟอร์นิเจอร์","buy furniture"),
          L("新しい家具を買いました","あたらしいかぐをかいました","ซื้อเฟอร์นิเจอร์ใหม่","I bought new furniture."),
          L("部屋に合う家具を探しています","へやにあうかぐをさがしています","กำลังหาเฟอร์นิเจอร์ที่เข้ากับห้อง","I'm looking for furniture that fits the room."),
          [E("新しい家具を買いました","あたらしいかぐをกいました","ซื้อเฟอร์นิเจอร์ใหม่","I bought new furniture.")],
          ["家","具"],"🪑"),
])

print("saved 200")
