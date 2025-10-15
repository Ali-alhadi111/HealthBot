"""
GUI Health Assistant Chatbot using tkinter
Provides a user-friendly graphical interface for the health chatbot
"""

try:
    import tkinter as tk
    from tkinter import ttk, scrolledtext, messagebox
    TKINTER_AVAILABLE = True
except ImportError:
    TKINTER_AVAILABLE = False
    print("⚠️  tkinter is not available on your system.")
    print("   This is common on some Python installations.")
    print("   You can still use the command line or web interface.")

import threading
from health_chatbot import HealthChatbot

class HealthChatbotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🏥 Health Assistant Chatbot")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f8ff')
        
        # Initialize chatbot
        self.chatbot = HealthChatbot()
        
        # Create GUI elements
        self.create_widgets()
        
        # Add welcome message
        self.add_message("HealthBot", "Welcome to the Health Assistant! I'm here to help with health tips and answer your questions. Type 'tip' for a random health tip or 'topics' for available topics.")

    def create_widgets(self):
        """Create and arrange GUI widgets"""
        # Title
        title_label = tk.Label(
            self.root, 
            text="🏥 Health Assistant Chatbot", 
            font=("Arial", 16, "bold"),
            bg='#f0f8ff',
            fg='#2c3e50'
        )
        title_label.pack(pady=10)
        
        # Disclaimer
        disclaimer_label = tk.Label(
            self.root,
            text="⚠️ This chatbot provides general health information only. Always consult healthcare professionals for medical advice.",
            font=("Arial", 9),
            bg='#f0f8ff',
            fg='#e74c3c',
            wraplength=750
        )
        disclaimer_label.pack(pady=5)
        
        # Chat display area
        self.chat_display = scrolledtext.ScrolledText(
            self.root,
            height=25,
            width=90,
            font=("Arial", 10),
            bg='white',
            fg='#2c3e50',
            wrap=tk.WORD,
            state=tk.DISABLED
        )
        self.chat_display.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        # Input frame
        input_frame = tk.Frame(self.root, bg='#f0f8ff')
        input_frame.pack(pady=10, padx=20, fill=tk.X)
        
        # User input entry
        self.user_input = tk.Entry(
            input_frame,
            font=("Arial", 11),
            width=70
        )
        self.user_input.pack(side=tk.LEFT, padx=(0, 10))
        self.user_input.bind('<Return>', self.send_message)
        
        # Send button
        send_button = tk.Button(
            input_frame,
            text="Send",
            command=self.send_message,
            font=("Arial", 10, "bold"),
            bg='#3498db',
            fg='white',
            width=10,
            height=1
        )
        send_button.pack(side=tk.LEFT)
        
        # Quick action buttons frame
        buttons_frame = tk.Frame(self.root, bg='#f0f8ff')
        buttons_frame.pack(pady=5)
        
        # Quick action buttons
        tip_button = tk.Button(
            buttons_frame,
            text="💡 Random Health Tip",
            command=self.get_random_tip,
            font=("Arial", 9),
            bg='#27ae60',
            fg='white',
            width=15
        )
        tip_button.pack(side=tk.LEFT, padx=5)
        
        topics_button = tk.Button(
            buttons_frame,
            text="📚 Available Topics",
            command=self.show_topics,
            font=("Arial", 9),
            bg='#9b59b6',
            fg='white',
            width=15
        )
        topics_button.pack(side=tk.LEFT, padx=5)
        
        clear_button = tk.Button(
            buttons_frame,
            text="🗑️ Clear Chat",
            command=self.clear_chat,
            font=("Arial", 9),
            bg='#e74c3c',
            fg='white',
            width=15
        )
        clear_button.pack(side=tk.LEFT, padx=5)
        
        # Focus on input field
        self.user_input.focus()

    def add_message(self, sender, message):
        """Add a message to the chat display"""
        self.chat_display.config(state=tk.NORMAL)
        
        # Add sender name with color
        if sender == "You":
            self.chat_display.insert(tk.END, f"{sender}: ", "user")
        else:
            self.chat_display.insert(tk.END, f"{sender}: ", "bot")
        
        # Add message
        self.chat_display.insert(tk.END, f"{message}\n\n")
        
        # Configure tags for colors
        self.chat_display.tag_configure("user", foreground="#2c3e50", font=("Arial", 10, "bold"))
        self.chat_display.tag_configure("bot", foreground="#27ae60", font=("Arial", 10, "bold"))
        
        # Scroll to bottom
        self.chat_display.see(tk.END)
        self.chat_display.config(state=tk.DISABLED)

    def send_message(self, event=None):
        """Send user message and get bot response"""
        user_message = self.user_input.get().strip()
        
        if not user_message:
            return
        
        # Add user message to chat
        self.add_message("You", user_message)
        
        # Clear input field
        self.user_input.delete(0, tk.END)
        
        # Get bot response in a separate thread to prevent GUI freezing
        threading.Thread(target=self.get_bot_response, args=(user_message,), daemon=True).start()

    def get_bot_response(self, user_message):
        """Get bot response and update GUI"""
        try:
            response = self.chatbot.get_response(user_message)
            # Update GUI in main thread
            self.root.after(0, lambda: self.add_message("HealthBot", response))
        except Exception as e:
            error_msg = f"Sorry, I encountered an error: {str(e)}"
            self.root.after(0, lambda: self.add_message("HealthBot", error_msg))

    def get_random_tip(self):
        """Get and display a random health tip"""
        tip = self.chatbot.get_random_health_tip()
        self.add_message("HealthBot", tip)

    def show_topics(self):
        """Show available health topics"""
        topics = self.chatbot.get_available_topics()
        self.add_message("HealthBot", topics)

    def clear_chat(self):
        """Clear the chat display"""
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.delete(1.0, tk.END)
        self.chat_display.config(state=tk.DISABLED)
        self.add_message("HealthBot", "Chat cleared! How can I help you today?")

def main():
    if not TKINTER_AVAILABLE:
        print("\n❌ GUI Interface is not available.")
        print("   Please use one of these alternatives:")
        print("   • Command line: python health_chatbot.py")
        print("   • Web interface: python web_chatbot.py")
        print("   • Demo mode: python demo.py")
        return
    
    root = tk.Tk()
    app = HealthChatbotGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
