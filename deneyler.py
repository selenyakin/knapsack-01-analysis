"""0/1 Sırt Çantası algoritmaları için deneysel performans ölçümü ve grafik üretimi."""

import csv
import math
from pathlib import Path
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from knapsack import (
    backtracking,
    brute_force,
    dp_memoization,
    dp_tabulation,
    generate_items,
    greedy,
)


TEKRAR_SAYISI = 5
RESULTS_DIR = Path("results")

KABA_KUVVET_BOYUTLARI = [(10, 100), (15, 150), (20, 200), (22, 220), (25, 250)]
GERI_IZLEME_BOYUTLARI = [(10, 100), (20, 200), (30, 300), (40, 400), (50, 500)]
BUYUK_BOYUTLAR = [(100, 1000), (250, 2500), (500, 5000), (1000, 10000)]

YAKLASIMLAR = {
    "brute_force": ("Kaba Kuvvet", brute_force, "2^n"),
    "backtracking": ("Budamalı Geri İzleme", backtracking, "2^n"),
    "dp_memoization": ("DP (Memoization)", dp_memoization, "nW"),
    "dp_tabulation": ("DP (Tabulation)", dp_tabulation, "nW"),
    "greedy": ("Açgözlü (Greedy)", greedy, "n log2(n)"),
}

GIRDI_ADLARI = {
    "uncorrelated": "İlişkisiz",
    "strongly_correlated": "Güçlü İlişkili (v = w + 10)",
}


def teorik_deger(algo_key, n, capacity):
    if algo_key in ("brute_force", "backtracking"):
        return 2**n
    if algo_key == "greedy":
        return n * math.log2(n)
    return n * capacity


def sure_olc(func, items, capacity):
    basla = time.perf_counter()
    deger, _ = func(items, capacity)
    bitir = time.perf_counter()
    return deger, bitir - basla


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


def deneyleri_calistir():
    """Tüm yaklaşımlar ve iki girdi türü için 5 tekrarlı ölçümleri yapar."""
    tum_boyutlar = sorted(
        set(KABA_KUVVET_BOYUTLARI) | set(GERI_IZLEME_BOYUTLARI) | set(BUYUK_BOYUTLAR)
    )
    bf_set = set(KABA_KUVVET_BOYUTLARI)
    bt_set = set(GERI_IZLEME_BOYUTLARI)

    sonuclar = []

    for tur_indeks, girdi_turu in enumerate(("uncorrelated", "strongly_correlated")):
        print(f"\n[{GIRDI_ADLARI[girdi_turu]}] Ölçümler başlatılıyor ({TEKRAR_SAYISI} tekrar)...")

        for n, capacity in tum_boyutlar:
            veri_kumeleri = [
                generate_items(n, girdi_turu, seed=2026 + tur_indeks * 10000 + n * 10 + t)
                for t in range(TEKRAR_SAYISI)
            ]

            calisacak_algolar = ["dp_tabulation", "dp_memoization", "greedy"]
            if (n, capacity) in bf_set:
                calisacak_algolar.insert(0, "brute_force")
            if (n, capacity) in bt_set:
                calisacak_algolar.insert(1 if "brute_force" in calisacak_algolar else 0, "backtracking")

            optimal_degerler = []

            for algo_key in calisacak_algolar:
                ad, func, fn_adi = YAKLASIMLAR[algo_key]
                sureler = []
                degerler = []

                for items in veri_kumeleri:
                    deger, sure = sure_olc(func, items, capacity)
                    degerler.append(deger)
                    sureler.append(sure)

                if algo_key == "dp_tabulation":
                    optimal_degerler = degerler

                ort_sure = sum(sureler) / len(sureler)
                teorik = teorik_deger(algo_key, n, capacity)
                oran = ort_sure / teorik

                sapma_yuzde = None
                if algo_key == "greedy":
                    sapmalar = [
                        (opt - grd) / opt * 100.0 if opt > 0 else 0.0
                        for opt, grd in zip(optimal_degerler, degerler)
                    ]
                    sapma_yuzde = sum(sapmalar) / len(sapmalar)

                sonuclar.append(
                    {
                        "girdi_turu": girdi_turu,
                        "yaklasim": algo_key,
                        "yaklasim_adi": ad,
                        "n": n,
                        "W": capacity,
                        "ort_sure": ort_sure,
                        "teorik_fn": fn_adi,
                        "oran": oran,
                        "sapma_yuzde": sapma_yuzde,
                    }
                )

            print(f"  -> n={n:4d}, W={capacity:5d} tamamlandı.")

    return sonuclar


