# Liam’s Big Little Adventure A3 art proof

## Approved v9 visual reference

The founder approved [the exact v9 PDF](liams-big-little-adventure-a3-proof-v9.pdf) on 30 November 2026 as the visual example for future Littlewyse books. The PDF contains the first twelve reader pages on six imposed A3 sides. Physical printing and fold alignment remain open.

| Look at | PDF location | What to carry forward |
| --- | --- | --- |
| Cover | Side 1 right, reader page 1 | Center the title in a quiet part of the illustration. Use the v9 hierarchy of Nunito Black title, Nunito ExtraBold callout, and Nunito SemiBold supporting copy. The deep blue and warm orange title has a white exterior outline. The activity line names the book’s real activities. |
| Story | Side 3 right, reader page 3, and side 5 right, reader page 5 | Plan a light, low-detail wall, sky, or other scene surface before generation. Set the real story as editable Fredoka in deep blue directly on that surface. Use a warm color or short yellow highlight to emphasize a key story beat. Let any necessary tint fade into the artwork. |
| Coloring | Side 4 left, reader page 4, and side 5 left, reader page 8 | Use story-appropriate color for the copy. Give children large, open shapes and visible contours for coloring. |
| Point and draw | Side 6, reader pages 6–7 | Place recognizable choices in the scene and keep the facing page’s writing or drawing space generous. |
| Seek and find | Side 3 left and side 2 right, reader pages 10–11 | Use one continuous illustration across the spread. Follow the current edition’s art for recurring animals and settings. Integrate the targets into the terrain and derive key images from the final art. Count every target after placement. |

The cover build uses vector PDF text with an exterior white edge of approximately 3.2 pt on the 61 pt top line and 4.6 pt on the 95 pt main line. These are v9 reference proportions. Adjust them for the length, size, and spacing of a new title, then review the rendered cover at thumbnail size and at print size.

## A3 arrangement

This sample covers reader pages 1–12, from the front cover through arrival at the zoo. Six landscape A3 sides make three duplex sheets. The left and right panels are paired as follows.

| PDF side | Left reader page | Right reader page |
| --- | ---: | ---: |
| 1 | 12 | 1 |
| 2 | 2 | 11 |
| 3 | 10 | 3 |
| 4 | 4 | 9 |
| 5 | 8 | 5 |
| 6 | 6 | 7 |

Print in landscape at actual size on A3, two-sided with short-edge flipping. Stack the three sheets in PDF order, nest them, and fold down the middle. Borderless printing is needed to carry the image to the physical sheet edge. The cover names coloring, tracing, seek-and-find, and drawing in the full book. Page 12 serves as the outside back of this excerpt.

## Sources and build

