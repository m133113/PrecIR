#!/usr/bin/env python3
"""Verify the PrecIR 2.1.1 publication bundle using only the Python stdlib.

The repository root is derived from this file, so this script can be invoked
from any working directory. Catalog SHA/screenshot placeholders and the written
major.minor version-rule discrepancy are intentional pre-publication blockers:
they are warnings while conspicuous, but malformed or silently unresolved
values are failures.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import struct
import sys
import urllib.parse
import zlib
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parent.parent
EXPECTED_VERSION = "2.1.1"
EXPECTED_SOURCE_COMMIT = "e584de8c16c28bb36a8e3d4bd1cc6d1f10f99f1a"
EXPECTED_APPLICATION_SOURCE_SHA256 = "908474a841464e11c1aea8e138b2079bb521fcb8f34d12a9a34f95fbe5a2c50c"
EXPECTED_APPLICATION_SOURCE_DIGEST_ALGORITHM = "sha256-framed-path-and-content-canonical-lf-v1"
EXPECTED_CATALOG_ORIGIN = "https://github.com/m133113/PrecIR.git"
EXPECTED_CATALOG_SUBDIR = "precir"
EXPECTED_OFFICIAL_SDK_SHA256 = "2e89e70c6b5770440cbf02f2ca01a2f8804e05ddb77f66afdd23ed2584740c7f"
EXPECTED_RELEASE_ASSETS = {
    "precir-v2.1.1-momentum-mntm-012-api87.1.fap": 44_320,
    "precir-v2.1.1-official-1.4.3-api87.1.fap": 44_320,
}
EXPECTED_FAP_API = (87 << 16) | 1
EXPECTED_FAP_TARGET = 7
EXPECTED_FAP_STACK = 8 * 1024
EXPECTED_FAP_APP_VERSION = (2 << 16) | 1
RELEASE_RELEVANT_FAP_SECTIONS = (
    ".text",
    ".rodata",
    ".ARM.exidx",
    ".fapmeta",
    ".fast.rel.text",
    ".fast.rel.rodata",
    ".fast.rel.ARM.exidx",
)


class Results:
    def __init__(self) -> None:
        self.passes = 0
        self.warnings = 0
        self.failures = 0

    def passed(self, area: str, message: str) -> None:
        self.passes += 1
        print(f"PASS [{area}] {message}")

    def warned(self, area: str, message: str) -> None:
        self.warnings += 1
        print(f"WARN [{area}] {message}")

    def failed(self, area: str, message: str) -> None:
        self.failures += 1
        print(f"FAIL [{area}] {message}")

    def finish(self) -> int:
        print()
        print(
            "SUMMARY "
            f"PASS={self.passes} WARN={self.warnings} FAIL={self.failures}"
        )
        if self.warnings:
            print("Catalog publication remains intentionally blocked until WARN items are resolved.")
        if self.failures:
            print("Publication verification failed.")
            return 1
        print("All non-blocked publication checks passed.")
        return 0


RESULTS = Results()


def relative(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def read_text(path: Path, area: str) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        RESULTS.failed(area, f"cannot read {relative(path)} as UTF-8: {exc}")
        return None


def extract(pattern: str, text: str) -> str | None:
    match = re.search(pattern, text, flags=re.IGNORECASE | re.MULTILINE)
    return match.group(1).strip() if match else None


def check_versions() -> None:
    area = "versions"
    specifications = {
        "precir/application.fam": r'^\s*fap_version\s*=\s*["\']([^"\']+)["\']\s*,?',
        "CHANGELOG.md": r"^##\s+v?(\d+\.\d+\.\d+)\b",
        "precir/changelog.md": r"^v(\d+\.\d+\.\d+):\s*$",
        "release/RELEASE_NOTES.md": r"^#\s+PrecIR\s+v?(\d+\.\d+\.\d+)\b",
    }
    versions: dict[str, str] = {}
    for name, pattern in specifications.items():
        text = read_text(ROOT / name, area)
        if text is None:
            continue
        value = extract(pattern, text)
        if value is None:
            RESULTS.failed(area, f"could not find a version in {name}")
        else:
            versions[name] = value

    if len(versions) != len(specifications):
        return
    unique = set(versions.values())
    if unique != {EXPECTED_VERSION}:
        details = ", ".join(f"{name}={value}" for name, value in versions.items())
        RESULTS.failed(
            area,
            f"publication versions must all equal {EXPECTED_VERSION}; found {details}",
        )
        return
    RESULTS.passed(area, f"all four source/release version declarations equal {EXPECTED_VERSION}")


def manifest_scalar(text: str, key: str) -> str | None:
    match = re.search(
        rf"^\s*{re.escape(key)}:\s*[\"']?([^\s\"']+)[\"']?\s*$",
        text,
        flags=re.MULTILINE,
    )
    return match.group(1) if match else None


def check_catalog_manifest() -> None:
    area = "catalog"
    path = ROOT / "catalog" / "manifest.yml"
    text = read_text(path, area)
    if text is None:
        return

    origin = manifest_scalar(text, "origin")
    subdir = manifest_scalar(text, "subdir")
    if origin == EXPECTED_CATALOG_ORIGIN and subdir == EXPECTED_CATALOG_SUBDIR:
        RESULTS.passed(area, "manifest source origin and subdir select m133113/PrecIR:precir")
    else:
        RESULTS.failed(
            area,
            "manifest source must use "
            f"origin={EXPECTED_CATALOG_ORIGIN!r}, subdir={EXPECTED_CATALOG_SUBDIR!r}; "
            f"found origin={origin!r}, subdir={subdir!r}",
        )

    catalog_version = manifest_scalar(text, "version")
    if catalog_version != EXPECTED_VERSION:
        RESULTS.failed(
            area,
            f"catalog version must match release {EXPECTED_VERSION}; found {catalog_version!r}",
        )
    else:
        RESULTS.passed(area, f"catalog skeleton matches release version {EXPECTED_VERSION}")
        RESULTS.warned(
            area,
            "official written manifest documentation says major.minor, while the current "
            "validator and live catalog accept some three-component versions; confirm the "
            "2.1.1 strategy during final bundle/reviewer validation",
        )

    commit_sha = manifest_scalar(text, "commit_sha")
    sha_is_placeholder = bool(commit_sha and "REPLACE" in commit_sha.upper())
    sha_is_final = bool(commit_sha and re.fullmatch(r"[0-9a-fA-F]{40}", commit_sha))
    blocked_markers = len(re.findall(r"(?im)^\s*#\s*BLOCKED\b", text))
    if sha_is_placeholder:
        if blocked_markers < 1:
            RESULTS.failed(area, "unresolved commit SHA is not marked with a conspicuous BLOCKED comment")
        else:
            RESULTS.warned(area, f"commit_sha is intentionally unresolved: {commit_sha}")
    elif sha_is_final:
        RESULTS.passed(area, f"catalog source uses a fixed 40-character commit SHA ({commit_sha})")
    else:
        RESULTS.failed(area, f"commit_sha must be a conspicuous REPLACE placeholder or 40 hex characters; found {commit_sha!r}")

    screenshot_match = re.search(
        r"(?ms)^screenshots:\s*\n\s*-\s*[\"']?([^\s\"']+)[\"']?\s*$",
        text,
    )
    screenshot = screenshot_match.group(1) if screenshot_match else None
    screenshot_is_placeholder = bool(screenshot and "REPLACE" in screenshot.upper())
    if screenshot_is_placeholder:
        if blocked_markers < 2:
            RESULTS.failed(area, "unresolved screenshot is not marked with its own conspicuous BLOCKED comment")
        else:
            RESULTS.warned(area, f"authentic qFlipper screenshot is intentionally unresolved: {screenshot}")
    elif screenshot:
        screenshot_path = ROOT / EXPECTED_CATALOG_SUBDIR / screenshot
        if screenshot_path.is_file():
            RESULTS.passed(area, f"catalog screenshot exists: {relative(screenshot_path)}")
        else:
            RESULTS.failed(area, f"catalog screenshot path does not exist: {relative(screenshot_path)}")
    else:
        RESULTS.failed(area, "manifest must contain exactly one initial screenshots list entry")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def elf_section(data: bytes, wanted_name: str) -> bytes:
    """Return one section from a 32-bit little-endian ELF file."""
    if len(data) < 52 or data[:4] != b"\x7fELF":
        raise ValueError("not an ELF file")
    if data[4] != 1 or data[5] != 1:
        raise ValueError("FAP must be a 32-bit little-endian ELF")
    section_offset = struct.unpack_from("<I", data, 32)[0]
    section_entry_size = struct.unpack_from("<H", data, 46)[0]
    section_count = struct.unpack_from("<H", data, 48)[0]
    string_section_index = struct.unpack_from("<H", data, 50)[0]
    if section_entry_size < 40 or not section_count or string_section_index >= section_count:
        raise ValueError("invalid ELF section table metadata")
    section_table_end = section_offset + section_entry_size * section_count
    if section_offset < 52 or section_table_end > len(data):
        raise ValueError("ELF section table is outside the file")

    headers: list[tuple[int, int, int]] = []
    for index in range(section_count):
        offset = section_offset + index * section_entry_size
        name_offset = struct.unpack_from("<I", data, offset)[0]
        payload_offset = struct.unpack_from("<I", data, offset + 16)[0]
        payload_size = struct.unpack_from("<I", data, offset + 20)[0]
        if payload_offset + payload_size > len(data):
            raise ValueError(f"ELF section {index} is outside the file")
        headers.append((name_offset, payload_offset, payload_size))

    _, strings_offset, strings_size = headers[string_section_index]
    strings = data[strings_offset : strings_offset + strings_size]
    for name_offset, payload_offset, payload_size in headers:
        if name_offset >= len(strings):
            raise ValueError("ELF section name is outside the string table")
        name_end = strings.find(b"\0", name_offset)
        if name_end < 0:
            raise ValueError("unterminated ELF section name")
        name = strings[name_offset:name_end].decode("ascii", errors="strict")
        if name == wanted_name:
            return data[payload_offset : payload_offset + payload_size]
    raise ValueError(f"missing {wanted_name} section")


def fap_metadata(path: Path) -> tuple[int, int, int, int, int, str]:
    metadata = elf_section(path.read_bytes(), ".fapmeta")
    if len(metadata) < 52:
        raise ValueError("truncated .fapmeta section")
    magic, manifest_version, api_version, hardware_target = struct.unpack_from(
        "<IIIh", metadata, 0
    )
    if magic != 0x52474448:
        raise ValueError(f"invalid manifest magic 0x{magic:08x}")
    stack_size, app_version = struct.unpack_from("<hI", metadata, 14)
    name = metadata[20:52].split(b"\0", 1)[0].decode("ascii", errors="strict")
    return manifest_version, api_version, hardware_target, stack_size, app_version, name


def application_source_digest() -> tuple[str, int]:
    """Hash build inputs with canonical LF endings for cross-platform reproducibility."""
    source_root = ROOT / "precir"
    files = sorted(
        [
            *source_root.glob("*.c"),
            *source_root.glob("*.h"),
            source_root / "application.fam",
            source_root / "images" / "precir_10px.png",
        ],
        key=lambda path: path.relative_to(ROOT).as_posix(),
    )
    digest = hashlib.sha256()
    for path in files:
        if not path.is_file():
            raise OSError(f"missing application source input: {relative(path)}")
        data = path.read_bytes()
        if path.suffix.lower() in {".c", ".h", ".fam"}:
            data = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
        name = path.relative_to(ROOT).as_posix().encode("utf-8")
        digest.update(len(name).to_bytes(4, "big"))
        digest.update(name)
        digest.update(len(data).to_bytes(8, "big"))
        digest.update(data)
    return digest.hexdigest(), len(files)


def compare_release_relevant_fap_sections(first: Path, second: Path) -> int:
    """Compare executable/metadata sections while ignoring debug-link build metadata."""
    try:
        first_data = first.read_bytes()
        second_data = second.read_bytes()
        mismatches: list[str] = []
        for section in RELEASE_RELEVANT_FAP_SECTIONS:
            first_section = elf_section(first_data, section)
            second_section = elf_section(second_data, section)
            if first_section != second_section:
                mismatches.append(section)
        first_meta = fap_metadata(first)
        second_meta = fap_metadata(second)
    except (OSError, UnicodeError, ValueError, struct.error) as exc:
        print(f"FAIL [fap-compare] {exc}")
        return 1
    if first_meta != second_meta:
        mismatches.append("decoded .fapmeta")
    if mismatches:
        print(
            "FAIL [fap-compare] release-relevant sections differ between "
            f"{first} and {second}: {', '.join(mismatches)}"
        )
        return 1
    print(
        "PASS [fap-compare] release-relevant code, data, relocation, and metadata "
        f"sections match between {first} and {second}"
    )
    return 0


def parse_checksum_file(path: Path, area: str) -> dict[str, str] | None:
    text = read_text(path, area)
    if text is None:
        return None
    entries: dict[str, str] = {}
    for line_number, raw_line in enumerate(text.splitlines(), 1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        match = re.fullmatch(r"([0-9a-fA-F]{64})\s{2,}(?:\*)?(.+?)", line)
        if not match:
            RESULTS.failed(area, f"malformed checksum line {line_number} in {relative(path)}")
            continue
        checksum = match.group(1).lower()
        name = match.group(2).strip()
        if "/" in name or "\\" in name or Path(name).name != name:
            RESULTS.failed(area, f"checksum entry must be a plain filename, not {name!r}")
            continue
        if name in entries:
            RESULTS.failed(area, f"duplicate checksum entry for {name!r}")
            continue
        entries[name] = checksum
    return entries


def check_checksum_directory(
    directory: Path,
    checksum_name: str,
    expected_names: set[str],
    area: str,
) -> dict[str, str] | None:
    entries = parse_checksum_file(directory / checksum_name, area)
    if entries is None:
        return None
    actual_names = {path.name for path in directory.glob("*.fap") if path.is_file()}
    entry_names = set(entries)
    if actual_names != expected_names:
        RESULTS.failed(
            area,
            f"FAP set in {relative(directory)} must be {sorted(expected_names)}; found {sorted(actual_names)}",
        )
    if entry_names != expected_names:
        RESULTS.failed(
            area,
            f"{checksum_name} must contain exactly {sorted(expected_names)}; found {sorted(entry_names)}",
        )
    if actual_names != expected_names or entry_names != expected_names:
        return entries

    mismatches: list[str] = []
    for name in sorted(expected_names):
        actual_hash = sha256(directory / name)
        if actual_hash != entries[name]:
            mismatches.append(f"{name}: listed {entries[name]}, actual {actual_hash}")
    if mismatches:
        RESULTS.failed(area, "checksum mismatch: " + "; ".join(mismatches))
    else:
        RESULTS.passed(area, f"{checksum_name} exactly covers and matches {len(expected_names)} FAP file(s)")
    return entries


def check_release_assets() -> None:
    area = "release"
    release_dir = ROOT / "release"
    entries = check_checksum_directory(
        release_dir,
        "SHA256SUMS.txt",
        set(EXPECTED_RELEASE_ASSETS),
        area,
    )

    size_errors: list[str] = []
    for name, expected_size in EXPECTED_RELEASE_ASSETS.items():
        path = release_dir / name
        if not path.is_file():
            continue
        actual_size = path.stat().st_size
        if actual_size != expected_size:
            size_errors.append(f"{name}: expected {expected_size:,}, found {actual_size:,}")
    if size_errors:
        RESULTS.failed(area, "release FAP size mismatch: " + "; ".join(size_errors))
    elif all((release_dir / name).is_file() for name in EXPECTED_RELEASE_ASSETS):
        RESULTS.passed(area, "both release asset names and 44,320-byte sizes are exact")

    metadata_errors: list[str] = []
    for name in EXPECTED_RELEASE_ASSETS:
        path = release_dir / name
        if not path.is_file():
            continue
        try:
            manifest_version, api_version, target, stack_size, app_version, app_name = (
                fap_metadata(path)
            )
        except (OSError, UnicodeError, ValueError, struct.error) as exc:
            metadata_errors.append(f"{name}: {exc}")
            continue
        expected = (1, EXPECTED_FAP_API, EXPECTED_FAP_TARGET, EXPECTED_FAP_STACK,
                    EXPECTED_FAP_APP_VERSION, "PrecIR")
        actual = (manifest_version, api_version, target, stack_size, app_version, app_name)
        if actual != expected:
            metadata_errors.append(f"{name}: expected {expected}, found {actual}")
    if metadata_errors:
        RESULTS.failed(area, "FAP metadata mismatch: " + "; ".join(metadata_errors))
    elif all((release_dir / name).is_file() for name in EXPECTED_RELEASE_ASSETS):
        RESULTS.passed(area, "both FAP manifests report PrecIR 2.1, target 7, API 87.1, and an 8 KiB stack")

    dist_dir = ROOT / "precir" / "dist"
    dist_entries = check_checksum_directory(
        dist_dir,
        "SHA256SUMS.txt",
        {"precir.fap"},
        "dist",
    )
    momentum_name = "precir-v2.1.1-momentum-mntm-012-api87.1.fap"
    if (
        entries is not None
        and dist_entries is not None
        and momentum_name in entries
        and "precir.fap" in dist_entries
    ):
        if entries[momentum_name] == dist_entries["precir.fap"]:
            RESULTS.passed("dist", "tracked precir.fap is byte-identical to the Momentum release asset")
        else:
            RESULTS.failed("dist", "tracked precir.fap does not match the Momentum release asset")

    for document_name in ("README.md", "RELEASE_NOTES.md"):
        text = read_text(release_dir / document_name, area)
        if text is None:
            continue
        missing = [name for name in EXPECTED_RELEASE_ASSETS if name not in text]
        if missing:
            RESULTS.failed(area, f"{document_name} does not name release asset(s): {', '.join(missing)}")
        else:
            RESULTS.passed(area, f"{document_name} names both packaged FAP assets")

    provenance_path = release_dir / "BUILD_PROVENANCE.json"
    try:
        provenance = json.loads(provenance_path.read_text(encoding="utf-8"))
        raw_provenance_assets = provenance["artifacts"]
        provenance_assets = {entry["file"]: entry for entry in raw_provenance_assets}
        current_source_digest, current_source_files = application_source_digest()
    except (OSError, UnicodeError, ValueError, KeyError, TypeError) as exc:
        RESULTS.failed(area, f"cannot parse {relative(provenance_path)}: {exc}")
    else:
        provenance_errors: list[str] = []
        if provenance.get("schema_version") != 1 or provenance.get("application") != "PrecIR":
            provenance_errors.append("schema/application identity is inconsistent")
        if provenance.get("application_version") != EXPECTED_VERSION:
            provenance_errors.append("application_version is inconsistent")
        if provenance.get("source_commit") != EXPECTED_SOURCE_COMMIT:
            provenance_errors.append("source_commit is not the audited reconstruction commit")
        if provenance.get("application_source_sha256") != EXPECTED_APPLICATION_SOURCE_SHA256:
            provenance_errors.append("recorded application source digest is inconsistent")
        if (
            provenance.get("application_source_digest_algorithm")
            != EXPECTED_APPLICATION_SOURCE_DIGEST_ALGORITHM
        ):
            provenance_errors.append("application source digest algorithm is inconsistent")
        if current_source_digest != EXPECTED_APPLICATION_SOURCE_SHA256:
            provenance_errors.append("current application source differs from the release source digest")
        if provenance.get("application_source_files") != current_source_files:
            provenance_errors.append("application source file count is inconsistent")
        if len(raw_provenance_assets) != len(provenance_assets):
            provenance_errors.append("artifact records contain duplicate filenames")
        if set(provenance_assets) != set(EXPECTED_RELEASE_ASSETS):
            provenance_errors.append("artifact set is inconsistent")
        elif entries is not None:
            expected_artifact_metadata = {
                "precir-v2.1.1-momentum-mntm-012-api87.1.fap": {
                    "firmware": "Momentum",
                    "firmware_version": "mntm-012",
                    "clean_rebuild_matched_tracked_fap": True,
                },
                "precir-v2.1.1-official-1.4.3-api87.1.fap": {
                    "firmware": "Official Flipper firmware",
                    "firmware_version": "1.4.3",
                    "firmware_channel": "release",
                    "ufbt_version": "0.2.6",
                    "sdk_sha256": EXPECTED_OFFICIAL_SDK_SHA256,
                },
            }
            for name, expected_size in EXPECTED_RELEASE_ASSETS.items():
                entry = provenance_assets[name]
                if entry.get("sha256") != entries.get(name):
                    provenance_errors.append(f"{name} checksum is inconsistent")
                if entry.get("size_bytes") != expected_size:
                    provenance_errors.append(f"{name} size is inconsistent")
                if entry.get("hardware_target") != 7 or entry.get("api") != "87.1":
                    provenance_errors.append(f"{name} target/API is inconsistent")
                for boolean_field in ("build_passed", "appcheck_passed", "lint_passed"):
                    if entry.get(boolean_field) is not True:
                        provenance_errors.append(f"{name} does not record {boolean_field}=true")
                for field, expected_value in expected_artifact_metadata[name].items():
                    if entry.get(field) != expected_value:
                        provenance_errors.append(f"{name} {field} is inconsistent")
        if provenance_errors:
            RESULTS.failed(area, "build provenance mismatch: " + "; ".join(provenance_errors))
        else:
            RESULTS.passed(
                area,
                "BUILD_PROVENANCE.json matches the audited source digest/commit, build inputs, "
                "target/API, sizes, checksums, and successful build checks",
            )


def paeth(a: int, b: int, c: int) -> int:
    prediction = a + b - c
    pa = abs(prediction - a)
    pb = abs(prediction - b)
    pc = abs(prediction - c)
    if pa <= pb and pa <= pc:
        return a
    if pb <= pc:
        return b
    return c


def unpack_samples(row: bytes, sample_count: int, bit_depth: int) -> list[int]:
    if bit_depth == 8:
        return list(row[:sample_count])
    if bit_depth == 16:
        needed = sample_count * 2
        if len(row) < needed:
            raise ValueError("scanline is shorter than its 16-bit samples")
        return list(struct.unpack(f">{sample_count}H", row[:needed]))
    if bit_depth not in (1, 2, 4):
        raise ValueError(f"unsupported PNG bit depth {bit_depth}")
    mask = (1 << bit_depth) - 1
    values: list[int] = []
    bit_offset = 0
    for _ in range(sample_count):
        byte_index = bit_offset // 8
        shift = 8 - bit_depth - (bit_offset % 8)
        values.append((row[byte_index] >> shift) & mask)
        bit_offset += bit_depth
    return values


def decode_png(path: Path) -> tuple[int, int, int, list[tuple[int, int, int, int]]]:
    raw = path.read_bytes()
    if not raw.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("invalid PNG signature")

    position = 8
    chunks: list[tuple[bytes, bytes]] = []
    saw_iend = False
    while position < len(raw):
        if position + 12 > len(raw):
            raise ValueError("truncated PNG chunk header")
        length = struct.unpack(">I", raw[position : position + 4])[0]
        chunk_type = raw[position + 4 : position + 8]
        data_start = position + 8
        data_end = data_start + length
        crc_end = data_end + 4
        if crc_end > len(raw):
            raise ValueError(f"truncated {chunk_type!r} chunk")
        data = raw[data_start:data_end]
        listed_crc = struct.unpack(">I", raw[data_end:crc_end])[0]
        actual_crc = zlib.crc32(chunk_type + data) & 0xFFFFFFFF
        if listed_crc != actual_crc:
            raise ValueError(f"CRC mismatch in {chunk_type.decode('latin1')} chunk")
        chunks.append((chunk_type, data))
        position = crc_end
        if chunk_type == b"IEND":
            saw_iend = True
            break
    if not saw_iend or position != len(raw):
        raise ValueError("PNG must end exactly after IEND")
    if not chunks or chunks[0][0] != b"IHDR" or len(chunks[0][1]) != 13:
        raise ValueError("IHDR must be the first chunk and contain 13 bytes")
    if sum(1 for kind, _ in chunks if kind == b"IHDR") != 1:
        raise ValueError("PNG must contain exactly one IHDR")

    width, height, bit_depth, color_type, compression, filtering, interlace = struct.unpack(
        ">IIBBBBB", chunks[0][1]
    )
    if not width or not height:
        raise ValueError("PNG dimensions must be positive")
    if compression != 0 or filtering != 0 or interlace != 0:
        raise ValueError("only standard compression/filtering and non-interlaced PNGs are supported")

    channels_by_type = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}
    valid_depths = {
        0: {1, 2, 4, 8, 16},
        2: {8, 16},
        3: {1, 2, 4, 8},
        4: {8, 16},
        6: {8, 16},
    }
    if color_type not in channels_by_type or bit_depth not in valid_depths[color_type]:
        raise ValueError(f"invalid PNG color-type/bit-depth pair {color_type}/{bit_depth}")
    channels = channels_by_type[color_type]

    idat = b"".join(data for kind, data in chunks if kind == b"IDAT")
    if not idat:
        raise ValueError("PNG contains no IDAT data")
    try:
        scanlines = zlib.decompress(idat)
    except zlib.error as exc:
        raise ValueError(f"cannot decompress IDAT: {exc}") from exc
    row_bytes = (width * channels * bit_depth + 7) // 8
    expected_bytes = height * (row_bytes + 1)
    if len(scanlines) != expected_bytes:
        raise ValueError(f"decoded scanline size is {len(scanlines)}, expected {expected_bytes}")

    bytes_per_pixel = max(1, (channels * bit_depth + 7) // 8)
    rows: list[bytes] = []
    offset = 0
    previous = bytearray(row_bytes)
    for _ in range(height):
        filter_type = scanlines[offset]
        encoded = scanlines[offset + 1 : offset + 1 + row_bytes]
        offset += row_bytes + 1
        decoded = bytearray(row_bytes)
        for index, value in enumerate(encoded):
            left = decoded[index - bytes_per_pixel] if index >= bytes_per_pixel else 0
            above = previous[index]
            upper_left = previous[index - bytes_per_pixel] if index >= bytes_per_pixel else 0
            if filter_type == 0:
                predictor = 0
            elif filter_type == 1:
                predictor = left
            elif filter_type == 2:
                predictor = above
            elif filter_type == 3:
                predictor = (left + above) // 2
            elif filter_type == 4:
                predictor = paeth(left, above, upper_left)
            else:
                raise ValueError(f"invalid PNG row filter {filter_type}")
            decoded[index] = (value + predictor) & 0xFF
        rows.append(bytes(decoded))
        previous = decoded

    palette_data = next((data for kind, data in chunks if kind == b"PLTE"), None)
    transparency = next((data for kind, data in chunks if kind == b"tRNS"), b"")
    palette: list[tuple[int, int, int]] = []
    if palette_data is not None:
        if not palette_data or len(palette_data) % 3:
            raise ValueError("invalid PNG palette length")
        palette = [tuple(palette_data[i : i + 3]) for i in range(0, len(palette_data), 3)]
    if color_type == 3 and not palette:
        raise ValueError("indexed PNG has no palette")

    maximum = (1 << bit_depth) - 1
    pixels: list[tuple[int, int, int, int]] = []
    for row in rows:
        samples = unpack_samples(row, width * channels, bit_depth)
        for x in range(width):
            values = samples[x * channels : (x + 1) * channels]
            if color_type == 0:
                gray = values[0]
                pixels.append((gray, gray, gray, maximum))
            elif color_type == 2:
                pixels.append((values[0], values[1], values[2], maximum))
            elif color_type == 3:
                index = values[0]
                if index >= len(palette):
                    raise ValueError(f"palette index {index} is out of range")
                red, green, blue = palette[index]
                alpha = transparency[index] if index < len(transparency) else 255
                pixels.append((red, green, blue, alpha))
            elif color_type == 4:
                gray, alpha = values
                pixels.append((gray, gray, gray, alpha))
            else:
                pixels.append((values[0], values[1], values[2], values[3]))
    pixel_maximum = 255 if color_type == 3 else maximum
    return width, height, pixel_maximum, pixels


def check_icon() -> None:
    area = "icon"
    path = ROOT / "precir" / "images" / "precir_10px.png"
    try:
        width, height, pixel_maximum, pixels = decode_png(path)
    except (OSError, ValueError, struct.error) as exc:
        RESULTS.failed(area, f"cannot validate {relative(path)}: {exc}")
        return
    if (width, height) != (10, 10):
        RESULTS.failed(area, f"icon dimensions must be 10x10, found {width}x{height}")
        return
    # Permit maximum sample values of 1, 255, or 65535 while requiring every
    # decoded pixel to be fully opaque and either black or white.
    invalid: list[tuple[int, int, int, int]] = []
    for red, green, blue, alpha in pixels:
        if alpha != pixel_maximum or (red, green, blue) not in (
            (0, 0, 0),
            (pixel_maximum, pixel_maximum, pixel_maximum),
        ):
            invalid.append((red, green, blue, alpha))
    if invalid:
        RESULTS.failed(area, f"icon has {len(invalid)} non-opaque or non-black/white decoded pixel(s)")
        return
    RESULTS.passed(area, "icon is a CRC-valid 10x10 PNG and all 100 decoded pixels are pure black/white")


MD_INLINE_LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
MD_REFERENCE_LINK = re.compile(r"(?m)^\s*\[[^\]]+\]:\s*(\S+)")


def markdown_files() -> Iterable[Path]:
    ignored_parts = {".git", ".ufbt", "build", "__pycache__"}
    for path in ROOT.rglob("*.md"):
        try:
            parts = path.relative_to(ROOT).parts
        except ValueError:
            continue
        if not any(part in ignored_parts for part in parts):
            yield path


def markdown_target(raw: str) -> str:
    value = raw.strip()
    if value.startswith("<") and ">" in value:
        return value[1 : value.index(">")]
    return value.split()[0] if value else ""


def is_external_or_allowed(target: str) -> bool:
    if not target or target.startswith("#"):
        return True
    parsed = urllib.parse.urlsplit(target)
    return parsed.scheme.lower() in {
        "http",
        "https",
        "mailto",
        "tel",
        "data",
    } or target.startswith("//")


def check_markdown_links() -> None:
    area = "links"
    checked = 0
    broken: list[str] = []
    for document in sorted(markdown_files()):
        text = read_text(document, area)
        if text is None:
            continue
        targets = [markdown_target(value) for value in MD_INLINE_LINK.findall(text)]
        targets.extend(markdown_target(value) for value in MD_REFERENCE_LINK.findall(text))
        for target in targets:
            if is_external_or_allowed(target):
                continue
            path_part = target.split("#", 1)[0].split("?", 1)[0]
            path_part = urllib.parse.unquote(path_part).replace("\\", "/")
            if not path_part:
                continue
            checked += 1
            candidate = (document.parent / path_part).resolve()
            try:
                candidate.relative_to(ROOT)
            except ValueError:
                broken.append(f"{relative(document)} -> {target!r} (escapes repository)")
                continue
            if not candidate.exists():
                broken.append(f"{relative(document)} -> {target!r}")
    if broken:
        for item in broken:
            RESULTS.failed(area, f"missing local Markdown target: {item}")
    else:
        RESULTS.passed(area, f"all {checked} local relative Markdown link target(s) exist")


def check_issue_forms() -> None:
    area = "issues"
    expected = (
        ROOT / ".github" / "ISSUE_TEMPLATE" / "bug-report.yml",
        ROOT / ".github" / "ISSUE_TEMPLATE" / "tag-compatibility.yml",
    )
    for path in expected:
        text = read_text(path, area)
        if text is None:
            continue
        if "\t" in text:
            RESULTS.failed(area, f"{relative(path)} contains tab indentation")
            continue
        top_level = {
            match.group(1): match.group(2).strip()
            for match in re.finditer(r"(?m)^([A-Za-z][A-Za-z0-9_-]*):\s*(.*)$", text)
        }
        missing_keys = {"name", "description", "title", "body"} - set(top_level)
        if missing_keys:
            RESULTS.failed(area, f"{relative(path)} lacks top-level key(s): {sorted(missing_keys)}")
            continue
        if not top_level["name"] or not top_level["description"]:
            RESULTS.failed(area, f"{relative(path)} has an empty name or description")
            continue

        starts = list(re.finditer(r"(?m)^  - type:\s*([A-Za-z0-9_-]+)\s*$", text))
        if not starts:
            RESULTS.failed(area, f"{relative(path)} has no issue-form body items")
            continue
        ids: list[str] = []
        structural_errors: list[str] = []
        allowed_types = {"markdown", "input", "textarea", "dropdown", "checkboxes"}
        for index, match in enumerate(starts):
            item_type = match.group(1)
            end = starts[index + 1].start() if index + 1 < len(starts) else len(text)
            block = text[match.start() : end]
            if item_type not in allowed_types:
                structural_errors.append(f"unknown body type {item_type!r}")
            id_match = re.search(r"(?m)^    id:\s*([A-Za-z0-9_-]+)\s*$", block)
            if item_type != "markdown" and not id_match:
                structural_errors.append(f"{item_type} body item lacks an id")
            if id_match:
                ids.append(id_match.group(1))
        duplicate_ids = sorted({value for value in ids if ids.count(value) > 1})
        if duplicate_ids:
            structural_errors.append(f"duplicate ids: {duplicate_ids}")
        if structural_errors:
            RESULTS.failed(area, f"{relative(path)}: {'; '.join(structural_errors)}")
        else:
            RESULTS.passed(area, f"{relative(path)} has valid basic structure and {len(ids)} unique id(s)")


def check_responsible_use() -> None:
    area = "responsible-use"
    documents = (
        "README.md",
        "precir/README.md",
        "TAG_COMPATIBILITY.md",
        "release/RELEASE_NOTES.md",
        "catalog/STATUS.md",
        "docs/LAUNCH.md",
    )
    missing: list[str] = []
    checked = 0
    for name in documents:
        text = read_text(ROOT / name, area)
        if text is None:
            continue
        checked += 1
        has_subject = bool(re.search(r"(?i)\b(?:ESLs?|electronic shelf labels?)\b", text))
        has_boundary = bool(
            re.search(r"(?i)\b(?:own|owned|owner|authorized|authorization|permission)\b", text)
        )
        if not has_subject or not has_boundary:
            missing.append(name)
    if missing:
        RESULTS.failed(area, "owned/authorized ESL language is missing from: " + ", ".join(missing))
    elif checked == len(documents):
        RESULTS.passed(area, "key README, release, compatibility, catalog, and launch docs state the owned/authorized ESL boundary")


def publication_text_files() -> Iterable[Path]:
    root_files = (
        "README.md",
        "CHANGELOG.md",
        "CONTRIBUTING.md",
        "RECONSTRUCTION.md",
        "TAG_COMPATIBILITY.md",
    )
    for name in root_files:
        path = ROOT / name
        if path.is_file():
            yield path
    for directory in (
        ROOT / "docs",
        ROOT / "catalog",
        ROOT / "release",
        ROOT / ".github" / "ISSUE_TEMPLATE",
    ):
        if not directory.is_dir():
            continue
        for path in directory.rglob("*"):
            if path.is_file() and path.suffix.lower() in {".json", ".md", ".yml", ".yaml", ".txt"}:
                yield path
    for name in ("README.md", "changelog.md"):
        path = ROOT / "precir" / name
        if path.is_file():
            yield path


def check_sensitive_text() -> None:
    area = "hygiene"
    patterns = {
        "Windows user/temp path": re.compile(r"(?i)(?:[A-Z]:[\\/]+Users[\\/]+|AppData[\\/]+(?:Local[\\/]+)?Temp)"),
        "Unix user/temp path": re.compile(r"(?i)(?:/home/[^/\s]+/|/Users/[^/\s]+/|/tmp/[^\s]+)"),
        "Codex sandbox/workspace path": re.compile(r"(?i)(?:sandbox:|workspace[\\/]scratch)"),
        "localhost OAuth callback": re.compile(r"(?i)(?:127\.0\.0\.1|localhost)[^\s]*[?&](?:code|state)="),
        "private key material": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
        "likely access token": re.compile(r"\b(?:github_pat_[A-Za-z0-9_]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})\b"),
        "bearer credential": re.compile(r"(?i)Authorization\s*:\s*Bearer\s+[A-Za-z0-9._~-]{12,}"),
    }
    findings: list[str] = []
    seen: set[Path] = set()
    for path in publication_text_files():
        resolved = path.resolve()
        if resolved in seen:
            continue
        seen.add(resolved)
        text = read_text(path, area)
        if text is None:
            continue
        for label, pattern in patterns.items():
            match = pattern.search(text)
            if match:
                line = text.count("\n", 0, match.start()) + 1
                findings.append(f"{relative(path)}:{line} ({label})")
    if findings:
        for finding in findings:
            RESULTS.failed(area, f"possible secret or personal temporary path: {finding}")
    else:
        RESULTS.passed(area, f"scanned {len(seen)} publication text files without finding credentials or personal temporary paths")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--compare-faps",
        nargs=2,
        metavar=("BUILT_FAP", "PACKAGED_FAP"),
        help="compare release-relevant ELF/FAP sections and exit",
    )
    args = parser.parse_args(argv)
    if args.compare_faps:
        first, second = (Path(value).resolve() for value in args.compare_faps)
        return compare_release_relevant_fap_sections(first, second)

    print(f"PrecIR publication verification root: {ROOT}")
    print()
    check_versions()
    check_catalog_manifest()
    check_release_assets()
    check_icon()
    check_markdown_links()
    check_issue_forms()
    check_responsible_use()
    check_sensitive_text()
    return RESULTS.finish()


if __name__ == "__main__":
    sys.exit(main())
