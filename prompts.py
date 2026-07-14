def get_prompt(code, language):

    return f"""
You are an expert software engineer.

Programming Language:
{language}

Code:

{code}

Requirements:

- Add meaningful inline comments.
- Add function documentation where appropriate.
- Do not change the code logic.
- Return only the commented code.
"""