#!/usr/bin/env python3
"""中國專屬款（原廠沒給韓國價）填台灣參考價。2026/12/07 Marc 指示。
參考價＝韓國舊款／相近款定價 × 0.0306（公司倍率），四捨五入到百位再減 20；445/446 為估值。
卡片顯示「參考價（原廠尚未提供本季定價）」。重產 data.js 後要再跑一次（重跑安全）。"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
REF = {'27WMPD690':10080,'27WWPD690':10080,'27FWGJ682':17080,'27WMJK606':7880,'27WWJK606':6680,
       '27WMPA602':15280,'27WWPA602':15280,'27WMPA603':13980,'27WWPA603':13980,'27WMJK604':11580,
       '27WWJK604':11580,'27WMJK605':13980,'27WWJK605':13980,'27FMPN075':5480,'27FWPN075':5480}
NOTE = '中國專屬款；參考價（原廠尚未提供本季定價）'
s = open('data.js').read(); i = s.index('['); j = s.index('];', i)
items = json.loads(s[i:j+1]); n = 0
for it in items:
    if it.get('style') in REF and (not it.get('price') or it.get('priceRef')):
        it['price'] = REF[it['style']]; it['priceRef'] = True
        it['note'] = NOTE + ('；' + it['note'].split('；',2)[2] if it.get('note','').count('；') >= 2 else '')
        n += 1
open('data.js','w').write(s[:i] + json.dumps(items, ensure_ascii=False) + s[j+1:])
print('updated', n)
