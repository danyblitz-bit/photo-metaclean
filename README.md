# Photo MetaClean

Remove sensitive metadata from JPEG and PNG images before you share them. One command, three modes.

## Why

A smartphone photo can carry **GPS coordinates, camera model, software and exact timestamps** in EXIF. When you email it, upload it to a client portal, or post it publicly, that data travels with the file — a geotag can reveal your home, your office, or a private shoot location. Photo MetaClean strips it at the byte level: no re-encode, no quality loss, no cloud upload.

## Install and run

[Download the Windows x64 executable](https://github.com/danyblitz-bit/photo-metaclean/releases/latest/download/photo-metaclean.exe) or use [Scoop](https://github.com/danyblitz-bit/scoop-bucket). The portable file runs directly as `photo-metaclean.exe`. Package managers provide the shorter `photometaclean` command.

On macOS or Linux with [Homebrew](https://github.com/danyblitz-bit/homebrew-tap), run `brew install danyblitz-bit/tap/photo-metaclean`.

To install the Python package from [this release](https://github.com/danyblitz-bit/photo-metaclean/releases/tag/v1.1.1), run the following command in a virtual environment.

```sh
python -m pip install https://github.com/danyblitz-bit/photo-metaclean/releases/download/v1.1.1/photo_metaclean-1.1.1-py3-none-any.whl
```

### Examples

```sh
photometaclean --version

# Inspect what's hidden in an image
photometaclean photo.jpg

# Inspect the metadata detected by the tool
photometaclean photo.jpg --verbose

# Write a sanitized copy
photometaclean photo.jpg --clean
# -> photo_clean.jpg

# Overwrite the original
photometaclean photo.jpg --in-place

# Verify the tool works on your machine
photometaclean --self-check
```

Pass several paths in one command, for example `photometaclean first.jpg second.jpg --clean`.

## Options

| Flag | Description |
|------|-------------|
| `--clean` | Write cleaned copy as `<name>_clean.<ext>` |
| `--in-place` | Overwrite the original file after cleaning |
| `--verbose` | List all metadata found before cleaning |
| `--self-check` | Run a built-in correctness test |

## Why the byte-level strip

Most editors "remove metadata" by re-encoding the image — losing quality and, in some cases, leaving thumbnail or maker-note residue. Photo MetaClean rewrites the JPEG/PNG container and **drops the metadata segments themselves**:

- **JPEG**: APP1 (EXIF and XMP), APP13 (IPTC/Photoshop) and COM comments. JFIF, ICC color profile and Adobe APP14 are preserved. Pixel data (SOF/SOS/entropy) is copied byte-for-byte.
- **PNG**: `tEXt`, `zTXt`, `iTXt`, `tIME` and `eXIf` chunks removed. Image data (`IDAT`) untouched.

Photo MetaClean keeps JPEG Orientation when it can be read. An orientation-only EXIF block may remain. PNG eXIf is dropped, so check the display orientation. Unknown formats, embedded data and visible content are outside the privacy check.

Use a copy first. An existing output copy is protected from replacement. A nonzero exit indicates a failed or skipped file.

## Report a bug

[Open an issue](https://github.com/danyblitz-bit/photo-metaclean/issues/new/choose) with your version, operating system, reproduction steps and the expected and actual results. Use a synthetic example. Keep personal files, configurations, tokens and sensitive logs out of public reports.

## License

MIT
