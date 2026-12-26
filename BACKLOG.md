# Backlog

Open ideas and known rough edges, roughly by priority. Decisions are made by the maintainer.

## Next
- Editing a past workout: a new set with only reps is still saved without the grey weight, and grey values can come from a later workout.
- First workout ever, nothing entered: “Finish” offers “Discard” as the main button; going back should be the main button there too.
- A new exercise created while swapping could take the muscle group of the exercise being replaced.
- Time block: “1 warm-up + duration” cannot be set (default detection too broad).
- Enter key in the remaining name fields (rename) should save.
- Sharing a plan with 0 training days should be blocked or explained.
- Browser back while a story is open from a past workout also leaves that workout.
- With “Past workouts” hidden on the home screen, monthly reviews can only be opened in the first week of the month.
- Sharing a plan includes only the machines that are listed in it, each as its own exercise with the maker in brackets. Decide whether to share the main machine under the plain name instead.
- An imported plan does not ask whether a new exercise is another machine of an existing one; only creating an exercise by hand does.

## Beginners
- After a first workout with only a warm-up set the summary shows a large “0 work sets”; a friendlier first slide would help.
- Workout view for newcomers: “A”, “Adaptive” and block names such as “Horizontal push” are jargon. Maintainer decides.
- Messages with “Undo” stay visible after changing pages, so it is unclear what they undo.
- Since 1.0.0-alpha.3 the app no longer explains blocks in the plan editor; consider one line in an open block: “In a workout you pick one of these.”
- “PR” and “1RM ≈” (Epley) are not explained anywhere since the notes paragraph in Settings was removed; add one sentence to Help.
- Workout without previous values: since the target/rest line was removed (1.0.0-alpha.1), the target (e.g. 8–12, 45 s) is not shown during a workout. Showing it as a grey placeholder needs care, because grey values are saved when a set is ticked. Maintainer decides.
- Less jargon in set labels.
- Empty block (“Still empty”) should directly offer to pick an exercise.

## Later
- Since 1.0.0-alpha.5 the ⚙ is only on the home screen; texts like “Load it via ⚙ → Load backup” could say “Training → ⚙”.
- The plan name pill (⌄) on the Plan tab looks like a label; make it clearer that it opens “New plan” and sharing.
- Exercise view remembers “Records | History” across exercises; consider starting each exercise on Records.
- “+ Adaptive” is cut off at 320 px in the set action row.
- Exercise detail of time exercises overflows horizontally at 320 px.
- Standard plans: dips are not a like-for-like swap for triceps pushdowns (overhead cable extension would be).
- “Rudermaschine”/“Row machine” can be read as the cardio rower; consider “Machine row”.
- Import toast “Imported … Undo” stays on screen very long.
- Restore all: show when “Ich” and “Me” are matched as the same profile.
- Number input: harden against “1,380” typed as a thousands separator in English.
- German wording polish from the copy review (e.g. “Ab zwei Trainingstagen”, “Es wird mit ersetzt”, “Hilfe” vs “Unterstützung”).
- Beginner feedback: explain blocks better, “Workout saved” sheet blocks tab switching, jargon such as “hip hinge”.
- Sharing a plan loses “adaptive off” and “no target” of a single exercise that has its own sets.
- Some tap targets in the workout are lower than 44 px (record line, exercise note).
- English exercise synonyms for import matching.
- Decide: should a new exercise added during training also become an alternative in the plan block?

## Decided against
- Bundled exercise library (keeps the app clean).
- Automatic preselection of an exercise in training.
- Automatic merging of exercises.
- Calorie tracking (only rough estimates possible, no Apple Health access from a web app).
- Release notes inside the app (they live on GitHub only).
