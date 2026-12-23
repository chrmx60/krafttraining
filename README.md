# Krafttraining

**A free, private strength-training tracker for your phone. No account, no cloud, no ads. Your data stays on your device.**

**Use it now:** https://chrmx60.github.io/krafttraining/ (open in Safari on iPhone, then *Add to Home Screen*)

<p>
<img src="docs/screenshots/en-0-home.png" width="200" alt="Home">
<img src="docs/screenshots/en-1-blocks.png" width="200" alt="Pick the exercise that is free today">
<img src="docs/screenshots/en-2-training.png" width="200" alt="Logging sets with last session's values">
<img src="docs/screenshots/en-3-progress.png" width="200" alt="Records and history">
</p>

<sub>Screenshots show sample data.</sub>

> Status: **1.0.0-alpha.1**. It works and I use it for my own training every week, but expect rough edges. Feedback is very welcome.

## Why I built this

I had two problems with workout apps:

1. **I didn't want to pay a subscription for a training diary that also harvests my data.**
2. **I train at peak hours, and the gym is full.** Normal apps let you build a plan with fixed exercises. In reality, almost every session I had to click through the app at least once to change my plan, because some machine was taken again. So in this app you write your plan in **blocks**, and each block has several exercises that do the same job. Bench is taken? Tap the dumbbell press and keep going. That's simply closer to how the gym actually works.

So I built my own app. It solves my problem, I use it for my own training, and now I want to share it with anyone who has the same or a similar problem.

## Built with AI, honestly

I haven't written a single line of this code myself. I'm not a developer. My part was the idea, the design decisions, testing everything in my own training, and using AI (Claude by Anthropic) as a tool until the result was actually useful. Everything in this repository was written by AI under my direction.

I'm sharing it this way on purpose: you no longer need to be a programmer, or pay for an app, to get a training app that fits *your* needs.

## The bigger idea