def ozet_satirlari_hazirla(sonuclar):
    harita = {(s["girdi_turu"], s["yaklasim"], s["n"]): s for s in sonuclar}

    tablo1 = []
    for algo_key, boyutlar in (
        ("brute_force", KABA_KUVVET_BOYUTLARI),
        ("backtracking", GERI_IZLEME_BOYUTLARI),
    ):
        ad = "Kaba Kuvvet" if algo_key == "brute_force" else "Geri İzleme"
        for n, w in boyutlar:
            u = harita[("uncorrelated", algo_key, n)]
            sc = harita[("strongly_correlated", algo_key, n)]
            tablo1.append(
                [
                    ad,
                    n,
                    w,
                    f"{u['ort_sure']:.6f}",
                    f"{u['oran']:.3e}",
                    f"{sc['ort_sure']:.6f}",
                    f"{sc['oran']:.3e}",
                ]
            )

    tablo2 = []
    for algo_key, etiket in (
        ("dp_tabulation", "DP Tabulation (nW)"),
        ("dp_memoization", "DP Memoization (nW)"),
        ("greedy", "Açgözlü (n log2 n)"),
    ):
        for n, w in BUYUK_BOYUTLAR:
            u = harita[("uncorrelated", algo_key, n)]
            sc = harita[("strongly_correlated", algo_key, n)]
            if algo_key == "greedy":
                sapma = f"%{u['sapma_yuzde']:.2f} / %{sc['sapma_yuzde']:.2f}"
            else:
                sapma = "-"
            tablo2.append(
                [
                    etiket,
                    n,
                    w,
                    f"{u['ort_sure']:.6f}",
                    f"{u['oran']:.3e}",
                    f"{sc['ort_sure']:.6f}",
                    f"{sc['oran']:.3e}",
                    sapma,
                ]
            )

    return tablo1, tablo2


def terminale_ozet_yazdir(sonuclar):
    tablo1, tablo2 = ozet_satirlari_hazirla(sonuclar)

    tablo_yazdir(
        "TABLO 1: KABA KUVVET VE BUDAMALI GERİ İZLEME SONUÇLARI (5 Tekrar, Teorik: 2^n)",
        ["Yaklaşım", "n", "W", "İlişkisiz (s)", "İlişkisiz / 2^n", "Güçlü İl. (s)", "Güçlü İl. / 2^n"],
        tablo1,
    )

    tablo_yazdir(
        "TABLO 2: BÜYÜK BOYUTLARDA DP VE AÇGÖZLÜ SONUÇLARI (5 Tekrar)",
        ["Yaklaşım (Teorik)", "n", "W", "İlişkisiz (s)", "İlişkisiz Oran", "Güçlü İl. (s)", "Güçlü İl. Oran", "Sapma (İl. / G.İl.)"],
        tablo2,
    )


