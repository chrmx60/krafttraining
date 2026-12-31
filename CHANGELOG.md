# Changelog

All notable changes to Krafttracker. Versions follow `0.MINOR.PATCH` during development:
a new feature raises MINOR, wording and small fixes raise PATCH.
The first public test version is `1.0.0-alpha.1`.

Older versions were numbered v1 to v19 internally; they are listed here with their new numbers.

## [1.0.0-alpha.29] – 2026-12-31
Long exercise names break with a hyphen. Your data is unchanged.
### Fixed
- A long word that does not fit on one line now breaks between its parts, with a hyphen, for example “Kurzhantelschulter-drücken”. Before, it could break after any letter and without a hyphen.
- This works everywhere in the app, for German and English names in both languages. Words that fit are left alone, and the names you saved are not touched.

## [1.0.0-alpha.28] – 2026-12-31
No more jumping while you type. Your data is unchanged.
### Changed
- “Do this next” takes you to the exercise at once instead of scrolling there, so no field moves away under your finger.
### Fixed
- After tapping a field and typing, the workout could jump somewhere else. The app now takes into account how far iOS has already moved the page for the keyboard, corrects at most once, and never after you have started typing.
- The top of the header was blurred in the installed app on iOS 26. A permanent invisible strip now tells iOS to keep that area sharp.
- A workout started from a scrolled home screen begins at its top.

## [1.0.0-alpha.27] – 2026-12-31
In a workout, everything about an exercise starts with a tap on it. Your data is unchanged.
### Changed
- The sheet behind the exercise name and the one behind the swap arrows show the same choice: the machines of the exercise with “+ Machine”, and the other exercises with “+ Another exercise”.
- Before you pick an exercise, every exercise that can have machines has the arrow on the right, with “+ Machine” inside, also if it has no machines yet.
- “+ Machine” is no longer behind the three dots.
### Fixed
- A quick double tap no longer hits what lies behind a sheet that just opened or closed.

## [1.0.0-alpha.26] – 2026-12-31
A calmer home screen. Your data is unchanged.
### Changed
- The home screen has no boxes, ticks or icons any more: plan name, start button, training days as plain text. The selected day is black and bold, the others are grey.
- The start button is above the days, so it always stays in the same place.
- Every day shows how long ago you trained it, for example “3 days ago”.
- Tap a day to select it, tap the selected day to see its blocks.

## [1.0.0-alpha.25] – 2026-12-30
A new machine can be added right in the workout. Your data is unchanged.
### Changed
- Tapping the name of an exercise in a workout opens a small sheet: its machines, “+ Machine”, records and history, and editing. Tapping another machine switches to it.
- “+ Machine” is also behind the three dots of the exercise. The new machine is selected right away and gets the same number of sets. The first time, you also name the machine you used so far.
### Fixed
- Words such as “Romanian” or “sumo” in an exercise name are no longer taken for a machine.

## [1.0.0-alpha.24] – 2026-12-30
The home screen shows at a glance which training day is selected. Your data is unchanged.
### Changed
- The plan name is always the big title. With several plans, tap it to switch.
- All training days are in one list, always in the order of your plan. The suggested next one has a tick; tap another day to select it instead.
- The button names the selected day, for example “Start Full body A”.
- Every day shows when you last trained it. The ⓘ next to it shows its blocks.
- “Free workout” and “Past workouts” share one box below.
- With “Suggest the next training day” switched off, no day is ticked until you pick one.

## [1.0.0-alpha.23] – 2026-12-27
The help behind the question mark shows how the app works instead of describing it. Your data is unchanged.
### Changed
- “How it works” is now five slides, one idea each, with an example from the app: plan and training days, picking an exercise in a block, machines, logging a set, your data. Tap or swipe; the slides wait for you.
- Help now also says that ticking off a set keeps the grey value from last time.

## [1.0.0-alpha.22] – 2026-12-26
Clearer button texts and the same corners everywhere. Your data is unchanged.
### Changed
- Button texts say what happens: “Remove from this workout” (was “Remove block”), “Separate from ‘Leg press’” (was “Take out of …”), “Separate one machine”, “Split into 3 exercises” (was “Separate all machines”), “Yes, but on another machine” (was “Another maker”) and “Use a block from another day” (was “Use an existing block”).
- Menu rows no longer have a second, explaining line.
- All boxes and text fields share one corner radius; buttons and switches are fully round.
### Fixed
- After removing an exercise from a workout, the message names the exercise you saw in the menu.
- The question about another machine no longer appears for exercises that are logged by time or reps only.
- An exercise with only one active machine no longer offers to be split.

