# Log

One short entry per session. Newest at the top. Only add, never rewrite old entries.

## 2026-12-08 (4)
- Fixed: the X on the version 2 cover screenshot is a render bug, not ridges (user). Caption, alt text and `trash-holder.md` updated

## 2026-12-08 (3)
- Did: user found the chapter tabs hard to navigate. `desk-bin.html` is now one scrolling page: 6 parts with headings and a thick line between them, sidebar sticks with an "On this page" jump list, the versions table and Back to top. Removed the tabs, page turn buttons and script from that page. Old design pictures shorter (16:9)
- Next: ask if the Book Chess Board page should lose its tabs too

## 2026-12-08 (2)
- Did: user asked if the desk bin has a design brief. It didn't, so wrote `sources/desk-bin-brief.md` (same headings as the chess brief) from what the user has said, TBD for unknowns, success criteria taken from their reasons. Added chapter "2. The Brief" to `desk-bin.html` (6 boxes, 3 per row), the page now has 6 chapters

## 2026-12-08
- Decided (user): the trash holder / desk bin is now my Q2 project, a main design like the chess board. Old design wasn't good, the redesign adds a water bottle holder on the desk edge so the bottle doesn't bother writing
- Did: new page `desk-bin.html` with chapter tabs (The Problem, Old Designs, Redesign, Iteration, What's Next) and a versions table in the sidebar. Moved the trash holder and desk bin sections there from Side Projects. Added "Desk Bin" to the nav on every page, sitemap entry. Home now has "My main projects" with Q2 Desk Bin and Book Chess Board. Old version 2 next steps list dropped (out of date), new next steps: print, fit with the water bottle, use, fix
- Checked: all 5 chapters switch, 1440 and 390px on every page, no sideways scroll, all images load, no JS errors

## 2026-12-07 (10)
- Did: user said the whole Side Projects page looked scattered (Bear Fix fine). Every project now follows the desk bin pattern: main picture next to key info, a row of small pictures, lined up text. Frame: photo next to poster meaning + success, 3 small photos (added the older 2026-11-16 frame photo back), 3 boxes, back/next steps next to the restart note. Trash holder: problem and why a clamp side by side, Version 1/2/3 as 3 boxes with a picture each (added tags Dropped/Replaced/Modeled and a short v3 line linking to the desk bin), Making version 2 with 3 small photos. Sidebar now sticks while scrolling, with a thumbnail per project and Back to top. Bear Fix untouched
- Checked: 1440 and 390px on all 5 pages, no sideways scroll, all images load

## 2026-12-07 (9)
- Did: redesigned the Chinese Class Frame section the same way (user asked): frame photo smaller next to What the poster means, How we made it / How it holds together / Materials as 3 boxes in a row, sanding and back photos small side by side next to The back and Success for me. No text changed (word check)
- Checked: 1440 and 390px, no sideways scroll, all images load

## 2026-12-07 (8)
- Did: user said the desk bin section was hard to read with lots of empty space and big images, and Bear Fix looked like part of it. Redesigned it: render next to a parts table, 4 small part renders in one row, before/after and the cross section drawing side by side (click to see bigger), then What changed next to How it was modeled and Files. Thicker line and more space between projects on the page
- Checked: 1440 and 390px, no sideways scroll, all images load, no JS errors

## 2026-12-07 (7)
- Decided (user): the desk bin is Trash Holder Version 3, a full redesign, so it uses the trash holder brief and needs no new design brief. Retitled the site section "Trash Holder Version 3: Desk Bin", trash holder tag now "Redesigned as version 3", v2 marked dropped in IDEAS, notes linked

## 2026-12-07 (6)
- Did: user said delete the Python script. Removed `work/side-projects/desk-bin/bin_model.py`, its link on the Side Projects page and the mentions in `desk-bin.md` and STATE

## 2026-12-07 (5)
- Did: user said delete the CadQuery text at the bottom of the Desk Bin section and say it was modeled in Blender this time, which is why the screenshots look different. Done in their words. No desk bin design brief yet, offered to make one

## 2026-12-07 (4)
- Did: user explained the before/after: it was too expensive while designing, so they made it thinner (3 mm to 2 mm walls). Added in their words to the site and `desk-bin.md`

## 2026-12-07 (3)
- Did: user sent a proper cross section drawing with sizes, it replaced the old matplotlib cross sections on the site (old file still in `sources/images/desk-bin/`)
- Did: user said the before/after picture was glitched. Installed CadQuery, ran `bin_model.py` with 3 mm and 2 mm walls (2 mm matches `bin.stl` exactly), rendered both in three.js, whole and cut open with the wall in orange. Replaced `bin-before-after.png`

## 2026-12-07 (2)
- Did: user sent the desk bin zip (bin, clamp, screw, pad STLs, bin STEP, bin_model.py CadQuery script, before/after and cross section pictures). Saved files to `work/side-projects/desk-bin/`, pictures to `sources/images/desk-bin/`
- Did: made renders of each STL with three.js (the matplotlib ones had see through faces), wrote `work/side-projects/desk-bin.md` from the file sizes and the script, added a Desk Bin section to the Side Projects page
- Noted: main bin mesh is watertight apart from 4 stray tiny triangles. bin.stl is saved standing on its end
- Checked: 1440 and 390px, no sideways scroll, all images load, no JS errors

## 2026-12-07
- Did: saved 3 new photos: finished printed chess board folded (`sources/images/chess-board/`), finished Chinese frame front and back with black paper (`sources/images/chinese-frame/`). The sanding photo was the same one already in the repo, not added again
- Did: Book Chess Board page has a new chapter "5. Board" with the photo, plan tables (home and chess page) now say board done, pieces being modeled. Home "right now" note updated
- Did: Side Projects frame section: new main photo, "The back" part in the user's words (back filled in with acrylic because Wu Laoshi asked, black paper to make it look nice), tag is "Frame done". Brief updated
- Checked: 1440 and 390px, no sideways scroll, all images load, no JS errors
- Next: ask if the frame got oiled. User is sending files for a brand new trash thing

## 2026-11-16 (4)
- Did: the cloud stop hook kept saying "unpushed commits" because the session started on a claude/ branch. Switched to `main` and added a rule to do that every session

## 2026-11-16 (3)
- Note: user says the chess book is done and folds, only the pieces are left to model. No new photos yet, asked for them

## 2026-11-16 (2)
- Did: undid the cutting mat home page (user: looks good but doesn't match the rest). Restored the backup as `index.html`, deleted `home.css`, `home.js` and the backup file
- Did: added the Chinese class frame to the Side Projects page (in progress, "Oiling next"), with both photos and the user's wording from the brief. Added it to the home "right now" note, updated sitemap dates
- Checked: 1440 and 390px, no sideways scroll, all images load, no JS errors

## 2026-11-16
- Did: new side project, Chinese class frame (present for Wu Laoshi). Asked the user design brief questions (they asked for them) and wrote `sources/chinese-frame-brief.md` in their wording, same headings as the chess brief. Saved 2 photos to `sources/images/chinese-frame/`
- Next: oiling tomorrow, then the "Class of 2030" plaque

## 2026-11-02 (3)
- Did: user didn't like the top half: text left and picture right is too common, the 3D book animation, and too chess focused. Replaced it: giant full width headline "Things I design and make." on the cutting mat, then a row of 5 real project photos (Book Chess Board, Hinge test 1, Trash holder, Bear fix, Phone stand). Each has a yellow dimension line above it like a technical drawing, labelled with how it was made (Laser cut, Fusion 360, Blender, 3D printed). Swipe row on phones
- Did: removed all the 3D book code from `home.css` and `home.js`
- Checked: 1440, 1024 and 390px, no sideways scroll, no JS errors

## 2026-11-02 (2)
- Did: Mobbin needs a paid plan, so looked at Godly instead (now called recent.design). Picked Gregor Collienne, Harry Atkins, AREA, Silo and Mike Matas as references
- Did: "Other stuff I made" is now photos scattered like on a workbench around the heading (6 real project photos, they drift a little on scroll, a plain grid on phones). Cover prototype got a small materials list (plywood, laser cutter, living hinge, measurements TBD). Footer has a giant full width "Ryan's DT Portfolio" wordmark
- Checked: 1440px and 390px, no sideways scroll, all images load, drift off for reduced motion

## 2026-11-02
- Did: backed up the home page to `work/website-v5/index-backup-2026-11-02.html` (noindex so Google skips it)
- Did: for fun, rebuilt `index.html` with a high production look: green cutting mat hero with ruler, 3D CSS plywood book case where the board slides out and unfolds at the column 4/5 fold (button puts it back), 9 week plan as a timeline track, cover prototype photos, other projects with big photos. New `home.css` and `home.js` only used by the home page, other pages untouched. All original text kept. Checked at 1440px and 390px, dark mode, no sideways scroll, all images load, reduced motion skips the animation
- Note: Mobbin needs a paid plan, so no Mobbin references were used
- Next: user decides to keep it or go back. To go back: copy the backup over `index.html`

## 2026-10-19 (5)
- Did: added a rule to `RULES.md`: no Co-Authored-By or session lines in commit messages. Old commits keep theirs

## 2026-10-19 (4)
- Did: reworded the notes files so they no longer say "AI" or "Claude" (except the file name `CLAUDE.md`, which has to stay)

## 2026-10-19 (3)
- Did: deleted the old v2 site folder `work/website/` (user said delete). Live site is only `work/website-v5/`

## 2026-10-19 (2)
- Did: moved `CLAUDE.md`, `RULES.md`, `STATE.md`, `LOG.md` and `IDEAS.md` into `.claude/` so the repo root only shows `sources/` and `work/`. Updated the paths in `CLAUDE.md`

## 2026-10-19
- Did: searched for what makes code look generic. Live site `work/website-v5/` was already clean (no comments, emojis, dashes, gradients). Removed the last pro level CSS: `env(safe-area-inset)` padding, `text-wrap: balance`, and a reduced motion block that did nothing
- Next: ask user whether to delete the old `work/website/` folder (v2, heavy styling, still visible in the repo)

## 2026-10-17
- Did: deleted `README.md` (it was just setup notes). Nothing else referenced it

## 2026-10-14 (3)
- Did: applied the user's text edits to `work/website-v5/side-projects.html`, exactly as written (typos kept): Bear Fix intro now tells the story with Ywn, the "Next time" note is now the "If I had more time" line, and "Why a clamp" is now two bullets in their voice
- Did: Name Tag page (`past-work.html`) Chinese-style pattern line rewritten in their words
- Did: removed "at ISY, Yangon. Teacher: Mr Yetihad" from all page subtitles and "from ISY, Yangon" from the home meta descriptions. Kept the Mr Yetihad hinge pattern credit (rule)
- Did: Storage and board status is now "work in progress" on the home page and the 9 week plan. User says it is hard: the hinge has to be small while the board also has to hold pieces
- Did: deleted the "I made this site myself with HTML and CSS instead of Google Sites" paragraph from the home page
- Next: user keeps sending text edits, apply them exactly. `work/side-projects/bear-fix.md` and `trash-holder.md` still have the old wording

## 2026-10-14 (2)
- Did: user said the v2 site looks too good and reads as too polished. Made a "hand coded student" home page draft as an artifact. First draft had a checkerboard background and mini chess board logo, user said no: chess is only the current project, not the whole site. Second draft: plain grey, orange DT box logo, ruler ticks
- Did: wrote a detailed plan and prompt with the full design spec, then built the home page in a new folder `work/website-v5/` (`index.html`, `style.css`). Old site untouched and still live. Checked at 1280px and 375px, no sideways scroll, all images load
- Decided: v5 goes in its own folder, home page first, other pages only after the user approves it
- Did: user said the centered floating box looks generic. Made v5 full width: header, nav and footer span the screen, main column on the left, sidebar on the right (right now note, other projects), stacks on phones. Saved as a rule
- Did: removed the orange tilted DT logo box from the header (user: too generic). Header is now just the title and subtitle over the ruler ticks
- Did: built the other 4 v5 pages (Book Chess Board, Side Projects, Tutorials, Brainstorm) with 4 subagents in parallel, after writing the shared CSS first so they did not clash. Checked: no text lost (word diff vs old pages, only the plan's "N weeks" became week ranges), all images load, no sideways scroll at 375px, chapter tabs, Previous/Next, arrow keys and #self-eval-2 work
- Did: switched GitHub Pages to `work/website-v5` (workflow copy path). Image paths changed to `images/...` for the live build. Added meta descriptions, canonical links, Open Graph tags, `sitemap.xml`, `robots.txt`, `<time>` dates, labelled sections, the "right now" note as an aside with a heading, width/height on all images, arrows hidden from screen readers. Darkened the orange to pass contrast (4.0 to 5.3). Checked: no code comments, no em dashes, audit clean on all 5 pages (alts, headings, landmarks, ids, skip link)
- Decided: v5 is the live site, v2 look rule replaced in RULES
- Did: added the Google Search Console verification file `work/website-v5/googlebdcb4a83493c9265.html` (do not edit or delete it, Google checks it)
- Did: user said sub pages were just one long scroll. Gave them the home page's modular layout: title row, main column plus 320px sidebar, short sections side by side (`.cols`), chess Brief and What's Next as bordered boxes (`.boxes`), 9 week plan in the chess page sidebar, trash holder Testing and Next steps in the sidebar, Name Tag in the Tutorials sidebar, brainstorm photo in the sidebar. Galleries 2 per row on phones. Word diff shows no text lost, audit clean
- Did: added Bear Fix to the Side Projects page (before/after Blender screenshots, triangle counts, how I did it, STL links, credit that the model is the classmate's). Side Projects sidebar is now a list of projects with status tags
- Did: user found the text hard to read. Switched body font to Atkinson Hyperlegible Next and notes/dates to Atkinson Hyperlegible Mono (Google Fonts), headings stay Georgia. Body 17px, bigger captions and tags
- Did: put the user's first name on the site so it can be found on Google: titles "... | Ryan's DT Portfolio", header "Ryan's DT Portfolio", home description starts with "Ryan's". First name only, no full name
- Next: user reads through every page and rewrites text in their own voice. Verify in Search Console, submit sitemap, request indexing. Decide what to do with the old `work/website/`

## 2026-10-14
- Did: tried two new websites (v3 chess colours with a fold board, v4 simple green). User didn't like either. Both deleted, the bookshelf site (v2) is back in `work/website/` and the workflow publishes it again, same as before today
- Did: added trash holder Fusion screenshots (v1, the cover, the 2 screws) to `sources/images/trash-holder/`, the writeup and the Side Projects page. v1 is one clamp with a ring the bag goes through, inner ring held by supports, screw to tighten
- Next: screws designed or downloaded (credit if downloaded)? Printed yet? Then cover measurements

## 2026-10-13 (2)
- Did: redesigned the Book Chess Board web page. It was one long scroll (about 5900px), now it shows one chapter at a time with bookmark tabs: The Idea, The Brief, Hinge, Cover, What's Next. Previous/Next "turn the page" buttons, arrow keys work on the tabs, links like #self-eval-2 open the right chapter
- Did: Brief is now a grid of small cards, predesign facts are numbered cards, photos sit beside the text, self-evaluations are sticky notes, cover redesign shown as Before and After cards, small animation of the board sliding into the case. No text was removed
- Next: user checks the new page, then cover measurements

## 2026-10-13
- Did: made the whole website an editable artifact (text only edits, "Copy my edits" export) and the DT rubric an editable artifact
- Did: fixed the home page book. Hover now swings the cover open smoothly (the old idle peek animation made it snap), book bobs gently, removed the pawn from the middle
- Did: user edited index.html (chapter numbers, card text). Reordered cards to chapters 1 to 4, swapped the card list for plain links in a grid, renamed Past Work to Tutorial Projects and Brainstorm to My Brainstorming Paper (page titles and h1), nav spine for Past Work now says Tutorials
- Next: user sends rubric wording and site edits back, then apply them. Cover measurements

## 2026-10-08
- Did: website v2 redesign. Bookshelf nav (links are book spines), checkerboard strips, CSS drawn chess book on home that opens on hover, chapter cover cards, 9 week plan bar on the Book Chess Board page, paper card sections, polaroid photo galleries, side by side Brainstorm layout. Phone layout checked at 375px
- Did: fixed live site photos. Pages workflow now builds `_site` with `sources/images` copied to `images/`
- Decided: look target is "about one month of freeCodeCamp CSS", original and themed instead of bland. Replaces the "basic and a little amateur" rule
- Next: turn on GitHub Pages, add Bear Fix to Side Projects page, cover measurements

## 2026-10-02 (2)
- Did: logged helping a classmate fix a bear toy model in Blender. Before/after screenshots and both STL files saved, writeup in `work/side-projects/bear-fix.md`
- Next: add the Blender steps used and the classmate's name if they want credit. Then cover measurements

## 2026-10-02
- Did: added GitHub Actions workflow `.github/workflows/pages.yml` that publishes `work/website` to GitHub Pages on every push to `main`
- Decided: deploy with the Actions source (not "deploy from branch") because the site lives in a subfolder
- Next: set Settings > Pages > Source to GitHub Actions, check the live site, then cover measurements

## 2026-10-01
- Did: switched the repo to the project-rag layout. `context/` became `RULES.md`, `STATE.md`, `LOG.md`, `IDEAS.md`. Brief, predesign notes, brainstorm and photos moved to `sources/`. Writeups and website moved to `work/`. All links fixed
- Decided: decisions now live in LOG entries ("Decided:") and IDEAS tags, no separate decisions file
- Next: cover measurements

## 2026-09-29
- Did: Book Chess Board design story started (`work/chess-board/design-story.md`). Idea came from a TikTok of board games that fold into books. Living hinge pattern made by Mr Yetihad
- Did: wrote up past work (name tag, phone stand, iPhone dummy) and the trash holder design process (v1 to v2)
- Did: built website v1 (plain HTML/CSS/JS), not hosted yet
- Decided: website stays basic and a little amateur on purpose, accessibility done properly. Host on GitHub Pages, not Google Sites. Stop quizzing with question lists
- Next: cover measurements, board model, print trash holder parts

## 2026-09-25
- Did: turned the repo into a context system, added cover prototype and trash holder photos
- Decided: redesign. Cover is now a static case and the folding board slides in (first version was too advanced). Board gets a built-in hinge
- Decided: all commits straight to `main`, `CLAUDE.md` is protected
- Next: cover measurements

## Before 2026-09-25 (rebuilt from git history)
- Did: brainstorm (2026-08-25), design brief, predesign notes, Hinge Test 1, past project photos
- Decided: Book Chess Board as final project. Mortised hinge for a flush book spine. Fold line between columns 4 and 5
