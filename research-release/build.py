"""Build the two research archives from verified repository files."""

import hashlib
import json
import tomllib
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "dist"
SOURCE = "https://github.com/Arungharami/DriftGuard-IoT/tree/7db1e4ed603eaf9b2ddd20b4d2be6c3b64afa54c"
NAMES = ["Arun Kumar Gharami", "Mohammad Nasir Uddin", "Ankith Gajam"]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def build():
    archives = {"Software": {}, "Data": {}}
    for line in (HERE / "inputs.sha256").read_text().splitlines():
        expected, path = line.split("  ", 1)
        data = (ROOT / path).read_bytes()
        if digest(data) != expected:
            raise ValueError(f"Input differs from release source: {path}")
        if path.startswith("paper_calculations/results/"):
            archives["Data"][path.removeprefix("paper_calculations/")] = data
        else:
            if path.endswith(".py"):
                compile(data, path, "exec")
            archives["Software"][path] = data

    software = archives["Software"]
    original = software["pyproject.toml"].decode()
    people = ",\n".join(f'  {{ name = "{name}" }}' for name in NAMES)
    revised = (
        original[: original.index("authors = [")]
        + f'license = "MIT"\nauthors = [\n{people}\n]\n'
        + original[original.index("classifiers = [") :]
    )
    tomllib.loads(revised)
    software["pyproject.toml"] = revised.encode()
    software["LICENSE"] = (HERE / "MIT.txt").read_bytes()
    archives["Data"]["LICENSE.txt"] = (
        "Creative Commons Attribution 4.0 International (CC BY 4.0)\n"
        "https://creativecommons.org/licenses/by/4.0/\n"
        + ", ".join(NAMES)
        + "\n"
    ).encode()
    OUT.mkdir(exist_ok=True)
    for kind, files in archives.items():
        doc = (HERE / (kind.lower() + ".md")).read_text(encoding="utf-8")
        license_id = "MIT" if kind == "Software" else "CC-BY-4.0"
        files["README.md"] = (
            doc + "\n## Provenance\n\nVersion 1.0.0 · " + license_id + "\n\n"
            + ", ".join(NAMES) + "\n\nSource " + SOURCE + "\n"
        ).encode()
        metadata = {
            "title": doc.splitlines()[0][2:],
            "creators": NAMES,
            "version": "1.0.0",
            "license": license_id,
            "source": SOURCE,
            "description": doc.split("\n\n")[1],
            "resource_type": "dataset" if kind == "Data" else "software",
        }
        files["metadata.json"] = (json.dumps(metadata, indent=2) + "\n").encode()
        files["SHA256SUMS"] = "".join(
            f"{digest(files[p])}  {p}\n" for p in sorted(files)
        ).encode()
        target = OUT / f"DriftGuard-IoT-{kind}-v1.0.0.zip"
        with zipfile.ZipFile(target, "w") as archive:
            for name in sorted(files):
                info = zipfile.ZipInfo(name, (2027, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                archive.writestr(info, files[name])
        with zipfile.ZipFile(target) as archive:
            if archive.testzip() or any(archive.read(n) != b for n, b in files.items()):
                raise ValueError("Archive integrity failure")
        print(digest(target.read_bytes()), target.name)


if __name__ == "__main__":
    build()
