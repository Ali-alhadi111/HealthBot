"""
Web-based Health Assistant Chatbot using Flask
Provides a web interface for the health chatbot
"""

from flask import Flask, render_template, request, jsonify
from health_chatbot import HealthChatbot
import json

app = Flask(__name__)
chatbot = HealthChatbot()

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'response': 'Please enter a message.'})
        
        # Get bot response
        response = chatbot.get_response(user_message)
        
        return jsonify({'response': response})
    
    except Exception as e:
        return jsonify({'response': f'Sorry, I encountered an error: {str(e)}'})

@app.route('/tip', methods=['GET'])
def get_tip():
    """Get a random health tip"""
    try:
        tip = chatbot.get_random_health_tip()
        return jsonify({'response': tip})
    except Exception as e:
        return jsonify({'response': f'Error getting tip: {str(e)}'})

@app.route('/topics', methods=['GET'])
def get_topics():
    """Get available topics"""
    try:
        topics = chatbot.get_available_topics()
        return jsonify({'response': topics})
    except Exception as e:
        return jsonify({'response': f'Error getting topics: {str(e)}'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
