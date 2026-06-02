from knowledge_base import knowledge_base


def get_response(user_input):

    user_input = user_input.lower().strip()

    # Exact match
    if user_input in knowledge_base:
        return knowledge_base[user_input]

    # Keyword-based matching
    keyword_map = {
        "python": "what is python",
        "pip": "what is pip",
        "pep": "what is pep",
        "class": "what is class",
        "object": "what is object",
        "inheritance": "what is inheritance",
        "polymorphism": "what is polymorphism",
        "encapsulation": "what is encapsulation",
        "abstraction": "what is abstraction",

        "ai": "what is ai",
        "artificial intelligence": "what is ai",
        "nlp": "what is nlp",
        "chatgpt": "what is chatgpt",
        "computer vision": "what is computer vision",

        "machine learning": "what is machine learning",
        "supervised": "what is supervised learning",
        "unsupervised": "what is unsupervised learning",
        "reinforcement": "what is reinforcement learning",

        "dbms": "what is dbms",
        "sql": "what is sql",
        "normalization": "what is normalization",
        "primary key": "what is primary key",
        "foreign key": "what is foreign key",

        "html": "what is html",
        "css": "what is css",
        "javascript": "what is javascript",
        "js": "what is javascript",

        "dom": "what is dom",
        "event": "what is event",

        "operating system": "what is operating system",
        "process": "what is process",
        "thread": "what is thread",
        "deadlock": "what is deadlock",

        "network": "what is network",
        "ip address": "what is ip address",
        "dns": "what is dns",
        "http": "what is http",
        "tcp": "what is tcp",

        "array": "what is array",
        "linked list": "what is linked list",
        "stack": "what is stack",
        "queue": "what is queue",
        "tree": "what is tree",
        "graph": "what is graph"
    }

    for keyword, question in keyword_map.items():

        if keyword in user_input:

            return knowledge_base.get(
                question,
                "Sorry, answer not available."
            )

    return "Sorry, I don't know that answer yet."