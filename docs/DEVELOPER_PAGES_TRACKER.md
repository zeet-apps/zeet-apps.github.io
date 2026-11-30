# Developer and ZeetRecall pages — 2026-10-19

| ID | Requirement / acceptance criteria | Status |
|---|---|---|
| WEB-001 | Home identifies Balaji Sivakumar as independent developer in Canada, retains all app links/contact, avoids blanket tracking claims and private identifiers. | Done |
| WEB-002 | Recall page explains current profiles, notes/tags/search, native sharing, local cleanup and ad/network limitations; keeps stable support/privacy URLs and avoids unverified store availability. | Done |
| WEB-003 | Validate HTML/links, responsive light/dark presentation; document evidence and checkpoint locally. No publication/push/store changes. | Done |

## Evidence and limits

- Python HTMLParser checks passed for both pages: one h1 each, developer identity present, every relative link resolves locally. `git diff --check` passed.
- Responsive max-width, viewport metadata, light/dark CSS retained; added email wrapping and keyboard focus outlines. No JavaScript, build tooling or analyzer/test suite exists in this static site.
- Browser visual verification remains pending: local-file URL rejected by browser policy; local server could not bind under sandbox. No workaround attempted. WEB-003 is complete for available static checks only; rendered mobile/desktop light/dark acceptance is still deferred.
- All four home app links and Recall privacy path preserved. No unverified store availability badges, government identifiers, private address or phone included. No site publication, push or store changes.
- Next: owner reviews copy; browser visual acceptance when available; publish only after explicit authorization.

## WEB-004 — Recall screenshot gallery (2026-10-19)

Requirement: show four verified current-widget scenes (Sources, Tags, Search, Notes) on the Recall home page with responsive sizing, descriptive alt text, captions and full-size links. Preserve privacy/support links. Use existing synthetic store artwork, no generation or fabricated screens. Acceptance: four images resolve and decode with correct intrinsic dimensions, optimized copies remain readable and existing URLs remain intact. Status: In progress.

WEB-004 complete: Python HTMLParser/Pillow validation passed (4 decodable 660×1434 WebP assets with alt text; every relative image/link target resolves); `git diff --check` passed. Source hashes recorded in recall/images/manifest.json. Existing verified artwork downsampled without cropping; CSS uses intrinsic aspect ratio, two desktop columns and one mobile column. Browser layout verification remains pending under the previously documented browser restriction. No store changes, push or publication in this slice.

## WEB-005 — Supported shared links and precise privacy copy

2026-10-19: Explain supported social URL sharing, recognized sources versus Other and unavailable private-post previews; remove public ad-availability sentence. Validate local HTML/links and copy against app detector and AdRequest. No push authorized in this slice. Status: In progress.

WEB-005 complete: HTML parser/local link checks and whitespace validation pass; copy verified against app source detector and empty ad requests. Removed public availability sentence; clarified automatic SDK collection versus saved-content targeting and preview network requests. Browser visual checks not rerun for text-only changes. No push or deployment.

## WEB-006 — Consistent advertising disclosure (2026-10-19)

Requirement: align Recall home/privacy statements with SDK automatic collection, distinguish saved content from preview requests, avoid claiming denial stops all collection, and remove contradictory no-third-party/no-personal-data claims. Acceptance: both pages name the same categories/purposes, preserve links, and policy covers local profiles/cleanup. Local preparation only. Status: In progress.

WEB-006 complete: compared app AdRequest fields, startup/consent code, preview fetch and current Google Android/iOS disclosure documentation (2026-10-19). Both pages disclose matching categories and purposes; policy corrects blanket non-sharing claims, adds consent limitations, developer identity, local profiles/cleanup and support email processing. HTMLParser/local link/category checks and `git diff --check` pass. No executable changes or packet capture; no assertion that SDK traffic has been measured on a physical device. Provider references: https://developers.google.com/admob/android/privacy/play-data-disclosure and https://developers.google.com/admob/ios/privacy/data-disclosure . Browser visual review remains pending. No push or publication.

## WEB-007 — iPhone/Android sharing tutorial videos

2026-10-19: Owner requested genuine sharing tutorials for website and separate store assets; Android emulator selected. Waiting for capture before adding video players (no fake/missing media). Use captions, MP4 controls, preload=none and portrait max-width; no autoplay. Separate Apple in-app-only preview from source-browser/OS sharing tutorial. Status: Pending real footage.

WEB-007 complete locally: real iPhone Safari and Android Chrome MP4 tutorials embedded with controls, playsinline, preload=none, no autoplay, captions, posters and transcripts; optional GIF download links. Visible simulator/test-ad labels; example source is Other. Two responsive columns collapse below600px. All media/link checks passed, both H.264 clips fully decode, intrinsic dimensions and15–30s tutorial durations validated. Key-frame montages visually reviewed. Website publication is authorized by the owner's request to post these tutorials; mobile store configuration remains deferred.

Publication verification: main806e1b9 deployed. HTTP200 public MP4/caption bytes match local exports. In-app browser confirmed both media readyState4, advancing time and no media errors; narrow mobile layout inspected. Final durations: iPhone17.7s,Android19.07s. Caption endpoint aligned with final duration. No mobile store/YouTube changes.

## WEB-008 / WEB-009 - Againlings pages and gallery (2026-10-24)

