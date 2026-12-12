# Generating the imagery with Higgsfield

Read this before any paid generation. It gives the order of work, the settings that were used, and prompt patterns. Sections marked **proven** were run on a real store build in December 2026 and are quoted from it; sections marked **pattern** follow the same rules but were not run in exactly this form, so look at the first result before making a batch.

## Rules for spending

- Model ids, parameters and prices change. Before the first run call `models_explore` for the model and the estimate tool for the exact request.
- Quote the batch, wait for the user's yes, then report credits from `transactions`, not from memory.
- One picture first, look at it, then the batch. Video: always a draft first.
- A safety or spending check that stops a batch is not an error to work around. Tell the user what was stopped and what it costs.

## Tools and settings

| Job | Tool and model | Settings that were used |
|---|---|---|
| Product pictures, people, photoshoots, edits | `generate_image`, `seedream_5_5` | `resolution: "4k"`, `aspect_ratio` per use, `background: "opaque"` or `"transparent"`, references in `medias` with role `image_references` |
| Cutouts | `remove_background` (model `image_background_remover`) | one image per call, 1 credit |
| Product turntable clip | `generate_video`, `seedance_2_5` | `mode: "omni_reference"`, `aspect_ratio: "1:1"`, `duration: 8`, `generate_audio: false`, `draft: true` first |
| Local files as references | `media_upload`, one HTTP PUT of the file to the URL it returns, then `media_confirm` | the media id goes into `medias[].value` |

Aspect ratios by use: 3:4 product card, 16:9 hero on desktop with a 3:4 or 9:16 picture for phones, 1:1 turntable, 3:4 or 9:16 on-model and lookbook. Ask only for ratios the model lists: Seedream 5.5 has no 4:5 and silently returns 3:4. "4k" is a size class, not a pixel promise (a test run got 2880x2880 for 1:1 and 2480x3312 for 3:4), so read the real size from the result before laying anything out.

## 1. Product pictures

The product must be one object across every picture. Make one **master** picture per product, get it approved, and derive everything else from it as a reference.

**If the user has good photos**: use them as they are. Cut out (section 4). Go to section 3.

**If the user has rough photos** (pattern): re-shoot with the photo as the reference.

> Product photo of the exact item from Image 1. Keep every design detail exactly as in the reference: the same shape, proportions, colours, materials, seams, print, logo and its placement. Shown alone, front view, upright, centred, the whole item in frame with a margin on every side. Pure white seamless background, soft even studio light, one faint contact shadow. No props, no hands, no text overlay, no watermark. Photorealistic, sharp, high detail.

**If there are no photos** (pattern): generate the master from a description. Describe it like a spec sheet, not like an advert: type, cut or shape, material, exact colours, every graphic and where it sits, hardware, size cues.

> Product photo of a heavyweight oversized hoodie in washed sand cotton fleece: dropped shoulders, kangaroo pocket, ribbed cuffs and hem, flat drawcords with metal tips. A small black embroidered wordmark "[NAME]" on the left chest, 6 cm wide. Presented as a ghost-mannequin garment, filled by an invisible torso, front view, upright, centred, the whole garment in frame with a margin on every side. Pure white seamless background, soft even studio light, one faint contact shadow. No person, no hanger, no props, no extra text. Photorealistic, sharp, high detail.

Then the other views, each with the approved master as Image 1:

> The exact same hoodie as Image 1, seen from directly behind. Same colour, fabric, proportions and details. The back is plain, with the hood hanging down. Same white background, light and framing.

> Macro detail of the exact same hoodie as Image 1: the embroidered wordmark on the chest and the fleece texture around it. Same colours. Shallow depth, sharp on the stitching.

Colourways: "The exact same hoodie as Image 1, changed only in colour to [colour]. Everything else identical."

For a non-clothing product replace the ghost-mannequin sentence with how it stands or lies (upright on its base, three-quarter view at 30 degrees, lying flat seen from above).

"Pure white" backgrounds often come back light grey. For pictures that sit on the page's own colour, do not fight it: cut the product out (section 4). For the turntable clip see section 5.

Check each view against the master: shape, colour, logo spelling and place. Brand text must be spelled exactly; if the model misspells it, regenerate rather than fix it by hand.

## 2. People and models

Seedream 5.5, adults only. Decide the cast first: how many people, clearly different from one another, matched to who buys. Write each person once (age range, build, hair, skin tone, expression) and reuse that description word for word.

Make a **character sheet** per person (pattern; the three-panel layout is proven):