My dream is something like *Linux for fitness apps*: one open base that everybody can fork and adapt for themselves. Want different set types, another layout, your own statistics, a version for your gym or your climbing training? Take the code and make it yours, or let an AI make the changes for you (see [Make it your own](#make-it-your-own-fork)).

And if you simply want to use my version every day: that would make me very happy.

## Features

- **Blocks with alternative exercises.** Plan → training days → blocks → exercises. A block stands for a movement pattern (e.g. "horizontal push") and holds several exercises. In the gym you pick the one that is free right now; the others are hidden and you can switch back any time.
- **Warm-up and work sets** with set types for reps, reps + weight, assisted or weighted bodyweight exercises (e.g. pull-ups), time and adaptive machine sets.
- **Last session's values** stay visible in every field, so you always know what to beat.
- **Notes** per set and per exercise.
- **Rest timer**, screen stays on during training.
- **History, progress charts and records** (estimated 1RM via the Epley formula, rep records, volume, muscle groups).
- **Import plans**: load one of three standard plans, paste a plan in a simple text format, or let an AI of your choice (e.g. ChatGPT) turn a photo or screenshot of your plan into an importable file. The app never talks to the AI itself, you copy and paste. The copied prompt includes the names of your existing exercises, so the AI can reuse them.
- **Several profiles** on one device, e.g. for you and your partner.
- **Backup** of all profiles as a file you keep wherever you want.
- **Works offline**, minimal black-and-white design, dark mode.
- **English and German**, picked automatically from your phone's language.

## Privacy

- Everything is stored locally in your browser (localStorage) on your device.
- There is no server, no account, no analytics and no tracking. GitHub Pages only delivers the app files.
- Because nothing is in the cloud, **you are responsible for your backups**: gear icon (Settings) → *Save backup as a file*. Deleting the app or clearing Safari's website data deletes your training data.
- Safari and the Home Screen app keep separate data. Use the Home Screen app for training.

## Install on iPhone

1. Open https://chrmx60.github.io/krafttraining/ in **Safari**.
2. Tap the menu next to the address (three lines or three dots) → **Share** → **View More** → **Add to Home Screen** → **Add**. If you can already see **Share**, tap that directly.
3. Start the app from the new icon and use it from there. Safari and the Home Screen app store their data separately, so don't start training in the Safari tab.
4. On first start, pick a standard plan or create your own.

Updates arrive automatically; sometimes it takes one or two app starts.

Android (Chrome): open the link, menu ⋮ → **Add to Home screen** / **Install app**. It is built and tested mainly for iPhone.

## Make it your own (fork)

The whole app is a single file, `index.html` (HTML, CSS and plain JavaScript, no build step, no dependencies). That also makes it easy to hand to an AI assistant: give it the file, describe what you want changed, and test the result.

1. **Fork** this repository on GitHub.
2. In your fork: **Settings → Pages → Deploy from a branch → `main` / root**. After a minute your copy runs at `https://<your-username>.github.io/krafttraining/`.
3. Edit `index.html` and commit. Then change the cache name in `sw.js` (`const C='kraft-…'`, any new value) so installed apps update. (`tools/build_pwa.py` is my own build helper: it expects a source `index.html` without the PWA tags next to the script and writes to `tools/pwa/`. You don't need it for small changes.)
4. The plan exchange format and an AI prompt template are documented in [`docs/import`](docs/import) (German).

Your data from my version does not move automatically to your fork (different web address). Use *Save backup as a file* in my version and *Load backup* in yours to move it.

Bug reports and ideas: please open an [issue](https://github.com/chrmx60/krafttraining/issues). Changes and release notes: [CHANGELOG.md](CHANGELOG.md).

## Licence

This project is **open source** under the [GNU Affero General Public License v3.0](LICENSE) (AGPL-3.0).

In short: you may use, study, change and share the app, also in your own versions. If you publish a changed version or run it for others (for example as a website), you must share your source code under the same licence and keep the copyright notice.

**Commercial use: please get in touch first by [opening an issue titled "Commercial use"](https://github.com/chrmx60/krafttraining/issues/new?title=Commercial%20use%3A%20).** If you need to discuss details privately, say so in the issue and we will find a way. The AGPL allows commercial use as long as everything stays open source under the AGPL. If you want to use the app in a closed or proprietary product, or simply want to build something with it, contact me and we can talk about a separate licence.

By submitting a pull request you agree that your contribution is licensed under the AGPL-3.0 and that I may also offer it under a separate licence as part of this project.

---

## Deutsch

**Kostenloser, privater Krafttraining-Tracker fürs Handy. Kein Konto, keine Cloud, keine Werbung. Deine Daten bleiben auf deinem Gerät.**

Ich wollte kein Abo für ein Trainingstagebuch zahlen, das auch noch meine Daten abgreift. Und weil ich zu Stoßzeiten trainiere, musste ich in anderen Apps fast bei jedem Training meinen Plan umbauen, da ständig ein Gerät besetzt war. Hier besteht jeder Trainingstag aus **Blöcken mit mehreren Übungen**: Ist ein Gerät besetzt, tippst du einfach eine andere Übung im Block an.

Ich habe keine Zeile Code selbst geschrieben. Die App ist komplett mit KI (Claude) entstanden; meine Leistung sind die Idee, die Entscheidungen und das Testen im eigenen Training. Genau das möchte ich zeigen: Du kannst dir deine eigene App für deine Bedürfnisse bauen, ohne Programmierer zu sein und ohne Geld auszugeben.

- **Loslegen:** https://chrmx60.github.io/krafttraining/ in Safari öffnen → Menü neben der Adresse → Teilen → Mehr anzeigen → **Zum Home-Bildschirm**. Starte die App danach immer über das neue Icon: Safari und die Homescreen-App speichern ihre Daten getrennt. Beim ersten Start wählst du einen Standardplan oder legst deinen eigenen an.
- Die App ist auf Deutsch, wenn dein iPhone auf Deutsch eingestellt ist, sonst auf Englisch.
- **Datenschutz:** Alles liegt nur lokal auf deinem Gerät. Mach regelmäßig ein Backup (Zahnrad → *Backup als Datei sichern*), denn ohne Cloud gibt es keine zweite Kopie.
- **Anpassen:** Forke das Repository und passe die App so an, wie du sie haben möchtest (Anleitung oben unter *Make it your own*).
- **Lizenz:** Open Source unter der AGPL-3.0. Veränderte Versionen, die du veröffentlichst, müssen ebenfalls offen sein. **Für kommerzielle Nutzung bitte vorher Kontakt aufnehmen, über ein [GitHub-Issue „Commercial use“](https://github.com/chrmx60/krafttraining/issues/new?title=Commercial%20use%3A%20)**. Für geschlossene Produkte ist eine eigene Lizenz möglich.
