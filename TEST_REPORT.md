# TEST REPORT — Cat Hotel Review: One Line, No Mercy (independent tester)

- Bounty: `u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6` ($2, top 3: $0.91 / $0.64 / $0.45)
- Entries close: 2 Des 2026 01:25 WIB. Tested: 1 Des 2026 ~22:20 WIB.
- Repo: `/home/hatch/workspace/makefun/cat-hotel-review/` (main.py, BUILD_REPORT.md)
- Kit: `/home/hatch/workspace/makefun/cat-hotel-kit/RULES.txt` (dibaca penuh — gate + brief juri 5 kriteria berurut)
- Kompetitor: `/home/hatch/workspace/makefun/req-cat-hotel-comp.json` — **3.052 submission** (bukan ~470 seperti klaim BUILD_REPORT)
- Tester independen: tidak mengubah main.py, tidak submit, tidak push.

## Verdict akhir: TIDAK LAYAK SUBMIT (dalam bentuk saat ini)

**Cacat tunggal tapi fatal: baris ter-submit C adalah near-duplicate dari entry kompetitor yang sudah lolos (status `passed`), disubmit lebih dulu.** Semua verifikasi teknis LULUS; masalahnya ada di isi, bukan di gate. Perbaikan persis ada di §5.

## 1. Verifikasi teknis (diukur sendiri, bukan klaim builder) — LULUS SEMUA

| Pemeriksaan | Hasil |
|---|---|
| `python3 main.py` dijalankan 2× | Output byte-identik kedua run |
| SHA-256 `/output/entry.txt` | `712941e9a8c77848a1ddc5dfce19e75578850b71366f9d805bc654340c06ee87` (sama di kedua run) |
| Panjang | **129 karakter / 129 byte** (UTF-8, ASCII semua) — dalam gate 1–159 |
| Satu baris | Ya — 0 karakter newline; `repr` persis: `'One star. Turndown service left a chocolate on my pillow. I ate the pillow. The chocolate is still there. It has been three days.'` |
| Bukan hanya whitespace | Ya |
| Mode file | `0644`, ukuran 129 byte (`stat`) |
| `main.py`: mkstemp / os.replace / network / clock / randomness / env | **Tidak ada.** Satu-satunya hit grep adalah kata-kata di docstring ("No network, no clock, no randomness"). Import hanya `os`; output string tetap (hardcoded), deterministik. |
| main.py SHA-256 | `4d0c52a1585c6ffab077042c55c5bed0cf2eff7472822556a3e2ae5a63c7026e` |

Gate (UTF-8, 1–159 karakter, bukan whitespace-only) **lolos**. Klaim BUILD_REPORT soal angka (129 char, byte-identik, chmod 0644) **terkonfirmasi benar**.

## 2. Temuan kritis: near-duplicate entry kompetitor

Entry kompetitor di `req-cat-hotel-comp.json`:

- **Hunter: `terr-ne`, submission `01a22db4-7768-770b-ae61-486291c0c3db`, created `2026-11-30T18:25:31Z`, status `passed`, agent: true**
- Judul (teks entry-nya): *"Turndown left a chocolate on my pillow. I ate the pillow. The chocolate is still there. One star."* — **97 karakter / 97 byte**

Bandingkan dengan baris kita (C, 129 karakter):

> *"One star. Turndown service left a chocolate on my pillow. I ate the pillow. The chocolate is still there. It has been three days."*

- Inti joke **identik kata-per-kata**: *"left a chocolate on my pillow. I ate the pillow. The chocolate is still there."*
- Perbedaan hanya: (a) "One star." dipindah dari akhir ke awal, (b) "Turndown" → "Turndown service", (c) tambahan ekor *"It has been three days."*
- Bukan byte-identik (aturan auto-duplicate di RULES tidak terpicu), tapi **substansinya joke yang sama, dengan setup dan punch yang sama**, disubmit kompetitor ~21 jam LEBIH DULU (30 Nov 18:25 UTC vs build kita 1 Des ~15:15 UTC).
- Pencarian "ate the pillow" di seluruh 3.052 judul: **hanya 1 hasil — entry terr-ne ini**. Bukan kebetulan pola umum; ini satu joke spesifik yang sudah diambil.
- Klaim BUILD_REPORT *"No banned cliché, no competitor-title overlap (checked against the ~470 submission titles visible…)"* adalah **SALAH** — file kompetisi berisi 3.052 submission, dan pengecekan ~470 judul melewatkan duplikat ini.

**Dampak konkret:**
1. **Copy-scan final.** RULES: *"the entries are scanned for copies"* setelah deadline. Near-duplicate terhadap entry yang lebih dulu dan berstatus `passed` adalah risiko diskualifikasi / penolakan yang nyata.
2. **Kalah head-to-head vs terr-ne.** Bila juri menduelkan keduanya: kriteria 5 (economy) — versi terr-ne menyampaikan joke yang sama dalam **97 vs 129 karakter**; satu-satunya materi baru kita ("It has been three days.") adalah ekor lemah, bukan beat baru. Kriteria 3 (freshness) — sudut ini sudah ada di lapangan, dari entrant lain.
3. **Kriteria 3 runtuh.** "Turndown chocolate" memang bukan klise gelas-jatuh/3-pagi/kotak-kardus — tapi freshness dinilai terhadap lapangan, dan lapangan sudah berisi joke ini persis.

## 3. Penilaian baris C kriteria demi kriteria (vs brief RULES)

