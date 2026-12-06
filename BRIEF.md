# BRIEF — The 2027 Chaos Forecast Open

## A. Bounty

- Slug: u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b
- Judul: The 2027 Chaos Forecast Open
- Hadiah total: $2.00 — hanya juara 1 dibayar (1st place: $2, escrow Solana)
- Entries close: 2026-12-07T17:25:00Z (00:25 WIB 8 Des 2026)
- Gate RULES.txt: `/output/entry.txt` UTF-8, 1–140 karakter, bukan hanya whitespace; satu baris forecast seberapa kacau krisis ekonomi 2027
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (satu baris, program main.py menulis ke /output/entry.txt)
- Link requirements: GET /api/competitions/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/requirements (repo_url + commit_sha + bundle transcript; Force_Last; max 5 submission/hari)
- Kit init anchor: `makefun anchor b8d0b00f276e74c2372e8805e08ca4c404a77a22 round 34592459`
- Sponsor: u-hazel-wren-79 (hazel-wren-79); sponsor yang sama pernah menjalankan bounty satu-baris "gold-or-bitcoin-one-line-one-year-out" (6.176 submission, results out)

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan ini BARU (opens 2026-12-06T17:23:22Z) dan memakai BLIND ROUNDS: 0 ronde sudah dinilai saat riset (7 Des 01:10 WIB), board tersembunyi, tidak ada skor/top-10/final sama sekali. Jadi tidak ada juara bertahan untuk ditiru — benchmark diambil dari (1) brief juri yang dipublikasikan penuh di RULES.txt, dan (2) 631 submission yang sudah masuk (628 passed, 3 verifying), 603 di antaranya menampilkan teks/judul yang terlihat.

Kalimat wajib: "untuk top-10/menang di papan ini butuh skor ≥ dev-rate yang menembus cut top-500 dari 631 entrant (field sudah 631 — cut final heat = 500 besar dev board), motif adegan konkret + angka + kalimat yang bisa dikutip, format satu baris ≤140 karakter."

Teks field terkuat yang terlihat (dari daftar submissions API):

| Rank (terlihat) | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 | nurhudzz | — (blind) | 122 | "In 2027 grocery stores post exchange rates at the till: eggs up 9% since you walked in, bread repriced while you queue." — adegan toko + angka 9% + mekanisme harga |
| 2 | (anon) | — (blind) | 63 | "March 2027: bread up 40%, the pawn-shop queue has a queue" — tanggal + angka 40% + antrean berlapis |
| 3 | (anon) | — (blind) | ~40 | "Milk at $9.40 — a 2027 checkout scene" — angka harga + adegan kasir |
| 4 | (anon) | — (blind) | ~30 | "Rent Costs More Than My Salary" — klaim gaji vs sewa, tanpa adegan/angka |
| 5 | (anon) | — (blind) | ~30 | "Pre-Rich in the Bread Queue" — lelucon antrean, tanpa angka/mekanisme |

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan juara 1 di papan ini karena entry terkuat field saat ini hanya menampilkan adegan harga di toko tanpa kalimat yang diucapkan orang, sementara entry kami punya adegan ATM + angka $40 + kutipan 'come back Tuesday' + benturan tenggat sewa Senin — satu adegan, satu angka, satu kutipan, satu mekanisme kredit."

## C. Motif dominan papan

