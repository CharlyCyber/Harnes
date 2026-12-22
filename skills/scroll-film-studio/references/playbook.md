# The Scroll-Film Playbook (Lane B — cinematic footage)

Hard-won rules for making the whole page one continuous Higgsfield film. These are a
floor, not a ceiling — break them knowingly, never by accident.

## 1. Footage-first law
The film is the source of truth; the website is a player. Design the camera arc first
(one continuous journey, ~5 chapters), then build the page around whatever footage
actually comes back. Never storyboard the site and force footage to match — footage
drifts, copy is cheap to move.

## 2. Chaining law (flawless joins)
Each clip's `--start-image` is the **ffmpeg-extracted literal last frame** of the previous
clip — not a lookalike keyframe, the actual pixels:

```bash
ffmpeg -sseof -0.05 -i clipN.mp4 -update 1 -q:v 1 clipN-last.png
higgsfield generate create seedance_2_0 --prompt "..." \
  --start-image clipN-last.png --duration 5 --resolution 1080p \
  --mode std --generate-audio false
```

Only the opening keyframe (Nano Banana Pro) starts the chain; every later start-image is a
real last frame. Keep one continuous camera direction (always descending / always pushing
in) — reversals read as cuts. Uniform clip length = constant scrub speed.

## 3. The junction gate (measured, never eyeballed)
```bash
ffmpeg -i A-last.png -i B-first.png -lavfi ssim -f null - 2>&1 | grep All
```
- **≥ 0.88 pass** · 0.80–0.88 watch it in motion · a true fail is **structural**.
- SSIM under-reads on stochastic texture (clouds ~0.66, embers ~0.72, liquid caustics
  ~0.60 can all be seamless). The number says *where* to look; the side-by-side decides.
- The #1 real failure is **grade/geometry drift** (an invented sunrise, a new horizon).
  Fix by regenerating with: *"Continue the exact same shot from the reference frame,
  identical framing, identical colour grade. Do not change the colour grade."*
- **Dissolves/crossfades over a bad junction are forbidden** — the scrub lets the user
  park on the seam, which exposes the mask instantly. Fix the join, don't hide it.

## 4. Billing truths (verify by balance delta, not docs)
- `--generate-audio false` is *the* cost lever — audio ON silently ~3×'s the bill.
- Measured price ladder per 5s clip (confirm with `higgsfield generate cost`):
  1080p/std ≈ 45 · 720p/std ≈ 22.5 · 720p/fast ≈ 17.5 · 480p/fast ≈ 7.5. 10s = 2×5s.
- **Draft the whole chain at 480p/fast to validate, then re-run approved prompts at
  1080p.** A regen at draft tier costs a fraction of a full one.
- ~15% of jobs fail server-side with no reason and don't bill — just retry the same call.

## 5. Assembly
- Concat dropping the duplicate junction frame (`select='gte(n,1)'` on clips 2+), and
  **always `-fps_mode vfr`** on the master encode — default CFR sync pads ~5 dup frames per
  junction = frozen scrub zones.
- Extract every 2nd frame to ~300 JPEGs at ~1280px, `-q:v 4`. (Dark, grainy footage nearly
  doubles JPEG bytes — 1280/q4 keeps the payload light without visible loss at cover-fit.)
- Sample the final frame's edge colour → the seam hex for the film→content handoff.

`scripts/chain-step.sh` and `scripts/assemble.sh` do all of this.

## 5b. Client-shot footage — when the business brings its own walkthrough

Lane B usually generates the film. For a physical place the client may already have (or
can shoot) the walk itself — a phone video is enough if it is **one steady forward move
with no cuts**. Specs that make it scrubbable:

- Trim to the best **4–8 seconds**: start outside or at the door, end on the spot that
  sells the place.
- Export H.264, 1920×1080, 25 or 30 fps, **no audio**. ~100–200 frames is ideal — every
  frame is decoded in the browser, so a 30-second film is too heavy.
- The poster is the film's **first frame** (`ffmpeg -i walk.mp4 -frames:v 1 -q:v 2 poster.jpg`,
  WebP at ~1920px wide if available), or the picture jumps when the film takes over.
- Shaky footage: ask for a retake or stabilise it first. A shaky scrub feels broken.
- Keep the film as the camera made it — **do not re-encode** unless the size is
  unusable; recompression softens it and can shift frames away from the stills they
  must match.
- The client's photos become the stops' stills, the story picture and the service cards.

If the client has no footage and no generation engine, write a **shot list** instead:
one line per still and one per clip, in order, ready to shoot or paste into their tools.

## 5c. Stand-in media — honest previews when there is no film yet

A working preview today beats a dead page — but a stand-in is another business's media,
so handle it honestly:

- Build with a reference film (see the archetype index below; the six reference sites
  are MIT, media included) **labelled on screen** (e.g. a small "Stand-in film" tag).
  You may borrow a film whose *space* is closer to the user's than the layout's.
- Every other picture slot: never use the reference's photos where they contradict the
  user's trade (a shave photo on a coffee site). Use a plain tone panel or gradient the
  same size, with a short label of what belongs there.
- Always include the **shot list** in the hand-over, and keep `assets/CREDITS.txt`
  naming the source repo and licence.
- Never invent facts about a real business (prices, address, hours, reviews): use
  clearly marked `[placeholders]` on the page and list them in the hand-over. The last
  stop's button must do something real (booking link, `mailto:`, phone, a form that
  actually posts) — never a fake "You're booked" confirmation. A form that sends
  nothing must say it is a preview.
