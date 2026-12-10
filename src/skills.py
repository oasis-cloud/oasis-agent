from native_tools import NativeTools
from pathlib import Path
import inspect
import yaml


class Skills(NativeTools):
    def add_skill(self, path: str) -> None:
        skill_dir = Path(path)
        content = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        # 分割 frontmatter 和内容
        _, frontmatter, instructions = content.split("---", 2)
        meta = yaml.safe_load(frontmatter)
        name, description = meta["name"], meta["description"]
        extra_files = [p.name for p in skill_dir.iterdir() if p.name != "SKILL.md"]

        # 结构和普通 tools 保持一致
        def skill(**args) -> str:
            return f"""{instructions}

Skill folder: {skill_dir}

Available files: {extra_files}"""

        skill.__name__ = name
        skill.__doc__ = "A skill. " + description
        skill.__signature__ = inspect.Signature()
        self.add_tool(name, skill, "A skill. " + description)

    @property
    def prompt(self):
        return """You have specialized skills available.
To activate a skill, call it with an empty argument object.
Skills return instructions; they do not process the task directly."""
