"""
Health Knowledge Base for the Health Assistant Chatbot
Contains Q&A pairs and health tips with proper categorization
"""

HEALTH_KNOWLEDGE = {
    "general_health": [
        {
            "question": "What are the benefits of drinking water?",
            "answer": "Drinking adequate water helps maintain body temperature, lubricates joints, protects spinal cord and sensitive tissues, aids digestion, flushes out waste, and keeps skin healthy. Aim for 8-10 glasses daily.",
            "keywords": ["water", "hydration", "drinking", "benefits", "health"]
        },
        {
            "question": "How much sleep do I need?",
            "answer": "Adults typically need 7-9 hours of sleep per night. Good sleep improves memory, immune function, mood, and overall health. Maintain a consistent sleep schedule.",
            "keywords": ["sleep", "rest", "hours", "bedtime", "insomnia"]
        },
        {
            "question": "What are the benefits of exercise?",
            "answer": "Regular exercise strengthens your heart, improves circulation, helps maintain healthy weight, boosts mood, increases energy, and reduces risk of chronic diseases. Aim for 150 minutes of moderate activity weekly.",
            "keywords": ["exercise", "workout", "fitness", "physical activity", "gym"]
        }
    ],
    
    "nutrition": [
        {
            "question": "What foods are good for heart health?",
            "answer": "Heart-healthy foods include fatty fish (salmon, mackerel), nuts, berries, leafy greens, whole grains, olive oil, and avocados. Limit processed foods, salt, and saturated fats.",
            "keywords": ["heart", "cardiac", "cholesterol", "blood pressure", "cardiovascular"]
        },
        {
            "question": "How can I boost my immune system?",
            "answer": "Eat a balanced diet rich in fruits, vegetables, and lean proteins. Get adequate sleep, exercise regularly, manage stress, stay hydrated, and consider vitamin D and zinc supplements.",
            "keywords": ["immune", "immunity", "vitamins", "supplements", "cold", "flu"]
        },
        {
            "question": "What are superfoods?",
            "answer": "Superfoods are nutrient-dense foods like blueberries, spinach, salmon, nuts, quinoa, and green tea. They're rich in antioxidants, vitamins, and minerals that support overall health.",
            "keywords": ["superfoods", "antioxidants", "nutrients", "healthy foods", "vitamins"]
        }
    ],
    
    "mental_health": [
        {
            "question": "How can I manage stress?",
            "answer": "Practice deep breathing, meditation, or yoga. Exercise regularly, maintain social connections, get adequate sleep, and consider talking to a mental health professional if stress becomes overwhelming.",
            "keywords": ["stress", "anxiety", "relaxation", "meditation", "mental health"]
        },
        {
            "question": "What are signs of depression?",
            "answer": "Signs include persistent sadness, loss of interest in activities, fatigue, changes in sleep or appetite, difficulty concentrating, and feelings of hopelessness. Seek professional help if experiencing these symptoms.",
            "keywords": ["depression", "sadness", "mood", "mental health", "therapy"]
        }
    ],
    
    "prevention": [
        {
            "question": "How can I prevent the common cold?",
            "answer": "Wash hands frequently, avoid touching your face, get adequate sleep, eat a balanced diet, exercise regularly, and avoid close contact with sick people. Consider annual flu vaccination.",
            "keywords": ["cold", "flu", "prevention", "vaccination", "hygiene"]
        },
        {
            "question": "What are cancer prevention tips?",
            "answer": "Don't smoke, limit alcohol, maintain healthy weight, eat plenty of fruits and vegetables, exercise regularly, protect skin from sun, and get recommended screenings.",
            "keywords": ["cancer", "prevention", "screening", "tobacco", "sun protection"]
        }
    ],
    
    "emergency": [
        {
            "question": "What should I do in a medical emergency?",
            "answer": "Call emergency services immediately (911). Stay calm, provide clear information about the situation, and follow any first aid instructions given by the operator.",
            "keywords": ["emergency", "911", "urgent", "ambulance", "crisis"]
        }
    ]
}

HEALTH_TIPS = [
    "Stay hydrated by drinking water throughout the day",
    "Take regular breaks from screens to protect your eyes",
    "Practice good hand hygiene to prevent illness",
    "Maintain a balanced diet with plenty of fruits and vegetables",
    "Get regular exercise, even if it's just a short walk",
    "Prioritize sleep and maintain a consistent sleep schedule",
    "Manage stress through relaxation techniques",
    "Stay socially connected with friends and family",
    "Get regular health check-ups and screenings",
    "Limit processed foods and added sugars"
]

DISCLAIMER = """
⚠️  IMPORTANT MEDICAL DISCLAIMER ⚠️

This health assistant chatbot provides general health information for educational purposes only. 
It is NOT a substitute for professional medical advice, diagnosis, or treatment.

ALWAYS consult with qualified healthcare professionals for:
- Medical emergencies
- Specific health concerns
- Medication questions
- Treatment decisions
- Any persistent or severe symptoms

Never ignore professional medical advice or delay seeking it because of information from this chatbot.
"""


