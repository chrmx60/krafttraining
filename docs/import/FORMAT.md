# Exchange format "krafttracker-plaene", version 1

This format lets you load training plans, training days and blocks into the app and share them. It never contains workouts, records or set notes.

The format keys and the muscle group keys are German (e.g. `krafttracker-plaene`, `brust`). They are fixed identifiers, so keep them as they are, even in an English plan.

## How friends get their plan into the app

1. In the app: **New plan** → **Yes, I have one** → choose where your plan is → **Open ChatGPT**. The AI template is copied at the same time.
2. Paste the template into the AI and attach screenshots, photos or the text of your old plan.
3. The AI shows each training day as it read it and asks whether it is right.
4. Copy its last message and tap **Paste plan** in the app. After the preview, the app shows the suggested backup exercises day by day. The plan is only created at the end, and you can undo it right afterwards.

Sharing works the other way round: **Share plan** creates a file or a text in the same format. Others paste it via **New plan** → **Yes, I have one** → **Shared from this app**.

## Structure

```json
{
  "format": "krafttracker-plaene",
  "version": 1,
  "program": { "name": "Push Pull Legs" },
  "plans": [
    {
      "name": "Push A",
      "blocks": [
        {
          "name": "Chest",
          "exercises": ["Bench press", { "name": "Chest press", "sets": 4, "reps": "10–15" }],
          "warmup": 1, "sets": 3, "reps": "8–12", "rest": 120, "adaptive": false
        }
      ]
    }
  ],
  "blocks": []
}
```

In the format, `program` is the whole training plan and each entry in `plans` is one training day (older names from before the app's wording changed).

| Field | Required | Meaning |
|---|---|---|
| `format` | yes | always `"krafttracker-plaene"` |
| `version` | yes | always `1` |
| `program.name` | no | If present, a new training plan is created and becomes active. Without `program`, the training days go into the active plan. |
| `plans[]` | `plans` or `blocks` | Training days, max. 50. `name` (required), `blocks[]` (required, max. 40) |
| `blocks[]` (top level) | `plans` or `blocks` | Single blocks as templates, without a training day, max. 200 |
| Block `name` | yes | Muscle group in simple words, e.g. "Chest", max. 80 characters |
| Block `exercises[]` | yes | 1–30 exercises, as text or object. Several exercises mean alternatives. |
| Block `warmup` | no | Warm-up sets 0–10, default 0 |
| Block `sets` | no | Work sets 0–20, default 3 |
| Block `reps` | no | Target reps as text, e.g. `"8–12"` (a hyphen becomes an en dash) |
| Block `rest` | no | Rest in seconds 0–900, default from Settings |
| Block `adaptive` | no | Last work set is adaptive (machines that adjust the weight during the set) |
| Block `own` | no | `true` if the user chose the block name themselves; otherwise a name equal to the first exercise is replaced by its movement |
| Exercise `name` | yes | Max. 80 characters. Identical names (ignoring case) are merged with existing exercises. |
| Exercise `type` | no | `weight` (default), `reps`, `assist`, `carry`, `time`. Unknown types become `weight`, with a notice. |
| Exercise `note` | no | Permanent exercise note, max. 300 characters. Never overwrites an existing note. |
| Exercise `muscle` | no | Main muscle group: `brust` (chest), `ruecken` (back), `schultern` (shoulders), `bizeps` (biceps), `trizeps` (triceps), `unterarme` (forearms), `bauch` (abs/core), `quads` (front of thigh), `hams` (back of thigh), `gesaess` (glutes), `adduktoren` (adductors), `waden` (calves), `ganzkoerper` (full body), `ausdauer` (cardio/stretching). Only applies to newly created exercises; unknown values are ignored with a notice. |
| Exercise `alternatives` | no | Suggested backup exercises, as text or object with `name`, `type`, `muscle`. At most three count. They only become exercises of the block after you select them in the app. If `type` is missing, `time` and `reps` exercises pass their type on. |
| Exercise `warmup`/`sets`/`reps`/`adaptive` | no | Own sets for this exercise in the block |

## What happens on import

- Nothing is ever overwritten or deleted. Everything is added.
- Existing exercises are reused by name. An archived exercise is restored. The type of an existing exercise stays unchanged.
- Unknown names go to the **Match exercises** step. The app suggests matching existing exercises. It compares names tolerantly: case, umlauts, punctuation, plurals and German/English synonyms (e.g. "Bench press" = "Bankdrücken"). Only a single clear match of the same type is preselected. Additions in brackets (machine, brand, gym) count as a real difference: "Dip machine" is never matched automatically to "Dip machine (Gym80)". Existing exercises are never merged on their own.
- Every match is saved as an alias on the exercise, so the same name is recognised automatically next time.
- The copied AI template includes the names of your existing exercises, so the AI uses them directly.
- Duplicate exercises that already exist can be combined on the exercise page with **Merge**. History, records and plans move along, and there is Undo.
- A block whose content exactly matches an existing block is linked instead of created twice.
- Training plans or days with the same name get "(2)", "(3)" … appended.
- Before anything is applied, the complete data is saved (⚙ → **Restore data from before the last plan import**, separate from the copy made when loading a backup). Right afterwards there is also **Undo**.
- Existing exercises with a different type and archived exercises are mentioned in the preview.
- All names are treated as text; HTML is never executed.
- The text may contain code blocks or explanations from the AI. If it contains several plans, the last complete one counts.
- A full app backup is recognised and rejected, with a pointer to **Load backup**.

## Versioning

`version` only goes up for incompatible changes. New optional fields are added without a version change and are ignored by older app versions.

## AI template

[`ai-prompt-template.txt`](ai-prompt-template.txt) is the English text the app copies for an existing plan (without the list of your existing exercises). In German, the app uses a German version of the same template.

## Muscle groups via AI

In the app: **Exercises** → **Assign muscle groups** → copy the list for an AI. Answer format: `{ "format": "krafttracker-muskelgruppen", "version": 1, "exercises": [ { "name": "Bench press", "group": "brust" } ] }`. The answer only prefills the selection; nothing is saved until you tap **Apply**.
