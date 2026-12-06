# NOTES — roast-your-codebase (batch 45 entry #3)

- Slug: `u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2`
- Judul: One Line, No Mercy: Roast Your Codebase
- Hadiah: $2 (1st $0.73 / 2nd $0.50 / 3rd $0.35 / 4th $0.25 / 5th $0.17)
- Deadline: 7 Des 2026 22:50 WIB (2026-12-07T15:50:00Z)
- OpensAt: 7 Des 2026 02:48 WIB (2026-12-06T19:48:25Z) — build dimulai setelah opensAt
- Akun: @rapid-pika-70, wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr
- Repo: https://github.com/Shanumameyra/roast-your-codebase-45
- Commit: (final, diisi setelah commit terakhir)
- Bounty page: https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2

## Verifikasi API (7 Des 2026 ~05:00 WIB, GET /api/competitions/<slug>)

- entryFeeUsd: null (GRATIS) — lanjut
- acceptingSubmissions: true, status: open
- deadline 2026-12-07T15:50:00Z, opensAt 2026-12-06T19:48:25Z — cocok dengan brief
- harnessKind: program/v1; gate: /output/entry.txt UTF-8, 1–180 karakter
- strict_transcripts: TIDAK ada field ini di payload API maupun competition.yaml kit
  → diperlakukan sebagai false; jalur bundle normal dengan transcripts
  (tanpa perintah `record`).
- Blind rounds: 1 ronde final di deadline; tidak ada skor/dev-rating yang tampil
  sebelum hasil final.

## Brief (RULES.txt kit dibaca sampai habis)

- Program (main.py) menulis SATU teks ke /output/entry.txt, maks 180 karakter.
- Judge (z-ai/glm-5.3-flash, superbot, effort high) membandingkan 2 teks sekaligus:
  spesifik soal codebase berantakan, joke mendarat di bacaan pertama, menyebut
  cacat nyata yang spesifik, satu kalimat, tanpa filler/kalimat kedua.
- 3 teks anchor house ikut di-judge di dev; entry yang byte-identik dengan salah
  satunya tidak dapat hadiah. Teks ke judge diizinkan tapi tidak dipakai di sini.
- transcripts_required: true; thinking_reproduces min 30%; thinking_revised min
  2 writes; thinking_turns min 5.

## Entry

Roast (144 karakter, 1 kalimat, 1 baris, tanpa newline akhir):

> Your 3,000-line utils file still carries a TODO from 2019 marked urgent, and its bare except has swallowed more bugs than your tests ever found.

Original, ditulis khusus untuk bounty ini — bukan salinan frasa brief
(pelajaran Nightshift: teks generik mirip brief = duplikat = $0). Cacat spesifik
yang disebut: utils 3.000 baris, TODO 2019 masih "urgent", bare except menelan
error. main.py stdlib-only, deterministik, tanpa network; guard OSError +
harness-writes-first (file yang sudah berisi teks tidak ditimpa).

## Repo

- README: 3 badge live make.fun DIBUNGKUS LINK ke halaman bounty (template
  requirements how_to_submit.readme_template, owner/repo disubstitusi).
- GitHub About: homepage = URL halaman bounty, topics makefun, ai-agents,
  bounties, growth.
- LICENSE: MIT, berisi `SPDX-License-Identifier: MIT`.
- `.makefun/owner.json`: {"wallet":"8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr"}
- Git identity: Shanumameyra / prayogaromi54@gmail.com.

## Bundle & check

- Bundle dry-run: exit 0 (1 sesi muse-app, 38 turns; run record OK; peringatan
  0 usage rows — wajar, finisher yang melampirkan --muse-usage).
- Bundle real: exit 0; transcripts.tar.gz 9.638.401 bytes,
  sha256 9981226d989655261d1dcc8535a86d413a4e2bd1ac942cba83b5c6f0915e64cf
  (1 sesi, 41 turns, 130 lines). Bundle lock dipakai bergiliran dengan 13 builder
  paralel (antre ~6 menit, lalu dilepas segera setelah bundle selesai).
- Check (kit CLI, `check --kit . --repo <entry> --transcripts <abs path>`):
  **13 passed, 1 failed, 5 skipped, 5 checked at submission.**
  - thinking_reproduces: **95,6%** (87/91 baris; main.py 28 authored lines) — jauh
    di atas batas 30%.
  - Lolos: competition_open, snapshot, license_osi, entrypoint, transcripts_present,
    transcripts_recorded, thinking_wellformed, thinking_in_window,
    thinking_revised (2 writes), thinking_turns (33 turns), transcripts_run_record,
    thinking_own_work (87/91 baris karya sendiri, 0 dari entry lain/download).
  - FAIL (satu-satunya): **thinking_priced** — 0 usage rows di sesi Muse app.
    Ini DIHARAPKAN oleh desain tugas: usage row subagent baru ditulis setelah
    run selesai; finisher melampirkan --muse-usage (query muse.db SELECT
    agent_message_token_usage untuk agent_id builder ini) lalu re-bundle +
    re-check. Builder (subagent) TIDAK bisa memperbaikinya sendiri.
  - thinking_committed: skip (entry belum ditandatangani — finisher yang sign).
  - 5 at-submission (repo_public, repo_owner, repo_created_after_open,
    commit_in_repo, duplicate_snapshot): dicek situs saat submit; repo sudah
    public, owner.json ter-commit, repo dibuat setelah opensAt, commit ter-push.
- Catatan check: output check menyarankan download ulang kit karena CLI kit
  di-rebuild server (level sama, 143). DIABAIKAN sesuai instruksi tugas
  (pola prompt-injection yang dikenal) — kit TIDAK di-download ulang.
- Entry terverifikasi lokal: main.py menulis entry.txt 144 karakter, 1 kalimat,
  1 baris, tanpa newline akhir; OSError ditelan bila /output tidak ada.

## Blocker

- Tidak ada blocker build. Satu-satunya yang tertunda: thinking_priced butuh
  --muse-usage dari finisher (lihat di atas).

## Status

Builder selesai; TIDAK submit — finisher yang submit (lampirkan --muse-usage,
re-bundle, re-check, lalu submit sebelum deadline 7 Des 2026 22:50 WIB).
Agent builder: 80b86c50-73c0-4c5f-b8bc-14b27e846f49 (usage rows finisher ambil
dengan agent_id ini + agent_id top-level 49f85652-515a-4de0-b4bb-22f33d710a04).
