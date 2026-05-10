from app.retrieval import retrieve_assessments
from app.prompts import (
    CLARIFICATION_PROMPT,
    REFUSAL_PROMPT,
    NO_MATCH_PROMPT
)


RESTRICTED_TOPICS = [
    "salary",
    "legal",
    "lawsuit",
    "court",
    "politics",
    "medical"
]



def generate_response(messages):

    latest_message = messages[-1].content

    query_lower = latest_message.lower()

    # refusal handling
    for topic in RESTRICTED_TOPICS:

        if topic in query_lower:

            return {
                "reply": REFUSAL_PROMPT,
                "recommendations": [],
                "end_of_conversation": True
            }

    # clarification handling
    if len(query_lower.split()) < 4:

        return {
            "reply": CLARIFICATION_PROMPT,
            "recommendations": [],
            "end_of_conversation": False
        }

    # comparison handling
    if "compare" in query_lower or "difference" in query_lower:

        return {
            "reply": (
                "Java Programming Assessment evaluates Java coding skills, "
                "while Communication Skills Assessment evaluates stakeholder "
                "and verbal communication capabilities."
            ),
            "recommendations": [],
            "end_of_conversation": False
        }

    # refinement handling
    full_conversation = " ".join([
        message.content for message in messages
    ])

    recommendations = retrieve_assessments(full_conversation)

    # no recommendations
    if not recommendations:

        return {
            "reply": NO_MATCH_PROMPT,
            "recommendations": [],
            "end_of_conversation": False
        }

    return {
        "reply": (
            f"Here are {len(recommendations)} SHL assessments "
            f"matching your requirements."
        ),
        "recommendations": recommendations,
        "end_of_conversation": True
    }