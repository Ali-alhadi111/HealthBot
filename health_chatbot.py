"""
Health Assistant Chatbot
A conversational AI that provides basic health tips and answers health-related questions
"""

import nltk
import re
import random
from collections import Counter
import math
from health_knowledge import HEALTH_KNOWLEDGE, HEALTH_TIPS, DISCLAIMER

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger')

from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')

class HealthChatbot:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        
        # Prepare knowledge base
        self.qa_pairs = []
        self.questions = []
        self.answers = []
        self.keywords_list = []
        
        self._prepare_knowledge_base()
        
        # Greeting responses
        self.greetings = [
            "Hello! I'm WellAI, your health assistant. How can I help you today?",
            "Hi there! I'm WellAI, here to provide health tips and answer your questions.",
            "Welcome! I'm WellAI, your health companion. What would you like to know?",
            "Hello! I'm WellAI, ready to help you learn about health and wellness. Ask me anything!"
        ]
        
        # Fallback responses
        self.fallback_responses = [
            "I understand you're asking about health. While I don't have specific information about that, here's a general health tip: " + random.choice(HEALTH_TIPS),
            "That's an interesting health question. I'd recommend consulting a healthcare professional for specific advice. In the meantime, here's a helpful tip: " + random.choice(HEALTH_TIPS),
            "I'm still learning about that topic. For now, here's a general wellness tip: " + random.choice(HEALTH_TIPS)
        ]

    def _prepare_knowledge_base(self):
        """Prepare the knowledge base for similarity matching"""
        for category, qa_list in HEALTH_KNOWLEDGE.items():
            for qa in qa_list:
                self.qa_pairs.append(qa)
                self.questions.append(qa['question'])
                self.answers.append(qa['answer'])
                self.keywords_list.append(' '.join(qa['keywords']))

    def _calculate_tfidf_similarity(self, text1, text2):
        """Calculate TF-IDF similarity between two texts"""
        # Simple TF-IDF implementation
        words1 = set(self._preprocess_text(text1).split())
        words2 = set(self._preprocess_text(text2).split())
        
        if not words1 or not words2:
            return 0
        
        # Calculate Jaccard similarity as a simple alternative
        intersection = len(words1.intersection(words2))
        union = len(words1.union(words2))
        
        return intersection / union if union > 0 else 0

    def _preprocess_text(self, text):
        """Preprocess text for better matching"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters and digits
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        
        # Tokenize
        tokens = word_tokenize(text)
        
        # Remove stopwords and lemmatize
        processed_tokens = []
        for token in tokens:
            if token not in self.stop_words and len(token) > 2:
                lemmatized = self.lemmatizer.lemmatize(token)
                processed_tokens.append(lemmatized)
        
        return ' '.join(processed_tokens)

    def _calculate_similarity(self, user_input):
        """Calculate similarity between user input and knowledge base"""
        processed_input = self._preprocess_text(user_input)
        
        if not processed_input.strip():
            return None, 0
        
        # Calculate similarities with questions
        question_similarities = []
        for question in self.questions:
            similarity = self._calculate_tfidf_similarity(user_input, question)
            question_similarities.append(similarity)
        
        # Calculate similarities with keywords
        keyword_similarities = []
        for keywords in self.keywords_list:
            similarity = self._calculate_tfidf_similarity(user_input, keywords)
            keyword_similarities.append(similarity)
        
        # Combine similarities (weighted average)
        combined_similarities = []
        for i in range(len(question_similarities)):
            combined = (question_similarities[i] * 0.7) + (keyword_similarities[i] * 0.3)
            combined_similarities.append(combined)
        
        # Find best match
        max_similarity = max(combined_similarities)
        best_match_index = combined_similarities.index(max_similarity)
        
        return best_match_index, max_similarity

    def _detect_greeting(self, user_input):
        """Detect if user input is a greeting"""
        greeting_words = ['hello', 'hi', 'hey', 'good morning', 'good afternoon', 'good evening', 'greetings']
        processed_input = self._preprocess_text(user_input)
        
        for greeting in greeting_words:
            if greeting in processed_input:
                return True
        return False

    def _detect_emergency(self, user_input):
        """Detect if user input indicates a medical emergency"""
        emergency_keywords = ['emergency', 'urgent', 'help', 'pain', 'bleeding', 'unconscious', 'can\'t breathe', 'chest pain', 'heart attack', 'stroke']
        processed_input = self._preprocess_text(user_input)
        
        for keyword in emergency_keywords:
            if keyword in processed_input:
                return True
        return False

    def get_response(self, user_input):
        """Get response for user input"""
        user_input = user_input.strip()
        
        if not user_input:
            return "Please ask me a health-related question or say hello!"
        
        # Check for special commands
        if user_input.lower() == 'tip':
            return self.get_random_health_tip()
        elif user_input.lower() == 'topics':
            return self.get_available_topics()
        
        # Check for greetings
        if self._detect_greeting(user_input):
            return random.choice(self.greetings)
        
        # Check for emergency
        if self._detect_emergency(user_input):
            return f"🚨 EMERGENCY DETECTED 🚨\n\nIf this is a medical emergency, please:\n1. Call 911 immediately\n2. Stay calm and follow operator instructions\n3. Do not rely on this chatbot for emergency medical advice\n\n{DISCLAIMER}"
        
        # Find best matching response
        best_match_index, similarity_score = self._calculate_similarity(user_input)
        
        if similarity_score > 0.1:  # Threshold for good match
            response = self.answers[best_match_index]
            return f"{response}\n\n{DISCLAIMER}"
        else:
            # Try keyword-based matching as fallback
            processed_input = self._preprocess_text(user_input)
            for i, keywords in enumerate(self.keywords_list):
                keyword_words = set(keywords.split())
                input_words = set(processed_input.split())
                if keyword_words.intersection(input_words):
                    response = self.answers[i]
                    return f"{response}\n\n{DISCLAIMER}"
            
            # Provide fallback response with health tip
            return f"{random.choice(self.fallback_responses)}\n\n{DISCLAIMER}"

    def get_random_health_tip(self):
        """Get a random health tip"""
        return f"💡 Health Tip: {random.choice(HEALTH_TIPS)}\n\n{DISCLAIMER}"

    def get_available_topics(self):
        """Get list of available health topics"""
        topics = list(HEALTH_KNOWLEDGE.keys())
        return f"Available health topics: {', '.join(topics).replace('_', ' ').title()}\n\nAsk me about any of these topics for more information!"

    def chat(self):
        """Interactive chat interface"""
        print("🏥 Health Assistant Chatbot 🏥")
        print("=" * 50)
        print("Type 'quit' to exit, 'tip' for a random health tip, 'topics' for available topics")
        print(DISCLAIMER)
        print("=" * 50)
        
        while True:
            user_input = input("\nYou: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("HealthBot: Thank you for using the Health Assistant! Stay healthy! 👋")
                break
            elif user_input.lower() == 'tip':
                print(f"HealthBot: {self.get_random_health_tip()}")
            elif user_input.lower() == 'topics':
                print(f"HealthBot: {self.get_available_topics()}")
            else:
                response = self.get_response(user_input)
                print(f"HealthBot: {response}")

if __name__ == "__main__":
    chatbot = HealthChatbot()
    chatbot.chat()