> A three-panel fashion reference sheet of one adult woman, about 28: [her description]. Left panel: full length from the front. Centre panel: full length from directly behind. Right panel: head-and-shoulders portrait, straight on. Standing, arms at her sides, relaxed, neutral expression. She wears plain black: fitted T-shirt, straight trousers, simple shoes. Plain light-grey seamless studio backdrop, soft even light, the same in all three panels. Photorealistic fashion photography, natural skin texture, sharp focus. One person repeated in three panels; no other people, no text, no watermark.

Then dress the person in the real products (proven pattern): the sheet as Image 1, each product's master as Images 2 to 6.

> Edit Image 1. It is a three-panel reference sheet of one person. Keep the sheet exactly as it is: the same person, face, hair, body, the same three panels, poses, framing, backdrop and light. Change only what they wear.
>
> Dress them in: the hoodie from Image 2, worn [how]; the trousers from Image 3, [how]; the shoes from Image 4, fully visible.
>
> Reproduce every item with the exact colours, panels, fabric, seams, labels and logo artwork of its reference, in the same place, sharp and correctly spelled. All three panels show the same complete outfit. Nothing of the old black clothes remains.
>
> Photorealistic fashion photography, natural folds and weight, true colours, sharp focus. No added text, no watermark.

Rules: every branded or featured item on a person is a real product from the catalogue, so the page can link to it. What the catalogue does not have (trousers for a knitwear brand, shoes) is plain and unbranded, described in one neutral phrase, and never listed or linked as a product. A line-up shows different styles, not one outfit in several colours. Never give a generated person a name, a quote or a role as a customer.

For beauty and products, people appear as hands, a shoulder, a face at rest holding or using the product. Do not generate skin "results".

## 3. The product photoshoot

Every site gets one: the pictures for the hero, the story blocks, the lookbook and the product pages. These are text-and-reference pictures; no video is needed.

What to put in the request, in this order: who or what is in the picture and what they do; the product, by reference, and that it must stay exactly as it is; the place; the camera position and framing; the light; the mood in two or three plain words. Keep it short. A person does not need camera settings to get a good picture; they need a clear scene.

> The woman from Image 1 wearing the hoodie from Image 2 and the trousers from Image 3, exactly as in the references. She leans on a concrete stair rail outside a brutalist building, looking off to the left. Shot from slightly below, full length, she fills two thirds of the frame. Overcast daylight, soft shadows. Calm, a little cold. Photorealistic editorial fashion photography.

Three rules that make a set look like a real shoot rather than one picture repeated:

1. **Change the camera.** Ask for a close-up, a full-length shot, one from above, one from behind, a detail of the fabric or the pack.
2. **Change the place**, within one world: three or four locations that belong together.
3. **Change the person or the arrangement.** Different models, pairs, a still life with no person.

Plan the set against the page: one wide picture for the hero with empty space where the headline goes (say on which side), two to four for the story blocks, one or two on-model or in-use pictures per product, three to six for a lookbook. Ask for the phone crop of the hero as its own picture instead of cropping the wide one.

Check every picture: the product matches its master; hands and faces are right; no stray text or logos of other brands in the background.

## 4. Cutouts

Cards, bags, builders and anything on a coloured field need the product on transparency. Run `remove_background` on the front view (1 credit). Pale products on white are where cheap masks leave a halo: look at every cutout on each of the site's background colours and on black at 100%. Do not mirror a product to change its direction; a logo flips. Re-shoot the view.

## 5. A 360 spin (proven)

Per product that turns: a front and a back picture as references, a draft, a check, a final, then frames.

Two ways to set the references. The second came out of a later test and is the one to start with: with two plain reference images a draft made only half a turn; with the front as both first and last frame it made one clean turn.

- **Start here**: the front picture as `start_image` and as `end_image`, the back picture as the only `image_references`, and the turn spelled out against the clock in the prompt ("[0s] front. [2s] its right side. [4s] the back, matching the reference. [6s] its left side. [8s] the same front view again.").
- **Alternative**: front and back both as `image_references`, as in the request below.

A draft that shows less or more than one full turn is not usable; fix the references and the timing before paying for a final.

Draft request:

```json
{
  "model": "seedance_2_5",
  "mode": "omni_reference",
  "aspect_ratio": "1:1",
  "duration": 8,
  "generate_audio": false,
  "draft": true,
  "medias": [
    {"role": "image_references", "value": "<front picture media id>"},
    {"role": "image_references", "value": "<back picture media id>"}
  ],
  "prompt": "..."
}
```

The prompt, word for word from a run that worked; replace the description with your product's:

