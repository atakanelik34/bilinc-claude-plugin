"""Keep the documented installation and exported manifest in sync, offline."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]


def test_plugin_install_matches_its_source_and_transport():
    manifest = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    readme = (ROOT / "README.md").read_text()
    owner_repo = "ReARCLabs/bilinc-claude-plugin"
    assert f"/plugin marketplace add {owner_repo}" in readme
    assert manifest["repository"] == f"https://github.com/{owner_repo}"
    name = manifest["name"]
    assert f"/plugin install {name}@{marketplace['name']}" in readme
    assert any(p["name"] == name and p["source"] == "./" for p in marketplace["plugins"])
    assert (ROOT / manifest["icon"]).is_file()
    assert manifest["mcpServers"][name] == {
        "type": "http",
        "url": "https://mcp.bilinc.space/mcp",
    }
    assert manifest["mcpServers"][name]["url"] in readme
