# Production Workflow

## Per-episode pipeline
1. Lock the script and continuity notes before generating shots.
2. Create and approve character/location reference frames (Aarav, landlord, corridor, Door 13).
3. Break the screenplay into 4–8 second shots; keep a shot list with prompt, reference frame, aspect ratio and status.
4. Generate visuals using one consistent model/style per sequence. Check tool pricing and free limits before every render; do not submit paid generations without user approval.
5. Generate Hindi narration/dialogue separately with a verified Hindi voice. Keep a voice reference/preset for consistency. Do not assume a video model supports Hindi speech unless documented.
6. Assemble shots in Python or a video editor; add licensed/original ambience and music.
7. Add English subtitles from the approved transcript; proofread names, timing and line breaks.
8. Export a 16:9 master for long-form YouTube and 9:16 teasers/cutdowns for Shorts and Reels.
9. Review the entire export for audio sync, continuity, subtitle safety margins, quality and watermark before publishing.
10. Save final script, shot list, subtitle file, metadata and production notes in GitHub. Store large rendered media externally; GitHub is for source and project notes, not large video hosting.

## Episode tracker
| Part | Title | Script | Visuals | Voice | Edit | Published |
|---|---|---|---|---|---|---|
| 1 | नया मकान और पहली आवाज़ | Draft | Pending | Pending | Pending | No |
| 2 | आधी रात का फोन | Outline | Pending | Pending | Pending | No |
| 3 | दीवार के पीछे | Outline | Pending | Pending | Pending | No |
| 4 | तस्वीर में अपना चेहरा | Outline | Pending | Pending | Pending | No |
| 5 | मकान मालिक का झूठ | Outline | Pending | Pending | Pending | No |
| 6 | कमरे के अंदर कौन है? | Outline | Pending | Pending | Pending | No |
| 7 | तेरह साल पुरानी सच्चाई | Outline | Pending | Pending | Pending | No |
| 8 | आखिरी दरवाज़ा | Outline | Pending | Pending | Pending | No |

## Important
GitHub commits scripts and production files. Python can help automate assembly and subtitle generation, but video rendering, voice generation, and social uploads require separate tools/services and permissions.