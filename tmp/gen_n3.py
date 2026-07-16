#!/usr/bin/env python3
"""Generate ~258 new N3 vocabulary words to reach 3,000 total."""
import json
import os

OUT_DIR = "/Users/nick/2_SideProjects/niko-flash/data/n3"

def make_entry(eid, kanji, kana, romaji, th, en, pos, cat, tags,
               hamburger_layers, examples, kanji_refs, emoji):
    return {
        "id": eid, "jlptLevel": "N3", "kanji": kanji, "kana": kana,
        "romaji": romaji, "meaningTh": th, "meaningEn": en,
        "partOfSpeech": pos, "category": cat, "tags": tags,
        "hamburger": {"word": hamburger_layers[0], "phrase": hamburger_layers[1],
                      "simpleSentence": hamburger_layers[2], "contextSentence": hamburger_layers[3]},
        "audioUrl": kana, "emoji": emoji, "source": "generated",
        "wordEn": en, "japaneseEquivalent": kanji,
        "examples": examples, "kanjiRefs": kanji_refs,
    }

def layer(ja, kana, th, en):
    return {"ja": ja, "kana": kana, "th": th, "en": en}

def ex(ja, kana, th, en):
    return {"ja": ja, "kana": kana, "th": th, "en": en,
            "vocabularyBreakdown": [], "grammarNotes": None}

def wf(filename, entries):
    path = os.path.join(OUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)
    print(f"  -> {filename}: {len(entries)} words")

