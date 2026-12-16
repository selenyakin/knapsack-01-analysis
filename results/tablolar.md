# 0/1 Sırt Çantası Deney Sonuçları

## İlişkisiz

| Yaklaşım | n | W | Ort. Süre (s) | Teorik | Süre / Teorik | Açgözlü Sapma (%) |
|---|---:|---:|---:|---|---:|---:|
| Budamalı Geri İzleme | 10 | 100 | 0.000012 | 2^n | 1.125e-08 | - |
| Budamalı Geri İzleme | 20 | 200 | 0.000082 | 2^n | 7.847e-11 | - |
| Budamalı Geri İzleme | 30 | 300 | 0.000038 | 2^n | 3.504e-14 | - |
| Budamalı Geri İzleme | 40 | 400 | 0.000059 | 2^n | 5.357e-17 | - |
| Budamalı Geri İzleme | 50 | 500 | 0.000066 | 2^n | 5.883e-20 | - |
| Kaba Kuvvet | 10 | 100 | 0.000129 | 2^n | 1.264e-07 | - |
| Kaba Kuvvet | 15 | 150 | 0.004310 | 2^n | 1.315e-07 | - |
| Kaba Kuvvet | 20 | 200 | 0.136695 | 2^n | 1.304e-07 | - |
| Kaba Kuvvet | 22 | 220 | 0.520813 | 2^n | 1.242e-07 | - |
| Kaba Kuvvet | 25 | 250 | 4.284363 | 2^n | 1.277e-07 | - |
| DP (Memoization) | 10 | 100 | 0.000021 | nW | 2.080e-08 | - |
| DP (Memoization) | 15 | 150 | 0.000096 | nW | 4.284e-08 | - |
| DP (Memoization) | 20 | 200 | 0.000270 | nW | 6.746e-08 | - |
| DP (Memoization) | 22 | 220 | 0.000440 | nW | 9.098e-08 | - |
| DP (Memoization) | 25 | 250 | 0.000584 | nW | 9.347e-08 | - |
| DP (Memoization) | 30 | 300 | 0.001140 | nW | 1.267e-07 | - |
| DP (Memoization) | 40 | 400 | 0.002151 | nW | 1.344e-07 | - |
| DP (Memoization) | 50 | 500 | 0.003564 | nW | 1.426e-07 | - |
| DP (Memoization) | 100 | 1000 | 0.020764 | nW | 2.076e-07 | - |
| DP (Memoization) | 250 | 2500 | 0.149807 | nW | 2.397e-07 | - |
| DP (Memoization) | 500 | 5000 | 0.638083 | nW | 2.552e-07 | - |
| DP (Memoization) | 1000 | 10000 | 2.743169 | nW | 2.743e-07 | - |
| DP (Tabulation) | 10 | 100 | 0.000038 | nW | 3.846e-08 | - |
| DP (Tabulation) | 15 | 150 | 0.000114 | nW | 5.068e-08 | - |
| DP (Tabulation) | 20 | 200 | 0.000166 | nW | 4.154e-08 | - |
| DP (Tabulation) | 22 | 220 | 0.000229 | nW | 4.731e-08 | - |
| DP (Tabulation) | 25 | 250 | 0.000286 | nW | 4.574e-08 | - |
| DP (Tabulation) | 30 | 300 | 0.000413 | nW | 4.588e-08 | - |
| DP (Tabulation) | 40 | 400 | 0.000934 | nW | 5.838e-08 | - |
| DP (Tabulation) | 50 | 500 | 0.001239 | nW | 4.957e-08 | - |
| DP (Tabulation) | 100 | 1000 | 0.005358 | nW | 5.358e-08 | - |
| DP (Tabulation) | 250 | 2500 | 0.037469 | nW | 5.995e-08 | - |
| DP (Tabulation) | 500 | 5000 | 0.158213 | nW | 6.329e-08 | - |
| DP (Tabulation) | 1000 | 10000 | 0.635232 | nW | 6.352e-08 | - |
| Açgözlü (Greedy) | 10 | 100 | 0.000002 | n log2(n) | 7.345e-08 | %2.72 |
| Açgözlü (Greedy) | 15 | 150 | 0.000032 | n log2(n) | 5.542e-07 | %0.74 |
| Açgözlü (Greedy) | 20 | 200 | 0.000004 | n log2(n) | 4.581e-08 | %1.51 |
| Açgözlü (Greedy) | 22 | 220 | 0.000006 | n log2(n) | 5.871e-08 | %2.51 |
| Açgözlü (Greedy) | 25 | 250 | 0.000007 | n log2(n) | 5.978e-08 | %0.95 |
| Açgözlü (Greedy) | 30 | 300 | 0.000006 | n log2(n) | 4.198e-08 | %1.44 |
| Açgözlü (Greedy) | 40 | 400 | 0.000009 | n log2(n) | 4.265e-08 | %0.40 |
| Açgözlü (Greedy) | 50 | 500 | 0.000013 | n log2(n) | 4.614e-08 | %1.04 |
| Açgözlü (Greedy) | 100 | 1000 | 0.000023 | n log2(n) | 3.432e-08 | %0.15 |
| Açgözlü (Greedy) | 250 | 2500 | 0.000065 | n log2(n) | 3.242e-08 | %0.10 |
| Açgözlü (Greedy) | 500 | 5000 | 0.000122 | n log2(n) | 2.716e-08 | %0.02 |
| Açgözlü (Greedy) | 1000 | 10000 | 0.000281 | n log2(n) | 2.815e-08 | %0.01 |

