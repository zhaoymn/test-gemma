"""Restore google/gemma-4-12B-it from split tar chunks downloaded from GitHub Release."""
from __future__ import annotations

import argparse
import hashlib
import json
import tarfile
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def merge_chunks(chunks_dir: Path, manifest: dict, output_tar: Path) -> None:
    with output_tar.open("wb") as out:
        for chunk in manifest["chunks"]:
            chunk_path = chunks_dir / chunk["name"]
            if not chunk_path.exists():
                raise FileNotFoundError(f"Missing chunk: {chunk_path}")
            digest = sha256_file(chunk_path)
            if digest != chunk["sha256"]:
                raise ValueError(f"Checksum mismatch for {chunk_path.name}")
            out.write(chunk_path.read_bytes())
            print(f"merged {chunk_path.name}")

    archive_digest = sha256_file(output_tar)
    if archive_digest != manifest["archive_sha256"]:
        raise ValueError("Merged archive checksum mismatch")


def extract_tar(archive_path: Path, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    with tarfile.open(archive_path, "r") as tar:
        tar.extractall(output_dir)
    print(f"extracted to {output_dir}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--chunks-dir",
        type=Path,
        default=Path("chunks"),
        help="Directory containing gemma-4-12B-it.tar.part* files and manifest.json",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("gemma-4-12B-it"),
        help="Directory to extract the restored model into",
    )
    args = parser.parse_args()

    manifest_path = args.chunks_dir / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    archive_path = args.chunks_dir / manifest["archive_name"]

    print("Merging chunks...")
    merge_chunks(args.chunks_dir, manifest, archive_path)
    print("Extracting archive...")
    extract_tar(archive_path, args.output_dir)
    print("Restore complete.")


if __name__ == "__main__":
    main()
