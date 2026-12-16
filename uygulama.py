"""Gerçek dünya 0/1 sırt çantası uygulaması: 32 seçenekli uçak kabin bagajı problemi."""

from knapsack import Item, dp_tabulation, greedy


KAPASITE = 80  # 8.0 kg (1 birim = 100 g)

# (eşya adı, ağırlık [x100 g], fayda puanı)
ESYALAR = [
    ("Pasaport ve Cüzdan", 2, 160),
    ("İlaç Kutusu", 3, 210),
    ("Telefon Şarj Aleti", 3, 175),
    ("Powerbank", 4, 210),
    ("Kulaklık", 3, 155),
    ("Güneş Gözlüğü", 2, 95),
    ("Diş Fırçası ve Macunu", 2, 110),
    ("Şampuan ve Duş Jeli (Seyahat Boy)", 4, 180),
    ("Parfüm / Deodorant", 3, 130),
    ("Tarak ve Bakım Çantası", 4, 170),
    ("Yağmurluk", 5, 225),
    ("Çorap ve İç Çamaşırı", 6, 280),
    ("Tişört (3 Adet)", 7, 315),
    ("Pantolon", 8, 350),
    ("Eşofman Altı", 6, 250),
    ("Sweatshirt / Hırka", 7, 305),
    ("Pijama Takımı", 5, 200),
    ("Gömlek", 5, 215),
    ("İnce Mont / Ceket", 11, 470),
    ("Laptop", 15, 650),
    ("Laptop Şarj Aleti", 4, 185),
    ("Tablet", 6, 245),
    ("Spor Ayakkabı", 10, 410),
    ("Terlik", 4, 135),
    ("Boyun Yastığı", 4, 150),
    ("Su Matarası (Boş)", 3, 115),
    ("Şemsiye", 4, 145),
    ("Havlu", 5, 185),
    ("Defter ve Kalem", 3, 105),
    ("Kitap", 6, 210),
    ("Atıştırmalık Paketi", 4, 140),
    ("Hediyelik Kutu", 8, 280),
]


def tablo_yazdir(baslik, sutunlar, satirlar):
    genislikler = [len(s) for s in sutunlar]
    for satir in satirlar:
        for i, hucre in enumerate(satir):
            genislikler[i] = max(genislikler[i], len(str(hucre)))

    ayirici = "+" + "+".join("-" * (g + 2) for g in genislikler) + "+"
    print(f"\n{baslik}")
    print(ayirici)
    print("| " + " | ".join(f"{sutunlar[i]:<{genislikler[i]}}" for i in range(len(sutunlar))) + " |")
    print(ayirici)
    for satir in satirlar:
        print("| " + " | ".join(f"{str(satir[i]):<{genislikler[i]}}" for i in range(len(satir))) + " |")
    print(ayirici)


def main():
    items = [Item(i, agirlik, puan, ad) for i, (ad, agirlik, puan) in enumerate(ESYALAR)]

    opt_deger, opt_idler = dp_tabulation(items, KAPASITE)
    grd_deger, grd_idler = greedy(items, KAPASITE)

    opt_agirlik = sum(items[i].weight for i in opt_idler)
    grd_agirlik = sum(items[i].weight for i in grd_idler)
    sapma = (opt_deger - grd_deger) / opt_deger * 100

    sadece_dp = [items[i] for i in sorted(set(opt_idler) - set(grd_idler))]
    sadece_grd = [items[i] for i in sorted(set(grd_idler) - set(opt_idler))]
    ortak = [items[i] for i in sorted(set(opt_idler) & set(grd_idler))]

    ozet_satirlar = [
        ["Toplam Fayda Puanı", str(opt_deger), str(grd_deger), f"+{opt_deger - grd_deger} (sapma %{sapma:.2f})"],
        [
            "Kullanılan Ağırlık",
            f"{opt_agirlik / 10:.1f} / {KAPASITE / 10:.1f} kg",
            f"{grd_agirlik / 10:.1f} / {KAPASITE / 10:.1f} kg",
            f"{(opt_agirlik - grd_agirlik) / 10:.1f} kg fark",
        ],
        ["Seçilen Eşya Sayısı", f"{len(opt_idler)} / {len(items)}", f"{len(grd_idler)} / {len(items)}", f"{len(ortak)} eşya ortak"],
        [
            "Farklılaşan Eşya",
            ", ".join(f"{it.name} ({it.weight / 10:.1f}kg, {it.value}p)" for it in sadece_dp),
            ", ".join(f"{it.name} ({it.weight / 10:.1f}kg, {it.value}p)" for it in sadece_grd),
            "DP tam kapasite kullandı",
        ],
    ]
    tablo_yazdir(
        f"UÇAK KABİN BAGAJI SEÇİM PROBLEMİ ({len(items)} Eşya, Sınır: {KAPASITE / 10:.1f} kg)",
        ["Ölçüt", "En İyi Çözüm (DP)", "Açgözlü (Greedy)", "Karşılaştırma"],
        ozet_satirlar,
    )

    fark_satirlar = []
    for it in ortak:
        fark_satirlar.append([it.name, f"{it.weight / 10:.1f} kg", it.value, f"{it.ratio():.1f}", "Ortak"])
    for it in sadece_dp:
        fark_satirlar.append([it.name, f"{it.weight / 10:.1f} kg", it.value, f"{it.ratio():.1f}", "Sadece DP"])
    for it in sadece_grd:
        fark_satirlar.append([it.name, f"{it.weight / 10:.1f} kg", it.value, f"{it.ratio():.1f}", "Sadece Açgözlü"])

    tablo_yazdir(
        "SEÇİLEN EŞYALARIN AYRINTISI",
        ["Eşya", "Ağırlık", "Puan", "Oran (v/w)", "Seçim Durumu"],
        fark_satirlar,
    )


if __name__ == "__main__":
    main()