Requirement: `/againlings/` (home and store support URL), `/againlings/privacy/`, a landing card and a gallery of real gameplay screenshots at `/againlings/images/`. Source of truth is the app repo (`store/site`, `store/privacy`, `store/site/images`); published with `release site publish` (release-tools `site.images`), which pushes `main` from a fresh clone. Evidence: home, privacy and all 8 images return HTTP 200 (`image/webp`, 25-41 KB each), landing page links to `againlings/`, narrow-width browser view shows a two-column gallery with captions, `app-ads.txt` unchanged. Status: Done and published. This docs-only branch is local.

## WEB-013 — Public iPhone beta links (2026-11-18)

Requirement: Let iPhone testers join Ragafy, ZeetRecall and Againlings directly through public TestFlight links. Explain that no approval is needed while spots are available, and provide an email option if the beta is full or the link fails. Keep Android closed testing through the existing email and Google Play links.

- [x] Update the beta page and README, and verify the three app-to-link mappings, support email and existing Android actions.

Evidence: Python `HTMLParser` assertions passed for the three public TestFlight mappings, availability copy, email fallback, all six existing Android links and all relative paths. `git diff --check` passed. This static site has no analyzer or test suite.

Publication: `fa70409` was pushed to `main`. The live beta page returned HTTP 200 and matched the committed HTML.

## WEB-014 — Separate Android access from joining (2026-11-18)

Requirement: Each app offers a separate email step to request Android access using the tester’s Google Play email. Testers wait for confirmation before opening the Google Play test link. Both Join buttons lead to their platform’s test link. iPhone public-access and help copy continue to apply.

- [x] Update all three app cards, the Android instructions and the README. Verify the action order, email templates and store destinations.

Evidence: Python `HTMLParser` checks passed for all three request templates, their position before the Join buttons, all six existing store destinations, public iPhone access and help, and relative paths. `git diff --check` passed. This static site has no analyzer or test suite.

Publish to `main` and verify the live HTML against the commit.

## WEB-015 — Tidewatchers Android closed beta (2026-11-26)

Requirement: Show Tidewatchers in the main app grid and on the beta page. Android testers can request access, opt in and open the exact Google Play listing supplied by the owner. Use the existing Tidewatchers information and privacy URLs. Add the iOS link when the owner supplies it.

- [x] Updated the home and beta pages. Python HTMLParser and Pillow checks verified relative links, the app-grid card, the access email template, both Google Play destinations, the PNG and preservation of all existing beta links. Compared the privacy policy byte-for-byte to `origin/main`. `git diff --check` passed.
- Published as `bf19114`. The live home and beta pages, icon and privacy policy returned HTTP 200 and matched their committed copies. Add the Tidewatchers TestFlight link once available.

## WEB-016 — Tidewatchers app page (2026-11-26)

Requirement: Give visitors a fuller overview of the current Android beta with gameplay details, real screenshots and clear paths to beta access, support and privacy. Keep the app's site source and published copy aligned.

- [x] Added a responsive gameplay overview, three genuine Android beta screenshots, Android access links and the refreshed icon. Python HTMLParser and Pillow checks passed for page links, fragment targets, alt text, image dimensions and byte-for-byte canonical copies. `git diff --check` passed. Next: verify the known URLs after GitHub Pages deploys this commit.

## WEB-017 — Clear availability per platform (2026-11-28)

Requirement: The home, beta and app pages say where each app is Live, in Public beta, in Closed beta or Coming soon,
and every button works for its audience. Source requirements and the status read from the stores:
`music_learning_app/docs/P27_SITE_STATUS_TRACKER.md`.

- [x] Status labels per platform; live apps first on the home page; Ragafy Free and Full explained with the iPhone beta
  link; Android access request before joining; Play link added for Music Note Trainer; links to unlisted Play pages removed.

Evidence: `python3 scripts/check_site.py` failed first (6 of 7), then 7 passed. Local preview viewed at 375 px (light) and
1100 px (dark); no page scrolls sideways at 375 px. The Tidewatchers screenshots are from an earlier beta.

Publication: the owner approved; `4bffe0c` was pushed to `main`. GitHub Pages reported it built and all eight pages
matched the commit byte for byte.

## WEB-018 — Tidewatchers iPhone beta (2026-11-28)

Requirement (owner): offer Tidewatchers to external iPhone testers and update the pages. Build 1.1.0 (4) was
submitted to Beta App Review on 2026-11-28, so the pages say **In review** and that the invitation opens once Apple
approves. Source requirements: `tidewatchers/docs/PHASE25_TRACKER.md`.

- [x] Invitation link and review note on the home, beta and app pages; published.
- [x] After approval: change the label to **Public beta** and remove the review note.

Evidence: `python3 scripts/check_site.py` failed first (3), then 7 passed; previewed at 375 px. `ff988b4` is on `main`,
Pages reported it built and the three changed pages matched the commit.

After approval (2026-11-30): `check_site.py` changed first and failed (4), then 9 passed; previewed at 375 px.
`12e8ed3` is on `main`, Pages reported it built and the three changed pages matched the commit.

## WEB-019 — Ragafy Free live on iPhone (2026-11-30)

Requirement (owner): show the iPhone app as live, with the App Store link, on the home, beta and Ragafy pages.
Source requirement: ST-R8 in `music_learning_app/docs/P27_SITE_STATUS_TRACKER.md`.

- [ ] App Store link and **Live** status; the Full TestFlight link kept as a beta; published.

