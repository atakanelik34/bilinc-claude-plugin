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



def test_setup_reuses_a_connection_and_verifies_an_exact_read():
    readme = (ROOT / "README.md").read_text()
    guide = (ROOT / "skills/bilinc-memory/SKILL.md").read_text()
    for text in (readme, guide):
        assert text.index("`status`") < text.index("first check")
        assert "existing connection" in text
        assert "read-only" in text
        assert "exact key" in text
        assert "source and version" in text
        assert "new chat" in text
        assert "without the answer" in text
        assert "Connected for reading. No matching memory was returned." in text
    assert "ask the user" in guide
    assert "Memory" in guide and "dashboard" in guide
    assert "expected_version" in guide
    assert "interrupted" in guide
    assert "https://bilinc.space/start" in readme