- If you *can* generate media: stills first (one per stop, same lens/light/time of day,
  ~16:9), then image-to-video clips that start on still *k* and end on still *k+1*,
  checked at the joins. Video generation costs the user real credits — ask before
  running it; if you cannot ask, don't.

## 6. The scrub engine (why it's jank-free)
- **Canvas + pre-extracted JPEGs**, never `<video currentTime>` scrubbing (seek stutter).
- **ImageBitmap sliding window**: `drawImage(HTMLImageElement)` forces a *synchronous* JPEG
  decode on first paint (and after cache eviction) — that decode spike *is* the frame-by-
  frame jank. `createImageBitmap` decodes off-thread; keep a window of decoded bitmaps
  around the playhead (±18 ahead, evict/close beyond ±28) so every draw is a pure GPU blit.
- Lerp the frame index (`current += (target-current)*0.14`) for butter. Cap DPR at ~1.5.
- Lenis smooth scroll; a concurrency-capped image pump; `nearestFrame()` fallback so a
  missing frame never blanks the canvas.
- **Measure jank with rAF deltas (p95/max), not average fps.** Target max < 50ms.
- **One alternative frame source**: runtime WebCodecs decode of a single MP4 (worker + mp4box + `VideoDecoder`, ~36-bitmap window, two-frame blend, poster fallback). Only when the deliverable must stay one MP4; the pre-extracted path above remains the default. See `references/engine.md` §Alternative scrub source.

## 7. Chrome, seam, and the ambient layer
- **Adaptive header**: sample the drawn frame's top strip luminance (~every 180ms) → toggle
  a `.on-light` class. Fixed chrome over changing film can't be one hard-coded colour.
- **Seamless handoff**: start the next section's background gradient at the *sampled* final-
  frame colour. No visible line between film and content.
- **Ambient hero layer** (optional, free): sprite-based canvas particles themed to the world
  (snow glisten, gold pollen) over the static first frame, fading out across the first ~7%
  of scroll — the hero feels alive before the scrub starts. Use one offscreen radial-gradient
  sprite + `drawImage` per particle (never `shadowBlur`); stop rendering entirely at alpha 0.
- Film grain + vignette sell the "one shot" feel; fade both out with the handoff.

## 8. Verification harness
Host preview panes throttle hidden tabs (rAF freezes → stale screenshots). The reliable path:
puppeteer-core + system Chrome + a page dev-contract:
- `?jump=<scrollY>` → land pre-scrolled and force-settle all scroll state.
- `window.__ready = true` only after frames are decoded and settled.
- Capture: `goto → waitForFunction(__ready) → wait ~1200ms → screenshot`. Shoot every beat
  position *and* every junction. Hide any cursor-follower until first real mousemove or it
  photobombs captures at 0,0.

`scripts/verify.js` does capture + jank-test.

## 10. Archetype index — closed patterns for physical places (external references)

When the brief is a *place* (shop, café, gym, hotel, gallery…) rather than a brand
world, six finished MIT sites from `Motionsites-AI/walk-in-skill` @ `cdcd866c` are a
useful pattern catalogue. **Pick by the walk, not the industry**, and treat each as a
reference to design from — not a template to copy: this studio still builds from
scratch per brand (see §1). Sites/prompts live upstream; nothing is vendored here.

| Archetype (upstream repo) | The walk | Pick it for |
|---|---|---|
| [barbershop-walk-in](https://github.com/Motionsites-AI/barbershop-walk-in) | One scrubbed film street → door → chair, then a landing page slides over it | The safest default for most local businesses: salons, clinics, studios, cafés, shops, anything with bookings or a price list |
| [gym-flythrough](https://github.com/Motionsites-AI/gym-flythrough) | One film flies down a room, holds while plan cards appear, rises overhead; one time value drives everything | One big room with a few offers to show inside it: gyms, venues, offices, showrooms |
| [alpine-tower-ride](https://github.com/Motionsites-AI/alpine-tower-ride) | Several stops (stills) joined by short flight clips; counter and labels follow the ride | Buildings, hotels, real estate — anything with floors or distinct spaces |
| [chaverse-tea-house](https://github.com/Motionsites-AI/chaverse-tea-house) | A short film plays once on load, walks in, lands on a product switcher; no scroll scrubbing | The lightest build; places/brands with a few signature products |
| [ghost-gallery](https://github.com/Motionsites-AI/ghost-gallery) | A real three.js curved room walked by scroll/drag; click an item to open it | Galleries, print shops, portfolios, small stores with ~6–20 items; needs only item pictures, no film |
| [bakery-tour](https://github.com/Motionsites-AI/bakery-tour) | Free movement between rooms with a minimap and live switches that change the scene | When the place itself is the product and the user wants an interactive tour; the most work |

Tie-breaks: bookings/price list → barbershop-walk-in; a few signature products →
chaverse-tea-house; nothing fits → barbershop-walk-in. In this studio the choice still
goes through STEP 1 (2–3 named concepts pitched to the user) — the archetype is
evidence for the pitch, not a shortcut around it.

## 9. Governance
Design taste and design code are done by the Claude model only. Mechanical steps (ffmpeg,
SSIM, puppeteer, vercel) are pure code — no model. Quote credits before spending; show the
receipt after. One continuous shot, one world per brand.
