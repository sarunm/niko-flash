#!/usr/bin/env python3
"""Generate N3 vocabulary from compact tuple data.
Each entry: (id, kanji, kana, romaji, th, en, pos, cat, tags, emoji, kanji_refs,
              word_ja, word_kana, word_th, word_en,
              phrase_ja, phrase_kana, phrase_th, phrase_en,
              ss_ja, ss_kana, ss_th, ss_en,
              cs_ja, cs_kana, cs_th, cs_en,
              ex1_ja, ex1_kana, ex1_th, ex1_en)
"""
import json, os

OUT = "/Users/nick/2_SideProjects/niko-flash/data/n3"

def entry(d):
    return {
        "id": d[0], "jlptLevel": "N3", "kanji": d[1], "kana": d[2], "romaji": d[3],
        "meaningTh": d[4], "meaningEn": d[5], "partOfSpeech": d[6], "category": d[7], "tags": d[8],
        "hamburger": {
            "word": {"ja": d[10], "kana": d[11], "th": d[12], "en": d[13]},
            "phrase": {"ja": d[14], "kana": d[15], "th": d[16], "en": d[17]},
            "simpleSentence": {"ja": d[18], "kana": d[19], "th": d[20], "en": d[21]},
            "contextSentence": {"ja": d[22], "kana": d[23], "th": d[24], "en": d[25]},
        },
        "audioUrl": d[2], "emoji": d[9], "source": "generated",
        "wordEn": d[5], "japaneseEquivalent": d[1],
        "examples": [{"ja": d[26], "kana": d[27], "th": d[28], "en": d[29],
                     "vocabularyBreakdown": [], "grammarNotes": None}],
        "kanjiRefs": d[30]
    }

def wf(name, entries):
    entries = [entry(d) for d in entries]
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)
    print(f"-> {name}: {len(entries)} words")
    return len(entries)

total = 0

