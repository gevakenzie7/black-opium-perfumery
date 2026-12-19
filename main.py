"""Kitchen Perfumery Black Opium - make.fun $2/3, cap 1000.

Recall tipe 1 formula/parfum: terakhir Matcha 44,6%, Bleu 35,0%,
Kitchen Candle 50,1%. Kunci wajib: batch 30-50g, desimal 0,1g,
piramida top/heart/base + persamaan cek, notes utama brief memimpin
(coffee+vanilla), macerate 21+ hari + filter/rest/label, patch test
encer (neat dilarang), batas IFRA, judul notes+angka, >=95% cap.
Dilarang: batch 100g, gram bulat kasar, macerate 14 hari, patch
neat, notes dibalik demi twist.

Survei referensi (struktur saja, teks orisinal): piramida publik top
pear/pink pepper/orange blossom, heart coffee/jasmine, base
vanilla/patchouli/cedar; DIY EDP 15-20%, timbangan 0,01-0,1g,
macerate 2-4 minggu/28 hari, patch inner forearm 24 jam.

Improvisasi: kesalahan Bleu (batch 100g, macerate 14 hari, patch
neat) diganti batch 40,0g/18%, macerate 28 hari, patch semprot
jadi; Candle notes pertama memimpin diterapkan coffee 1,6g +
vanilla 1,6g terbesar. Humor nol, brief angka/bukti.

Varian satu mekanisme diadu: EDP 15% vs 18% vs 20% (18% menang,
coffee/vanilla terasa tanpa kasar); macerate 21 vs 28 hari (28
menang, sesuai survei atas); patch neat vs semprot jadi (semprot
menang, aman pemula).

Entry final 964 dari 1000 karakter, dihitung program di bawah.
"""

ENTRY = "Black Coffee Vanilla 40.0g, 18% EDP (0.1g scale; cosmetic fragrance oils). TOP 1.8g: pear 0.7, orange blossom 0.8, pink pepper 0.3. HEART 2.8g: black coffee 1.6, jasmine 1.2. BASE 2.6g: vanilla 1.6, patchouli 0.6, cedar 0.4. Check 1.8+2.8+2.6=7.2g; add perfumer's alcohol 95% 32.8g; total 40.0g. Weigh base, heart, then top into amber glass, tare between oils; alcohol last, cap, swirl 30 sec. Macerate cool/dark 28 days: shake daily days 1-7, then weekly; coffee/vanilla lead, pear-pepper only sparkle. Filter via unbleached coffee filter, rest 3 days, label date/18%. Fixes next batch: too sweet, vanilla -0.2g/coffee +0.2g; too sharp, macerate +7 days; flowers lost, jasmine +0.2g/pear -0.2g. Safety: never patch-test neat oils; spray finished perfume once on inner forearm, wait 24h, stop if itching/redness. Check supplier IFRA limits; if any max is lower, scale all oils down together, top up alcohol to 40.0g. No vodka/rubbing alcohol. Keep away from flame."

if __name__ == "__main__":
    import os

    assert len(ENTRY) == 964, len(ENTRY)
    assert 1 <= len(ENTRY) <= 1000
    assert ENTRY.startswith("Black Coffee Vanilla 40.0g")
    for key in ("40.0g", "18% EDP", "black coffee 1.6", "vanilla 1.6",
                "1.8+2.8+2.6=7.2g", "28 days", "never patch-test neat",
                "IFRA"):
        assert key in ENTRY, key
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))
    print(ENTRY)