## [1.0.0-alpha.21] – 2026-12-26
The levels are named the same everywhere: plan › training day › block › exercise › machine. Your data is unchanged.
### Changed
- A training day lists its blocks again, not “exercises”. A block is called by its movement in plain words, for example “Push forward” or “Pull down”; its exercises are shown below in grey. The app reads the movement from the exercises. Names you gave yourself stay, and the pencil renames any block.
- Every tap goes one level deeper: training day, block, exercise, machine. The back button names the level above.
- A block shows its exercises first, then sets and rest.
- “+ Add block” replaces “+ Exercise” and “+ Block”, in the plan and in a workout: pick the first exercise, or use an existing block.
- “+ Machine” is on the page of an exercise and asks for the new machine straight away. It replaces “Connect another maker”.
- Workout: a block without a choice yet shows its movement as title. Once you have picked an exercise, only its name is shown, with the machine in grey behind it.
- Standard plans, the plan preview and the AI prompt name blocks by movement too. Shared plans keep your own block names.
- Help explains blocks and machines.
### Fixed
- Long names break between their parts, no longer before the last letter.
- “Main machine” no longer breaks in the middle of the word on narrow screens.

## [1.0.0-alpha.20] – 2026-12-26
A calmer exercise page, and no more duplicates because of a different spelling. Your data is unchanged.
### Added
- When you create an exercise you already have in another spelling, for example “Hammercurl” for “Hammer Curls”, the app asks whether you mean it. You can use the existing one, add another machine or create a new exercise. Spaces, hyphens, singular and plural, small typos and archived exercises are recognised.
- The search when choosing an exercise finds other spellings too.
### Changed
- A tap on an exercise opens a calm page to edit it: note, muscle group and weight per side. Changes are saved at once. Records and history are one tap further.
- An exercise with several machines lists its machines; the muscle group is set once for all of them.
- Rename, main machine, take out, merge and archive are behind the dots at the top right. The crowded edit sheet is gone.
- From a workout or the Progress tab, a tap still leads straight to the records.
- Clearer names: “Connect another maker” (was “Same exercise, other machine”) and “Merge duplicates” (was “Merge with another exercise”).
- Adding an exercise to a block that already has it now says “Already added”.

## [1.0.0-alpha.19] – 2026-12-26
Machines of one exercise are easier to sort out. Your workouts are unchanged.
### Added
- Take a single machine out of an exercise: open the machine → Edit → “Take out of ‘Leg press’”, or open the exercise → Edit → “Take out one machine”. It becomes a separate exercise again and keeps its history and records. If it was the main machine, the most used of the others takes over. You can undo it.
- When you create an exercise that is named like an existing one, for example “Butterfly (Matrix)” or “Technogym Butterfly”, the app asks whether it belongs to it. You always decide; nothing is grouped automatically.
- An exercise can join one that already has several machines: Exercises → exercise → Edit → “Same exercise, other machine”.
### Changed
- A machine can no longer get the same full name as a separate exercise.

## [1.0.0-alpha.18] – 2026-12-26
The weight you moved comes to life. Your data is unchanged.
### Added
- Story after a workout and monthly review: a small figure lifts what your total weight compares to, for example 3 rhinos or 5 giraffes. The animation stands still if you prefer reduced motion.
### Changed
- 22 comparisons instead of 5, from a panda to a locomotive. The steps are much smaller, usually within 5 % of your total, and the app rotates between the ones that fit.

## [1.0.0-alpha.17] – 2026-12-26
Add a whole block during a workout. Your data is unchanged.
### Added
- “+ Block” at the bottom of a workout, next to “+ Exercise”: pick a block from another training day with all its exercises to choose from, its sets and its rest time. It only applies to this workout; your plan stays the same.
### Changed
- A block added this way highlights the exercise you chose last time. If you use “Another exercise” in it, the exercise also becomes available in that block in your plan, as with any other block.
### Fixed
- iPhone with iOS 26: the name of the workout and the “Finish” button were blurred at the top edge of the installed app. The bar at the top is now solid. (Not confirmed on a real iPhone yet.)
- “Undo” after removing an exercise no longer discards an exercise or block you added afterwards.