def html_rapor_kaydet(sonuclar):
    RESULTS_DIR.mkdir(exist_ok=True)
    tablo1, tablo2 = ozet_satirlari_hazirla(sonuclar)

    def html_tablo(sutunlar, satirlar):
        bas = "<tr>" + "".join(f"<th>{s}</th>" for s in sutunlar) + "</tr>"
        govde = "\n".join(
            "<tr>" + "".join(f"<td>{hucre}</td>" for hucre in satir) + "</tr>"
            for satir in satirlar
        )
        return f"<table>\n<thead>{bas}</thead>\n<tbody>\n{govde}\n</tbody>\n</table>"

    t1_html = html_tablo(
        ["Yaklaşım", "n", "W", "İlişkisiz Süre (s)", "İlişkisiz Süre / 2^n", "Güçlü İl. Süre (s)", "Güçlü İl. Süre / 2^n"],
        tablo1,
    )
    t2_html = html_tablo(
        ["Yaklaşım (Teorik)", "n", "W", "İlişkisiz Süre (s)", "İlişkisiz Oran", "Güçlü İl. Süre (s)", "Güçlü İl. Oran", "Sapma % (İl. / G.İl.)"],
        tablo2,
    )
    t3_html = html_tablo(
        ["Ölçüt", "En İyi Çözüm (DP)", "Açgözlü (Greedy)", "Fark"],
        [
            ["Toplam fayda puanı", "3820", "3735", "+85 (%2,23 sapma)"],
            ["Kullanılan ağırlık", "8,0 / 8,0 kg", "7,8 / 8,0 kg", "0,2 kg daha verimli"],
            ["Seçilen eşya sayısı", "16", "16", "15 eşya ortak"],
            ["Farklılaşan eşya", "Gömlek (0,5 kg, 215 puan, oran: 43,0)", "Parfüm / Deodorant (0,3 kg, 130 puan, oran: 43,3)", "DP tam kapasite doldurdu"],
        ],
    )

    html = f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<title>0/1 Sırt Çantası - Deney Tabloları ve Grafikler</title>
