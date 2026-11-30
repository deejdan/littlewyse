---
name: littlewyse-illustrate
description: Generate or revise Littlewyse character art, story scenes, cover illustrations, and activity artwork using image generation with the canonical character studies as visual inputs.
---

# Littlewyse Illustrate

Use image generation for new Littlewyse illustrations. Start with the [illustration instructions](../../../creative/illustrations/AGENTS.md), the [brand illustration direction](../../../brand/guidelines/index.html#illustration-direction), and the approved page blueprint or standalone brief. Define the story beat, action, emotion, viewpoint, composition, and intended placement before choosing references.

## Reference and generate

1. Select inputs from the [visual reference index](../../../creative/illustrations/imagegen-reference/README.md). For each established character in the scene, attach their individual study. Add the lineup when staging the children together. For full-color story scenes and covers, attach [Liam’s joyful morning](../../../creative/illustrations/imagegen-reference/liams-joyful-morning.png) (Visual Reference, p. 9) as the background style input. For coloring and tracing pages, select the corresponding activity sample. In a revision, attach the selected image as the edit target and keep the relevant studies and style reference attached.
2. Use the host's ImageGen workflow. Pass the selected PNGs as actual visual inputs to the generator. Use direct file attachments where supported or the host's supported image-context mechanism. If you cannot supply the relevant studies to the generator, report the limitation and preserve the scene brief and selected references for handoff.
3. Name each input's role in the prompt. Use the individual studies for identity, including face shape, hairstyle, proportions, wardrobe and signature details. Specify the requested pose, expression, setting, and viewpoint separately. Use the lineup for staging, with its relative heights treated as provisional. Use story and activity samples for finish and layout cues. Generate the requested scene as a single illustration and reserve space for separately typeset text where the layout calls for it.

## Full-color backgrounds

Use the [approved v9 visual reference](../../../products/learning-materials/workspace/liams-big-little-adventure/a3-imagegen-proof/liams-big-little-adventure-a3-proof-v9.pdf) to review finished composition and art-to-type placement. PDF side 1 right shows the cover, and side 3 right shows a story page with copy set into the wall. Render and crop the relevant panel if it will serve as a layout reference in ImageGen. Label its role as composition and reserve the individual studies for character identity.

Match the guide’s broad, overlapping shapes and mostly flat color fills. In the morning scene, the pale wall, angular plane of light, window frame, blue sky and rounded shrubs read as distinct shapes. Carry that treatment into the requested setting. In a forest scene, for example, use a simple sky field, distant tree silhouettes, a clearly defined path and a few large foreground leaves.

Name the actual foreground, middle ground and distance shapes in the prompt. Create depth through overlap, scale and shifts in color value. Keep edges clean, texture subtle and the copy area quiet. Keep blended lighting, painterly brushwork, haze and modeled shadows out of the background. For a background-only revision, preserve the characters’ faces, clothing, poses and placement, along with the space reserved for text.

Plan scene-led art to reach the page edges, with room around the focal action for trim and separately set copy. Generate a facing scene as one continuous illustration. Use the current edition's neighboring art as visual input for recurring settings, props and animals. Draw activity targets as part of the same scene, with consistent shape language, scale, perspective and ground contact. When exact placement needs compositing, use matching current-edition artwork and check the finished result against the activity.

Plan the reading area before generating cover or story art. Estimate space from the approved copy at its intended size and line breaks. Give ImageGen the approximate position and proportions of that area and attach the appropriate [lettering and placement example](../../../creative/illustrations/imagegen-reference/README.md#lettering-and-placement-examples). Compose an existing scene plane such as a wall, sky, or open ground as a light, low-detail field behind the text. Let a subtle fade blend into the surrounding surface where contrast needs help. Keep faces, gestures, props, and hard edges clear of that field. Generate the art without lettering and set the actual copy in layout.

## Verify and deliver

- Compare the result side by side with the individual studies. Check age cues, facial features, hair, skin tone, proportions, signature details and intended wardrobe. Across a sequence, check continuity alongside the neighboring selected images. Correct specific drift with a targeted revision using the canonical studies again.
- Compare full-color backgrounds side by side with the style reference at page size. Check that the layers read through their shapes and overlaps, the character remains the focal point, and the area for copy stays quiet. If the background drifts toward a painted or rendered look, revise that area using the style reference again.
- Place the actual copy over the generated reading area before accepting the art. Check line breaks, contrast, and the distance from nearby details. If the art competes with the text, edit that part of the wall, sky, or shared scene plane. Preserve the accepted illustration as the edit target when the revision is local.
- Inspect at placed size. Story art needs a readable action, expression and focal point. Coloring pages need bold contours and generous open areas. Tracing pages need readable dashed paths, solid contextual outlines, and a clear model where the activity calls for one. Work through the actual activity and use deterministic geometry when exact counts, routes, matching targets, or trace paths require it. Apply the [book production standards](../../../products/PRODUCTION_STANDARDS.md#preflight-and-review) for print work.
- Save the selected art in the product or job workspace. Record the reference filenames, final prompt, selected file, and review status in `BOOK_SPEC.md` or the job's art notes. Follow the shared library's [contribution guidance](../../../creative/illustrations/README.md#contribute-reusable-artwork) for any proposed reusable result.