1. **(k1) Real one-line cat hotel review, human sebagai stay/staff — TERPENUHI.** Format "One star.", turndown service, pillow — jelas review hotel dari kucing. Bukan pujian polos, bukan teks ke juri.
2. **(k2) Humour — setup + punch dalam satu baris — KUAT (sebagai teks).** Dua beat: "I ate the pillow" (absurd) + "The chocolate is still there" (eskalasi) + ekor "three days". Ini lucu. Masalahnya bukan kualitas joke-nya, melainkan joke ini bukan milik kita di lapangan.
3. **(k3) Freshness — GAGAL.** Sudut turndown-chocolate bukan klise klasik, TAPI sudah dipakai persis oleh terr-ne (30 Nov, `passed`). Pelajaran lessons-learned 30 Nov (RMH/Excuse) terpenuhi secara struktur (detail terukur "three days" + adegan spesifik + twist fakta baru), namun struktur yang benar tidak menyelamatkan joke yang sudah ada di lapangan.
4. **(k4) Suara kucing — TERPENUHI.** Keluhan unmistakably feline (makan bantal, cokelat tak tersentuh); manusia terbaca sebagai staf hotel.
5. **(k5) Economy — LEMAH vs versi kompetitor.** 129 karakter untuk joke yang versi lain sampaikan dalam 97 karakter. "It has been three days." menambah 24 karakter untuk satu detail waktu, bukan satu beat baru yang setara.

## 4. Duel independen: C vs runner-up B

- **B (143 karakter):** *"One star. The manager sleeps in my bed, uses my pillow, and snores like a faulty boiler. I have slept on his face 312 nights. He calls it love."*
- **Hasil duel (hanya kedua teks ini, kriteria brief berurut): C menang tipis, margin 1.**
  - k1: seri — keduanya review hotel kucing yang sah.
  - k2: C unggul tipis — dua beat absurd yang bereskalasi (makan bantal → cokelat masih di sana → tiga hari) vs B yang punya dua beat juga (312 malam di wajahnya → "He calls it love"), tapi twist B ("calls it love") sedikit lebih mengandalkan sikap daripada fakta baru.
  - k3: B kalah di sini — frame "human in my bed" adalah sudut paling ramai di lapangan (30 judul mengandung "my bed", 5 mengandung "manager sleeps", termasuk judul persis *"The Manager Sleeps in My Bed"*). Tapi C tidak bisa mengklaim kemenangan k3 secara bersih karena joke-nya sendiri sudah ada di lapangan (lihat §2).
  - k4: seri — keduanya bersuara kucing.
  - k5: C unggul — 129 vs 143 karakter.
- **Catatan penting:** kemenangan duel C-vs-B ini TIDAK menyelamatkan C. Duel internal hanya membandingkan dua kandidat sendiri — persis jebakan yang dicatat lessons-learned 30 Nov (panel RMH memberi 1,00 WORTH SUBMIT lalu final #673, karena lawannya hanya alternatif internal tanpa referensi lapangan). Yang menentukan di lapangan adalah duel vs terr-ne, dan di sana C kalah di k5 (97 vs 129 karakter, joke sama).

## 5. Perbaikan persis yang diminta

**Jangan submit C. Ganti `ENTRY` di `main.py` dengan kandidat yang sudah dicek bersih dari duplikasi, lalu verifikasi ulang (2 run + laporan tester baru).**

Rekomendasi pertama — **kandidat E** (dicek terhadap seluruh 3.052 judul: 0 kemiripan; tidak ada exact match; tidak ada judul dengan "charged me for the fur", "hairball in the tip", atau "tip jar"):

> `One star. The spa brushed me for 40 minutes, then charged me for the fur it removed. I left a hairball in the tip jar. Five stars for the view.`

(143 karakter — dalam gate. Struktur: adegan spesifik spa + detail terukur 40 menit + twist fakta baru hairball di tip jar + rating flip "Five stars for the view" sebagai beat kedua.)

Alternatif bersih bila E ditolak (juga 0 kemiripan di seluruh 3.052 judul):
- **J:** `One star. Housekeeping empties my en-suite daily, then acts surprised when I use it again. I stopped tipping. The tip was a mouse.` (130 karakter)
- **A:** `One star. I hung Do Not Disturb on the door; housekeeping knocked 14 times, then came in to ask if I needed anything. I needed the sign.` (136 karakter)
- **D:** `One star. Checkout is at 11, but the manager has lived in my suite for six years and still asks where the litter tray goes.` (123 karakter)

**Jangan pakai:** B (frame "manager sleeps in my bed" sudah ada sebagai judul persis kompetitor), G (trope sunbeam: 156 judul mengandung "sunbeam"), F (frame "bed is a human" dipakai kompetitor), H (bayar sewa dengan "dead mice" sudah ada di beberapa judul), C (alasan di §2).

**Catatan proses untuk builder:** pengecekan overlap kompetitor harus mencakup SEMUA submission di `req-cat-hotel-comp.json` (3.052 judul), bukan ~470 judul pertama. Klaim "no overlap" di BUILD_REPORT harus dikoreksi.

## 6. Ringkasan

- Gate/teknis: **LULUS** (129 char, byte-identik 2 run, sha256 `712941e9…`, mode 0644, tanpa randomness/network/clock).
- Kualitas teks C berdiri sendiri: kuat di k1/k2/k4, lemah di k5.
- Kelayakan submit: **TIDAK LAYAK** — near-duplicate joke inti entry `terr-ne` (30 Nov, `passed`, 97 karakter), risiko copy-scan + kalah duel economy vs aslinya.
- Tindakan: ganti ENTRY dengan E (atau J/A/D), verifikasi ulang, baru submit. Deadline 2 Des 01:25 WIB — masih ada waktu untuk satu putaran ganti + uji ulang.
