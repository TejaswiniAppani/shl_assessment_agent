import json


CATALOG_PATH = "data/catalog.json"


with open(CATALOG_PATH, "r", encoding="utf-8") as file:
    SHL_CATALOG = json.load(file)


# Custom metadata for matching
CUSTOM_TAGS = {
    "java": [
        "programming",
        "developer",
        "software"
    ],
    "communication": [
        "communication",
        "personality",
        "behavior"
    ],
    "stakeholder": [
        "communication",
        "personality",
        "behavior"
    ],
    "python": [
        "programming",
        "developer"
    ],
    "frontend": [
        "javascript",
        "frontend",
        "developer"
    ],
    "leadership": [
        "leadership",
        "manager"
    ]
}


def retrieve_assessments(query: str):

    query_lower = query.lower()

    recommendations = []

    for assessment in SHL_CATALOG:

        name_lower = assessment["name"].lower()

        score = 0

        for query_word, related_terms in CUSTOM_TAGS.items():

            if query_word in query_lower:

                for term in related_terms:

                    if term in name_lower:

                        score += 1

        # fallback matching
        for word in query_lower.split():

            if word in name_lower:

                score += 1

        if score > 0:

            recommendations.append({
                "name": assessment["name"],
                "url": assessment["url"],
                "test_type": assessment["test_type"],
                "score": score
            })

    # sort by score
    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    # remove duplicates
    final_results = []

    seen = set()

    for rec in recommendations:

        if rec["name"] not in seen:

            final_results.append({
                "name": rec["name"],
                "url": rec["url"],
                "test_type": rec["test_type"]
            })

            seen.add(rec["name"])

    # fallback recommendations
    if not final_results:

        final_results = SHL_CATALOG[:3]

    return final_results[:10]