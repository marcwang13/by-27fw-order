import sys; sys.path.insert(0,'cfg'); from by_common import story, mk_intro
REPO='/home/claude/by-27fw-order'; KEY='by-27fw'
TITLE='BLACK YAK 27FW 系列樹狀圖'; WM='BLACK YAK'; H1='27FW 系列樹狀圖'
LINK='https://marcwang13.github.io/by-27fw-order/'; PDF='BLACKYAK_27FW_系列樹狀圖.pdf'
ROOT='BLACK YAK 27FW'; ROOTSUB='2027 秋冬'; COLS=3
FOOT='資料來源：BLACK YAK 27FW 訂貨系統（原廠 27FW 訂單本、27FW Visual Strategy 中文版），2026/12 版。建議售價＝台灣建議售價（NTD）。角色標籤依台灣氣候與通路建議、款色數判斷，為艾盟仕內部整理，供選貨參考。'
ST=story(REPO); intro=mk_intro(ST)
def series(x): return x['theme']
BOOKS=[
 dict(k='app',t='服裝',sub='上身＋下身',season='27FW',col='#2d4a3e',lines=[
   dict(name='山岳保暖',series=['ALPINE A','ALPINE B','TOUGH SHIELD','THERMO SHIELD'],t='秋冬登山與日常的層次穿搭：排汗層、刷毛中層、羽絨與 Tough Shield 防護。'),
   dict(name='專業運動',series=['攀岩','越野跑','DNS 頂規線'],t='Stone Master 攀岩系列、冬季越野跑，與 DNS 頂規線。'),
   dict(name='中國專屬款',series=['中國專屬款'],t='原廠中國市場專屬款，選款前先確認台灣是否適用。'),
 ]),
 dict(k='acc',t='配件',sub='Accessories',season='27FW',col='#8a6d1f',lines=[
   dict(name='配件',match=lambda x:x['sheet']=='配件',t='帽子、手套、頸圍依保暖程度分級，加上背包與冬季襪。'),
 ]),
 dict(k='ftw',t='鞋款',sub='Footwear',season='27FW',col='#5a3e2b',lines=[
   dict(name='鞋款',match=lambda x:x['sheet']=='鞋款',t='快速健行鞋、越野跑鞋與休閒保暖鞋。'),
 ]),
]
MAP=dict(t='服裝系列定位圖',d='橫軸是使用情境（日常 → 高山），縱軸是產品層級（依機能、材質與系列角色判斷）。圓點大小＝款色數，顏色＝角色。',
 xl=[['日常',0.8],['郊山',3],['登山',5.5],['越野／攀岩',7.4],['高山',9.5]],yl=['基本','日常','主力','進階','頂規'])
P={
'ALPINE A':dict(role='主力',map=1,ctx=2.8,tier=1.5,pos='秋冬基本層次：長袖T、刷毛中層、輕量保暖外套，台灣秋冬最好搭。'),
'ALPINE B':dict(role='主力',map=1,ctx=4.6,tier=2.6,pos='輕量羽絨與保暖中層，適合台灣冬季洋蔥式穿搭。'),
'TOUGH SHIELD':dict(role='主力',map=1,ctx=5.6,tier=2.3,pos='從長褲延伸成整套，台灣山友全年穿長褲，可列主力。'),
'THERMO SHIELD':dict(role='補充款',map=1,ctx=4,tier=1.9,pos='保暖拉鍊衫，補足中層選擇。',intro='保暖拉鍊中層，可單穿也可疊穿。'),
'攀岩':dict(role='主力',map=1,ctx=7,tier=2.8,pos='Stone Master 輕暖羽絨與刷毛，攀岩出身也適合冬季日常。'),
'越野跑':dict(role='專業機能',map=1,ctx=7.8,tier=2.4,pos='冬季越野跑，透氣好活動、保暖適中。'),
'DNS 頂規線':dict(role='高單形象',map=1,ctx=9.4,tier=4,pos='完整洋蔥式頂規線：外層防護、保暖層、厚羽絨，形象陳列。'),
'中國專屬款':dict(role='試單觀察',map=1,ctx=2,tier=2.2,pos='原廠中國市場專屬款，選款前先確認台灣是否適用。',intro='原廠為中國市場規劃的外套、鋪棉與羽絨款。'),
'背包／包款':dict(role='補充款',pos='經典、技術、模組三種用途的背包與配件包。'),
'帽子':dict(role='長銷基本',pos='依保暖程度分 LV1／LV2／LV3，秋冬加購主力。'),
'手套':dict(role='補充款',pos='輕量日常、防風活動、寒冷多層三種用途。'),
'頸圍／頭帶':dict(role='加購小物',pos='輕薄好帶，台灣秋冬登山與騎車都用得到。'),
'襪子／綁腿':dict(role='加購小物',pos='冬季健行的腳部保暖與防護。'),
'健行鞋':dict(role='主力',pos='EXUM GTX 快速健行鞋，鞋款主力。'),
'越野跑鞋':dict(role='專業機能',pos='依地形、緩震與用途分級的越野跑鞋。'),
'休閒／保暖鞋':dict(role='補充款',pos='LOAF 好穿脫、YORKSHIRE 經典、ALASKA 寒季靴，建議少量。'),
}
SHORT={'ALPINE A':'Alpine A','ALPINE B':'Alpine B','TOUGH SHIELD':'Tough Shield','THERMO SHIELD':'Thermo Shield','DNS 頂規線':'DNS 頂規線'}
