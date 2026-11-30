#!/usr/bin/env python3
"""Restore a masked, opaque, single-color plane in a static 8-bit PNG."""
import argparse
from pathlib import Path
import struct

from PIL import Image, PngImagePlugin


def read_png(path, modes, depths):
    with path.open("rb") as stream:
        header = stream.read(26)
        stream.seek(0)
        with Image.open(stream) as image:
            if (image.format != "PNG" or image.mode not in modes
                    or image.n_frames != 1 or header[24] not in depths):
                raise ValueError(f"Unsupported PNG format for {path.name}")
            if "transparency" in image.info:
                raise ValueError("Convert color-key transparency to explicit RGBA first")
            return image.copy()


def png_options(image):
    info = image.info
    color = PngImagePlugin.PngInfo()
    if "gamma" in info:
        color.add(b"gAMA", struct.pack(">I", round(info["gamma"] * 100000)))
    if "srgb" in info:
        color.add(b"sRGB", bytes([info["srgb"]]))
    if "chromaticity" in info:
        values = (round(value * 100000) for value in info["chromaticity"])
        color.add(b"cHRM", struct.pack(">8I", *values))
    options = {key: info[key] for key in ("dpi", "icc_profile", "exif") if key in info}
    return dict(options, pnginfo=color)


def repair(source_path, mask_path, output_path, sample):
    if output_path.suffix.lower() != ".png":
        raise ValueError("Choose a new .png output file")
    source = read_png(source_path, {"RGB", "RGBA"}, {8})
    mask = read_png(mask_path, {"1", "L"}, {1, 8}).convert("L")
    if source.size != mask.size:
        raise ValueError("Source and mask must have the same dimensions")
    colors = {value for count, value in mask.getcolors()}
    if 255 not in colors or not colors <= {0, 255}:
        raise ValueError("Use a binary mask with at least one white repair pixel")
    x, y = sample
    if not (0 <= x < source.width and 0 <= y < source.height):
        raise ValueError("The sample must be inside the source image")
    if mask.getpixel((x, y)):
        raise ValueError("Choose a clean sample outside the white repair mask")

    color = source.getpixel((x, y))
    if source.mode == "RGBA":
        alpha = source.getchannel("A")
        if color[3] != 255 or any(alpha.histogram(mask)[:255]):
            raise ValueError("The sample and masked pixels must all be fully opaque")
    source.paste(color, (0, 0, source.width, source.height), mask)

    with output_path.open("xb") as stream:
        try:
            source.save(stream, format="PNG", **png_options(source))
        except BaseException:
            stream.close()
            output_path.unlink(missing_ok=True)
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("mask", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--sample", type=int, nargs=2, metavar=("X", "Y"), required=True)
    args = parser.parse_args()
    try:
        repair(args.source, args.mask, args.output, args.sample)
    except (ValueError, OSError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")


if __name__ == "__main__":
    main()