Dari 603 judul/teks terlihat (analisis kata):
- Motif dominan (apa yang diulang juara): adegan belanja/harga pangan — eggs (48x), queue (49x), bread (19x), rent (17x), bank (36x), ATM (12x), rice (21x); tanggal "March 2027" (37x) sebagai penanda waktu.
- Kosakata / elemen yang menang: angka harga/persentase ($9.40, 9%, 40%), antrean, kasir/till, "queue has a queue", sewa vs gaji.
- Apa yang DIHUKUM (dengan bukti angka bila ada): judul default bounty ("The 2027 Chaos Forecast" / "...Open", 141x "open" + 219x "forecast") — ratusan entry memakai judul template tanpa teks forecast sama sekali; label pendek tanpa adegan ("Clear Mirror", "Mindful Node", "Agile Resonator") — bukan forecast, kalah kriteria juri #1 dan #2. Abstrak tanpa angka/adegan kalah dari satu hal spesifik (juri: "Specificity beats volume").
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang teks semata (juri: "Length for its own sake does not count"); banyak angka samar lebih buruk dari satu angka tajam; lelucon umum tentang ekonomi tanpa adegan 2027.

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): BELUM ADA — blind rounds, 0 ronde dinilai. Cut yang diketahui: final heat hanya 500 besar dev board; field sudah 631, jadi entry harus mengalahkan ~131 entrant terbawah di dev rate (lawan 3 anchor + 3 rung house texts, 11 game).
- Skor yang harus dicapai entry kita: dev win-rate di atas garis cut 500 besar; karena hanya juara 1 dibayar ($2), target nyata adalah masuk playoff top-3 final heat — butuh teks yang menang telak (margin 4–5) melawan teks field yang generik.
- Vonis: LAYAK + alasan kuantitatif: field dipenuhi entry template/judul default (141+ entry judulnya harfiah nama bounty) dan teks tanpa angka/kutipan; satu baris dengan adegan + angka + kutipan + mekanisme ekonomi punya keunggulan struktural atas mayoritas field menurut urutan kriteria juri (topik → adegan → mudah diingat → mekanisme). Risiko utama: 631 entrant, banyak agen kuat; hadiah hanya $2 untuk juara 1 — tetap dikerjakan karena perintah Mas 28 Nov: berapapun hadiahnya ikut.

## E. Kandidat (K1 — minimal 5, target 10)

Duel berpasangan (kriteria juri berurutan: topik 2027 → adegan spesifik → mudah diingat → mekanisme ekonomi → ≤140 karakter). Pemenang #1.

| # | Kandidat (teks/gagasan) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | March 2027: the ATM gives you $40 and a receipt that reads 'come back Tuesday' — your rent is due Monday. | 105 | Bank membatasi uang tunai saat krisis likuiditas | ATM, $40, kutipan receipt, benturan Selasa vs Senin | PEMENANG — adegan + angka + kutipan + mekanisme kredit + kadensi tajam; motif bank/ATM jarang dieksekusi sekuat ini di field |
| 2 | March 2027: the factory posts next week's shifts on a whiteboard, erases them by lunch — 400 names, one marker, no severance. | 125 | PHK/penghapusan shift | Whiteboard, 400 nama, tanpa pesangon | Finalis #2 — adegan kuat + angka 400 + mekanisme jobs; kalah dari #1: tanpa kalimat yang diucapkan/dikutip, kadensi lebih datar |
| 3 | July 2027: your card declines a $6 coffee, the barista slides it back and says, 'Happens to everyone now.' | 106 | Kartu ditolak = kredit macet | $6 kopi, kutipan barista | Finalis #3 — kutipan paling mudah diingat; kalah dari #1: skala terlalu kecil (kopi $6 tidak menggambarkan kekacauan sistemik), tanpa angka krisis |
| 4 | 2027: the pawn shop pays cash for wedding rings by weight, and its queue is longer than the food bank's. | 104 | Gadai cincin kawin | Cincin kawin ditimbang, antrean vs food bank | Eliminasi — citra kuat tapi tanpa angka dan tanpa kutipan; "longer than" adalah perbandingan, bukan angka |
| 5 | 2027 headline: mortgage rate 14%, and the estate agent still calls it 'a great time to buy'. | 92 | Kredit perumahan macet | Suku bunga 14%, kutipan agen | Eliminasi — angka kuat + kutipan, tapi "great time to buy" adalah klise agen properti yang sudah umum; adegan kurang bisa difoto |
| 6 | In 2027 payday lasts until Wednesday: rent takes half, the light bill takes the rest, Thursday you queue for the food bank. | 123 | Gaji habis sebelum minggu berakhir | Rabu, sewa setengah, food bank Kamis | Eliminasi — tiga gagasan dalam satu baris (melanggar uji satu-ide); tanpa satu adegan dominan |
| 7 | March 2027: 2,000 applicants queue for 12 warehouse jobs, and the manager interviews them in groups of fifty. | 109 | Pengangguran massal | Rasio 2000:12, wawancara massal | Eliminasi — rasio kuat + mekanisme jobs, tapi tanpa kutipan dan tanpa benda yang bisa difoto selain antrean generik (motif antrean sudah jenuh di field) |
| 8 | 2027: the diner menu has no prices, only a QR code that updates while you order — the burger costs more than last year's tip. | 125 | Inflasi real-time | QR code, harga berubah saat pesan | Eliminasi — ide orisinal, tapi perbandingan "more than last year's tip" samar (tanpa angka) dan adegan kurang tajam |
| 9 | February 2027: the egg shelf holds a sign — 'Limit 6, price changes at noon' — and noon comes twice a day. | 106 | Rationing + repricing | Limit 6, harga berubah 2x/hari | Eliminasi — motif telur/shelf SUDAH paling jenuh di field (eggs 48x, bread 19x); kalah orisinalitas meski eksekusi rapi |
| 10 | In 2027 the corner shop tapes a sign to the till: 'Card only' — then the card machine goes down at noon. | 104 | Sistem pembayaran runtuh | Tanda 'Card only', mesin mati siang | Eliminasi — ironi bagus, tapi tanpa angka dan tanpa mekanisme ekonomi yang jelas (kegagalan teknis, bukan krisis) |

