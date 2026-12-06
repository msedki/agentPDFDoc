"""Rebuild the exact reserved archive from its unpacked, hash-checked payload."""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import tarfile
from pathlib import Path


def build(source: Path, manifest_path: Path, output: Path) -> str:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    source = source.resolve(strict=True)
    prefix = manifest["archive_root"]
    if "/" in prefix or prefix in {".", "..", ""}:
        raise ValueError("Invalid archive root")
    with output.open("xb") as raw:
        with gzip.GzipFile(filename="", fileobj=raw, mode="wb", compresslevel=9, mtime=0) as compressed:
            with tarfile.open(fileobj=compressed, mode="w", format=tarfile.PAX_FORMAT) as archive:
                for relative, metadata in sorted(manifest["payload"].items()):
                    path = (source / relative).resolve(strict=True)
                    if not path.is_relative_to(source) or not path.is_file():
                        raise ValueError("Invalid payload path")
                    content = path.read_bytes()
                    if len(content) != metadata["bytes"] or hashlib.sha256(content).hexdigest() != metadata["sha256"]:
                        raise ValueError("Payload identity changed: " + relative)
                    entry = tarfile.TarInfo(prefix + "/" + relative)
                    entry.size = len(content)
                    entry.mode = 0o644
                    entry.mtime = 0
                    entry.uid = entry.gid = 0
                    entry.uname = entry.gname = ""
                    archive.addfile(entry, io.BytesIO(content))
    return hashlib.sha256(output.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    print(build(args.source, args.manifest, args.output))


if __name__ == "__main__":
    main()
