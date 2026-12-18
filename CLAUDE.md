# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Project overview

Dan Edwards' personal site at danedwards.us: a type-led editorial portfolio. Built with Next.js 14 (App Router), React 18 and TypeScript. All pages are static. Yarn 3.6.4 is the package manager.

This repo started on 2026-11-20 as a fresh copy of the editorial redesign. The previous site, a terminal simulator, lives in the `cdanwards/terminal-site` repo. Design notes are in `plans/`, a symlink into the sibling notes folder that git does not track.

## Commands

```bash
yarn dev          # Start dev server on localhost:3000
yarn build        # Production build
yarn start        # Start production server
yarn lint         # Run ESLint (next/core-web-vitals)
```

No test framework is configured. Check changes with `yarn lint`, `npx tsc --noEmit` and `yarn build`.

## Layout of the code

- `app/layout.tsx`: root layout. Loads the fonts through `next/font` (Fraunces for display, Grenze Gotisch for blackletter accents, Instrument Sans for text, JetBrains Mono for labels) and the `#ed-ink` SVG filter that roughens static blackletter, sets site metadata and the JSON-LD `Person` block, and renders the header and colophon footer.
- `app/content.ts`: all site content as typed data. `STRENGTHS` (the home page focus list), `PROJECTS` (case studies), `MORE_PROJECTS`, `EXPERIENCE`, `EDUCATION`, `SKILLS` and `LINKS`.
- `app/vine-frame.tsx`: the ornamental frame around the home hero. One corner vine, drawn as a git graph, mirrored into four corners.
- `app/durer.tsx`: the decorative Dürer art, drawn with CSS masks in the ornament color. `Roundel` is a static knot roundel: beside Focus and Contact on the home page, at the top right of each case study (`knotFor(index)` picks a different knot per project) and on the resume. Its parent needs `ed-roundel-host`, which keeps it behind the content. `Flourish` is a corner ornament, mirrored for the other corners. Use it on diagonals around content: `DiagonalFlourishes` puts one at the top left and one at the bottom right of a block with the `ed-diag` class (the home hero lede and "Currently" paragraph, the about bio, and each case study's standfirst and closing block). The resume has none.. The about portrait has a single one, top right. Never all four corners.
- `app/page.tsx`: home. Headline, focus list, selected work, more projects, currently, contact.
- `app/work/[slug]/page.tsx`: case study pages, generated from `PROJECTS`.
- `app/about/page.tsx`: bio and headshot.
- `app/resume/page.tsx`: experience, education and skills, with a link to `public/dan-edwards-resume.pdf`.
- `app/editorial.css`: all site styling, scoped under `.ed` (set on `<body>`).
- `app/globals.css`: Tailwind base and utilities only. Tailwind is here for its reset and `sr-only`.
- `app/opengraph-image.tsx`: the social card, generated at build time.
- `public/art/durer/`: vector traces of Albrecht Dürer's six knot woodcuts (National Gallery of Art open access, public domain), one roundel and one corner ornament per knot. Each uses `fill="currentColor"`, so it takes the palette when used as a CSS mask or inline. The credit is a comment at the top of each file. `preview.html` there is the art direction page, which shows every piece in both palettes. Keep it.
- `scripts/durer-trace/`: the scripts that traced the Dürer art from the NGA scans, with a README. Use them to trace more pieces.
- `app/sitemap.ts`, `public/robots.txt`, `public/llms.txt`: discovery files. Update all three when pages are added.
- `app/llms-full.txt/route.ts`: serves `/llms-full.txt`, the whole site as markdown for AI crawlers and agents. It is generated from `content.ts`, so it needs no manual upkeep. `public/llms.txt` is the short hand-written index and links to it.

## Design rules

- Type is the artwork. Headlines are very large Fraunces with tight tracking. Labels are small uppercase mono. Keep images few and plain.
- Blackletter (Grenze Gotisch) is for names and labels of five words or fewer: the masthead, home section names, "App Store" in the headline, the work list numbers, focus titles, more projects titles, case study block headings and "Next", the case study drop cap, and the resume title, section names, company names and skill groups. Never set sentences, case study titles or body text in it, and never uppercase it.
- The home hero is the one centered, framed section. A faint paper grain covers every page.
- Roundels sit partly off the page edge and never move. Use full color only where no text crosses them; anything under text gets `opacity: 0.22`, as on phones, because bone ink on the dark theme's yellow is unreadable.
- Colors follow `prefers-color-scheme`, with two poster palettes. Light ("doom") is black ink on acid yellow, with signal red for ornament (frame, vine, drop cap box, italic focus titles, pull quotes) and cobalt (`--hot`) for the blackletter section names, "App Store" in the headline, the drop cap letter, and hover and focus. Dark ("night") is bone ink on black, with acid yellow for ornament and hot magenta for `--hot`. Red on yellow is only 3.8:1, so `--accent-bright` is for large type and ornament only. The values are CSS custom properties at the top of `editorial.css`.
- Layout is a 12-column grid (`.ed-grid`). Break it only on purpose, as the pull quote does.
- Motion is CSS only: view transitions between pages, a scroll-driven change to the home headline, and short hover transitions. All of it is switched off under `prefers-reduced-motion`.

## Conventions

- Internal links are plain `<a>` elements, never `next/link`. Cross-document view transitions need real page loads. Files that link internally carry an eslint-disable comment for `@next/next/no-html-link-for-pages` that says so.
- A project title has the same `view-transition-name` (`title-<slug>`) on the home page and on its case study, which is what makes it morph between pages.
- Career facts come from Dan's own profile documents, which live outside this repo. Check copy against them and ask Dan when something is not covered. Use career facts and public interests only, and never client names.
- Every link must work for a logged-out visitor. Never link a private repo: leave `href` out of a `MORE_PROJECTS` entry instead, and the row renders without a link.
- This repo is public. Keep private notes, paths and personal details out of code comments, docs and commit messages.
- Standing facts: the title is Staff Software Engineer at Infinite Red (since June 2025). Total experience is worded "over ten years" on this site (Dan's instruction, 2026-11-20). Wise Technologies / MyWell is described neutrally, with no logistics, healthcare or finance domain. German is parked, so it does not appear in the copy.
- Agentic engineering is a lead selling point (Dan, 2026-11-20). What is true: he designs and runs agentic workflows (specs, context files, skills, parallel agents on worktrees, automated checks) and built the workshop "The New Stack". Do not claim he builds agent orchestration infrastructure or eval frameworks, and do not name Infinite Red's internal tooling.
- Describe the Infinite Red work as product ownership (architecture, standards, releases), not as client or agency work.
- Do not invent facts about Dan's work. Unknown details go into a case study as a block with `draft: true` and a `note` saying what is missing. Draft blocks render with a wavy underline and a "Draft" margin note in `yarn dev` only. Production builds leave them out of the page and of `/llms-full.txt`.
- Resume wording in `EXPERIENCE` follows the master profile for software roles. Do not add metrics or techniques that are not in the profile.
- Page components are server components. Add `"use client"` only when a page needs browser state.
- Update the "Last edited" date in the footer colophon when content changes.
