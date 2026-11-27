"""Validate the pstack-agy Antigravity plugin repository without third-party dependencies."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    manifest = read_json(ROOT / "plugin.json")
    assert manifest["$schema"] == "https://antigravity.google/schemas/v1/plugin.json"
    assert manifest["name"] == "pstack-agy"
    assert manifest["displayName"] == "pstack"
    assert manifest["repository"] == "https://github.com/chiewoscar/pstack-agy"
    assert manifest["license"] == "MIT"
    assert (ROOT / manifest["logo"]).is_file(), f"Missing logo: {manifest['logo']}"
    assert 1 <= len(manifest.get("suggestedPrompts", [])) <= 3

    skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
    assert len(skills) == 57, f"Expected 57 skills, found {len(skills)}"
    assert not (ROOT / "skills" / "ketchup-video").exists()
    assert not (ROOT / "skills" / "make-bot-ui").exists()
    for colliding in ("swarm", "tdd", "teach"):
        assert not (ROOT / "skills" / colliding).exists(), f"Colliding skill name should stay prefixed: {colliding}"
        assert (ROOT / "skills" / f"pstack-{colliding}" / "SKILL.md").is_file(), f"Missing renamed skill: pstack-{colliding}"
    for skill in skills:
        lines = skill.read_text(encoding="utf-8-sig").splitlines()
        assert lines[0] == "---", skill
        assert f"name: {skill.parent.name}" in lines[:12], skill
        assert any(line.startswith("description:") for line in lines[:12]), skill

    assert len(list((ROOT / "skills").glob("principle-*/SKILL.md"))) == 24
    assert len(list((ROOT / "skills" / "poteto-mode" / "playbooks").glob("*.md"))) == 23

    agents = sorted((ROOT / "agents").glob("*.md"))
    assert [a.stem for a in agents] == ["comment-sicko", "poteto-agent"], f"Unexpected agents: {agents}"
    for agent in agents:
        lines = agent.read_text(encoding="utf-8-sig").splitlines()
        assert lines[0] == "---", agent
        assert f"name: {agent.stem}" in lines[:12], agent
        assert "model: inherit" in lines[:15], f"Agent should default to model: inherit: {agent}"

    assert not any("benny" in path.name.lower() for path in ROOT.rglob("*"))

    forbidden = re.compile(
        r"codex-runtime\.md|spawn_agent|request_user_input_async|list_threads|read_thread|\$pstack-codex:|CODEX_HOME|codex exec|codex cloud",
        re.IGNORECASE,
    )
    for folder in (ROOT / "skills", ROOT / "agents"):
        for md in sorted(folder.rglob("*.md")):
            text = md.read_text(encoding="utf-8")
            match = forbidden.search(text)
            if match:
                raise AssertionError(f"Leftover Codex reference '{match.group(0)}' in {md.relative_to(ROOT)}")

    public_docs = (
        ROOT / "README.md",
        ROOT / "README.zh-CN.md",
        ROOT / "NOTICE.md",
        ROOT / "LICENSE",
        ROOT / "third_party" / "cursor-team-kit-LICENSE",
        ROOT / "references" / "agy-runtime.md",
    )
    for path in public_docs:
        assert path.is_file(), path
        if path.suffix == ".md":
            for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if target.startswith(("https://", "http://", "#", "mailto:")):
                    continue
                local_target = target.split("#", 1)[0]
                assert (path.parent / local_target).exists(), f"Broken link in {path}: {target}"

    for path in (ROOT / "README.md", ROOT / "README.zh-CN.md"):
        content = path.read_text(encoding="utf-8")
        assert len(content.strip()) > 1000, f"README is empty or truncated: {path}"
        assert "agy plugin install https://github.com/chiewoscar/pstack-agy" in content, path

    print(
        f"OK: {len(skills)} skills, 23 playbooks, 24 principles, {len(agents)} custom agents, "
        "manifest, runtime adapter, and licenses verified"
    )


if __name__ == "__main__":
    main()
