"""Validate the latest main and publish its quality reports with a fast-forward push."""

import subprocess
import sys


REPORTS = ("QUALITY_VALIDATION.md", "QUALITY_AUDIT_AUTOMATED.md")
MAX_ATTEMPTS = 3


def git(*args, capture=False, check=True):
    return subprocess.run(
        ["git", *args], check=check, text=True, capture_output=capture,
    )


def fetch_main():
    git("fetch", "--no-tags", "origin", "refs/heads/main")
    return git("rev-parse", "FETCH_HEAD", capture=True).stdout.strip()


def main():
    git("config", "user.name", "github-actions[bot]")
    git("config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
    for attempt in range(1, MAX_ATTEMPTS + 1):
        base = fetch_main()
        print(f"Auditing main at {base} (attempt {attempt}/{MAX_ATTEMPTS}).", flush=True)
        git("switch", "--detach", base)
        subprocess.run([sys.executable, "tools/validate_games.py"], check=True)
        subprocess.run([sys.executable, "tools/quickplay_quality_audit.py"], check=True)
        changed = git("status", "--porcelain", "--", *REPORTS, capture=True).stdout
        if changed:
            git("add", "--", *REPORTS)
            git("commit", "-m", "update minigame validation reports [skip ci]")
            if git("push", "origin", "HEAD:refs/heads/main", check=False).returncode == 0:
                return
            if fetch_main() == base:
                raise SystemExit("Report push failed without a concurrent change to main.")
        else:
            if fetch_main() == base:
                print("Validation reports unchanged.")
                return
        print("main advanced during the audit. Validating the new head.", flush=True)
    raise SystemExit(f"Could not publish reports after {MAX_ATTEMPTS} attempts.")


if __name__ == "__main__":
    main()
