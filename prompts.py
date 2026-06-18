def build_analysis_prompt(diff: str) -> str:
    return f"""
You are ForgeOS, an AI engineering reviewer.

Analyze this Git diff and return:

1. Summary of what changed
2. Why this change matters
3. Potential risks
4. Affected areas
5. Suggested tests
6. Follow-up engineering tasks

Be specific, practical, and concise.

Git diff:
{diff}
"""