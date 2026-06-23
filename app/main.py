from fastapi import FastAPI, HTTPException

from app.models import AskRequest
from app.services.intent_service import detect_intent
from app.services.ticket_service import ticket_service
from app.services.rag_service import rag_service
from app.services.llm_service import llm_service
from app.services.memory_service import memory_service

app = FastAPI(
    title="AI IT Support Assistant",
    version="1.0.0"
)


@app.get("/")
def health_check():
    return {
        "status": "running",
        "service": "AI IT Support Assistant"
    }


def handle_knowledge_query(
    question: str,
    session_id: str
):

    context = rag_service.retrieve(question)

    history = memory_service.get_history(
        session_id
    )

    prompt = f"""
You are an IT Support Assistant.

Use ONLY the provided knowledge base context.

Conversation History:
{history}

Knowledge Base Context:
{context}

User Question:
{question}

Instructions:
- Answer clearly and professionally.
- If the answer is not present in the context, say you do not have enough information.
- Keep the answer concise.
"""

    response = llm_service.generate(
        prompt
    )

    memory_service.add_message(
        session_id,
        "user",
        question
    )

    memory_service.add_message(
        session_id,
        "assistant",
        response
    )

    return response


def handle_ticket_creation(
    question: str,
    session_id: str
):

    ticket = ticket_service.create_ticket(
        question
    )

    response = f"""
Ticket created successfully.

Ticket ID: {ticket['ticket_id']}
Status: {ticket['status']}
Issue: {ticket['issue']}
"""

    memory_service.add_message(
        session_id,
        "user",
        question
    )

    memory_service.add_message(
        session_id,
        "assistant",
        response
    )

    return response.strip()


@app.post("/ask")
def ask_question(request: AskRequest):

    try:

        intent = detect_intent(
            request.question
        )

        if intent == "create_ticket":

            response = handle_ticket_creation(
                request.question,
                request.session_id
            )

        else:

            response = handle_knowledge_query(
                request.question,
                request.session_id
            )

        return {
            "response": response
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Error processing request: {str(e)}"
        )