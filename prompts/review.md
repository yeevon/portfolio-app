# Recruiter review

Judge the finished site as a technical recruiter and as a front-end designer. You did not build it. Look at all four images with your image viewing tool: `shots/desktop-top.png` (first screen at 1440x900), `shots/desktop-full.png`, `shots/mobile-top.png` and `shots/mobile-full.png` (390px wide, centered on a gray background). If you cannot view images, write `blocked.json` saying so; do not guess from the code. Then read `site/index.html`, `site/styles.css`, `plan/content.json`, and `source/`.

Write `reviews/site.json`:

- `viewed`: the list of the four image paths
- `reviewed`: an object giving the SHA-256 of `site/index.html` and `site/styles.css` as they are now, keyed by path
- `glance`: an object with `who`, `role`, `availability`, `strengths`, `next_action`: what you learned from `shots/desktop-top.png` alone
- `scores`: 1 to 5 for `clarity`, `visual_quality`, `readability`, `navigation`, `mobile`
- `findings`: a list of `{"owner", "reason", "evidence"}`; empty when the site is ready

Report a finding only for a defect worth another round: a fact that `source/` does not support, something missing or broken, overlapping, clipped or misaligned elements, hard-to-read text, a first screen that fails the 20 second test, or a visibly unprofessional or unfinished area. Any score below 4 needs a finding that explains it. The owner chose the books, the years label and the jochi-loop callout, so judge only how they are presented. Do not report preferences or tiny polish. State what to change, precisely.

`owner` is `content` for wrong or badly worded content or a flawed brief, `page` for markup, `styles` for appearance and layout.
