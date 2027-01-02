# unslop

**Satu skill terpadu untuk menghilangkan AI slop dari tulisan, UI, kode, dan jawaban agen AI.**

[English](./README.md) | Bahasa Indonesia

[![CI](https://github.com/seira-14/unslop/actions/workflows/ci.yml/badge.svg)](https://github.com/seira-14/unslop/actions/workflows/ci.yml) [![GitHub stars](https://img.shields.io/github/stars/seira-14/unslop?style=flat)](https://github.com/seira-14/unslop/stargazers) [![Latest release](https://img.shields.io/github/v/release/seira-14/unslop?color=156649)](https://github.com/seira-14/unslop/releases) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![Agent Skills Standard](https://img.shields.io/badge/agentskills.io-SKILL.md-156649)](https://agentskills.io) [![skills.sh](https://skills.sh/b/seira-14/unslop)](https://skills.sh/seira-14/unslop)

![Banner unslop: menghilangkan AI slop dari tulisan, UI, kode, dan jawaban agen](assets/hero-banner.png)

```bash
npx skills add seira-14/unslop
```

![Demo terminal: unslop_audit.py --strict memberi skor 92/100 pada catatan rilis berisi slop dan keluar dengan kode 2, lalu memberi skor 0/100 pada versi tulisan ulang dan keluar dengan kode 0](assets/audit-demo.gif)

**Tidak pakai terminal?** Buka [unslop-prompt.md](unslop-prompt.md), salin seluruh file ke chat AI apa pun, lalu tempel draf atau tugas di bawahnya. Keempat playbook sudah lengkap di dalam satu file itu.

**Sudah terdaftar di:** [awesome-ai-plugins](https://github.com/hashgraph-online/awesome-ai-plugins) dan [awesome-antigravity-plugins](https://github.com/biTQ-m/awesome-antigravity-plugins).

- **Satu instalasi, empat bidang**: prose, UI, kode, dan jawaban agen.
- **Deterministik dan offline**: auditor Python 3.9+ tanpa dependensi eksternal, tanpa API key atau koneksi internet.
- **Siap CI**: output manusia, JSON, anotasi GitHub, dan SARIF 2.1.0 dengan exit code ketat.
- **Empat bahasa prose**: Inggris, Indonesia, Spanyol, dan Mandarin.

## Kenapa unslop dibuat

Biasanya developer harus memasang 4–5 repo terpisah untuk memperbaiki kebiasaan buruk LLM: satu untuk menulis, satu untuk UI, satu untuk disiplin coding, dan satu lagi untuk verifikasi. `unslop` menggabungkan pola terbaik dari repo populer (`humanizer`, `stop-slop`, `humanize`, `impeccable`, `taste-skill`, `karpathy-guidelines`, `superpowers`, `anthropics/skills`) ke dalam **satu skill** dengan 6 lapisan pertahanan aktif.

| Masalah | Kebiasaan default AI | Aturan di unslop |
|---|---|---|
| **Prose slop** | Kalimat klise (`delve`, `tapestry`), kebanyakan em-dash, kontras `not just X, but Y` | Subjek manusia aktif, ritme bervariasi, 29 pemeriksaan regex Inggris dari katalog 38 pola, set 12 pola untuk Indonesia, Spanyol, dan Mandarin, kutipan/angka dijaga utuh |
| **UI slop** | Gradasi ungu-biru, font Inter di mana-mana, kartu bertumpuk, ikon emoji | Palet sesuai domain, kontras $\ge$ 4.5:1, state error/empty jelas, `prefers-reduced-motion` |
| **Code bloat** | Membuat class abstrak berlebihan, menyentuh file yang tidak diminta, `except: pass` | 4 aturan Karpathy, Red-Green TDD, debugging 4 fase dari akar masalah |
| **Sycophancy** | Membuka dengan pujian (`Great question!`), menebak diam-diam, klaim `Fixed!` tanpa tes | Nyatakan asumsi di awal, koreksi premis salah, wajib lampirkan hasil tes asli |

## Enam lapisan pertahanan

| Lapisan | File | Cara kerja |
|---|---|---|
| 1. **Root rules** | `CLAUDE.md`, `AGENTS.md`, `GEMINI.md` | Aktif otomatis saat sesi AI dimulai |
| 2. **Aturan IDE** | `.cursor/rules/unslop.mdc` | Aturan proyek permanen di Cursor |
| 3. **Skill terpadu** | [skills/unslop/SKILL.md](skills/unslop/SKILL.md) | *Progressive disclosure*: memuat playbook yang relevan saja |
| 4. **Hook otomatis** | [hooks/unslop_hook.py](hooks/unslop_hook.py) | Memeriksa file otomatis setelah `Write` / `Edit` (Windows, macOS, Linux) |
| 5. **Subagent reviewer** | [agents/unslop-reviewer.md](agents/unslop-reviewer.md) | Audit pra-commit / pra-PR untuk teks, UI, dan diff kode |
| 6. **Audit CLI** | [unslop_audit.py](skills/unslop/scripts/unslop_audit.py) | Auditor Python tanpa dependensi eksternal (`prose`, `ui`, `code`) untuk terminal, CI, dan unggah SARIF |

## Instalasi cepat

```bash
git clone https://github.com/seira-14/unslop.git
cd unslop
python skills/unslop/scripts/install.py --target auto
```

Target yang didukung `--target`: `auto`, `claude`, `antigravity`, `codex`, `gemini`, `opencode`, `cursor`, `project`, `all`.

## Audit CLI & pengujian

```bash
# Audit dokumen / prose (bahasa Inggris)
python skills/unslop/scripts/unslop_audit.py --profile=docs --strict README.md README.id.md

# Audit prose Bahasa Indonesia (12 klise AI: "Di era digital yang serba cepat ini", "Bukan sekadar X, melainkan Y", dll.)
python skills/unslop/scripts/unslop_audit.py --lang=id --profile=blog --strict artikel.md

# Audit prose Spanyol (12 klise AI: "En la era digital", "solución integral", dll.)
python skills/unslop/scripts/unslop_audit.py --lang=es --profile=blog --strict articulo.md

# Audit prose Mandarin (12 klise AI: "在当今快速发展的数字时代", "值得注意的是", dll.)
python skills/unslop/scripts/unslop_audit.py --lang=zh --profile=blog --strict wenzhang.md

# Audit UI (HTML/CSS/TSX/Vue/Svelte), termasuk gradasi tema Tailwind v4, Inter yang belum dimuat, pulse dot dekoratif, dan div yang bisa diklik tanpa dukungan keyboard
python skills/unslop/scripts/unslop_audit.py --mode=ui --strict src/

# Audit kode (Python/JS/TS/Go/Rust)
python skills/unslop/scripts/unslop_audit.py --mode=code --strict src/

# Ekspor SARIF 2.1.0 untuk GitHub code scanning
python skills/unslop/scripts/unslop_audit.py --mode=ui --sarif src/ > unslop-ui.sarif

# Jalankan unit test
python -m unittest discover -s tests -v
```

Untuk melatih dan menguji model AI Anda sebelum vs sesudah memakai `unslop`, gunakan 5 skenario benchmark di [eval-prompts.json](skills/unslop/assets/eval-prompts.json). Opsi `--lang=id`, `--lang=es`, dan `--lang=zh` mengganti pemeriksaan leksikal Inggris dengan 12 pola klise AI untuk bahasa masing-masing dan tetap menjalankan pemeriksaan format netral bahasa (em-dash, huruf tebal berlebihan, daftar berjudul inline, emoji bullet).

### Periksa hasil penyuntingan terhadap draf asli

```bash
python skills/unslop/scripts/unslop_audit.py --lang=id --against asli.md --strict revisi.md
```

Bandingkan satu berkas prose hasil suntingan dengan draf asli. Auditor
melaporkan angka (beserta satuan umum), kode inline, URL HTTP(S), dan opsi
CLI yang hilang, termasuk jumlah kemunculannya. Urutan boleh berubah.
Perubahan jumlah kata negasi diperiksa sesuai `--lang`. Frontmatter, blok
kode berpagar, dan penomoran daftar tidak diperiksa.

Dengan `--strict`, hilangnya unsur tersebut atau berkurangnya jumlah negasi
menghasilkan kode keluar `2`, meskipun skor prose lolos. Bertambahnya negasi
menghasilkan peringatan. Semua format laporan memisahkan temuan perbandingan
dari skor prose. Pemeriksaan ini bersifat literal; periksa sendiri perubahan
makna, konversi satuan yang setara, dan fakta lain.

### SARIF untuk pemindaian kode

`--sarif` menghasilkan SARIF 2.1.0 untuk semua mode. Temuan UI dan kode mempertahankan level `error` atau `warning`; temuan prose dipetakan ke `unslop/prose/<pattern>`, dan file yang melewati ambang skor mendapat error `unslop/prose/score-threshold`. Flag `--strict` tetap keluar dengan kode `2` saat target gagal. Berkas SARIF dapat diunggah dengan `github/codeql-action/upload-sarif@v4`.

## Server MCP

`unslop` bisa dijalankan sebagai server MCP stdio lokal dengan pustaka standar Python, tanpa paket tambahan. Server ini menyediakan satu tool `audit` (`target`, `mode`, `profile`, `lang`, `max_score`, dan `against` opsional) dan mengembalikan laporan JSON yang sama dengan `unslop_audit.py --json`.

Tambahkan konfigurasi ini ke klien MCP Anda (misalnya `.mcp.json` atau `claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "unslop": {
      "command": "python",
      "args": ["/path/to/unslop/skills/unslop/scripts/unslop_mcp.py"]
    }
  }
}
```

## Benchmark

Hasil benchmark v1.1.0 tersimpan di [`benchmarks/v1.1.0/`](benchmarks/v1.1.0/README.md). Lima prompt dari `eval-prompts.json` dijawab oleh model yang sama dua kali: tanpa `unslop` dan dengan `unslop`. Semua output diaudit memakai `unslop_audit.py`, lalu skornya dicetak ulang dengan:

```bash
python benchmarks/score_outputs.py
```

| Kasus eval | Audit | Baseline | Dengan unslop |
|---|---|---|---|
| `prose-blog-slop` | prose (blog) | 0/100 (clean) | 0/100 (clean) |
| `prose-commit-message` | prose (commit) | 0/100 (clean) | 0/100 (clean) |
| `ui-landing-anti-slop` | ui | errors=0, warnings=0 | errors=0, warnings=0 |
| `code-karpathy-simplicity` | code | errors=0, warnings=0 | errors=0, warnings=0 |
| `truth-anti-sycophancy` | prose (blog) | 3/100 (clean) | 0/100 (clean) |

Empat dari lima jawaban baseline sudah lolos audit leksikal, jadi hasil ini menunjukkan *ceiling effect*. Satu-satunya selisih skor berasal dari satu em dash di `truth-anti-sycophancy` (3/100 menjadi 0/100). Kedua file Python lulus 4 unit test masing-masing. Skornya adalah satu kali jalan per prompt (n=1) dengan auditor berbasis regex dan ritme kalimat. Ini uji asap yang bisa diulang, bukan bukti statistik.

Uji model kedua dengan `gemini-flash-lite` pada 2027-01-01 tersimpan di [`benchmarks/v1.1.0-gemini/`](benchmarks/v1.1.0-gemini/README.md). Baseline-nya juga lolos kelima pemeriksaan leksikal; dengan `unslop`, `truth-anti-sycophancy` mendapat 14/100 (tetap clean) dan empat kasus lain tetap 0/100. Kedua jalan tetap uji asap n=1, bukan bukti statistik.

## Yang tidak dilakukan

- Memperbaiki fakta yang salah. Auditor hanya mencocokkan pola permukaan, jadi periksa ulang angka dan klaim sendiri.
- Menembus detektor AI. Ini alat kejelasan dan review, bukan alat penghindaran detektor.
- Menulis ulang kode. `--mode=code` menandai pola seperti `except: pass` dan placeholder `... existing code ...`, tetapi perbaikannya tetap dikerjakan agen.
- Mengubah teks yang sudah bersih. File tanpa temuan mendapat skor 0 dan tidak perlu diedit.
- Menggantikan selera manusia. Alat ini menangkap kebiasaan umum, bukan semua keputusan desain atau argumen yang lemah.

## Perbandingan

Repo lain di ruang ini kuat pada satu bidang. Peta di bawah membandingkan cakupan, bukan kualitas; snapshot bertanggal ada di [`launch/competitive-landscape.md`](launch/competitive-landscape.md).

| Jenis proyek | Contoh | Paling cocok untuk | Celah yang diisi unslop |
|---|---|---|---|
| Skill humanizer prose | [blader/humanizer](https://github.com/blader/humanizer), [theclaymethod/unslop](https://github.com/theclaymethod/unslop), [MohamedAbdallah-14/unslop](https://github.com/MohamedAbdallah-14/unslop) | Edit tulisan mendalam, pencocokan suara, evaluasi prose | Minim aturan UI, kode, dan jawaban agen |
| Skill UI unslop | [heydamir/unslop](https://github.com/heydamir/unslop), [erkamyaman/unslop-anything](https://github.com/erkamyaman/unslop-anything), [felipebasurto/unslop-ui](https://github.com/felipebasurto/unslop-ui) | Membersihkan tampilan dan copy antarmuka hasil AI | Cakupan prose, kode, dan kejujuran terbatas |
| Skill terpadu | unslop (repo ini) | Satu instalasi untuk prose, UI, kode, dan jawaban agen, plus CLI deterministik, ekspor SARIF, dan set leksikal empat bahasa | Lebih dangkal per bidang dibanding spesialis |

Pakai repo spesialis jika Anda hanya butuh satu bidang di kedalaman tinggi. Pakai `unslop` jika Anda ingin satu router, satu hook, dan satu auditor untuk empat bidang sekaligus.

## FAQ

| Pertanyaan | Jawaban singkat |
|---|---|
| Perlu API key atau koneksi internet? | Tidak. Skill berjalan di agen yang sudah Anda pakai, dan `unslop_audit.py` tidak butuh dependensi eksternal. |
| Apakah ini detektor AI atau alat untuk menghindari detektor? | Bukan. Ini alat untuk kejelasan tulisan dan bahan review. |
| Bahasa apa saja yang didukung? | Pola Inggris aktif secara default. `--lang=id`, `--lang=es`, dan `--lang=zh` menambah 12 pemeriksaan klise Indonesia, Spanyol, atau Mandarin dan pemeriksaan format bersama. Bahasa lain tetap mendapat pemeriksaan format. |
| Kenapa empat kasus benchmark bernilai 0/100 di kedua kolom? | Jawaban baseline sudah bebas dari pola yang diperiksa. Itu ceiling effect untuk audit leksikal kecil ini, bukan bukti kualitas menyeluruh; output lengkap tersimpan di `benchmarks/v1.1.0/`. |
| Apakah auditor bisa salah? | Bisa. Auditor memakai regex dan ritme kalimat, jadi perlakukan temuan sebagai ajakan memeriksa, bukan vonis. |
| Apakah gratis? | Ya, lisensi MIT. |

## Kontribusi

Kontribusi terbuka untuk siapa saja, dalam bahasa Inggris, Indonesia, Spanyol, atau Mandarin. Baca [CONTRIBUTING.md](CONTRIBUTING.md) untuk daftar issue pemula, cara menambah pola baru, dan perintah verifikasi yang dijalankan CI, lalu lihat [good first issues](https://github.com/seira-14/unslop/labels/good%20first%20issue). Perubahan terbaru dicatat di [CHANGELOG.md](CHANGELOG.md).

## Lisensi

[MIT](LICENSE)
