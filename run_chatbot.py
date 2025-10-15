#!/usr/bin/env python3
"""
Health Assistant Chatbot Launcher
Choose which interface to run
"""

import sys
import os

def main():
    print("🏥 Health Assistant Chatbot Launcher")
    print("=" * 40)
    print("Choose an interface:")
    print("1. Command Line Interface")
    print("2. GUI Interface (tkinter)")
    print("3. Web Interface (Flask)")
    print("4. Demo Mode")
    print("5. Exit")
    
    while True:
        try:
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == '1':
                print("\nStarting Command Line Interface...")
                from health_chatbot import HealthChatbot
                chatbot = HealthChatbot()
                chatbot.chat()
                break
                
            elif choice == '2':
                print("\nStarting GUI Interface...")
                from gui_chatbot import main as gui_main
                gui_main()
                break
                
            elif choice == '3':
                print("\nStarting Web Interface...")
                print("The web interface will be available at: http://localhost:5001")
                print("Press Ctrl+C to stop the server")
                from web_chatbot import app
                app.run(debug=True, host='0.0.0.0', port=5001)
                break
                
            elif choice == '4':
                print("\nRunning Demo...")
                from demo import run_demo
                run_demo()
                break
                
            elif choice == '5':
                print("Goodbye! 👋")
                break
                
            else:
                print("Invalid choice. Please enter 1-5.")
                
        except KeyboardInterrupt:
            print("\n\nGoodbye! 👋")
            break
        except Exception as e:
            print(f"Error: {e}")
            print("Please make sure you're running this from the correct directory and have activated the virtual environment.")
            break

if __name__ == "__main__":
    main()
