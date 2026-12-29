# portfolio-app

My portfolio site, **built by AI coding agents running through [jochi-loop](https://github.com/yeevon/jochi-loop)**.

**[See the live site](https://yeevon.github.io/portfolio-app/)**

![The first screen of the site](shots/desktop-top.png)

## How it was built

I supplied the resume, the decisions and the checks. Agents wrote the content, design brief, HTML and CSS. jochi-loop started a fresh agent session for each step and moved on only when that step's check passed.

| Step | What it does | What has to pass |
| --- | --- | --- |
| `content` | An agent plans the content and design from [`source/`](source/) | Jobs, dates, skills and numbers match the sources; no phone number |
| `page` | An agent writes the HTML | All content present, valid structure, working links |
| `styles` | An agent writes the CSS, at the same time as the page | Style rules, such as no external assets |
| `shots` | A command takes desktop and mobile screenshots | Layout and text contrast |
| `review` | A fresh agent judges the screenshots as a recruiter | No open findings, or the work goes back to the step at fault |

It took four runs: one built the site, and three made small updates, such as adding my real book list and the jochi-loop note. In the fourth, the review stopped the run because the resume download still had old details, so I supplied a corrected one. Every pass is one commit, and the record is in [`.jochi/`](.jochi/progress.md).

Before publishing, I removed my phone number from the repo's history. That changed the first run's commit hashes, so the `base` hashes in its log no longer match.

## Look around

- [`site/`](site/): the finished site, plain HTML and CSS
- [`workflow.json`](workflow.json): the steps and what each may change
- [`prompts/`](prompts/) and [`checks/`](checks/): what the agents were told, and how their work was judged

To view it locally, open `site/index.html` in a browser.
