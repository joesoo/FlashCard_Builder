from flask import Blueprint, request

flashcards_bp = Blueprint("flashcards", __name__)

@flashcards_bp.post("/flashcards") 
def create_flashcards():
    data =  request.get_json(silent=True)

    if not isinstance(data, dict):
        return {"error": "Missing Json obj"}, 400

    notes = data.get("notes")

    if not isinstance(notes, str) or not notes.strip():
        return {"error": "Notes is not in string format or contains nothing"}, 400

    return {
        "cards" : [
            {
                "question": "What is 2 + 2?",
                "answer": "4", 
            }
        ]
    }

