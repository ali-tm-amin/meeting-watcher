# Meeting Watcher

**Never forget to record a client call again.**

Meeting Watcher runs quietly on your Mac (Windows version in beta, see below). The moment a **Zoom** or **Microsoft Teams** call starts, it opens [Meetily](https://meetily.ai) — a free, open-source meeting transcriber — and pops up a reminder. You click record only for the calls you want.

No subscription. No bot in your call. Nothing leaves your Mac.

- 💸 **Free** — no monthly fee, no account. Meeting Watcher and Meetily are both free and open source.
- 🔒 **Private** — transcribing happens on your computer. No bot joins your calls, nothing is uploaded.
- 🎯 **Smart** — watches which app is using your microphone, so YouTube, podcasts and dictation never trigger it.
- 🙋 **You stay in control** — it reminds, it doesn't record by itself.

Made by [IhsanOps](https://ihsanops.ai) — *Less admin. More growth.*

![Join a Zoom call and Meetily pops up, ready to record](docs/demo.gif)

---

## Install on Mac (about 10 minutes)

**You need:** a Mac (Apple Silicon or Intel) on macOS 14.2 or newer.

1. Open **Terminal** (press `⌘ Space`, type *Terminal*, press Enter).
2. Paste this and press Enter:

   ```bash
   curl -fsSL https://ihsanops.ai/meet.sh | bash
   ```

   If that link doesn't work, use: `curl -fsSL https://raw.githubusercontent.com/ali-tm-amin/meeting-watcher/main/install.sh | bash`

3. Open **Meetily** and allow **Microphone** and **Screen & System Audio Recording** in *System Settings → Privacy & Security*. Quit and reopen Meetily.
4. In Meetily, choose the transcription model: **Parakeet** for English-only calls, **Whisper** if your calls mix in Arabic or other languages.
5. Test it: join [zoom.us/test](https://zoom.us/test). Within ~20 seconds Meetily pops up with a notification.

That's it — it starts automatically every time you log in.

## Install on Windows (beta — not tested yet)

> **Heads up:** the Windows version is brand new and has **not been tested on a real Windows PC yet**. We need a first tester. If anything fails, please [open an issue](https://github.com/ali-tm-amin/meeting-watcher/issues) or reply to the email you get, paste what you saw, and we'll fix it.

**You need:** Windows 10 (version 1903 or newer) or Windows 11, and the [Windows version of Meetily](https://github.com/Zackriya-Solutions/meeting-minutes/releases/latest).

1. Open **Windows PowerShell** (press `Win`, type *PowerShell*, press Enter — the blue one, not as administrator).
2. Paste this and press Enter:

   ```powershell
   irm https://ihsanops.ai/meet.ps1 | iex
   ```

   If that link doesn't work, use: `irm https://raw.githubusercontent.com/ali-tm-amin/meeting-watcher/main/windows/install.ps1 | iex`

3. Open **Meetily** and allow microphone access if Windows asks. Choose the transcription model: **Parakeet** for English-only calls, **Whisper** if your calls mix in Arabic or other languages.
4. Test it: join [zoom.us/test](https://zoom.us/test). Within ~20 seconds Meetily pops up with a notification.

It starts automatically every time you sign in (a per-user Scheduled Task called *IhsanOps Meeting Watcher*). It never asks for admin rights and installs only to `%USERPROFILE%\meeting-watcher`. Read every line first: [windows/install.ps1](windows/install.ps1).

**How it detects calls on Windows:** it reads the same per-app "microphone in use" record Windows uses for the mic icon in the system tray, and matches Zoom (desktop or Store) and Teams (new or classic).

| Problem | Fix |
|---|---|
| No notification appears | Settings → System → Notifications → make sure **Windows PowerShell** is allowed |
| Meetily doesn't open | Create `%USERPROFILE%\meeting-watcher\config.ps1` with `$RECORDER_APP = 'C:\full\path\to\meetily.exe'` |
| Nothing happens in a call | Run `powershell -ExecutionPolicy Bypass -File ~\meeting-watcher\meeting-watcher.ps1 -Once` during the call and send us the output |
| See what it detected | `Get-Content ~\meeting-watcher\meeting-watcher.log` |
| Uninstall | `powershell -ExecutionPolicy Bypass -File ~\meeting-watcher\uninstall.ps1` |

## Is this safe?

- **The installer is open source.** Read every line before you run it: [install.sh](install.sh).
- **It installs only to `~/meeting-watcher`** in your home folder, plus one launch-agent file in `~/Library/LaunchAgents` so it starts at login. Nothing goes into system folders.
- **It never asks for your password.** There is no `sudo` anywhere in it.
- **It never records or sends data anywhere.** It only asks macOS which app is using the microphone. Meetily does the transcribing, on your Mac.
- If Meetily isn't installed yet, the installer adds it with Homebrew or opens the official download page — your choice.

## How it works

Every 10 seconds, Meeting Watcher asks macOS (or Windows) which apps are using the microphone. If Zoom or Teams has it for ~20 seconds, a call has started: it opens Meetily and notifies you. When the call has been off the mic for ~1 minute, it reminds you to stop recording.

It never records audio itself and never sends anything anywhere.

## Your transcripts

Every recorded meeting appears in Meetily's sidebar. Copy the transcript into Claude, ChatGPT, Notion or your CRM.

> **Tip:** Let people know you're recording at the start of the call — it's good practice and helps with UK GDPR.

## Summaries in English, Arabic terms kept

Many of our calls are in English with Arabic or Islamic terms mixed in, and a normal summary either drops them or mistranslates them. The installer adds a summary template to Meetily that fixes this. It is the default **Standard Meeting Notes + glossary** template you see next to *Generate Summary*:

- English only, never any other language.
- Every Arabic (or Urdu, Turkish, …) word stays as spoken, in Latin letters, with its closest English meaning in brackets the first time it appears, like "sadaqah (voluntary charity)".
- A glossary table at the end: term, meaning, the sentence it came from.

It works with whatever summary model you picked in Meetily (built-in, Ollama, Claude, OpenAI…). For the words to reach the summary at all, the transcription model must be **Whisper**, since Parakeet does not understand Arabic.

The template is one file: [meetily/standard_meeting.json](meetily/standard_meeting.json). It lives in `~/Library/Application Support/Meetily/templates/` on Mac and `%APPDATA%\Meetily\templates\` on Windows. Edit it to suit your calls (restart Meetily afterwards), or delete it to get Meetily's original template back. To add your own templates, drop more `.json` files in the same folder; Meetily lists them automatically.

### Quran and tafsir sessions

A business-style summary is the wrong shape for a study circle, so the installer also adds **Tafsir / Quran study circle** to the Template dropdown ([meetily/tafsir_study_circle.json](meetily/tafsir_study_circle.json)). It is longer and verse by verse:

- the surah and verse references in Arabic and English, numbers in both scripts;
- each verse in Arabic as in the mushaf, then its English meaning, then what the teacher explained;
- every worthwhile point and reflection as full sentences, the teacher named, other participants not;
- a glossary of the Arabic terms. No tables, no action items.

Pick it from the Template dropdown before *Generate Summary*. Use **Whisper** for the transcription, not Parakeet, or the Arabic never reaches the transcript.

The template asks for verse references only, never the Arabic text, because summary models (the built-in local one above all) invent Quranic Arabic when asked to recite it. To add the exact Arabic and an English translation of every verse the summary mentions, run [meetily/quran_fill.py](meetily/quran_fill.py) on the copied summary:

```bash
pbpaste | python3 quran_fill.py > tafsir-notes.md
```

It fetches each referenced verse (Uthmani text, Saheeh International) from the public api.alquran.cloud; only the verse numbers leave your machine. For a long session the built-in 4B model also compresses heavily. For anything over an hour, set Meetily's summary model to Claude or OpenAI in Settings: it reads the whole transcript and writes at the length the template asks for. Already have Meeting Watcher? Re-running the install command adds the template without changing anything else; or download the file into the templates folder above and restart Meetily.

## Settings (optional)

Mac: create `~/meeting-watcher/config` to change the defaults, for example:

```bash
INTERVAL=5          # check every 5 seconds
START_AFTER=3       # wait ~15s before treating it as a meeting
```

Then restart: `launchctl kickstart -k gui/$(id -u)/com.ihsanops.meeting-watcher`

Windows: the same settings go in `~\meeting-watcher\config.ps1` with a `$` in front (`$INTERVAL = 5`), then sign out and back in.

## Troubleshooting (Mac)

| Problem | Fix |
|---|---|
| No notification appears | System Settings → Notifications → **Script Editor** → allow |
| Meetily doesn't open | Check Meetily is in your Applications folder |
| Nothing happens in a call | Run `~/meeting-watcher/mic-users` during the call and send us the output |
| See what it detected | `cat ~/Library/Logs/meeting-watcher.log` |

## Uninstall (Mac)

```bash
bash ~/meeting-watcher/uninstall.sh
```

Meetily and your transcripts are not touched.

---

## Want it done for you?

### £49 Quick Setup

- **30-minute remote session.** We install and test Meeting Watcher + Meetily on your Mac, set the permissions, run a test call, and show you where your transcripts are saved.
- **Bonus:** a quick look at where else admin is eating your time.

👉 [Pay £49 and pick your slot](https://buy.stripe.com/7sY3cx3CS8smg1abdL0RG0n) — you choose your 30-minute slot straight after paying.

### From £250 — Transcripts filed automatically

- **Everything in Quick Setup**, plus an automation that sends every meeting transcript into your CRM, Notion or Google Drive, filed under the right client.
- **Optional:** action items pulled out by AI after each call.

👉 [Talk to us](https://cal.com/ihsanopsai/15min)

---

MIT licence. Meetily is © Zackriya Solutions, MIT licence. Not affiliated with Meetily, Zoom or Microsoft.
