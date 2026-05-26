def evaluate_response(prompt, response):
    # Simple scoring logic (you can upgrade later)
    score = 0

    if len(response) > 50:
        score += 30
    if prompt.lower() in response.lower():
        score += 40
    if "error" not in response.lower():
        score += 30

    return score