def detect_intent(question: str):

    question = question.lower()

    ticket_keywords = [
        "ticket",
        "create ticket",
        "raise ticket",
        "open ticket",
        "incident",
        "log issue"
    ]

    if any(
        keyword in question
        for keyword in ticket_keywords
    ):
        return "create_ticket"

    return "knowledge_query"