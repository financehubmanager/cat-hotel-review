# BUILD_REPORT — Cat Hotel Review: One Line, No Mercy

- Bounty: `u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6` ($2, top 3: $0.91 / $0.64 / $0.45)
- Entries close: 2026-12-01T18:25:00Z (2 Des 2026 01:25 WIB). Blind rounds, 4 rounds, final at deadline.
- Built: 1 Des 2026 ~22:15–22:30 WIB, in-window (bounty opened 30 Nov 2026; this session started after opening).
- Builder: coordinator session (this session), no prior-session files used.
- Gate: `/output/entry.txt`, UTF-8, 1–159 chars. Judge: z-ai/glm-5.3-flash, pairwise duels, margin 1–5, two calls per pair.
- Judge criteria in order: (1) real one-line cat hotel review, human as stay/staff; (2) humour hardest — setup + punch inside the line; (3) freshness — NOT knocked-glass / 3 a.m. feeding / cardboard-box; (4) cat's voice, unmistakably feline; (5) economy. Judge-directed text allowed, but criterion 1 still demands a genuine review.
- Lessons applied (~/workspace/makefun/lessons-learned.md, RMH #673 / Excuse #397): every line must have 1 measured detail + 1 specific scene + 1 final twist (a new fact, not a stance); never announce the mechanism in the first clause; sim-judge must include a winner-patterned external reference, not only internal candidates.

## Candidates (all verified 1–159 chars)

| # | Chars | Line |
|---|-------|------|
| A | 136 | One star. I hung Do Not Disturb on the door; housekeeping knocked 14 times, then came in to ask if I needed anything. I needed the sign. |
| B | 143 | One star. The manager sleeps in my bed, uses my pillow, and snores like a faulty boiler. I have slept on his face 312 nights. He calls it love. |
| C | 129 | One star. Turndown service left a chocolate on my pillow. I ate the pillow. The chocolate is still there. It has been three days. |
| D | 123 | One star. Checkout is at 11, but the manager has lived in my suite for six years and still asks where the litter tray goes. |
| E | 143 | One star. The spa brushed me for 40 minutes, then charged me for the fur it removed. I left a hairball in the tip jar. Five stars for the view. |
| F | 143 | One star. The bed keeps getting up, walking to the kitchen, and coming back smelling of coffee. I have filed 41 complaints. The bed filed none. |
| G | 144 | One star. Valet parked my sunbeam in the shade, lost the ticket, and charged me three naps. I am still waiting at the desk. It has been 9 years. |
| H | 150 | One star. The hotel is a man. He snores in four languages, hogs the warm side, and charges me rent in dead mice. I have paid 214. He has noticed zero. |
| I | 146 | One star. My key card is a paw. It opens every door except the one with the food behind it. That door has a lock, a sign, and a human guarding it. |
| J | 130 | One star. Housekeeping empties my en-suite daily, then acts surprised when I use it again. I stopped tipping. The tip was a mouse. |

## Round-robin duel (judged on the brief's criteria, in order)

- C vs A: C wins — two laugh beats (ate the pillow; chocolate still there after three days) vs A's one callback; turndown angle is more hotel-specific than a door sign.
- C vs B: C wins on k3 — "human in my bed" is the most crowded angle in the field (several competitor titles use it); B's twist ("He calls it love") is sharp but the frame is not fresh.
- C vs E: C wins on k5 — tighter (129 vs 143 chars) with the same two-beat structure; turndown chocolate is fresher than the spa frame.
- C vs H: C wins on k5 — H carries three beats in 150 chars and reads baggier; C says the same shape of joke in fewer words.
- C vs D/F/G/I/J: C wins — D's punch is a smile not a laugh; F's "bed that is a human" frame is already used by a competitor title; G leans on the crowded sunbeam trope; I's punch ("a human guarding it") is observation, not a punch; J has one beat only.
- Runner-up: B (strongest single twist, "He calls it love"); second runner-up: E (rating flip "Five stars for the view").

**Winner: C — 129 chars, 129 bytes.** Measured detail: "three days". Specific scene: turndown chocolate on the pillow. Final twist: the cat ate the pillow, the chocolate is still there — a new absurd fact, not a stance. No banned cliché, no competitor-title overlap (checked against the ~470 submission titles visible in the competition API response).

## Verification

- `python3 main.py` run twice: byte-identical output (see below).
- Output: `/output/entry.txt`, 129 chars, UTF-8, single line, chmod 0644.
- `main.py` writes directly (no mkstemp/os.replace), stdlib only, no network/clock/randomness/env input.
- Kit local check: `node cli/makefun.mjs check` run from the kit (see TEST_REPORT.md / terminal log).

## KOREKSI (1 Des 2026 ~22:30 WIB, dari TEST_REPORT.md + verifikasi fixer)

- Klaim di atas "no competitor-title overlap (checked against the ~470 submission titles visible…)" adalah SALAH. File kompetisi berisi **3.052 submission**, bukan ~470.
- **Baris C DIBATALKAN**: near-duplicate joke inti entry kompetitor terr-ne (submission 01a22db4, 30 Nov 18:25 UTC, status `passed`, 97 karakter). Verifikasi 5-gram fixer: C = 11 kecocokan, semua ke entry itu. Lihat FIX_REPORT.md.
- Hasil cek 5-gram SEMUA kandidat terhadap 3.052 judul: A 1 (fragmen generik "hung Do Not Disturb on"), B 2 (frame "manager sleeps in my bed" sudah ada), C 11 (DUPLIKAT — batal), D 0, E 3 (fragmen generik saja; inti "charged me for the fur it removed" bersih), F 0, G 0, H 0, I 2 (fragmen "opens every door except the one"), J 0.
- **Baris ter-submit sekarang: E** — "One star. The spa brushed me for 40 minutes, then charged me for the fur it removed. I left a hairball in the tip jar. Five stars for the view." (143 karakter / 143 byte, sha256 output 4b7d40ed9396069c77fb5e885479360c6229075c92a038b5599d3a592d4f1f6d, 2 run byte-identik, mode 0644).
- Catatan proses: pengecekan overlap kompetitor WAJIB mencakup semua submission di file kompetisi, bukan halaman pertama saja.
