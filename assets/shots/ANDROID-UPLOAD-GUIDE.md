# Episode 1 visual assets — Android upload guide

The episode build workflow expects these exact 12 filenames in this folder:

- shot_01.jpg — old house exterior in rain
- shot_02.jpg — Aarav arrives with suitcase
- shot_03.jpg — landlord warns Aarav
- shot_04.jpg — Aarav enters the dim corridor
- shot_05.jpg — close-up of brass room 13 plaque
- shot_06.jpg — Aarav listens at the closed door
- shot_07.jpg — Aarav hears something inside
- shot_08.jpg — frightened close-up of Aarav
- shot_09.jpg — Aarav checks his phone in the corridor
- shot_10.jpg — a strange shadow appears
- shot_11.jpg — room 13 door begins to open
- shot_12.jpg — Aarav reacts to the dark opening

## Upload from Android
1. Open the repository in Chrome or the GitHub app.
2. Open `assets/shots/`.
3. Tap Add file → Upload files.
4. Select the 12 JPG files from your phone.
5. Commit the upload to the default branch.

Keep the filenames exactly as written. The generated storyboard is a visual reference; each panel should be saved as its matching JPG before the build workflow can run.

## Important
The GitHub Actions workflow only assembles supplied still images with motion and audio. It does not generate AI footage or speech by itself. No paid generation credits are required for the FFmpeg assembly step.
