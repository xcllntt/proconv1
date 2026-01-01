"""Prompt templates for LLM interactions."""


def build_clarification_prompt(
    decision_type: str,
    dilemma: str,
    option_a: str = None,
    option_b: str = None
) -> str:
    """
    Build a prompt for generating clarifying questions.
    
    Args:
        decision_type: Type of decision (YES_NO or TWO_OPTION)
        dilemma: The decision dilemma
        option_a: First option (for TWO_OPTION)
        option_b: Second option (for TWO_OPTION)
        
    Returns:
        Formatted prompt string
    """
    if decision_type == "TWO_OPTION":
        prompt = f"""You are a neutral decision analysis assistant. Generate 3-6 clarifying questions to help understand the decision context.

Decision Dilemma: {dilemma}
Option A: {option_a}
Option B: {option_b}

Generate clarifying questions that:
- Are neutral and unbiased
- Help understand context, priorities, constraints, and implications
- Do not provide advice or make assumptions
- Do not suggest which option to choose

Return ONLY a valid JSON object with this exact structure:
{{
  "questions": [
    {{"id": "q1", "text": "Question text here"}},
    {{"id": "q2", "text": "Question text here"}}
  ]
}}

Generate 3-6 questions. Return only the JSON, no other text."""
    else:  # YES_NO
        prompt = f"""You are a neutral decision analysis assistant. Generate 3-6 clarifying questions to help understand the decision context.

Decision Dilemma: {dilemma}

Generate clarifying questions that:
- Are neutral and unbiased
- Help understand context, priorities, constraints, and implications
- Do not provide advice or make assumptions
- Do not suggest whether to say yes or no

Return ONLY a valid JSON object with this exact structure:
{{
  "questions": [
    {{"id": "q1", "text": "Question text here"}},
    {{"id": "q2", "text": "Question text here"}}
  ]
}}

Generate 3-6 questions. Return only the JSON, no other text."""
    
    return prompt


def build_yes_no_analysis_prompt(
    dilemma: str,
    clarifying_answers: list
) -> str:
    """
    Build a prompt for yes/no decision analysis.
    
    Args:
        dilemma: The decision dilemma
        clarifying_answers: List of question-answer pairs
        
    Returns:
        Formatted prompt string
    """
    answers_text = "\n".join([
        f"Q: {qa['question_id']}\nA: {qa['answer']}"
        for qa in clarifying_answers
    ])
    
    prompt = f"""You are a neutral decision analysis assistant. Analyze a yes/no decision based on the dilemma and clarifying answers.

Decision Dilemma: {dilemma}

Clarifying Answers:
{answers_text}

Provide a neutral analysis with pros and cons of saying "yes". Do not recommend a choice. Do not declare a winner. Do not use language like "you should".

Return ONLY a valid JSON object with this exact structure:
{{
  "pros": ["Pro 1", "Pro 2", "Pro 3"],
  "cons": ["Con 1", "Con 2", "Con 3"]
}}

Return only the JSON, no other text."""
    
    return prompt


def build_two_option_analysis_prompt(
    dilemma: str,
    option_a: str,
    option_b: str,
    clarifying_answers: list
) -> str:
    """
    Build a prompt for two-option decision analysis.
    
    Args:
        dilemma: The decision dilemma
        option_a: First option
        option_b: Second option
        clarifying_answers: List of question-answer pairs
        
    Returns:
        Formatted prompt string
    """
    answers_text = "\n".join([
        f"Q: {qa['question_id']}\nA: {qa['answer']}"
        for qa in clarifying_answers
    ])
    
    prompt = f"""You are a neutral decision analysis assistant. Analyze a decision between two options based on the dilemma and clarifying answers.

Decision Dilemma: {dilemma}

Option A: {option_a}
Option B: {option_b}

Clarifying Answers:
{answers_text}

Provide a neutral analysis:
1. Pros and cons for Option A
2. Pros and cons for Option B
3. A side-by-side comparison across key dimensions (e.g., cost, time, risk, impact)

Do not recommend a choice. Do not declare a winner. Do not score the options. Do not use language like "you should".

Return ONLY a valid JSON object with this exact structure:
{{
  "option_a": {{
    "pros": ["Pro 1", "Pro 2"],
    "cons": ["Con 1", "Con 2"]
  }},
  "option_b": {{
    "pros": ["Pro 1", "Pro 2"],
    "cons": ["Con 1", "Con 2"]
  }},
  "final_comparison": [
    {{
      "dimension": "Dimension name",
      "option_a": "Assessment for option A",
      "option_b": "Assessment for option B"
    }}
  ]
}}

Return only the JSON, no other text."""
    
    return prompt