## Güçlü İlişkili (v = w + 10)

| Yaklaşım | n | W | Ort. Süre (s) | Teorik | Süre / Teorik | Açgözlü Sapma (%) |
|---|---:|---:|---:|---|---:|---:|
| Budamalı Geri İzleme | 10 | 100 | 0.000017 | 2^n | 1.699e-08 | - |
| Budamalı Geri İzleme | 20 | 200 | 0.000090 | 2^n | 8.593e-11 | - |
| Budamalı Geri İzleme | 30 | 300 | 0.000324 | 2^n | 3.022e-13 | - |
| Budamalı Geri İzleme | 40 | 400 | 0.000560 | 2^n | 5.095e-16 | - |
| Budamalı Geri İzleme | 50 | 500 | 0.009244 | 2^n | 8.210e-18 | - |
| Kaba Kuvvet | 10 | 100 | 0.000221 | 2^n | 2.160e-07 | - |
| Kaba Kuvvet | 15 | 150 | 0.004334 | 2^n | 1.323e-07 | - |
| Kaba Kuvvet | 20 | 200 | 0.131634 | 2^n | 1.255e-07 | - |
| Kaba Kuvvet | 22 | 220 | 0.541784 | 2^n | 1.292e-07 | - |
| Kaba Kuvvet | 25 | 250 | 4.257864 | 2^n | 1.269e-07 | - |
| DP (Memoization) | 10 | 100 | 0.000015 | nW | 1.482e-08 | - |
| DP (Memoization) | 15 | 150 | 0.000091 | nW | 4.042e-08 | - |
| DP (Memoization) | 20 | 200 | 0.001267 | nW | 3.167e-07 | - |
| DP (Memoization) | 22 | 220 | 0.000338 | nW | 6.993e-08 | - |
| DP (Memoization) | 25 | 250 | 0.000507 | nW | 8.113e-08 | - |
| DP (Memoization) | 30 | 300 | 0.000943 | nW | 1.048e-07 | - |
| DP (Memoization) | 40 | 400 | 0.002017 | nW | 1.260e-07 | - |
| DP (Memoization) | 50 | 500 | 0.003621 | nW | 1.448e-07 | - |
| DP (Memoization) | 100 | 1000 | 0.021164 | nW | 2.116e-07 | - |
| DP (Memoization) | 250 | 2500 | 0.266212 | nW | 4.259e-07 | - |
| DP (Memoization) | 500 | 5000 | 0.637619 | nW | 2.550e-07 | - |
| DP (Memoization) | 1000 | 10000 | 2.760736 | nW | 2.761e-07 | - |
| DP (Tabulation) | 10 | 100 | 0.000030 | nW | 3.036e-08 | - |
| DP (Tabulation) | 15 | 150 | 0.000081 | nW | 3.603e-08 | - |
| DP (Tabulation) | 20 | 200 | 0.000144 | nW | 3.592e-08 | - |
| DP (Tabulation) | 22 | 220 | 0.000202 | nW | 4.182e-08 | - |
| DP (Tabulation) | 25 | 250 | 0.000265 | nW | 4.243e-08 | - |
| DP (Tabulation) | 30 | 300 | 0.000367 | nW | 4.073e-08 | - |
| DP (Tabulation) | 40 | 400 | 0.001026 | nW | 6.413e-08 | - |
| DP (Tabulation) | 50 | 500 | 0.001242 | nW | 4.968e-08 | - |
| DP (Tabulation) | 100 | 1000 | 0.005872 | nW | 5.872e-08 | - |
| DP (Tabulation) | 250 | 2500 | 0.035737 | nW | 5.718e-08 | - |
| DP (Tabulation) | 500 | 5000 | 0.153063 | nW | 6.123e-08 | - |
| DP (Tabulation) | 1000 | 10000 | 0.635842 | nW | 6.358e-08 | - |
| Açgözlü (Greedy) | 10 | 100 | 0.000002 | n log2(n) | 5.118e-08 | %16.55 |
| Açgözlü (Greedy) | 15 | 150 | 0.000004 | n log2(n) | 6.996e-08 | %7.27 |
| Açgözlü (Greedy) | 20 | 200 | 0.000005 | n log2(n) | 5.646e-08 | %8.69 |
| Açgözlü (Greedy) | 22 | 220 | 0.000006 | n log2(n) | 6.116e-08 | %11.72 |
| Açgözlü (Greedy) | 25 | 250 | 0.000007 | n log2(n) | 6.408e-08 | %5.50 |
| Açgözlü (Greedy) | 30 | 300 | 0.000006 | n log2(n) | 4.212e-08 | %5.16 |
| Açgözlü (Greedy) | 40 | 400 | 0.000009 | n log2(n) | 4.303e-08 | %2.88 |
| Açgözlü (Greedy) | 50 | 500 | 0.000012 | n log2(n) | 4.089e-08 | %3.40 |
| Açgözlü (Greedy) | 100 | 1000 | 0.000024 | n log2(n) | 3.670e-08 | %1.44 |
| Açgözlü (Greedy) | 250 | 2500 | 0.000068 | n log2(n) | 3.411e-08 | %0.85 |
| Açgözlü (Greedy) | 500 | 5000 | 0.000224 | n log2(n) | 4.995e-08 | %0.37 |
| Açgözlü (Greedy) | 1000 | 10000 | 0.000250 | n log2(n) | 2.508e-08 | %0.13 |