# ===== 200-home.json (15) =====
wf("200-home.json", [
    make_entry("n3-kagu","家具","かぐ","kagu","เฟอร์นิเจอร์","furniture","noun","home",
               ["furniture","house","interior"],
               [layer("家具","かぐ","เฟอร์นิเจอร์","furniture"),
                layer("家具を買う","かぐをกう","ซื้อเฟอร์นิเจอร์","buy furniture"),
                layer("新しい家具を買いました","あたらしいかぐをかいました","ซื้อเฟอร์นิเจอร์ใหม่","I bought new furniture."),
                layer("部屋に合う家具を探しています","へにあにあうかぐをさがしています","กำลังหาเฟอร์นิเจอร์ที่เข้ากับห้อง","I'm looking for furniture that fits the room.")],
               [ex("新しい家具を買いました","あたらしいかぐをかいました","ซื้อเฟอร์นิเจอร์ใหม่","I bought new furniture.")],
               ["家","具"],"🪑"),
    make_entry("n3-shushin","住宅","じゅうたく","juutaku","ที่อยู่อาศัย / บ้าน","housing / residence","noun","home",
               ["house","residence","living"],
               [layer("住宅","じゅうたく","ที่อยู่อาศัย","housing"),
                layer("住宅を建てる","じゅうたくをたてる","สร้างบ้าน","build a house"),
                layer("新しい住宅を建てました","あたらしいじゅうたくをたてました","สร้างบ้านใหม่แล้ว","I built a new house."),
                layer("この辺りは住宅が多くて静かです","このあたりはじゅうたくがおおくてしずかです","แถวนี้มีบ้านมากและเงียบ","This area has many houses and is quiet.")],
               [ex("新しい住宅を建てました","あたらしいじゅうたくをたทました","สร้างบ้านใหม่แล้ว","I built a new house.")],
               ["住","宅"],"🏠"),
    make_entry("n3-shinshitsu","寝室","ししんしつ","shinshitsu","ห้องนอน","bedroom","noun","home",
               ["bedroom","room","sleep"],
               [layer("寝室","ししんしつ","ห้องนอน","bedroom"),
                layer("寝室で寝る","ししんしつでねる","นอนในห้องนอน","sleep in the bedroom"),
                layer("寝室は二階にあります","ししんしつにかいにあります","ห้องนอนอยู่ชั้นสอง","The bedroom is on the second floor."),
                layer("朝起きてまず寝室の窓を開けます","あさおきてまずししんしつのまどをあけます","ตื่นมาแล้วเปิดหน้าต่างห้องนอนก่อน","When I wake up I first open the bedroom window.")],
               [ex("寝室は二階にあります","ししんしつにかいにあります","ห้องนอนอยู่ชั้นสอง","The bedroom is on the second floor.")],
               ["寝","室"],"🛏️"),
    make_entry("n3-daidokoro","台所","だいどころ","daidokoro","ครัว","kitchen","noun","home",
               ["kitchen","cooking","house"],
               [layer("台所","だいどころ","ครัว","kitchen"),
                layer("台所で料理する","だいどころでりょうりする","ทำอาหารในครัว","cook in the kitchen"),
                layer("台所で朝ご飯を作ります","だいどころであさごはんをつくります","ทำอาหารเช้าในครัว","I make breakfast in the kitchen."),
                layer("母は台所で夕食の準備をしています","はははだいどころでゆうしょくのじゅんびをしています","แม่กำลังเตรียมอาหารเย็นอยู่ในครัว","My mother is preparing dinner in the kitchen.")],
               [ex("台所で朝ご飯を作ります","だいどころであさごはんをつくります","ทำอาหารเช้าในครัว","I make breakfast in the kitchen.")],
               ["台","所"],"🍳"),
    make_entry("n3-genkan","玄関","げんかん","genkan","ทางเข้าบ้าน / หน้าต่าง","entrance / entryway","noun","home",
               ["entrance","door","house"],
               [layer("玄関","げんかน","ทางเข้าบ้าน","entrance"),
                layer("玄関で靴を脱ぐ","げんかんでくつをぬぐ","ถอดรองเท้าหน้าบ้าน","take off shoes at the entrance"),
                layer("玄関に花を飾りました","げんかんにかをかざりました","แต่งดอกไม้หน้าบ้าน","I decorated the entrance with flowers."),
                layer("彼が来たら玄関まで迎えに行きます","かれがきたらげんかんまでむかえにいきます","ถ้าเขามาจะออกไปต้อนรับที่ทางเข้า","When he comes I'll go to the entrance to greet him.")],
               [ex("玄関で靴を脱ぎます","げんかんでくつをぬぎます","ถอดรองเท้าหน้าบ้าน","I take off my shoes at the entrance.")],
               ["玄","関"],"🚪"),
    make_entry("n3-rouka","廊下","ろうか","rouka","ทางเดิน / ระเบียง","hallway / corridor","noun","home",
               ["hallway","corridor","house"],
               [layer("廊下","ろうか","ทางเดิน","hallway"),
                layer("廊下を歩く","ろうかをあるく","เดินในทางเดิน","walk in the hallway"),
                layer("廊下が少し暗いです","ろうかがすこしくらいです","ทางเดินค่อนข้างมืด","The hallway is a bit dark."),
                layer("廊下を走らないでください","ろうかをはしらないでください","อย่าวิ่งในทางเดิน","Please don't run in the hallway.")],
               [ex("廊下が少し暗いです","ろうかがすこしくらいです","ทางเดินค่อนข้างมืด","The hallway is a bit dark.")],
               ["廊","下"],"🚶"),
])
print("Saved 200-home.json")

# ===== 201-money.json (15) =====
wf("201-money.json", [
    make_entry("n3-ryoukin","料金","りょうきん","ryoukin","ค่าบริการ / ราคา","fee / charge","noun","money",
               ["fee","charge","price"],
               [layer("料金","りょうきน","ค่าบริการ","fee"),
                layer("料金を払う","りょうきんをはらう","จ่ายค่าบริการ","pay the fee"),
                layer("このレストランの料金は高かったです","このれすとらんのりょうきんはたかかった","ค่าอาหารร้านนี้แพงมาก","The fee at this restaurant was high."),
                layer("駐車場の料金は時間によって違います","ちゅうしゃじょうのりょうきんはじきんによってちがいます","ค่าจอดรถแตกต่างตามเวลา","The parking fee varies by time.")],
               [ex("このレストランの料金は高かったです","このれすとらんのりょうきんはたかかった","ค่าอาหารร้านนี้แพงมาก","The fee at this restaurant was high.")],
               ["料","金"],"💰"),
])
print("Saved 201-money.json")

print("GEN COMPLETE")
