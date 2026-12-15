# unslop

**Satu skill terpadu untuk menghilangkan AI slop dari tulisan, UI, kode, dan jawaban agen AI.**

[English](./README.md) | Bahasa Indonesia

[![GitHub stars](https://img.shields.io/github/stars/seira-14/unslop?style=flat)](https://github.com/seira-14/unslop/stargazers) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![Agent Skills Standard](https://img.shields.io/badge/agentskills.io-SKILL.md-156649)](https://agentskills.io)

![Perbandingan sebelum dan sesudah menggunakan unslop pada prose, UI, dan kode](assets/unslop-banner.svg)

```bash
npx skills add seira-14/unslop
```

**Tidak pakai terminal?** Buka [SKILL.md](skills/unslop/SKILL.md), salin isinya ke chat AI Anda, lalu tempel draf atau tugas di bawahnya.

## Kenapa unslop dibuat

Biasanya developer harus memasang 4–5 repo terpisah untuk memperbaiki kebiasaan buruk LLM: satu untuk menulis, satu untuk UI, satu untuk disiplin coding, dan satu lagi untuk verifikasi. `unslop` menggabungkan pola terbaik dari repo populer (`humanizer`, `stop-slop`, `humanize`, `impeccable`, `taste-skill`, `karpathy-guidelines`, `superpowers`, `anthropics/skills`) ke dalam **satu skill** dengan 6 lapisan pertahanan aktif.

| Masalah | Kebiasaan default AI | Aturan di unslop |
|---|---|---|
| **Prose slop** | Kalimat klise (`delve`, `tapestry`), kebanyakan em-dash, kontras `not just X, but Y` | Subjek manusia aktif, ritme bervariasi, 38 pola deteksi, kutipan/angka dijaga utuh |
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
| 6. **Audit CLI** | [unslop_audit.py](skills/unslop/scripts/unslop_audit.py) | Auditor Python tanpa dependensi eksternal (`prose`, `ui`, `code`) |

## Instalasi cepat

```bash
git clone https://github.com/seira-14/unslop.git
cd unslop
python skills/unslop/scripts/install.py --target auto
```

Target yang didukung `--target`: `auto`, `claude`, `antigravity`, `codex`, `gemini`, `opencode`, `cursor`, `project`, `all`.

## Audit CLI & pengujian

```bash
# Audit dokumen / prose
python skills/unslop/scripts/unslop_audit.py --profile=docs --strict README.md README.id.md

# Audit UI (HTML/CSS/TSX/Vue/Svelte)
python skills/unslop/scripts/unslop_audit.py --mode=ui --strict src/

# Audit kode (Python/JS/TS/Go/Rust)
python skills/unslop/scripts/unslop_audit.py --mode=code --strict src/

# Jalankan unit test
python -m unittest discover -s tests -v
```

Untuk melatih dan menguji model AI Anda sebelum vs sesudah memakai `unslop`, gunakan 5 skenario benchmark di [eval-prompts.json](skills/unslop/assets/eval-prompts.json).

## Lisensi

[MIT](LICENSE)
