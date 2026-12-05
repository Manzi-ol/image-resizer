# Image Resizer

> Project #30 - [Manzi's 100 GitHub Projects Roadmap](https://github.com/Manzi-ol)

Resize one image or a whole folder from the command line. Keeps aspect ratio,
can convert formats, and writes a summary of what it did.

## Features

- Resize by width, height, bounding box or percentage
- Preserves aspect ratio (no stretching)
- Batch mode: process every image in a folder
- Converts between JPEG, PNG and WebP
- Adjustable JPEG/WebP quality
- Skips files that are not images
- Uses Pillow's high-quality Lanczos resampling

## Install

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate      # macOS / Linux
pip install -r requirements.txt
```

## Use it

```bash
python image_resizer.py photo.jpg --width 800 -o resized/photo.jpg
python image_resizer.py photo.jpg --percent 50 -o small.jpg
python image_resizer.py photo.jpg --width 1200 --height 1200 -o fit.jpg
python image_resizer.py ./photos --width 1080 --output-dir ./web
```

| Flag | Meaning |
|------|---------|
| `-o, --output` | Output file for a single input |
| `--output-dir` | Output folder for batch mode |
| `--width` | Target width in pixels |
| `--height` | Target height in pixels |
| `--percent` | Scale by percentage |
| `--quality` | JPEG/WebP quality, 1-100 (default: 85) |
| `--format` | Force `JPEG`, `PNG` or `WEBP` |

When both width and height are given, the image is scaled to fit inside the box
without cropping or stretching.

## Test

```bash
python -m unittest -v
```

## Layout

| File | Purpose |
|------|---------|
| `image_resizer.py` | Resize logic and CLI |
| `test_image_resizer.py` | Tests using generated images |

---

Built by [Manzi](https://github.com/Manzi-ol) - Phase 2: Real Projects.