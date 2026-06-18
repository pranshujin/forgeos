from analyzer import analyze_diff
from git_reader import get_git_diff


def main():
    diff = get_git_diff()

    if not diff.strip():
        print("No git changes found. Make a code change first, then run ForgeOS again.")
        return

    result = analyze_diff(diff)

    print("\n=== ForgeOS Analysis ===\n")
    print(result)


if __name__ == "__main__":
    main()