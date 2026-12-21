# BLACK YAK 27FW 下單指南
# ★ 品牌主打：品牌 27FW 簡報各系列點名的核心款（HIMA、ALAYA、STONE MASTER、TL-3000、EXUM、YAK HORN）。
# ☆ 機能重點：品牌標示 GORE-TEX、POLARTEC、CORDURA、WINDSTOPPER、DYNEEMA 等機能材質的款（中國專屬款不列）。
# BLACK YAK 剛代理，沒有台灣銷售資料，第三段放品牌重點。
import json, os, collections
ROOT_REL = '../../..'
TREE = 'tree'
OUT = 'guide/index.html'
TITLE = 'BLACK YAK 27FW 下單指南'
WM = 'BLACK YAK'
H1 = '27FW 下單指南'
SUB = '27FW 經銷訂貨'
DEADLINE = ''
ACC = '#b4232a'
G1, G2 = '★ 品牌主打', '☆ 機能重點'
L1 = '品牌本季各系列點名的核心款'
L2 = '品牌標示機能材質（GORE-TEX、POLARTEC、CORDURA 等）的款'
_here = os.path.dirname(os.path.abspath(__file__))
_d = open(os.path.join(_here, '../../../data.js'), encoding='utf-8').read()
_it = json.JSONDecoder().raw_decode(_d[_d.index('window.SDR_ITEMS=') + 17:])[0]
_t = open(os.path.join(_here, '../../../tree/index.html'), encoding='utf-8').read()
_B = json.JSONDecoder().raw_decode(_t[_t.find('const B=') + 8:])[0]
_cn = {y['no'] for b in _B for l in b['lines'] for s in l['series'] if s['name'] == '中國專屬款' for y in s['sty']}
_icon = collections.defaultdict(set)
for x in _it:
    for k in str(x.get('icon') or '').split(','):
        if k.strip(): _icon[x['style']].add(k.strip())
STAR = {
 '27WWPA101': 'HIMA 是消費者熟悉的冬季羽絨版型，品牌這季保留經典。',
 '27WMPA101': 'HIMA 經典羽絨版型，男款短版。',
 '27WWPA102': 'HIMA 經典羽絨中長版，女款冬季主力。',
 '27WWPA104': 'ALAYA 經典羽絨版型，GORE-TEX 防水。',
 '27WUPA300': 'STONE MASTER 攀岩出身，輕、暖，冬季日常也能穿。',
 '27FMPN071': 'TOUGH SHIELD 從長褲擴大成整套，TL-3000 CORDURA 長褲是主角。',
 '27FWPN070': 'TL-3000 CORDURA 女款喇叭長褲，台灣山友全年穿長褲。',
 'EXUM TR GTX': '品牌快速健行鞋核心款：Vibram 大底、Y-FRAME 支撐、CORDURA 鞋面。',
 'EXUM TR LOW GTX': 'EXUM 低筒版，郊山、步道都好穿。',
 '27FWKS02': 'YAK HORN 經典登山包系列，這季翻新。',
}
GR = {k: [1, v] for k, v in STAR.items()}
for no, ic in _icon.items():
    if no in GR or no in _cn: continue
    GR[no] = [2, '品牌標示 ' + '、'.join(sorted(ic)) + ' 機能材質。']
WHY = dict(short='戶外與運動消費還在長', h2='為什麼值得下：運動的人變多，機能外套全球還在長',
  stats=[dict(n='83.3', unit='%', l='2025 年台灣有運動習慣的人口比例，規律運動 35.6% 創十年新高', src='運動部〈114 年運動現況調查〉（Yahoo 新聞 2025/12/22）', url='https://tw.news.yahoo.com/114%E5%B9%B4%E9%81%8B%E5%8B%95%E7%8F%BE%E6%B3%81%E8%AA%BF%E6%9F%A5%E5%85%AC%E5%B8%83-%E8%A6%8F%E5%BE%8B%E9%81%8B%E5%8B%95%E4%BA%BA%E5%8F%A3%E9%81%9435-6-081044600.html'),
         dict(n='1,190', unit='億元', l='2025 年台灣運動經濟規模，運動用品與服飾佔 57.4%', src='未來流通研究所〈台灣運動經濟關鍵數據〉（2026/6/22）', url='https://www.mirai.com.tw/key-statistics-and-trends-in-taiwans-sports-economy-diagram/'),
         dict(n='182', unit='億美元', l='2025 年全球機能外套（衝鋒衣）市場，2021 年起每年成長約 5%', src='前瞻產業研究院（網易 2026）', url='https://www.163.com/dy/article/KQT591GM051480KF.html')],
  concl='台灣秋冬登山、郊山的人越來越多。BLACK YAK 27FW 把登山穿搭做成一整套冬季系統：排汗層、刷毛中層、羽絨與防護外層，一層一層疊。')
