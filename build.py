#!/usr/bin/env python3
"""Check the plugin and build its two archives, from this repository and nothing else.

    python3 build.py            check, then write dist/loudbox-VERSION.zip and dist/loudbox-VERSION-directory.zip
    python3 build.py --check    check only

loudbox-VERSION.zip            the plugin as people install it (Codex, Claude Code).
loudbox-VERSION-directory.zip  what is uploaded to OpenAI's plugin directory (ChatGPT and Codex): the same plugin
                               without the Claude files, plus directory.json's sign-in, test cases and release notes.

Same files in, same bytes out: entries are sorted and dated 1980-01-01, so a release's SHA-256 can be rebuilt.
"""
import argparse
import hashlib
import json
import re
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PACKAGE = (
    "plugin.json", ".codex-plugin/plugin.json", "mcp.json", ".agents/plugins/marketplace.json",
    ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json",
    "skills/loudbox/SKILL.md", "assets/icon.svg", "assets/icon.png", "README.md",
)
DIRECTORY = ("plugin.json", "mcp.json", "skills/loudbox/SKILL.md", "assets/icon.svg", "assets/icon.png", "README.md")
SECRET = re.compile(r"lb_sk_|lb_oa_|Bearer |client_secret|password|127\.0\.0\.1", re.I)

problems: list[str] = []

def need(ok: bool, what: str) -> None:
    if not ok:
        problems.append(what)

def png_size(data: bytes) -> tuple[int, int]:
    return struct.unpack(">II", data[16:24]) if data[:8] == b"\x89PNG\r\n\x1a\n" else (0, 0)

def check(files: dict[str, bytes]) -> dict:
    manifest = json.loads(files["plugin.json"])
    need(files["plugin.json"] == files[".codex-plugin/plugin.json"], ".codex-plugin/plugin.json must equal plugin.json")
    need(json.loads(files[".claude-plugin/plugin.json"])["version"] == manifest["version"], ".claude-plugin/plugin.json has another version")
    need(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", manifest["name"]) is not None and len(manifest["name"]) <= 64, "name: lowercase, single hyphens, ≤64")
    need(re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"]) is not None, "version must be MAJOR.MINOR.PATCH")
    need(len(manifest["description"]) <= 4000, "description ≤4000")
    openai = manifest["extensions"]["com.openai"]
    ui = openai["interface"]
    for field, limit in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000), ("developerName", 80)):
        need(0 < len(ui.get(field, "")) <= limit, f"interface.{field}: required, ≤{limit}")
    for field in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        need(str(ui.get(field, "")).startswith("https://"), f"interface.{field}: required https URL")
    prompts = ui.get("defaultPrompt", [])
    need(len(prompts) <= 3 and all(len(p) <= 128 for p in prompts), "defaultPrompt: ≤3, each ≤128")
    need(len(ui.get("capabilities", [])) <= 20 and all(len(c) <= 120 for c in ui.get("capabilities", [])), "capabilities: ≤20, each ≤120")
    for field in ("logo", "composerIcon", "logoDark", "composerIconDark"):
        if field in ui:
            need(ui[field].removeprefix("./") in files, f"interface.{field} names a file the package lacks")
    width, height = png_size(files["assets/icon.png"])
    need(width == height and width >= 48, "assets/icon.png must be square, ≥48 px")
    need(openai.get("onboardingSkill", "").removeprefix("./") in files, "onboardingSkill names a file the package lacks")
    server = json.loads(files["mcp.json"])["mcpServers"]
    need(len(server) == 1 and all(s.get("url", "").startswith("https://") for s in server.values()), "mcp.json: one https server")
    directory = json.loads(files["directory.json"])
    cases = directory["review"]["test_cases"]
    need(len(cases["positive"]) == 5, "directory.json: exactly five positive test cases")
    need(len(cases["negative"]) == 3, "directory.json: exactly three negative test cases")
    for case in cases["positive"]:
        need(all(case.get(k) for k in ("description", "prompt", "tools_triggered", "expected_behavior")), f"positive case incomplete: {case.get('prompt')}")
    for case in cases["negative"]:
        need(all(case.get(k) for k in ("description", "prompt", "expected_behavior")), f"negative case incomplete: {case.get('prompt')}")
    need(directory["auth"]["type"] in ("none", "oauth", "mixed"), "directory.json: auth.type is none, oauth or mixed")
    text = b"".join(data for name, data in files.items() if not name.endswith(".png")).decode()
    need(SECRET.search(text) is None, "a file looks like it holds a credential or a local address")
    return {"manifest": manifest, "directory": directory}

def directory_files(files: dict[str, bytes], directory: dict) -> dict[str, bytes]:
    dump = lambda value: (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode()
    manifest = json.loads(files["plugin.json"])
    manifest["extensions"]["com.openai"].update(review=directory["review"], publication=directory["publication"])
    servers = json.loads(files["mcp.json"])
    for server in servers["mcpServers"].values():
        server["extensions"] = {"com.openai": {"auth": directory["auth"]}}
    return {name: files[name] for name in DIRECTORY} | {"plugin.json": dump(manifest), "mcp.json": dump(servers)}

def write(target: Path, files: dict[str, bytes]) -> dict:
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name in sorted(files):
            entry = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            entry.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(entry, files[name])
    return {"path": str(target.relative_to(ROOT)), "sha256": hashlib.sha256(target.read_bytes()).hexdigest(), "files": sorted(files)}

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="check only, write nothing")
    args = parser.parse_args()
    files = {}
    for name in (*PACKAGE, "directory.json"):
        path = ROOT / name
        if not path.is_file() or any(p.is_symlink() for p in (path, *path.parents)):
            sys.exit(f"Missing or a symbolic link: {name}")
        files[name] = path.read_bytes()
    found = check(files)
    if problems:
        sys.exit("The plugin is not ready:\n- " + "\n- ".join(problems))
    version = found["manifest"]["version"]
    if args.check:
        print(f"loudbox {version}: every check passes.")
        return
    print(json.dumps({"version": version, "archives": [
        write(ROOT / "dist" / f"loudbox-{version}.zip", {name: files[name] for name in PACKAGE}),
        write(ROOT / "dist" / f"loudbox-{version}-directory.zip", directory_files(files, found["directory"])),
    ]}, indent=2))

if __name__ == "__main__":
    main()
