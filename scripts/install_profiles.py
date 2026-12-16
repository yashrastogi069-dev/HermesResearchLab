#!/usr/bin/env python3
"""Install or update Hermes Research Lab agent profiles into the local Hermes home.

Copies SOUL.md, profile.yaml, custom skills, and (if absent or --force) config.yaml
for all 5 permanent Research Lab profiles while preserving existing .env, state.db,
vault, and auth files.
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path

PROFILES = (
    "research-head",
    "researcher",
    "chief-reviewer",
    "research-librarian",
    "technical-quantitative-analyst",
)


def default_hermes_home() -> Path:
    env_home = os.environ.get("HERMES_HOME")
    if env_home:
        return Path(env_home).expanduser()
    if sys.platform == "win32":
        local_app_data = os.environ.get("LOCALAPPDATA")
        if local_app_data:
            candidate = Path(local_app_data) / "hermes"
            if candidate.exists():
                return candidate
    return Path.home() / ".hermes"


def install_profile(
    repo_root: Path,
    hermes_profiles_dir: Path,
    profile_name: str,
    *,
    force_config: bool = False,
    dry_run: bool = False,
) -> None:
    src_dir = repo_root / "profiles" / profile_name
    dst_dir = hermes_profiles_dir / profile_name
    if not src_dir.is_dir():
        raise FileNotFoundError(f"Missing profile source directory: {src_dir}")

    print(f"[{profile_name}] -> {dst_dir}")
    if not dry_run:
        dst_dir.mkdir(parents=True, exist_ok=True)

    for filename in ("SOUL.md", "profile.yaml"):
        src_file = src_dir / filename
        dst_file = dst_dir / filename
        if src_file.exists():
            print(f"  copy {filename}")
            if not dry_run:
                shutil.copy2(src_file, dst_file)

    src_cfg = src_dir / "config.yaml"
    dst_cfg = dst_dir / "config.yaml"
    if src_cfg.exists():
        if dst_cfg.exists() and not force_config:
            print("  skip config.yaml (already exists; pass --force-config to overwrite)")
        else:
            print("  write config.yaml (with resolved lab workspace path)")
            if not dry_run:
                rendered = src_cfg.read_text(encoding="utf-8").replace(
                    "${HERMES_RESEARCH_LAB_DIR}",
                    repo_root.as_posix(),
                )
                dst_cfg.write_text(rendered, encoding="utf-8")

    src_skills = src_dir / "skills"
    if src_skills.is_dir():
        for skill_file in sorted(src_skills.rglob("*")):
            if skill_file.is_file():
                rel = skill_file.relative_to(src_skills)
                dst_skill = dst_dir / "skills" / rel
                print(f"  copy skills/{rel.as_posix()}")
                if not dry_run:
                    dst_skill.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(skill_file, dst_skill)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--hermes-home",
        type=Path,
        default=default_hermes_home(),
        help="Path to Hermes home directory (default: auto-detected)",
    )
    parser.add_argument(
        "--force-config",
        action="store_true",
        help="Overwrite existing config.yaml files in target profiles",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show actions without modifying files",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    hermes_profiles_dir = args.hermes_home / "profiles"

    for profile in PROFILES:
        install_profile(
            repo_root,
            hermes_profiles_dir,
            profile,
            force_config=args.force_config,
            dry_run=args.dry_run,
        )
    print("Done. Add your own .env / auth credentials per profile if needed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