## [1.0.0-alpha.16] – 2026-12-26
One exercise, several machines, for everyone who trains in more than one gym. Your workouts are unchanged.
### Added
- Combine the same exercise on machines by different makers: Exercises → exercise → Edit → “Same exercise, other machine”. Every machine keeps its own weights, history, records and notes. You can undo it or separate the machines again later.
- Main machine: in a workout, one tap on the exercise picks your main machine, and the arrow next to it shows the others.
- In the plan and in the exercise list the exercise appears once. A new machine is available on every training day that uses the exercise.
- Sets in the plan can apply to all machines or to a single one, for example if only one of them is adaptive.
### Security
- Loading a backup drops invalid values in the new machine fields.

## [1.0.0-alpha.15] – 2026-12-25
Your highlights in more places. Your data is unchanged.
### Added
- Monthly review: in the first week of a new month the home screen offers “Your December” if you did at least three workouts. It shows your training days, the weight you moved, your biggest step up and your records. Later you find it next to the month under “Past workouts”.
- Milestones: the story after a workout has an extra slide for your 10th, 25th, 50th and 100th workout, then every 50.
- “View highlights” in a past workout plays its story again, including the milestone.
### Security
- Loading a prepared backup from someone else could run code in the app. Backups are now cleaned while loading: number fields can only hold numbers.

## [1.0.0-alpha.14] – 2026-12-24
Pounds as a weight unit and small improvements for testing and training. Your data is unchanged.
### Added
- Weight unit: choose kg or lbs in Settings. Weights you already entered are converted for display only, so you can switch back at any time. New users in the US start with lbs.
- Settings show the app version at the bottom, so you can see whether an update has arrived.
### Changed
- Swapping an exercise in a workout: “Another exercise” starts with the muscle group of the current exercise. For a leg exercise the other leg muscles come next, then everything else.
- Finishing a workout with no sets to save yet: the main button now takes you back to the workout instead of ticking and saving every set.
- When you finish, the text for sets with your own values is shorter.
### Fixed
- If you typed only the reps and finished without ticking the set, the grey weight was lost and missing in the next workout. It is now saved, just as when you tick the set.
- English: sets of exercises with lengths now say “lengths” instead of the German word.
- Small iPhones: long weights are no longer cut off in the fields.
### Repository
- README, import format and AI prompt template are now in English only, with new screenshots.

## [1.0.0-alpha.13] – 2026-12-23
The same things now look and work the same everywhere. Your data is unchanged.
### Changed
- Workout: an entry is called the same as in the plan (“Chest press or 2 others”). The extra line above the exercise is gone.
- While a workout is running, the other tabs show one bar with the workout and the rest time instead of two. The buttons for the rest are in the workout.
- “Change order” in a workout uses the same arrows as the training day. For past workouts, “…” opens it directly.
- “Assign muscle groups” uses the same rows as the rest of the app.
- Profiles are a simple list with a tick next to the active one and “+ Profile” below.
- Edit exercise: merging and archiving are above “Save”.
- Finish workout: the button now says “Save only ticked sets”.
- The questions for a new plan no longer show a progress bar, and empty tabs line up.
### Fixed
- A message no longer jumps to the top when a window opens.
- Switching profiles stops the rest of the other profile’s workout.

## [1.0.0-alpha.12] – 2026-12-23
Changes after a review from a sports science point of view. Your data is unchanged.
### Added
- Progress: “Sets per muscle” shows your average work sets per week for each muscle group over the last 4 weeks.
- After a break of 4 weeks or more from training, the workout suggests starting a little lighter.
### Changed
- Instead of a suggested weight there is a short hint to go a little heavier when you hit all your reps last time.
- Records come from a single set only. More sets, more total reps or more total weight no longer count as a record, so some older records disappear from the lists. The totals are still shown on the exercise page.
- Standard plan “Full body A/B”: chest is now trained on both days. Plans you already have stay as they are.
### Fixed
- The hint to go heavier now also appears when the last set is adaptive.
- Large exercise names are no longer cut off at the bottom after a workout.

