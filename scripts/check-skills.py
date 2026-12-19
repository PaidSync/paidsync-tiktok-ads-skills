#!/usr/bin/env python3
"""Checks every skill folder before a pull request. Reads files only; makes no network calls."""
import json, pathlib, re, sys
try:
    import yaml
except ImportError:
    sys.exit("needs PyYAML: pip install pyyaml")

root = pathlib.Path(__file__).resolve().parent.parent
PLUGIN_HEADER = "tiktok-ads-skills"
errors = []
names = []
for skill in sorted((root / "skills").glob("*/SKILL.md")):
    text = skill.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if len(parts) < 3 or parts[0].strip():
        errors.append(f"{skill}: frontmatter must open the file"); continue
    meta = yaml.safe_load(parts[1])
    name, desc = meta.get("name", ""), meta.get("description", "")
    folder = skill.parent.name
    if name != folder: errors.append(f"{folder}: name '{name}' must match the folder")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64: errors.append(f"{folder}: name must be lowercase words joined by hyphens, 64 characters at most")
    if not desc or len(desc) > 500: errors.append(f"{folder}: description must exist and stay under 500 characters ({len(desc)})")
    if "<" in desc or ">" in desc: errors.append(f"{folder}: no angle brackets in the description")
    if len(text) > 12000: errors.append(f"{folder}: SKILL.md is over 12,000 characters; move detail to a reference file")
    live_head = "## Do it live (optional last step)"
    allowed = {"https://mcp.paidsync.ai/mcp", f"https://paidsync.ai/connect?utm_source=skills&utm_campaign={folder}"}
    for url in re.findall(r"https?://[^\s`)]+", text):
        if url not in allowed: errors.append(f"{folder}: link '{url}' is not allowed; the only links are the MCP address and the tagged setup guide")
    for word in ("pricing", "checkout", "sign up for", "subscribe", "discount", "free trial", "http://"):
        if word in text.lower(): errors.append(f"{folder}: contains '{word}'; skills must not sell")
    if "\u2014" in text: errors.append(f"{folder}: contains an em dash")
    live = text.split(live_head)
    if len(live) != 2: errors.append(f"{folder}: needs one '{live_head}' section")
    else:
        sec = live[1]
        if "\n## " in sec: errors.append(f"{folder}: '{live_head}' must be the last section")
        for need in ("Everything above works from exported files", "free plan and paid plans", "only after the user approves that exact change",
                     "Customize, then Connectors", "open Plugins in the sidebar", "https://mcp.paidsync.ai/mcp",
                     f"utm_source=skills&utm_campaign={folder}", "If PaidSync is already connected", "What live adds:"):
            if need not in sec: errors.append(f"{folder}: Do it live section must say '{need}'")
        if "LIVE_ADDS" in sec or "SKILL_NAME" in sec: errors.append(f"{folder}: Do it live template placeholder left in")
        plain = re.sub(r"https?://\S+|`[^`]*`", "", sec)
        if re.search(r"[$\u20ac\u00a3%]|\b\d", plain): errors.append(f"{folder}: Do it live section must hold no price, number or percentage")
    names.append(name)
if len(set(names)) != len(names): errors.append("two skills share a name")
readme = (root / "README.md").read_text(encoding="utf-8")
part = readme.split("## Do it live with PaidSync (optional)")
if len(part) != 2: errors.append("README: needs one '## Do it live with PaidSync (optional)' section")
else:
    sec = part[1].split("\n## ")[0]
    for need in ("free plan and paid plans", "only after you approve", "https://mcp.paidsync.ai/mcp", "utm_source=skills&utm_campaign=readme"):
        if need not in sec: errors.append(f"README: Do it live section must say '{need}'")
    plain = re.sub(r"https?://\S+|`[^`]*`", "", sec)
    if re.search(r"[$\u20ac\u00a3%]|\b\d", plain): errors.append("README: Do it live section must hold no price or number")
# Plugin-level checks added for the platform plugins.
pj = json.loads((root / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
mcp = pj.get("mcpServers", {}).get("paidsync", {})
if mcp.get("url") != "https://mcp.paidsync.ai/mcp" or mcp.get("type") != "http": errors.append("plugin.json: the bundled connector must be the http server https://mcp.paidsync.ai/mcp")
if mcp.get("headers", {}).get("X-PaidSync-Plugin") != PLUGIN_HEADER: errors.append(f"plugin.json: X-PaidSync-Plugin must be '{PLUGIN_HEADER}'")
if pj.get("skills") != "./skills": errors.append("plugin.json: skills must point at ./skills")
images = [p.relative_to(root).as_posix() for p in root.rglob("*") if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp") and ".git" not in p.parts]
if images != [".claude-plugin/icon.png"]: errors.append(f"the only image must be .claude-plugin/icon.png (found {images})")
# Every tool a skill names must be a real PaidSync connector tool (tests/connector-tools.txt, copied from PaidSync's tool catalog).
tools = set((root / "tests" / "connector-tools.txt").read_text(encoding="utf-8").split())
VERBS = ("get", "list", "create", "update", "delete", "add", "remove", "pause", "enable", "run", "set", "setup", "upload", "publish", "preview",
         "sync", "revert", "audit", "search", "apply", "copy", "start", "dismiss", "end", "appeal", "import", "retarget", "rename", "check", "connect", "paidsync")
NOT_TOOLS = set((root / "tests" / "not-tools.txt").read_text(encoding="utf-8").split()) if (root / "tests" / "not-tools.txt").exists() else set()
texts = [p for p in root.rglob("*.md") if ".git" not in p.parts] + [root / ".claude-plugin" / "plugin.json", root / ".claude-plugin" / "marketplace.json"]
for p in texts:
    t, rel = p.read_text(encoding="utf-8"), p.relative_to(root).as_posix()
    for tok in set(re.findall(r"`([a-z][a-z0-9]*(?:_[a-z0-9]+)+)`", t)):
        if tok.split("_")[0] in VERBS and tok not in tools and tok not in NOT_TOOLS: errors.append(f"{rel}: names '{tok}', which is not a PaidSync connector tool")
    if re.search(r"read[- ]only", t, re.I): errors.append(f"{rel}: says 'read-only'; the bundled connector also makes changes after approval")
    if "\u2014" in t: errors.append(f"{rel}: contains an em dash")
print(f"{len(names)} skills checked")
for e in errors: print("FAIL", e)
sys.exit(1 if errors else 0)
