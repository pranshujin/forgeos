import subprocess


def get_git_diff() -> str:
    """
    Gets the current uncommitted git diff from this repo.
    Equivalent to running: git diff
    """
    result = subprocess.run(
        ["git", "diff"],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr)

    return result.stdout