# ──────────────── 200-home.json ────────────────
total += wf("200-home.json", [
("n3-kagu","家具","かぐ","kagu","เฟอร์นิเจอร์","furniture","noun","home",["furniture","interior"],"🪑",["家","具"],
"家具","かぐ","เฟอร์นิเจอร์","furniture",
"家具を買う","かぐをかう","ซื้อเฟอร์นิเจอร์","buy furniture",
"新しい家具を買いました","あたらしいかぐをかいました","ซื้อเฟอร์นิเจอร์ใหม่","I bought new furniture.",
"部屋に合う家具を探しています","へやにあうかぐをさがしています","กำลังหาเฟอร์นิเจอร์ที่เข้ากับห้อง","I'm looking for furniture that fits the room.",
"新しい家具を買いました","あたらしいかぐをかいました","ซื้อเฟอร์นิเจอร์ใหม่","I bought new furniture."),

("n3-shushin","住宅","じゅうたく","juutaku","ที่อยู่อาศัย / บ้าน","housing / residence","noun","home",["house","residence","living"],"🏠",["住","宅"],
"住宅","じゅうたく","ที่อยู่อาศัย","housing",
"住宅を建てる","じゅうたくをたてる","สร้างบ้าน","build a house",
"新しい住宅を建てました","あたらしいじゅうたくをたてました","สร้างบ้านใหม่แล้ว","I built a new house.",
"この辺りは住宅が多くて静かです","このあたりはじゅうたくがおおくてしずかです","แถวนี้มีบ้านมากและเงียบ","This area has many houses and is quiet.",
"新しい住宅を建てました","あたらしいじゅうたくをたてました","สร้างบ้านใหม่แล้ว","I built a new house."),

("n3-shinshitsu","寝室","ししんしつ","shinshitsu","ห้องนอน","bedroom","noun","home",["bedroom","room","sleep"],"🛏️",["寝","室"],
"寝室","ししんしつ","ห้องนอน","bedroom",
"寝室で寝る","ししんしつでねร","นอนในห้องนอน","sleep in the bedroom",
"寝室は二階にあります","ししんしつにかいにあります","ห้องนอนอยู่ชั้นสอง","The bedroom is on the second floor.",
"朝起きてまず寝室の窓を開けます","あさおきてまずししんしつのまどをあけます","ตื่นมาแล้วเปิดหน้าต่างห้องนอนก่อน","When I wake up I first open the bedroom window.",
"寝室は二階にあります","ししんしつにかいにあります","ห้องนอนอยู่ชั้นสอง","The bedroom is on the second floor."),

("n3-daidokoro","台所","だいどころ","daidokoro","ครัว","kitchen","noun","home",["kitchen","cooking","house"],"🍳",["台","所"],
"台所","だいどころ","ครัว","kitchen",
"台所で料理する","だいどころでりょうりする","ทำอาหารในครัว","cook in the kitchen",
"台所で朝ご飯を作ります","だいどころであさごはんをつくります","ทำอาหารเช้าในครัว","I make breakfast in the kitchen.",
"母は台所で夕食の準備をしています","はははだいどころでゆうしょくのじゅんびをしています","แม่กำลังเตรียมอาหารเย็นอยู่ในครัว","My mother is preparing dinner in the kitchen.",
"台所で朝ご飯を作ります","だいどころであさごはんをつくります","ทำอาหารเช้าในครัว","I make breakfast in the kitchen."),

("n3-genkan","玄関","げんかん","genkan","ทางเข้าบ้าน","entrance / entryway","noun","home",["entrance","door","house"],"🚪",["玄","関"],
"玄関","げんかん","ทางเข้าบ้าน","entrance",
"玄関で靴を脱ぐ","げんかんでくつをぬぐ","ถอดรองเท้าหน้าบ้าน","take off shoes at the entrance",
"玄関に花を飾りました","げんかんにかをかざりました","แต่งดอกไม้หน้าบ้าน","I decorated the entrance with flowers.",
"彼が来たら玄関まで迎えに行きます","かれがきたらげんかんまでむかえにいきます","ถ้าเขามาจะออกไปต้อนรับที่ทางเข้า","When he comes I'll go to the entrance to greet him.",
"玄関に花を飾りました","げんかんにかをかざりました","แต่งดอกไม้หน้าบ้าน","I decorated the entrance with flowers."),

("n3-rouka","廊下","ろうか","rouka","ทางเดิน / ระเบียง","hallway / corridor","noun","home",["hallway","corridor","house"],"🚶",["廊","下"],
"廊下","ろうか","ทางเดิน","hallway",
"廊下を歩く","ろうかをあるく","เดินในทางเดิน","walk in the hallway",
"廊下が少し暗いです","ろうかがすこしくらいです","ทางเดินค่อนข้างมืด","The hallway is a bit dark.",
"廊下を走らないでください","ろうかをはしらないでください","อย่าวิ่งในทางเดิน","Please don't run in the hallway.",
"廊下が少し暗いです","ろうかがすこしくらいท","ทางเดินค่อนข้างมืด","The hallway is a bit dark."),

("n3-mado","窓","まど","mado","หน้าต่าง","window","noun","home",["window","room","house"],"🪟",["窓"],
"窓","まど","หน้าต่าง","window",
"窓を開ける","まどをあける","เปิดหน้าต่าง","open the window",
"窓から山が見えます","まどからやまがみえます","มองเห็นภูเขาจากหน้าต่าง","I can see mountains from the window.",
"朝起きたらまず窓を開けて空気を入れ替えます","あさおきたらまずまどをあけてくうきをいれかえます","ตื่นมาแล้วเปิดหน้าต่างเพื่อเปลี่ยนอากาศ","When I wake up I first open the window to let in fresh air.",
"窓から山が見えます","まどからやまがみえます","มองเห็นภูเขาจากหน้าต่าง","I can see mountains from the window."),

("n3-yane","屋根","やね","yane","หลังคา","roof","noun","home",["roof","house","building"],"🏡",["屋","根"],
"屋根","やね","หลังคา","roof",
"屋根が赤い","やねがあかい","หลังคาสีแดง","the roof is red",
"屋根に鳥が止まっています","やねにとりとまっています","มีนกเกาะอยู่บนหลังคา","A bird is perched on the roof.",
"先週屋根の修理をしてもらいました","せんしゅうやねのしゅうりをしてもらいました","ช่างมาซ่อมหลังคาเมื่อสัปดาห์ที่แล้ว","I had the roof repaired last week.",
"屋根に鳥が止まっています","やねにとりとまっています","มีนกเกาะอยู่บนหลังคา","A bird is perched on the roof."),

("n3-kaidan","階段","かいだん","kaidan","บันได","stairs","noun","home",["stairs","building","floor"],"🪜",["階","段"],
"階段","かいだん","บันได","stairs",
"階段を上がる","かいだんをあがる","ขึ้นบันได","go up the stairs",
"階段を降りて二階に行きます","かいだんをおりてにかいにいきます","ลงบันไดไปชั้นสอง","I go down the stairs to the second floor.",
"この建物は階段がないので不便です","このたてものはいかいだんがないのでふべนです","อาคารนี้ไม่มีบันไดซึ่งไม่สะดวก","This building has no stairs which is inconvenient.",
"階段を降りて二階に行きます","かいだんをおりてにかいにいきます","ลงบันไดไปชั้นสอง","I go down the stairs to the second floor."),

("n3-reizouko","冷蔵庫","れいぞうこ","reizouko","ตู้เย็น","refrigerator","noun","home",["refrigerator","kitchen","appliance"],"🧊",["冷","蔵","庫"],
"冷蔵庫","れいぞうこ","ตู้เย็น","refrigerator",
"冷蔵庫に牛乳を入れる","れいぞうこにぎゅうにゅうをいれる","ใส่นมในตู้เย็น","put milk in the refrigerator",
"冷蔵庫に何もありません","れいぞうこになにもありมせん","ไม่มีอะไรในตู้เย็นเลย","There's nothing in the refrigerator.",
"冷蔵庫のドアを開けて飲み物を取り出しました","れいぞうこのどあをあけてのみものをとりだしました","เปิดตู้เย็นแล้วหยิบเครื่องดื่มออกมา","I opened the refrigerator door and took out a drink.",
"冷蔵庫に何もありません","れいぞうこになにもありません","ไม่มีอะไรในตู้เย็นเลย","There's nothing in the refrigerator."),

("n3-sentakuki","洗濯機","せんたくき","sentakuki","เครื่องซักผ้า","washing machine","noun","home",["washing machine","laundry","appliance"],"👕",["洗","濯","機"],
"洗濯機","せんたくき","เครื่องซักผ้า","washing machine",
"洗濯機を回す","せんたくきをまわす","เรียกเครื่องซักผ้า","run the washing machine",
"洗濯機で服を洗います","せんたくきでふくをあรいます","ซักเสื้อผ้าด้วยเครื่องซักผ้า","I wash clothes in the washing machine.",
"新しい洗濯機は静かで便利です","あたらしいせんたくきはしずかでべんりです","เครื่องซักผ้าใหม่เงียบและสะดวก","The new washing machine is quiet and convenient.",
"洗濯機で服を洗います","せんたくきでふくをあรいます","ซักเสื้อผ้าด้วยเครื่องซักผ้า","I wash clothes in the washing machine."),

("n3-futon","布団","ふとん","futon","ที่นอนแบบญี่ปุ่น","futon / Japanese bedding","noun","home",["bedding","sleep","japanese"],"🛏️",["布","団"],
"布団","ふとน","ที่นอนแบบญี่ปุ่น","futon",
"布団を干す","ふとんをほす","ตากที่นอน","air out the futon",
"布団で寝ます","ふとんでねます","นอนบนที่นอนแบบญี่ปุ่น","I sleep on a futon.",
"天気がいい日は布団を干します","てんきがいいひはふとんをほします","วันที่อากาศดีจะตากที่นอน","On nice days I air out the futon.",
"布団で寝ます","ふとんでねます","นอนบนที่นอนแบบญี่ปุ่น","I sleep on a futon."),

("n3-makura","枕","まくら","makura","หมอน","pillow","noun","home",["pillow","sleep","bedding"],"🛌",["枕"],
"枕","まくら","หมอน","pillow",
"枕を替える","まくらをかえる","เปลี่ยนหมอน","change the pillow",
"この枕は柔らかいです","このまくらやわらかいです","หมอนใบนี้นุ่มมาก","This pillow is soft.",
"寝る前に枕の位置を直します","ねるまえにまくらのいちをなおします","ก่อนนอนจะจัดตำแหน่งหมอนให้เรียบร้อย","Before sleeping I adjust the position of my pillow.",
"この枕は柔らかいです","このまくらやわรかいです","หมอนใบนี้นุ่มมาก","This pillow is soft."),

("n3-kagami","鏡","かがみ","kagami","กระจก","mirror","noun","home",["mirror","room","furniture"],"🪞",["鏡"],
"鏡","かがみ","กระจก","mirror",
"鏡を見る","かがみをみる","มองกระจก","look in the mirror",
"玄関に大きな鏡があります","げんかんにおおきなかがみがあります","ที่ทางเข้ามีกระจกขนาดใหญ่","There's a large mirror in the entrance.",
"毎朝鏡を見て髪を整えます","まいあさかがみをみてかみをととのえます","ทุกเช้ามองกระจกและเกร็ดผม","Every morning I look in the mirror and fix my hair.",
"玄関に大きな鏡があります","げんかんにおおきなかがมあります","ที่ทางเข้ามีกระจกขนาดใหญ่","There's a large mirror in the entrance."),
])

print(f"Batch total: {total}")