> E-commerce product 360-degree turntable video. @image1 shows the exact garment from the front and @image2 shows its back: an oversized heavyweight hoodie in washed ice-blue cotton fleece, kangaroo pocket, ribbed cuffs and hem, a bold navy italic wordmark printed across the chest, a small black woven neck label; the back is completely plain ice-blue with the hood hanging down. Present it as a VOLUMETRIC ghost-mannequin garment, filled by an invisible torso, sleeves gently inflated and hanging naturally, floating centred against a pure white seamless studio backdrop with soft even lighting. The garment occupies at most two-thirds of the frame width with generous margins and stays fully in frame at every angle. CAMERA LOCKED, zero camera movement, no zoom. The garment rotates smoothly around its vertical axis at PERFECTLY CONSTANT speed, exactly ONE full 360 degree revolution across the whole video, turning clockwise seen from above, starting and ending facing the camera front. All printed graphics and labels stay rigidly locked to the fabric through every angle; the back view matches @image2 exactly. Only a soft contact shadow directly beneath it. Nothing else in frame: no mannequin, no hanger, no floor line, no text, no props.

Keep in every version: a plain description of both sides naming each graphic and where it sits; camera locked; constant speed; exactly one revolution, starting and ending on the front; a size limit with margins; pure white and nothing else in frame. For a rigid object (a bottle, a speaker, a shoe) say "standing on an invisible turntable" instead of the ghost-mannequin sentence.

Check the draft: one full even turn, the back matches, nothing leaves the frame, graphics stay put. Then finalise: send the whole original request again, with `draft: true` removed, plus `draft_job_id` and `resolution` ("1080p" is sharp enough for a viewer up to about 1,000 px; "4k" leaves room for a larger one). A finalise call without the prompt and medias is refused.

Frames:

```bash
swiftc -O scripts/frames.swift -o frames && ./frames clip.mp4 work/frames
```

On a machine without Swift, any extractor that writes `f_0000.jpg`, `f_0001.jpg`, ... works, for example `ffmpeg -i clip.mp4 -q:v 2 -start_number 0 work/frames/f_%04d.jpg`.

```bash
python3 scripts/build_spin.py work/frames site/assets/spin/<product-id> 60 1000
```

It finds where the loop closes, takes 60 evenly spaced frames, flattens the backdrop to pure white, crops one square around the object so it never changes size, and writes `00.webp` to `59.webp` and `meta.json`. Look at the frames: when the clip came back with a grey floor or a reflection under the object, a patch of it survives beside the object and the crop is tight. Then either regenerate the draft with "no floor, no reflection, no shadow other than a faint contact shadow" stressed, or place the viewer on a field of the same light grey so the patch does not show. On the page: `data-spin="assets/spin/<product-id>/{i}.webp" data-frames="60"`.

A person turning on the first screen is the same idea with a 9:16 clip, the front picture as first and last frame and the back as the only reference, both on the same plain backdrop. It is the most expensive and fragile asset: two drafts per person, and cutting the person out of every frame needs a matting step that this skill does not ship. Offer it only in the Showpiece scope and say so.

## 6. Pictures for a signature scene (pattern)

Plan these with the scene chosen in `references/wow-library.md`.

- **Wipe** (two states of one thing): generate the first picture, then the second as an edit of the first so the framing is identical: "Edit Image 1. Keep the camera, framing, light and background exactly. Change only: the jacket is now unzipped and open." Closed and open, empty and full, day and night, bare and styled.
- **Exploded view**: generate the whole object, then each part alone on a transparent background, same angle and light, one request per part with the whole object as the reference. Stack them in the page; the effect moves them apart.
- **Scroll sequence that is not a spin**: one short Seedance 2.5 clip with a locked camera in which one thing happens once, at constant speed: a zip opening, a lid lifting, cream spreading, a box unpacking, a garment unfolding. Draft first. Then frames as in section 5, without `build_spin.py`: resize to at most 1,000 px, save 40 to 90 evenly spaced frames as WebP named `00.webp`, `01.webp`, …
- **Gather, deck, horizontal section, peek list**: these use the photoshoot and product pictures you already have; make sure there are enough different ones (section 3, the three rules).
- **Zoom-through**: one wide picture whose subject sits in the middle third, because the frame starts as a small window on it.

## 7. Other pictures

- **Logo and marks**: draw as SVG in code. Generated logos are sketches to redraw, not files to ship.
- **Textures and loops** (beauty, food): a macro picture of the product itself; a short loop only if the scope has video.
- **Scenes for services**: the space, tools, hands at work. Never the real team, premises or results.
- **Icons and illustrations**: inline SVG in the brand's line and colour.

## Before the pictures go on the site

Resize to what the page shows (a card rarely needs more than 1,200 px), save as WebP, keep the 4K originals outside the site folder, and name files by product id and view (`hoodie-sand-front.webp`).