- The Wonder Bridge lockup and bridge mark come from the first side of the approved v9 proof. The v1–v8 proofs took them from the earlier SVG proof, `liams-big-little-adventure.pdf`, now preserved in the [SVG archive](../../../../../foundation/decisions/0008-adopt-reference-led-image-generation.md#retirement-of-the-svg-workflow). The job’s [manuscript](../manuscript.json) and [activity specification](../activity-spec.json) supply the text. The type is embedded and remains selectable.
- The built-in ImageGen tool generated the scene art from the [Littlewyse visual reference inputs](../../../../../creative/illustrations/imagegen-reference/README.md). The revised cover was checked against page 9 of the Visual Reference before the remaining art was generated. The page 9 sample guided background shapes. The individual studies guided face, hair, and outfit details.
- Reader pages 10 and 11 share a new panorama generated as one illustration with one cow, two houses, three birds, and four flowers. The build places the same scene across both pages and samples its own artwork for the picture key.
- To regenerate, run `python3 build.py <output-pdf>` from this proof folder with Pillow, pypdf and ReportLab installed. `--brand-source <pdf>` takes the marks from another PDF whose first side carries the same 570 px lockup and 128 px mark. The latest proof embeds subsets of the bundled [Fredoka](fonts/OFL-Fredoka.txt) and [Nunito](fonts/OFL-Nunito.txt) fonts under the SIL Open Font License.

## Review status

Scene-led art reaches the page edges, with local fades behind separately set text. The three coloring panels use black contours and open interiors, with blue to emphasize selected story lines. The backpack activity leaves two large empty areas for drawing. The image assets are native ImageGen resolution. The panorama is about 87 effective ppi at printed size. Physical duplex alignment, borderless printing, color on stock, and folding await a printer proof.

The fourth proof applies the founder’s lettering examples. Fredoka carries the cover and interior copy, with deep blue and selective orange and yellow emphasis. Four illustrations were revised with reading areas planned into the sky or wall. The editable manuscript sits directly over those areas. The seek-and-find spread and activity artwork carry forward.

The fifth proof sets the cover title and activity label in Inter ExtraBold, with Inter SemiBold for the series and activity list. Fredoka carries the interior copy.

The sixth proof tries Nunito ExtraBold for the title and activity label, with Nunito SemiBold for the series and activity list. Fredoka carries the interior copy.

The seventh proof uses Nunito Black (900) for both lines of the cover title. The activity label uses Nunito ExtraBold, and the series and activity list use Nunito SemiBold.

The eighth proof adds a white outline to both lines of the Nunito Black title.

The ninth proof doubles the weight of the white outline on both title lines.

## ImageGen prompts and selected files

## Art with integrated reading areas

### 01-cover-v4

[01-cover-v4.png](art/01-cover-v4.png). Image inputs in order are `01-cover.png`, `cover-lettering-example.png`, `liams-joyful-morning.png`, `liam.png`, `daddy-robert.png`.

> Edit image 1, the existing accepted art, with a narrow background-only adaptation for new print typography. Image 2 is a user-supplied reference for how the placement and brightness of the illustration’s own quiet area let typeset words sit naturally in the scene. Ignore any wording and graphic marks in image 2. Image 3 is the same-edition flat-layered art reference. Further images anchor the character identities. Preserve character traits, expression, pose, hands, garments, focal gesture, most of the art, and framing. A4 portrait, art reaches all four edges. Keep the scene backgrounds flat, with crisp, overlapping simple shapes. A very restrained, local soft brightness fade into the surrounding wall or sky is allowed to give the quiet area even contrast. Keep this quiet light area seamlessly part of the wall, sky or adjacent flat plane, with no visible box edges, panel, card, capsule, white rectangle, outline, drop shadow, pattern or framed graphic behind future text. No generated words, lettering, artboard labels, type or symbols added. Reserve an unbroken vanilla sky shape in the upper center for a large two-line title, a small brand mark over it and a short activities line under it: roughly x=0.13–0.87 and y=0.02–0.35 from the top. Keep foliage as bold edge framing, a few playful yellow sun rays at the sides of the title area only if they stay out of that safe region, and show Liam with blue magnifier, Daddy Robert, trail and gate below as in image 1.

### 03-morning-v4

[03-morning-v4.png](art/03-morning-v4.png). Image inputs in order are `03-morning.png`, `story-lettering-example.png`, `liams-joyful-morning.png`, `liam.png`.

> Edit image 1, the existing accepted art, with a narrow background-only adaptation for new print typography. Image 2 is a user-supplied reference for how the placement and brightness of the illustration’s own quiet area let typeset words sit naturally in the scene. Ignore any wording and graphic marks in image 2. Image 3 is the same-edition flat-layered art reference. Further images anchor the character identities. Preserve character traits, expression, pose, hands, garments, focal gesture, most of the art, and framing. A4 portrait, art reaches all four edges. Keep the scene backgrounds flat, with crisp, overlapping simple shapes. A very restrained, local soft brightness fade into the surrounding wall or sky is allowed to give the quiet area even contrast. Keep this quiet light area seamlessly part of the wall, sky or adjacent flat plane, with no visible box edges, panel, card, capsule, white rectangle, outline, drop shadow, pattern or framed graphic behind future text. No generated words, lettering, artboard labels, type or symbols added. Make the existing wall behind the story copy a broad very pale inviting parchment-peach above Liam. Keep x=0.13–0.84, y=0.07–0.29 from top smoothly light, near-uniform and unobstructed. Keep the window, curtain and wall details on the edges or beneath that copy area. Retain the explorer hat on the hook as in image 1, Liam’s two raised arms, blue quilt and plush lion, placement and lighting feel.

### 05-joke-v4

[05-joke-v4.png](art/05-joke-v4.png). Image inputs in order are `05-joke.png`, `story-lettering-example.png`, `liams-joyful-morning.png`, `liam.png`, `daddy-robert.png`.

> Edit image 1, the existing accepted art, with a narrow background-only adaptation for new print typography. Image 2 is a user-supplied reference for how the placement and brightness of the illustration’s own quiet area let typeset words sit naturally in the scene. Ignore any wording and graphic marks in image 2. Image 3 is the same-edition flat-layered art reference. Further images anchor the character identities. Preserve character traits, expression, pose, hands, garments, focal gesture, most of the art, and framing. A4 portrait, art reaches all four edges. Keep the scene backgrounds flat, with crisp, overlapping simple shapes. A very restrained, local soft brightness fade into the surrounding wall or sky is allowed to give the quiet area even contrast. Keep this quiet light area seamlessly part of the wall, sky or adjacent flat plane, with no visible box edges, panel, card, capsule, white rectangle, outline, drop shadow, pattern or framed graphic behind future text. No generated words, lettering, artboard labels, type or symbols added. Preserve Liam laughing and pointing and Daddy Robert waking, the bed and window. Make the existing upper wall naturally pale and low contrast over x=0.11–0.86, y=0.07–0.33 from the top, to hold four short dialogue lines. Keep the window, curtain, furniture, plants and any high-contrast edges clear of the copy area.

### 09-moo-v4

[09-moo-v4.png](art/09-moo-v4.png). Image inputs in order are `09-moo.png`, `story-lettering-example.png`, `liams-joyful-morning.png`, `liam.png`, `daddy-robert.png`.

> Edit image 1, the existing accepted art, with a narrow background-only adaptation for new print typography. Image 2 is a user-supplied reference for how the placement and brightness of the illustration’s own quiet area let typeset words sit naturally in the scene. Ignore any wording and graphic marks in image 2. Image 3 is the same-edition flat-layered art reference. Further images anchor the character identities. Preserve character traits, expression, pose, hands, garments, focal gesture, most of the art, and framing. A4 portrait, art reaches all four edges. Keep the scene backgrounds flat, with crisp, overlapping simple shapes. A very restrained, local soft brightness fade into the surrounding wall or sky is allowed to give the quiet area even contrast. Keep this quiet light area seamlessly part of the wall, sky or adjacent flat plane, with no visible box edges, panel, card, capsule, white rectangle, outline, drop shadow, pattern or framed graphic behind future text. No generated words, lettering, artboard labels, type or symbols added. Keep the warm quiet sky above the interior as a naturally pale area for the dialogue at x=0.12–0.84, y=0.06–0.30 from the top. Keep the small current-edition silhouette of the car roof just outside the copy area. Preserve the exact points of view, two safety belts, both characters making their moo sounds, and the recognizable friendly brown-and-cream cow through the window.

## Revised full-page art

### 06-pack-v2-first-pass

[06-pack-v2-first-pass.png](art/06-pack-v2-first-pass.png). Image inputs in order are `06-pack.png`, `liams-joyful-morning.png`.

> Edit the first input from square into one full-bleed A4 portrait illustration (roughly 0.707:1 width:height), with image 2 supplying background style. Input 1 is the currently approved bedroom pointing activity. Preserve all five existing objects as large, distinct and easy to see: blue water bottle, Liam's tan explorer hat with green mountain badge, green picture book, coral ball, turquoise block. Preserve their design, position relationships, and clean flat color. Reframe the existing scene for a real portrait illustration by extending the pale peach wall up, drawing a bit more floor below, and recropping the window and shelf at sides only where safe. Center the five objects around the mid-to-lower 65% and keep them all fully inside the illustration. Reserve the top 22% as simple light peach wall with one broad subtle flat daylight shape for separate print text. Use clean broad flat-colored overlapping wall, furniture, floor, rug and window greenery shapes. No canvas border, framed inset, letters, words, typography or logos.

### 06-pack-v2

[06-pack-v2.png](art/06-pack-v2.png). Image inputs in order are `06-pack-v2-first-pass.png`.

> Edit this full-page Littlewyse children's book illustration with a small architectural correction. Preserve the blue water bottle, mountain-mark explorer hat, green book, coral ball, turquoise cube, all furniture, rug, window view, color palette and composition exactly. Change the top of the scene only: draw the window’s top horizontal timber bar and top of curtain just over the existing window footprint on the left. Continue the quiet peach wall behind the title area naturally into the rest of the background at right. Remove the perfectly straight full-width artificial seam that currently cuts the top of the window and curtains and continues right across the wall at about the top 23% line. Make this feel like one seamlessly drawn room with a clean quiet space for typesetting above the picture, simple flat overlapping shapes, no text. Keep A4 portrait.

### 08-window-v2

[08-window-v2.png](art/08-window-v2.png). Image inputs in order are `08-window.png` and `liam.png`.

> Reframe image 1 as a seamless full-page A4 portrait coloring illustration for Littlewyse; image 2 is Liam's character identity only. Preserve the same scene: Liam delighted in the lower left looking from the car at the mountain, broad winding road, sun and cloud. Match the spare black outline drawing with generous open paper-white areas and the canonical mountain-mark explorer hat. Keep Liam’s complete head, smile, shoulder and both hands (if visible) clearly in the printable area, above the bottom 8%, with the mountain and road broad and easy to color. IMPORTANT COMPOSITION: the top 20% is unbroken plain white with absolutely no drawing. Begin the car-window frame below that clear text area and let it naturally run off the left and right edges of the page, with the car door or window rail naturally running to the lower edge. The image has no inset rectangular artwork edges, no line separating copy from art, no border, no typography. Aim to see more of Liam's torso and the car door than in a tight crop. 0.707:1 portrait.

### 10-11-search-v2

[10-11-search-v2.png](art/10-11-search-v2.png). Image inputs in order are `09-moo.png`, `01-cover.png`, `06-pack.png`.

> Create a fresh text-free full-bleed landscape illustration for two facing A4 portrait Littlewyse preschool book pages, 1.414:1 landscape (overall aspect 3:2 if necessary). The three actual reference images are the CURRENT edition: image 1 is the animal model (use this same friendly brown-and-cream cow from reader page 9) and valley shapes; image 2 supplies layered flat tropical silhouettes and path palette; image 3 supplies clean flat color finish. Use these references as visual art direction. One seamless coherent illustration of a Philippine valley, rendered in flat shape art with bold overlapping silhouettes, clean edges, and a warm simple palette. Overlapping fields and rounded tropical palms frame a single distinct blue-green mountain, continuous curving ochre road and single clean pale sky. Each target is drawn as part of the same foreground or middle-ground scene, with feet/foundation touching the correct hill plane and spare flat contact shadows when appropriate. Make the seated view feel like looking out at a valley. The upper 21% is pale blue/cream quiet sky for typesetting, with no objects. Keep the central 10% clear of countable objects so no target gets split by the fold. Exactly these countable things, all clearly readable at small child-friendly scale and away from top and bottom edges: LEFT HALF: one standing brown-and-cream cow below the road, one small cream farmhouse with coral roof firmly grounded above the road, one dark blue swallow in the sky at about 32% through image and 32% down, and TWO separate single coral flowers (one near lower-left, one nearer center-left). RIGHT HALF: one small cream farmhouse with coral roof firmly grounded on a field above the road, TWO dark blue swallows (one high in the sky on the right, one lower right), and TWO separate single coral flowers in the grassy foreground. TOTAL precisely 1 cow, 2 houses, 3 birds, 4 individual one-blossom flowers, distributed as specified. No other animals, other structures, decorative flower shapes, loose marks, branding, lettering, numbers, guide lines or dividing seam. Leave a calm low-detail green strip near bottom for picture key. Make it look unmistakably like one artist drew the cow, houses, fields, road and mountain together.

## First-proof art

### 01-cover

Selected file [01-cover.png](art/01-cover.png). Image inputs in order are earlier ImageGen cover edit target (`exec-0ce0008e-115c-428e-bf34-6b3e204ece60.png`), `liam.png`, `daddy-robert.png`, `liams-joyful-morning.png`.

> Background-only illustration edit for a portrait Littlewyse preschool picture-book front cover. Image 1 is the edit target: preserve both characters as closely as possible, including faces, hair, ages, expressions, clothes, colors, positions, proportions, and stride. Keep Liam in front, Robert behind, the existing zoom, both characters' clean silhouette and the blank top 29% for typography. Images 2 and 3 are canonical Liam and Robert identity studies. Image 4 (Liam’s joyful morning, visual guide page 9) is the authoritative background style: look at its sharply distinct flat colored wall, window, and outdoor shrub layers. Rebuild only the environment around the two characters as EDITORIAL FLAT SHAPE ART, with a smooth uniform pale warm-cream sky field (not paper grain), two overlapping large rounded silhouettes in light mint and light olive for distant tree masses, one clearly defined warm-sand pathway as a flat curved shape, a simplified wood entrance at right in three flat warm brown fills and simple colored mountain badge, and 4–6 large dark green foreground leaf shapes (single flat fills with at most one vein each) framing the bottom corners, two simple coral flowers. Silhouettes overlap cleanly. Depth via overlap, scale and flat value steps. Remove painterly brushwork, mottling, grain, glows, shading and tiny details from all background elements. Keep just a tiny flat contact shadow below each figure. No text anywhere, no borders. A4 portrait ratio if possible.

### 02-ownership

Selected file [02-ownership.png](art/02-ownership.png). Image inputs in order are `liams-joyful-morning.png`.

> This is a text-free Littlewyse preschool book illustration. The attached joyful morning art is the authoritative style reference for backgrounds: compose broad overlapping flat-filled silhouettes, clean edges, limited color values, warmth conveyed by angular flat light shapes and simple color choices. Depth via scale, overlap and clear hue/value steps. Keep painterly wash, paper grain, soft-focus haze, detailed texture, modeled shadows and gradients out of the surrounding environment. The chapter uses separately typeset text. Never draw text, letters, watermarks, borders or title boxes. Use the input only for flat background style. Square illustration of a sunny sunrise vignette for the ownership page: one large golden sun peeking over two broad overlapping softly rounded sage and mint hills and framed by two leafy sprigs and one small coral leaf. The sun, hills and sprigs form a compact single vignette on plain solid warm ivory #fff8e9, with no rectangle behind it. Large, simple sunny mid-century shapes and a little blank surrounding space.

### 03-morning

Selected file [03-morning.png](art/03-morning.png). Image inputs in order are `liam.png`, `liams-joyful-morning.png`.

> This is a text-free Littlewyse preschool book illustration. The attached joyful morning art is the authoritative style reference for backgrounds: compose broad overlapping flat-filled silhouettes, clean edges, limited color values, warmth conveyed by angular flat light shapes and simple color choices. Depth via scale, overlap and clear hue/value steps. Keep painterly wash, paper grain, soft-focus haze, detailed texture, modeled shadows and gradients out of the surrounding environment. The chapter uses separately typeset text. Never draw text, letters, watermarks, borders or title boxes. Image 1 is Liam's identity (round face, brown hair, big dark brown eyes, mountain-mark hat). Image 2 is the composition and background reference as well. Illustrated A4 portrait scene of Liam waking and stretching happily in his bed on a special Saturday. Liam wears cheerful short-sleeved yellow pajamas, both arms and sleeves anatomically continuous, no hat on his head; the exact canonical explorer hat hangs from a peg above the lower bed at left. A small plush lion is tucked next to him, a blue mountain-pattern quilt lays across his lap. From child-height in a three-quarter view: low cropped bedside book/table and quilt are the foreground, Liam and the headboard are the middle ground, pale apricot wall, angular plane of light, wooden right window, cream curtain, bright blue sky and clearly separated green shrub silhouettes are the background. Keep him in the middle/lower half of the page; keep top 24% calm with flat pale apricot wall, no plant, window or hat in top 24%.

### 04-sleeping

Selected file [04-sleeping.png](art/04-sleeping.png). Image inputs in order are `daddy-robert.png`, `countryside-road-trip.png`.

> This is a standalone text-free portrait white coloring illustration for Littlewyse preschoolers. Use strong smooth black contour lines, large open white interiors, economical marks, simple overlapping silhouettes, no gray shading, no hatch, no black fill except very small facial details, a clear focal point and generous white breathing room. Keep complete outer contours and key details safely inside the crop. Art only: no type, border or caption box. Image 1 is Daddy Robert’s identity: canonical simple wavy hair silhouette and adult face, sleeping with closed eyes and wearing sleep clothes, visible only above the blanket. Image 2 is the black line and open coloring style. Robert is the only character. His head sinks naturally into one big pillow and one broad blanket covers him up to his shoulders. Include a simple bed frame and one bedside table with an alarm clock for context. Angle from the front and slightly above so his face and pillow are readable. His hands are hidden under the blanket. Make the bed take most of the composition.

### 05-joke

Selected file [05-joke.png](art/05-joke.png). Image inputs in order are `liam.png`, `daddy-robert.png`, `liams-joyful-morning.png`.

> This is a text-free Littlewyse preschool book illustration. The attached joyful morning art is the authoritative style reference for backgrounds: compose broad overlapping flat-filled silhouettes, clean edges, limited color values, warmth conveyed by angular flat light shapes and simple color choices. Depth via scale, overlap and clear hue/value steps. Keep painterly wash, paper grain, soft-focus haze, detailed texture, modeled shadows and gradients out of the surrounding environment. The chapter uses separately typeset text. Never draw text, letters, watermarks, borders or title boxes. Inputs 1 and 2 identify Liam and Daddy Robert, and input 3 is the background style. Wide portrait crop, closer at child height. In Daddy's bedroom, Liam in short-sleeved sunny yellow pajamas stands beside the bed at left, laughing and pointing at Daddy in a playful reveal. Daddy Robert, in a warm simple sleep shirt under a sea-green blanket, rests against a cream pillow and peeks one eye open, with a small affectionate smile and recognizable wavy dark hair. Group both figures into the lower two-thirds so their faces are immediately readable. Foreground near edge of teal blanket overlaps the simple honey-wood bed, and the far wall is broad peach with one flat daylight shape and simple window showing two overlapping shrub silhouettes. Top 24% remains a quiet field for copy. A few confident angular or rounded shapes, all flat color.

### 06-pack

Selected file [06-pack.png](art/06-pack.png). Image inputs in order are `liam.png`, `liams-joyful-morning.png`.

> This is a text-free Littlewyse preschool book illustration. The attached joyful morning art is the authoritative style reference for backgrounds: compose broad overlapping flat-filled silhouettes, clean edges, limited color values, warmth conveyed by angular flat light shapes and simple color choices. Depth via scale, overlap and clear hue/value steps. Keep painterly wash, paper grain, soft-focus haze, detailed texture, modeled shadows and gradients out of the surrounding environment. The chapter uses separately typeset text. Never draw text, letters, watermarks, borders or title boxes. Input 1 is the explorer hat design reference only, input 2 is background style. A nearly square illustration for an I-spy point-and-choose activity taking up most of an A4 page. Bright simple child's bedroom at toy height with no people visible. Five clearly separate big recognizable objects, all fully in frame and easy for a preschooler to point to: BLUE reusable water bottle and tan mountain-mark explorer hat side by side on a low honey-wood bench, one closed picture book on a low shelf at right, one coral ball on the flat oval pale yellow rug, one turquoise toy block on the wood floor. Keep objects large, with room and visual contrast around each. Broad simple pale peach wall, window and layered distant mint shrubs, almost no other clutter. Keep image free of words.

### 07-backpack

Selected file [07-backpack.png](art/07-backpack.png). Image inputs in order are `liam.png`, `countryside-road-trip.png`.

> A single centered large preschool drawing activity illustration, full portrait composition on clean #ffffff background. Image 1 is design input for Liam’s green explorer backpack shape and signature pocket details; image 2 is for broad smooth line treatment. Redraw the backpack from the front, open, its lid lifted fully upright and its open body below, no contents at all. Extremely generous blank paper-white area inside the raised flap and the front body to draw in. Bold, smooth dry charcoal contours approximately 2pt at A4, minimal flat mint accents only on edge seams/straps if any, no dark fill across the drawing area. Show the whole bag with straps and no other scene, no texture, no instructions, no text, no border.

### 08-window

Selected file [08-window.png](art/08-window.png). Image inputs in order are `liam.png`, `countryside-road-trip.png`.

> This is a standalone text-free portrait white coloring illustration for Littlewyse preschoolers. Use strong smooth black contour lines, large open white interiors, economical marks, simple overlapping silhouettes, no gray shading, no hatch, no black fill except very small facial details, a clear focal point and generous white breathing room. Keep complete outer contours and key details safely inside the crop. Art only: no type, border or caption box. Image 1 is Liam's identity; image 2 is framing and coloring-page style. The mountain is the hero: view from inside the rear seat of a car on a drive, a gently winding broad road bends toward one large mountain and a low overlapping hill outside a large window. A small simple cloud and a sun in the open sky. Show Liam’s delighted profile at one lower corner, smaller than the countryside, in his explorer hat with mountain emblem. Frame the action with the simple silhouette of the car window. No cows or other animals on this page. Keep shapes open and easy to color.

### 09-moo

Selected file [09-moo.png](art/09-moo.png). Image inputs in order are `liam.png`, `daddy-robert.png`, `liams-joyful-morning.png`.

> This is a text-free Littlewyse preschool book illustration. The attached joyful morning art is the authoritative style reference for backgrounds: compose broad overlapping flat-filled silhouettes, clean edges, limited color values, warmth conveyed by angular flat light shapes and simple color choices. Depth via scale, overlap and clear hue/value steps. Keep painterly wash, paper grain, soft-focus haze, detailed texture, modeled shadows and gradients out of the surrounding environment. The chapter uses separately typeset text. Never draw text, letters, watermarks, borders or title boxes. Images 1 and 2 are identity for Liam in his explorer hat and Daddy Robert in olive shirt; input 3 is background style. Story beat: safely belted Liam in the back seat looks at the cow and makes a delighted round-mouth ‘moo’; Daddy Robert in the front seat replies with a small round-mouth grin, eyes on the road, one hand visible on the steering wheel. Show them from the passenger side looking into the car, viewer near the center line, with one friendly brown-and-cream cow clearly visible through the opposite side window. Make the cow and two faces easy to follow, with a calm warm vanilla area above the scene for copy, around upper 25%. Flat layered navy and pale blue car interior shapes, mint green field and two sage hills as discrete shapes beyond the glass. A4 portrait, simple and lively.

### 10-11-search, first proof

Selected file [10-11-search.png](art/10-11-search.png). Image inputs in order are `liams-joyful-morning.png`.

> This is a text-free Littlewyse preschool book illustration. The attached joyful morning art is the authoritative style reference for backgrounds: compose broad overlapping flat-filled silhouettes, clean edges, limited color values, warmth conveyed by angular flat light shapes and simple color choices. Depth via scale, overlap and clear hue/value steps. Keep painterly wash, paper grain, soft-focus haze, detailed texture, modeled shadows and gradients out of the surrounding environment. The chapter uses separately typeset text. Never draw text, letters, watermarks, borders or title boxes. One panoramic landscape, exactly 2:1 aspect ratio, to be split through the middle across facing book pages. Input is background style only. Philippine countryside in geometric flat layered shapes. Uniform pale blue sky in top third, distant broad slate-sage mountain silhouettes, two layers of lime and sage fields, a wide curving ochre road continuing uninterrupted across the exact central fold around 56% down, and a few large simplified sparse palms at the outer edges. Within the center keep areas between road and trees open. All landscape is a setting for a book’s seek-and-find targets, which will be laid on separately. No animals, cows, houses, buildings, birds, flowers, signs, isolated little marks or flower-like shapes at all. No trim marks or internal line on the center. The two halves must share one continuous panorama.

### 12-gate

Selected file [12-gate.png](art/12-gate.png). Image inputs in order are `countryside-road-trip.png`.

> This is a standalone text-free portrait white coloring illustration for Littlewyse preschoolers. Use strong smooth black contour lines, large open white interiors, economical marks, simple overlapping silhouettes, no gray shading, no hatch, no black fill except very small facial details, a clear focal point and generous white breathing room. Keep complete outer contours and key details safely inside the crop. Art only: no type, border or caption box. The reference supplies only the open coloring style. Show the friendly wooden entrance to a forest park and zoo straight ahead, large simple wooden arch with a little outline plaque bearing a three-mountain symbol and no letters. A broad path leads from the bottom toward the open entrance. One rounded leafy tree on each side, a hint of a low hillside and one cloud behind. A few broad leaves in lower corners. No visitors or animals. Keep open white areas and minimize seams and interior lines.