## [1.0.0-alpha.11] – 2026-12-23
A calmer, self-explanatory app after a full review. Your data is unchanged.
### Changed
- Plan: the tab shows your training days. Renaming, sharing, a new plan and deleting are behind “…”.
- Training day: each entry is called by its exercise (“Leg press, or squat”) instead of a movement pattern.
- Exercise in the plan: one page with sets, reps and rest as simple rows, and the backup exercises below.
- Exercise page: records and history. “Edit” is at the top right.
- Progress: recent records show the weight and reps.
- Finish workout: one short sentence and clear buttons. Anything that would not be saved is announced.
- Plainer words: “Max strength (estimated)” instead of 1RM, “Weight moved” instead of volume, everyday names for the groups in the standard plans.
- The suggested weight in a workout can be taken over with one tap. It stays grey until the set is ticked off.
- Menus are shorter, close with “Done” and show delete as a grey line. Messages disappear when you change pages.
### Fixed
- After swapping an exercise, the workout keeps the order in which you trained.
- A note from last time only appears on the same set.
- A set with only a note is no longer saved as done.
- Time exercises keep a range you typed yourself.
- Undo restores exactly what was removed and keeps the exercise you have open.
- Long names no longer overlap on small iPhones; remaining German words in the English app are translated.

## [1.0.0-alpha.10] – 2026-12-23
Bringing in an existing plan with AI is now a short conversation. Your data is unchanged.
### Changed
- The AI shows the plan as it read it, one training day per message, and asks only whether that is right (“Looks good” or “I want to change something”). At the end it sends you back to the app.
- Backup exercises are now chosen in the app: after pasting, it explains the idea with an example from your plan, then shows one training day per page. “Looks good” takes them all, “I want to change something” lets you remove some or type your own. You can also continue without.
- Every exercise in your plan stays its own exercise. Exercises are only combined if the plan clearly says so (“A or B”) or you choose a backup.
- The paste screen is called “Is your plan ready?” and its button “Paste plan”, matching what the AI says.
### Fixed
- Pasting a whole chat finds the last complete plan in it. If the plan is missing or cut off, the app says what to do.
- English: pasting our own instructions for a new plan is recognised.

## [1.0.0-alpha.9] – 2026-12-23
Your data is unchanged.
### Changed
- First start in the iPhone browser: the steps for adding the app to the home screen now match current iPhones (menu next to the address, “Share”, “View More”, “Add to Home Screen”). The hint in the Safari tab says the same.

## [1.0.0-alpha.8] – 2026-12-23
A calmer first start and home screen. Your data is unchanged; the workout screen stays as it was.
### Added
- First start: name, then one question (“Do you already have a training plan?”). In the iPhone browser the app first shows how to add it to the home screen. A backup can be loaded straight away.
- “+ Add exercise” on a training day opens the exercise list directly; the block is created along with it. A new exercise only asks for its name, the rest is under “More”. Saved blocks are still available below.
### Changed
- New plan: full-screen pages with one question each instead of one long list. Standard plans are chosen by training days per week.
- Bringing in an existing plan: the app asks where it is (phone, paper, shared from this app), then for screenshots or photos, and only then explains ChatGPT in three short steps. One button pastes the answer. The questionnaire asks one question per page.
- Plan preview: training days are collapsed, tap one to see its exercises.
- Home: your next training day large with one button, then the other days, “Free workout” and “Past workouts”. The list of recent workouts moved behind “Past workouts”, the backup reminder is a quiet line at the end.
- Load backup: one button for the file, one for copied text.
### Fixed
- A message shown above an open sheet during a workout could cover the whole screen.
- Browser Back goes back one step in the new pages; a double tap no longer skips a question.

## [1.0.0-alpha.7] – 2026-12-22
The remaining points of the design review. Your data is unchanged.
### Added
- “Show all” under Recent workouts opens a list of every workout by month. Before, only the last eight could be reached.
### Changed
- Home: only the next training day has a black “Start” button. Tap another day to see its preview and start it there. “Customise home screen” moved to Settings.
- New plan: “Create it yourself” and standard plans come first, everything else is grouped under “Import”.
- Training days and blocks use their own name as the page title. Lines in lists are shorter; warm-ups and rest are shown inside the block.
- Exercises: a plain + and a sort menu replace the black button and the three tabs. The form asks for muscle group and tracking before the note.
- Progress: “Last 7 days” instead of “This week”, and only the latest week carries its number. No empty chart after a single workout.
- Workout details: “Edit” is at the top right, delete is a grey line at the end.
- Workout: the exercise choice shows dates only, with your last choice in bold. The hint above it disappears after your first workout.
- Rest, muscle group and similar choices look like iOS rows; no more capital-letter headings outside the workout.
- Standard plans: the block “Squat” is now “Leg push”, so it no longer has the same name as one of its exercises. Plans you already use keep their names.
### Fixed
- A block with an unusual rest time (e.g. 1:40 from an import) shows the right value.
- Training day preview showed “2 × ?” for timed exercises.
- After editing a workout, Back returns to the list you came from.