OURS = dict(nav='品牌這季的重點', kicker='BRAND FOCUS', short='一整套冬季系統', h2='品牌這季的重點', lead='整理自品牌 27FW 商品簡報。',
  pts=[('洋蔥式', '27FW 主軸：排汗層、刷毛中層、輕量保暖外層，一層一層疊。', 'ALPINE A 先下整套，客人一次買齊。'),
       ('HIMA・ALAYA', '消費者熟悉的冬季羽絨版型，這季保留經典。', '羽絨先下 HIMA、ALAYA，再看 DNS 做形象。'),
       ('TOUGH SHIELD', '從長褲擴大成整套，外層、中層、內層互相搭配。', 'TL-3000 CORDURA 長褲下足，再配外套。'),
       ('9–11 月', '大部分款 9–11 月到貨，正好接秋冬登山季。', '帽子、頸圍、手套依保暖等級帶齊。')])
HOW = {
 'ALPINE A': '秋冬基本層次，長袖 T＋刷毛中層＋輕暖外套成套下。',
 'ALPINE B': 'HIMA、ALAYA 經典羽絨先下，再補刷毛拉鍊 T。',
 'TOUGH SHIELD': 'TL-3000 CORDURA 長褲下足，再配防風外套。',
 'THERMO SHIELD': '保暖中層，可單穿可疊穿。',
 '攀岩': 'STONE MASTER 羽絨先下，365 長褲補日常。',
 '越野跑': '冬季越野跑，有跑者客群的店加。',
 'DNS 頂規線': '頂規形象線，專賣店做形象牆。',
 '中國專屬款': '品牌為中國市場規劃，先確認台灣適不適用再少量下。',
 '帽子': '依保暖程度分 LV1–LV3，秋冬加購主力。',
 '頸圍／頭帶': '輕薄好帶，登山、騎車都用得到。',
 '手套': '輕量、防風、保暖三種用途各挑 1 款。',
 '襪子／綁腿': '搭健行鞋一起帶。',
 '背包／包款': 'YAK HORN 30 先下，再依店型挑。',
 '健行鞋': 'EXUM GTX 是核心，先下。',
 '休閒／保暖鞋': 'LOAF 好穿脫，少量下。',
 '越野跑鞋': '依地形與緩震分級，有越野客群的店挑 1–2 款。',
}
STORES = [
 ('品牌專賣店', 'BLACK YAK 單品牌店', ['★ 品牌主打全下，HIMA、ALAYA 羽絨做冬季門面。', 'DNS 頂規線做形象牆。', 'ALPINE A 整套洋蔥式陳列。', '帽子、頸圍、手套依保暖等級成套。']),
 ('戶外多品牌店、登山專門店', '跟其他戶外品牌放同一區', ['TL-3000 CORDURA 長褲、刷毛中層、羽絨先下。', 'GORE-TEX 外套、手套補齊。', 'EXUM GTX 健行鞋＋羊毛襪。', '背包挑 YAK HORN 30。']),
 ('百貨櫃、社區店', '款少、要好賣、好解釋', ['刷毛拉鍊 T、輕暖外套先下。', '羽絨挑 1–2 款經典版型。', '毛帽、頸圍好加購。', '中國專屬款先不下。']),
]
CHECK = ['★ 品牌主打有沒有排進去？HIMA、ALAYA、TL-3000、EXUM GTX。', '洋蔥式三層（排汗、中層、外層）都有排。', '帽子、頸圍、手套、襪子這些加購品有帶。', '中國專屬款先確認台灣適用再下。']
