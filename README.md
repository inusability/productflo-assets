# ProductFlo.ai social assets

Public images used in ProductFlo.ai social posts (scheduled via Buffer).

## Layout

- `images/YYYY-MM-DD/` — post images (X and LinkedIn), grouped by the date they were made. LinkedIn files start with `productflo-linkedin-`.
- `images/YYYY-MM-DD/carousel-*/` — individual slides behind each LinkedIn carousel PDF (the PDF sits next to the folder).
- `linkedin/posts/` — one markdown file per LinkedIn post: date, type, persona, source draft, image/document path, alt text and the exact post text.
- `videos/reels/` — Instagram Reel videos, named by their series number (`NN-title.mp4`).
- `instagram/posts/` — one markdown file per Reel: video path, audio, caption, schedule and Buffer ID.
- `linkedin/scripts/` — the Playwright scripts that render the images (`brand_base.py` holds the shared brand styles) and the script that writes the post files.

## Re-rendering

```
cd linkedin/scripts
python3 render_week2_images.py /tmp/out   # needs playwright + Pillow and the Anton, DM Sans, Comic Relief, Anonymous Pro fonts
```
