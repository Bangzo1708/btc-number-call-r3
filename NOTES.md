# BTC Number Call — Ronde 3 — NOTES

Bounty: Call the Bitcoin number (u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
Target: harga Bitcoin pada 00:00 UTC 8 Desember 2026. Tutup 6 Des 20:45 WIB.
Konteks harga saat build (6 Des 2026, siang UTC): BTC ~$44.000–45.300
(Finnhub 11:07 UTC: $45.315; low 5 Des $40.833; RSI harian 15, oversold;
-26,7% dalam 7 hari; ATH $126.080).

Ronde lama (dilarang dipakai ulang):
- R1: ETF outflow → $41.900.
- R2 (63,0%, rank 86/2231): kaskade likuidasi long → $40.850.

## 3 varian kandidat (driver BERBEDA satu sama lain)

### Varian A — Opsi expiry / max pain (NAIK)
"Bitcoin prints $47,400 at 00:00 UTC on 8 December 2026 because Deribit's
8 December expiry settles eight hours later with max pain at $47,500, and
dealers hedge toward the strike that pays option holders least."
- Angka: $47.400 (tepat di bawah max pain $47.500).
- Driver: Deribit expiry 8 Des 08:00 UTC, max pain $47.500, put/call 1,05,
  OI 1.543 BTC (Castle Labs, dibaca 6 Des 2026); DVOL 93,6 (~4,9%/hari).
- Sumber: castlelabs.io/research/bitcoin-options; xoomar.com (max pain 8 Des
  $47.000, varian antar sumber $47.000–48.000 — dipakai $47.500 dari tabel
  Castle Labs yang paling rinci).

### Varian B — Aksi jual miner (TURUN, grind)
"Bitcoin prints $42,800 at 00:00 UTC on 8 December 2026 because miners are
forced sellers: reserves hit a 16-year low of 1.77 million BTC on 28 November
and Bitdeer sold all 258.6 BTC it mined in the week to 4 December."
- Angka: $42.800 (-3% dari ~$44.300).
- Driver: cadangan miner 1,77 juta BTC terendah sejak 2010 (28 Nov, The Block
  via Coindoo); Bitdeer jual 100% hasil tambang 258,6 BTC pekan berakhir 4 Des,
  treasury nol, minggu ketiga berturut-turut; harga di bawah biaya listrik
  rata-rata miner ~$62.000.

### Varian C — Arus stablecoin mengering (TURUN, likuiditas)
"Bitcoin prints $42,150 at 00:00 UTC on 8 December 2026 because the
stablecoin float that buys dips has shrunk $17.9 billion since 28 October to
$280.4 billion, while 5,727 BTC flowed onto exchanges on 1 December."
- Angka: $42.150.
- Driver: total stablecoin $298,3 miliar (28 Okt) → $280,4 miliar (30 Nov),
  -$17,9 miliar (DefiLlama via OnchainBeat); stablecoin Binance $49,0 miliar
  → $39,3 miliar; net inflow BTC ke exchange 5.727 BTC pada 1 Des.

## Uji checklist (riset pemenang 6 Des 2026)

| Kriteria | A | B | C |
|---|---|---|---|
| Angka pasti + satu kalimat alasan | Ya | Ya | Ya |
| Driver kausal bernama (bukan perasaan/slogan) | Ya — max pain + dealer hedging | Ya — forced selling miner | Ya — kontraksi float stablecoin |
| Spesifik: level/%, arus, katalis bertanggal & bisa dicek | Ya — $47.500, 8 Des 08:00 UTC, P/C 1,05 | Ya — 1,77 jt BTC 28 Nov, 258,6 BTC, 4 Des | Ya — $17,9 miliar, 28 Okt→30 Nov, 5.727 BTC 1 Des |
| Kecocokan alasan ↔ besar/arah gerak | Ya — +6% dalam 1,5 hari ≈ 1x vol harian implisit (DVOL 93,6 ≈ 4,9%/hari); magnet expiry nyata | Ya — -3%, grind pelan sesuai jual produksi harian | Ya — -4%, sesuai daya beli menyusut |
| Jelas satu kali baca | Ya | Ya | Ya |
| Larangan: bukan ETF outflow / bukan kaskade likuidasi | Lolos | Lolos | Lolos |
| Angka berbeda dari R1 ($41.900) & R2 ($40.850) | Ya, jauh | Ya | Ya, tapi dekat R1 ($42.150 vs $41.900) |

## Keputusan: VARIAN A terpilih

Alasan eksplisit:
1. **Kaitan waktu paling tajam.** Momen yang diprediksi (00:00 UTC 8 Des)
   jatuh tepat 8 jam sebelum expiry Deribit 8 Des 08:00 UTC — drivernya
   melekat pada tanggal target itu sendiri, bukan latar umum. Tidak ada
   varian lain yang mengikat angka ke jam target.
2. **Arah berbeda dari ronde lama.** R1 dan R2 sama-sama memanggil turun
   (~$41–42 ribu). Varian A satu-satunya yang memanggil naik ($47.400),
   jadi entry ini benar-benar berbeda, bukan variasi turun ketiga.
3. **Angka paling jauh dari ronde lama** ($47.400 vs $41.900/$40.850) —
   memenuhi "angka BERBEDA" dengan margin paling besar; varian C ($42.150)
   hanya berjarak $250 dari R1 dan karena itu dicoret sebagai cadangan.
4. **Spesifisitas tertinggi per byte.** Satu kalimat memuat level ($47.500),
   tanggal + jam expiry, rasio put/call 1,05, dan mekanisme (dealer hedging
   ke strike yang meminimalkan payout) — semua bisa dicek di buku opsi
   Deribit. Varian B kuat tapi "miner selling" adalah trope yang lebih umum
   di field; varian C kuat datanya tapi angkanya nyaris duplikat R1.
5. **Fit gerak masuk akal.** +6% dalam ~36 jam ≈ satu pergerakan harian
   implisit pada DVOL 93,6 — bukan lompatan mustahil, bukan pula gerak
   yang terlalu kecil untuk driver sebesar itu.

Kelemahan yang disadari: OI expiry 8 Des kecil (1.543 BTC) dibanding expiry
mingguan 11 Des (30.411 BTC) — magnet max pain hariannya lebih lemah daripada
expiry besar. Diterima karena (a) targetnya memang tanggal 8 Des, (b) teks
tidak mengklaim OI besar, hanya menyebut max pain + mekanisme hedging.
