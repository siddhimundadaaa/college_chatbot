import json
from flask import Flask, render_template, request, jsonify

# Create the Flask app
app = Flask(__name__)

# --- Chatbot Logic Functions ---

def load_knowledge_base(file_path: str) -> dict:
    """Loads the knowledge base from a JSON file."""
    # The correction is in the line below
    with open(file_path, 'r') as file:
        data = json.load(file)
    knowledge_base = {item["question"]: item["answer"] for item in data["questions"]}
    return knowledge_base

def find_best_match(user_question: str, knowledge_base: dict) -> str | None:
    """Finds the best match for the user's question in the knowledge base."""
    user_words = set(user_question.lower().split())
    
    best_match_score = 0
    best_match_question = None

    for question in knowledge_base:
        kb_words = set(question.lower().split())
        common_words = user_words.intersection(kb_words)
        score = len(common_words)
        
        if score > best_match_score:
            best_match_score = score
            best_match_question = question
            
    return knowledge_base.get(best_match_question)

# --- Load the Knowledge Base ---
knowledge_base = load_knowledge_base('knowledge_base.json')


# --- Flask Routes ---

@app.route('/')
def home():
    """Serves the main HTML page."""
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    """Handles incoming chat messages."""
    user_message = request.json.get('message')
    if not user_message:
        return jsonify({'answer': 'Invalid request.'}), 400

    bot_response = find_best_match(user_message, knowledge_base)
    
    if not bot_response:
        bot_response = "I'm sorry, I don't have information about that. Please try rephrasing your question."
        
    return jsonify({'answer': bot_response})


# --- Run the App ---
if __name__ == '__main__':
    app.run(debug=True)