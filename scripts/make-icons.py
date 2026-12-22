# Builds the favicon and app icons from the Instagram profile picture.
# Run: python3 scripts/make-icons.py
from pathlib import Path
from PIL import Image
root = Path(__file__).resolve().parent.parent
src = Image.open(root / "brand/logo/bryant-profile-picture.webp").convert("RGB")
w, h = src.size
out = root / "src/assets/icons"
# Large icons: the full square, exactly as on Instagram.
for size, name in [(180, "apple-touch-icon.png"), (192, "icon-192.png"), (512, "icon-512.png")]:
    src.resize((size, size), Image.LANCZOS).save(out / name, optimize=True)
# Browser tab: crop in around the wordmark so it stays legible at tiny sizes.
# The wordmark sits a little right of centre (the copyright mark), so the crop is too.
tight = src.crop((int(w * 0.13), int(h * 0.10), int(w * 0.95), int(h * 0.92)))
for size in (32, 48):
    tight.resize((size, size), Image.LANCZOS).save(out / f"favicon-{size}.png", optimize=True)
tight.resize((48, 48), Image.LANCZOS).save(root / "src/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
print("icons done")
