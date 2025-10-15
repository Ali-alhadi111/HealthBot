# 🤖 WellAI - Health Assistant Chatbot

A comprehensive AI-powered health assistant chatbot that provides basic health tips, answers health-related questions, and offers wellness guidance. Built with Python, NLTK, and Flask for natural language processing.

## ⚠️ Important Medical Disclaimer

**This chatbot provides general health information for educational purposes only. It is NOT a substitute for professional medical advice, diagnosis, or treatment. Always consult with qualified healthcare professionals for medical concerns, emergencies, or specific health questions.**

## 🌟 Features

- **Intelligent Q&A**: Answers health-related questions using natural language processing
- **Health Tips**: Provides random health tips and wellness advice
- **Multiple Interfaces**: 
  - Command-line interface
  - GUI application (tkinter)
  - Web application (Flask)
- **Emergency Detection**: Recognizes emergency keywords and provides appropriate guidance
- **Topic Categories**: Covers general health, nutrition, mental health, and prevention
- **Similarity Matching**: Uses Jaccard similarity and keyword matching for accurate responses
- **Proper Disclaimers**: Includes medical disclaimers with every response

## 📋 Requirements

- Python 3.7+
- NLTK (Natural Language Toolkit)
- Flask (for web interface)
- tkinter (usually included with Python)
- colorama (for colored terminal output)

## 🚀 Installation

### Quick Start (Recommended)
```bash
# Make the startup script executable and run it
chmod +x start.sh
./start.sh
```

### Manual Installation

1. **Create and activate virtual environment:**
   ```bash
   python3 -m venv healthbot_env
   source healthbot_env/bin/activate  # On Windows: healthbot_env\Scripts\activate
   ```

2. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Download NLTK data (done automatically on first run):**
   - The chatbot will automatically download required NLTK data on first run
   - Required data: punkt, stopwords, averaged_perceptron_tagger, wordnet

## 🎯 Usage

### Easy Launcher (Recommended)
```bash
python run_chatbot.py
```
This will give you a menu to choose between different interfaces.

### Individual Interfaces

#### 1. Command Line Interface
```bash
python health_chatbot.py
```

#### 2. GUI Application
```bash
python gui_chatbot.py
```

#### 3. Web Application
```bash
python web_chatbot.py
```
Then open your browser and go to: `http://localhost:5001`

#### 4. Demo Mode
```bash
python demo.py
```

## 💬 Example Interactions

**User:** "What are the benefits of drinking water?"
**HealthBot:** "Drinking adequate water helps maintain body temperature, lubricates joints, protects spinal cord and sensitive tissues, aids digestion, flushes out waste, and keeps skin healthy. Aim for 8-10 glasses daily."

**User:** "How can I manage stress?"
**HealthBot:** "Practice deep breathing, meditation, or yoga. Exercise regularly, maintain social connections, get adequate sleep, and consider talking to a mental health professional if stress becomes overwhelming."

**User:** "tip"
**HealthBot:** "💡 Health Tip: Stay hydrated by drinking water throughout the day"

## 🧠 How It Works

1. **Text Preprocessing**: User input is cleaned, tokenized, and lemmatized
2. **Similarity Matching**: Uses Jaccard similarity and keyword matching to find the best matching question
3. **Response Generation**: Returns the most relevant answer from the knowledge base
4. **Fallback Handling**: Provides general health tips when no specific match is found
5. **Emergency Detection**: Recognizes emergency keywords and provides appropriate guidance

## 📚 Knowledge Base Categories

- **General Health**: Basic health information, sleep, exercise
- **Nutrition**: Diet, superfoods, heart-healthy foods
- **Mental Health**: Stress management, depression awareness
- **Prevention**: Disease prevention, hygiene tips
- **Emergency**: Emergency response guidance

## 🔧 Customization

### Adding New Q&A Pairs
Edit `health_knowledge.py` to add new questions and answers:

```python
{
    "question": "Your question here?",
    "answer": "Your detailed answer here.",
    "keywords": ["keyword1", "keyword2", "keyword3"]
}
```

### Adding New Health Tips
Add tips to the `HEALTH_TIPS` list in `health_knowledge.py`:

```python
HEALTH_TIPS = [
    "Your new health tip here",
    # ... existing tips
]
```

## 🛡️ Safety Features

- **Medical Disclaimers**: Every response includes appropriate medical disclaimers
- **Emergency Detection**: Recognizes emergency keywords and provides immediate guidance
- **Professional Advice**: Always recommends consulting healthcare professionals
- **Educational Focus**: Provides general information, not medical advice

## 📁 Project Structure

```
HealthBot/
├── health_chatbot.py      # Main chatbot class and CLI interface
├── health_knowledge.py    # Knowledge base and health tips
├── gui_chatbot.py         # GUI application (tkinter)
├── web_chatbot.py         # Web application (Flask)
├── templates/
│   └── index.html         # Web interface template
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 🤝 Contributing

Feel free to contribute by:
- Adding more health Q&A pairs
- Improving the natural language processing
- Adding new features
- Enhancing the user interfaces

## 📄 License

This project is for educational purposes. Please ensure you include proper medical disclaimers when using or modifying this code.

## 🆘 Support

If you encounter any issues:
1. Check that all dependencies are installed correctly
2. Ensure NLTK data is downloaded
3. Verify Python version compatibility (3.7+)

Remember: This chatbot is for educational purposes only and should never replace professional medical advice!