## [1.0.0-alpha.6] – 2026-12-22
### Added
- Workout: every exercise shows its record under the name, with the date (“today” when you just set it). Adaptive sets have their own line. Tap it to open the exercise’s records.
- After a workout: two or three full-screen slides instead of the text summary. Weight moved, your best record with its trend, then the overview. Tap or swipe to move on, hold to pause, swipe down to close.
### Changed
- Adaptive sets: the four fields (start, reps, end, total) are always labelled, also when they are empty.
- An exercise’s Records tab also counts the ticked sets of the running workout.
### Fixed
- Adaptive sets: ticking a set with all values unchanged now also saves the grey total from last time.
### Removed
- “Same as last time” above the exercise choice. “Last used” in the list stays.

## [1.0.0-alpha.5] – 2026-12-17
Design review: calmer and more consistent screens. The workout screen is unchanged.
### Changed
- Sheets you only look at close with a grey “Done”; delete and remove actions are a plain grey line, with the same confirmation or undo as before.
- “New plan” and sharing a plan are now reached by tapping the plan name (⌄) on the Plan tab; the “Name for new plan” field is gone.
- Progress is one page again; the exercise list in the Exercises tab shows “1RM ≈” for weight exercises with records.
- Help (?) and Settings (⚙) are only on the home screen. The profile is now the first line in Settings.
### Fixed
- Standard plan preview: exercise names no longer overlap or break in the middle.
- An empty bar above the exercise list is gone.

## [1.0.0-alpha.4] – 2026-12-16
### Changed
- Exercise: a third tab “Settings” next to “Records | History” shows name, muscle group, tracking and note; tap a line to edit. “Merge with another exercise” (and “Restore” for archived exercises) is there too. The ⋯ menu in the header is gone.
- Exercise without any workouts yet: only the settings are shown.
- README screenshots show the current version.

## [1.0.0-alpha.3] – 2026-12-16
A tidy-up round: less text, one thing per screen. Your data and the workout screen are unchanged.
### Changed
- Exercise: “Records | History” switch. Records are a plain list; history holds the chart and all workouts. “Edit” is in the ⋯ menu.
- Progress: “Overview | Exercises” switch. Three numbers instead of four, the five latest records, and only the key values per exercise.
- Training day: “Reorder” next to “Blocks” shows up and down arrows on every block; “Done” hides them again. Blocks are no longer moved from inside a block.
- Block: opens as its own screen with an “Exercises | Settings” switch. “Remove block from training day” (on the Blocks tab: “Delete block”) is at the bottom of both.
- Home: the block list under the training days is off by default; switch it on under “Customise”.
- Settings, edit exercise, plan and workout details: fewer explanations and labels. “Merge with another exercise” is in the exercise’s ⋯ menu.
### Fixed
- English: a single rep count in rep records and the “Load” chart value are now translated.

## [1.0.0-alpha.2] – 2026-12-16
### Added
- Exercises: new option “Weight per side” for reps + weight exercises. The workout shows “kg per side”. If you switch it on or off for an exercise that already has sets, the app asks whether to halve or double the previous weights (with undo).
- Workout: “Change order” (workout ⋯ and block ⋯) lists all blocks with up and down arrows; “Do this next” moves a block right after the ones you have started. Both only change this workout, not the plan.
- Set notes: ✕ deletes your note (with undo) or hides last time’s note for this set.
### Changed
- Workout: blocks no longer reorder themselves when you tick the first set of a block.
- Workout: a new weight or rep count replaces last time’s value in the field instead of showing it small above; clear the field and last time’s value is back in grey.
- Set notes wrap over several lines instead of being cut off; last time’s note shows in grey inside the field.
- Tapping the active tab scrolls to the top.
### Fixed
- iPhone (iOS 26): the tab bar, rest timer and workout header no longer drift into the middle of the screen while scrolling, especially after the keyboard was open. The page now scrolls in its own area.