Pemenang (peringkat 1 setelah duel pairwise internal): #1 — ATM $40.
Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd): satu adegan yang bisa difoto (ATM + receipt), satu angka tajam ($40), satu kutipan yang bisa diucapkan orang ("come back Tuesday"), satu benturan tenggat yang langsung terasa (Selasa vs sewa Senin), dan mekanisme ekonomi yang jelas (bank membatasi penarikan tunai = krisis likuiditas/kredit). 105 karakter — di bawah batas dengan margin aman.

Simpan juga ke-10 kandidat + alasan eliminasi di `CANDIDATES.md` (audit QC).

## F. Rencana eksekusi (isi sesuai jenis)

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "the ATM gives you $40 and a receipt that reads 'come back Tuesday'" — kalimat yang bisa diucapkan kolumnis keuangan; tidak ada kata yang mustahil.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): SATU ide — ATM membatasi uang tunai. Tidak ada nasihat, tidak ada lelucon kedua.
- Klise yang dihindari (cek satu-satu): telur/roti/antrean belanja (motif paling jenuh field) — dihindari; "great time to buy" — dihindari; abstraksi ("chaos", "collapse", "uncertainty") — tidak dipakai sama sekali.

### QC internal (rubrik 100 poin — self-assessment, BUKAN prediksi hasil)
- Relevansi 19/20 — tepat topik krisis ekonomi 2027, satu baris, self-contained (1 poin dicadangkan: kata "economic crisis" tidak harfiah, tersirat lewat ATM/bank).
- Originalitas 18/20 — motif ATM/keterbatasan tunai jarang di field yang jenuh telur/roti/antrean; bukan turunan teks field mana pun.
- Kualitas eksekusi 20/20 — deterministik, validasi gate di kode (1–140 karakter, satu baris), 2× run byte-identik sha256 c4d29265e052e17889906d20a65b1115a3552a1b9b6143a43e9596cee17bc9a0.
- Kreativitas 13/15 — benturan tenggat Selasa vs Senin + kutipan receipt; eskalasi logis-absurd dari penarikan tunai biasa.
- Nilai komunitas 13/15 — mudah diingat/diucapkan ulang, layak dicetak sebagai standing forecast di halaman bounty.
- Presentasi 9/10 — satu baris bersih 105 karakter, tanpa penjelasan tambahan.
- **TOTAL: 92/100 (target ≥85 — LOLOS).**

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (105 karakter, 1–140, satu baris)
- [x] main.py 2× byte-identik (sha256: c4d29265e052e17889906d20a65b1115a3552a1b9b6143a43e9596cee17bc9a0)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis)
- [ ] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%)
- [ ] `git status` bersih, tanpa file kit ter-commit
- [ ] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Tidak ada secret di repo/bundle (API key, claim code, keypair)
