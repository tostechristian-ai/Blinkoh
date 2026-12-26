from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "www"
ASSETS = ROOT / "assets"
ICON = WEB / "icon.png"
BANNER = WEB / "banner.png"
BACKGROUND = "#020617"


def main():
    with Image.open(ICON) as source:
        icon = source.convert("RGBA")
        if icon.width != icon.height:
            raise ValueError(f"The Android app icon must be square, got {icon.size}")
        if icon.width < 1024:
            raise ValueError(f"The Android app icon must be at least 1024x1024, got {icon.size}")

        ASSETS.mkdir(exist_ok=True)
        icon.save(ASSETS / "icon-only.png", format="PNG")
        icon.save(ASSETS / "icon-foreground.png", format="PNG")
        Image.new("RGBA", icon.size, BACKGROUND).save(
            ASSETS / "icon-background.png", format="PNG"
        )

    with Image.open(BANNER) as source:
        banner = source.convert("RGBA")
        side = max(2732, banner.width, banner.height)
        scale = side / max(banner.width, banner.height)
        resized = banner.resize(
            (round(banner.width * scale), round(banner.height * scale)),
            Image.Resampling.LANCZOS,
        )
        splash = Image.new("RGBA", (side, side), BACKGROUND)
        splash.alpha_composite(
            resized,
            ((side - resized.width) // 2, (side - resized.height) // 2),
        )
        splash.save(ASSETS / "splash.png", format="PNG")
        splash.save(ASSETS / "splash-dark.png", format="PNG")


if __name__ == "__main__":
    main()
