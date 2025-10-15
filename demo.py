"""
Demo script for Health Assistant Chatbot
Shows example interactions and capabilities
"""

from health_chatbot import HealthChatbot

def run_demo():
    """Run a demonstration of the chatbot capabilities"""
    print("🏥 Health Assistant Chatbot Demo")
    print("=" * 50)
    
    # Initialize chatbot
    chatbot = HealthChatbot()
    
    # Demo questions
    demo_questions = [
        "Hello!",
        "What are the benefits of drinking water?",
        "How much sleep do I need?",
        "What foods are good for heart health?",
        "How can I manage stress?",
        "How can I prevent the common cold?",
        "tip",
        "topics"
    ]
    
    print("Running demo with sample questions...\n")
    
    for i, question in enumerate(demo_questions, 1):
        print(f"Demo {i}:")
        print(f"User: {question}")
        response = chatbot.get_response(question)
        print(f"HealthBot: {response}")
        print("-" * 50)
    
    print("\n🎉 Demo completed!")
    print("The chatbot is ready to use. Run one of the following:")
    print("  • python health_chatbot.py (command line)")
    print("  • python gui_chatbot.py (GUI)")
    print("  • python web_chatbot.py (web interface)")

if __name__ == "__main__":
    run_demo()