<style>
  body {{ font-family: Calibri, Arial, sans-serif; max-width: 1050px; margin: 24px auto; color: #222; }}
  h1 {{ font-size: 20pt; border-bottom: 2px solid #2b579a; padding-bottom: 6px; }}
  h2 {{ font-size: 13pt; color: #2b579a; margin-top: 24px; }}
  table {{ border-collapse: collapse; width: 100%; margin: 10px 0 18px 0; font-size: 10pt; }}
  th, td {{ border: 1px solid #999; padding: 6px 8px; text-align: right; }}
  th {{ background-color: #d9e2f3; color: #111; text-align: center; }}
  td:first-child {{ text-align: left; font-weight: 500; }}
  tr:nth-child(even) {{ background-color: #f7f9fc; }}
  img {{ max-width: 100%; border: 1px solid #ddd; margin: 8px 0; }}
</style>
</head>
<body>
<h1>0/1 Sırt Çantası — Deney Tabloları ve Grafikler</h1>

<h2>Tablo 3.1. Kaba Kuvvet ve Budamalı Geri İzleme Deney Sonuçları (5 Tekrar, Teorik: 2^n)</h2>
{t1_html}

<h2>Tablo 3.2. Büyük Boyutlarda (n = 100–1000) DP ve Açgözlü Deney Sonuçları (5 Tekrar)</h2>
{t2_html}

<h2>Tablo 3.3. Uçak Kabin Bagajı Uygulaması (32 Eşya, 8,0 kg) DP ve Açgözlü Karşılaştırması</h2>
{t3_html}

<h2>Şekil 1. İlişkisiz Girdilerde Süre–n Grafiği</h2>
<img src="grafik_iliskisiz.png" alt="İlişkisiz Süre-n Grafiği">

<h2>Şekil 2. Güçlü İlişkili (v = w + 10) Girdilerde Süre–n Grafiği</h2>
<img src="grafik_guclu_iliskili.png" alt="Güçlü İlişkili Süre-n Grafiği">
</body>
</html>
"""
    (RESULTS_DIR / "tablolar.html").write_text(html, encoding="utf-8")


def dosyalara_kaydet(sonuclar):
    RESULTS_DIR.mkdir(exist_ok=True)

    csv_yolu = RESULTS_DIR / "sonuclar.csv"
    with csv_yolu.open("w", newline="", encoding="utf-8") as f:
        alanlar = ["girdi_turu", "yaklasim", "n", "W", "ort_sure", "teorik_fn", "oran", "sapma_yuzde"]
        writer = csv.DictWriter(f, fieldnames=alanlar)
        writer.writeheader()
        for s in sonuclar:
            writer.writerow(
                {
                    "girdi_turu": s["girdi_turu"],
                    "yaklasim": s["yaklasim"],
                    "n": s["n"],
                    "W": s["W"],
                    "ort_sure": f"{s['ort_sure']:.6f}",
                    "teorik_fn": s["teorik_fn"],
                    "oran": f"{s['oran']:.3e}",
                    "sapma_yuzde": f"{s['sapma_yuzde']:.2f}" if s["sapma_yuzde"] is not None else "",
                }
            )

    md_yolu = RESULTS_DIR / "tablolar.md"
    satirlar = ["# 0/1 Sırt Çantası Deney Sonuçları\n"]
    for girdi_turu in ("uncorrelated", "strongly_correlated"):
        satirlar.append(f"## {GIRDI_ADLARI[girdi_turu]}\n")
        satirlar.append("| Yaklaşım | n | W | Ort. Süre (s) | Teorik | Süre / Teorik | Açgözlü Sapma (%) |")
        satirlar.append("|---|---:|---:|---:|---|---:|---:|")
        alt = [s for s in sonuclar if s["girdi_turu"] == girdi_turu]
        alt.sort(key=lambda s: (s["yaklasim"], s["n"]))
        for s in alt:
            sapma = f"%{s['sapma_yuzde']:.2f}" if s["sapma_yuzde"] is not None else "-"
            satirlar.append(
                f"| {s['yaklasim_adi']} | {s['n']} | {s['W']} | "
                f"{s['ort_sure']:.6f} | {s['teorik_fn']} | {s['oran']:.3e} | {sapma} |"
            )
        satirlar.append("")

    md_yolu.write_text("\n".join(satirlar), encoding="utf-8")
    html_rapor_kaydet(sonuclar)


def grafikleri_ciz(sonuclar):
    RESULTS_DIR.mkdir(exist_ok=True)
    dosya_adlari = {
        "uncorrelated": "grafik_iliskisiz.png",
        "strongly_correlated": "grafik_guclu_iliskili.png",
    }

    for girdi_turu, dosya_adi in dosya_adlari.items():
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
        alt = [s for s in sonuclar if s["girdi_turu"] == girdi_turu]

        for algo_key in ("brute_force", "backtracking", "dp_memoization", "dp_tabulation", "greedy"):
            noktalar = sorted(
                [s for s in alt if s["yaklasim"] == algo_key and s["n"] <= 50],
                key=lambda s: s["n"],
            )
            if noktalar:
                ax1.plot(
                    [p["n"] for p in noktalar],
                    [max(p["ort_sure"], 1e-7) for p in noktalar],
                    marker="o",
                    label=YAKLASIMLAR[algo_key][0],
                )
        ax1.set_yscale("log")
        ax1.set_title("Küçük Boyutlar (n <= 50, Log Ölçek)")
        ax1.set_xlabel("Nesne Sayısı (n)")
        ax1.set_ylabel("Ortalama Süre (saniye)")
        ax1.grid(True, linestyle="--", alpha=0.4)
        ax1.legend(fontsize=8)

        for algo_key in ("dp_memoization", "dp_tabulation", "greedy"):
            noktalar = sorted(
                [s for s in alt if s["yaklasim"] == algo_key and s["n"] >= 100],
                key=lambda s: s["n"],
            )
            if noktalar:
                ax2.plot(
                    [p["n"] for p in noktalar],
                    [p["ort_sure"] for p in noktalar],
                    marker="s",
                    label=YAKLASIMLAR[algo_key][0],
                )
        ax2.set_title("Büyük Boyutlar (n = 100..1000)")
        ax2.set_xlabel("Nesne Sayısı (n)")
        ax2.set_ylabel("Ortalama Süre (saniye)")
        ax2.grid(True, linestyle="--", alpha=0.4)
        ax2.legend(fontsize=8)

        fig.suptitle(f"0/1 Sırt Çantası Süre–n Grafiği ({GIRDI_ADLARI[girdi_turu]})")
        fig.tight_layout()
        fig.savefig(RESULTS_DIR / dosya_adi, dpi=150)
        plt.close(fig)


if __name__ == "__main__":
    veriler = deneyleri_calistir()
    terminale_ozet_yazdir(veriler)
    dosyalara_kaydet(veriler)
    grafikleri_ciz(veriler)
    print("\nTablolar (CSV, MD, HTML) ve 2 grafik 'results/' klasörüne kaydedildi.")