## [1.0.0-alpha.1] – 2026-12-14
First public test version.
### Added
- README in English and German with screenshots, and the AGPL-3.0 licence.
### Changed
- Workout: the exercise note is always visible under the exercise name; tap it to add or edit a note. It is no longer in the ⋯ menu.
- Workout: the line with target and rest time is gone; a weight suggestion still appears there when there is one.

## [0.21.1] – 2026-12-14
### Fixed
- English: in Progress › All exercises, the summary lines for time, carry and bodyweight exercises (including assisted and weighted) are now translated too.

## [0.21.0] – 2026-12-14
### Changed
- Standard plans: every exercise has a muscle group, better alternatives per block, separate biceps and triceps blocks, “Full body A/B”.
- The plan preview lists the exercises of each block.
- “Use this plan” takes you straight to the Training tab.
- Workout: the block name shows only if it differs from the exercise, ⇄ swaps, the title opens history and records.
- English: “Finish” ends a workout, the rest timer shows “OK” when it runs out, records are fully translated.
### Added
- “Same as last time” picks last time’s exercises for all open blocks in one tap.
### Notes
- Muscle groups you have already set are kept.

## [0.20.0] – 2026-12-13
### Added
- The app follows the device language: German if it is set to German, English for any other language.
  This covers all screens, help, the AI template and the standard plans.
- `?lang=de` or `?lang=en` in the URL forces a language (for testing).
- In English, warm-up sets are marked “W” and weights use a decimal point.
### Notes
- Your saved data (exercise, block and plan names) stays as you typed it.

## [0.19.0] – 2026-12-13
- New sheet “New plan” with three main options (transfer, let the AI create one, standard plan) plus “Create it yourself” and “Paste a shared plan”.
- “Create it yourself” only creates the plan when the first training day is saved.

## [0.18.0] – 2026-12-13
- “Grundplan” renamed to “Standardplan”.
- Hint “Tap the exercise …” above the first open block; help entry on sets (A / adaptive).

## [0.17.0] – 2026-12-13
- Wording: plan › training day › block › exercise.
- Home screen with “Create plan” and three loadable standard plans.
- Questionnaire asks for the split (AI decides, full body, upper/lower, push/pull/legs, by muscle group).
- AI template follows the ACSM 2026 guidelines (each muscle ≥ 2× per week, about 10 sets per muscle per week).
- Undo after import only if nothing changed in between.

## [0.16.2] – 2026-12-13
- Plan label no longer overlaps the plan name on iOS.
- Hint on how to get back from the in-app browser; link for the installed ChatGPT app.

## [0.16.0] – 2026-12-13
- Guided AI import: “Do you already have a plan?”, questionnaire for new plans, ChatGPT link, photo or screenshot hint,
  resume after returning, paste button, tolerant reading of AI answers, way out to type the plan yourself.

## [0.15.0] – 2026-12-13
- “+ New exercise” at the top of the exercise picker; swap icon ⇄ in training.

## [0.14.0] – 2026-12-13
- Backup contains all profiles; restoring shows a preview first; “Restore all profiles”.
- Time exercises: fixes for default sets.

## [0.13.0] – 2026-12-13
- “?” next to the settings with a short guide; flatter plan switcher.

## [0.12.0] – 2026-12-13
- Finishing a workout saves entered sets; grey suggestions only on request; warning for sets without reps.
- Zoom disabled, inputs ≥ 16 px.

## [0.11.0] – 2026-12-12
- Muscle groups per exercise (suggestion or AI, always confirmed), cascading delete, three-step import, ⋯ menus.

## [0.10.0] – 2026-12-12
- Import matches exercises to existing ones (aliases), AI template lists your exercises, merge exercises, delete profile.

## [0.9.0] – 2026-12-12
- Programs (now: plans), block editor, exchange format “krafttracker-plaene” v1 with AI template.

## [0.1.0 – 0.8.0] – 2026-12-12
- First versions: plans with blocks and alternative exercises, warm-up and work sets, set types
  (reps, reps + kg, assisted/added weight, adaptive, time), note per set, rest timer, history and records,
  local storage with profiles and backup, installable as a home-screen app.
