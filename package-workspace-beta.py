"""Build the private ChatGPT Work beta from a Katalyz release ZIP."""

import argparse
import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


def build(release, app_id):
    with ZipFile(release) as source:
        original = json.loads(source.read("plugin.json"))
        if original["name"] != "katalyz":
            raise ValueError("Expected the Katalyz ChatGPT release ZIP")
        interface = original["extensions"]["com.openai"]["interface"]
        interface["displayName"] = "Katalyz (Beta)"
        manifest = {key: original[key] for key in ("$schema", "version", "description", "author")}
        manifest["name"] = "katalyz-beta"
        manifest["extensions"] = {
            "com.openai": {"interface": interface, "apps": "./.app.json"}
        }
        files = {
            name: source.read(name)
            for name in source.namelist()
            if name.startswith("skills/") and not name.endswith("/")
        }
        if not any(name.endswith("/SKILL.md") for name in files):
            raise ValueError("The release contains no skills")
        for key in ("logo", "logoDark", "composerIcon", "composerIconDark"):
            path = interface[key].removeprefix("./")
            files[path] = source.read(path)

    files["plugin.json"] = json.dumps(manifest, indent=2) + "\n"
    binding = {"apps": {"katalyz": {"id": app_id}}}
    files[".app.json"] = json.dumps(binding, indent=2) + "\n"
    output = release.with_name(f"katalyz-beta-{manifest['version']}-{app_id}.zip")
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for path, contents in files.items():
            archive.writestr(path, contents)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release", type=Path, help="Katalyz ChatGPT release ZIP")
    parser.add_argument("app_id", help="Customer workspace's Katalyz app ID (asdk_app_…)")
    args = parser.parse_args()
    if not re.fullmatch(r"asdk_app_[A-Za-z0-9]+", args.app_id):
        parser.error("Supply the workspace app ID beginning with asdk_app_")
    print(build(args.release, args.app_id))
