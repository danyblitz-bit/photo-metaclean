# Photo MetaClean

Remove sensitive metadata from JPEG and PNG images before you share them. One command, three modes.

## Why

Every photo taken with a smartphone quietly carries **GPS coordinates, camera model, software and exact timestamps** in EXIF. When you email it, upload it to a client portal, or post it publicly, that data travels with the file — a geotag can reveal your home, your office, or a private shoot location. Photo MetaClean strips it at the byte level: no re-encode, no quality loss, no cloud upload.

## Install & Run

`pip install photo-metaclean` — zero dependencies, Python standard library only.

```bash
# Inspect what's hidden in an image
photometaclean photo.jpg

# See the full metadata list (GPS, camera, timestamps)
photometaclean photo.jpg --verbose

# Write a sanitized copy
photometaclean photo.jpg --clean
# -> photo_clean.jpg

# Overwrite the original
photometaclean photo.jpg --in-place

# Verify the tool works on your machine
photometaclean --self-check
```

Works with multiple files at once: `photometaclean *.jpg --clean`.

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

The current source keeps JPEG Orientation when it can be read. An orientation-only EXIF block may remain. PNG eXIf is dropped, so check the display orientation. Unknown formats, embedded data and visible content are outside the privacy check.

Use a copy first. An existing output copy is protected from replacement. A nonzero exit indicates a failed or skipped file. Installed releases can differ from this source.

## Support the Project

Photo MetaClean is free and open source. Like it?

- [Get your site audited — €49](https://danyblitz.gumroad.com/l/jsuyla) — I run the audit and send you the fixes
- [Buy me a coffee](https://danyblitz.gumroad.com/l/hrvpiu) — one-time support

## Report a bug

[Open an issue](https://github.com/danyblitz-bit/photo-metaclean/issues/new/choose) with your version, operating system, reproduction steps and the expected and actual results. Use a synthetic example. Keep personal files, configurations, tokens and sensitive logs out of public reports.

## License

MIT