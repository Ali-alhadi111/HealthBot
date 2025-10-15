"""
Setup script for Health Assistant Chatbot
Installs dependencies and downloads required NLTK data
"""

import subprocess
import sys

def install_requirements():
    """Install required packages from requirements.txt"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False

def download_nltk_data():
    """Download required NLTK data"""
    print("📚 Downloading NLTK data...")
    try:
        import nltk
        nltk.download('punkt', quiet=True)
        nltk.download('stopwords', quiet=True)
        nltk.download('averaged_perceptron_tagger', quiet=True)
        nltk.download('wordnet', quiet=True)
        print("✅ NLTK data downloaded successfully!")
        return True
    except ImportError:
        print("❌ NLTK not found. Please install requirements first.")
        return False
    except Exception as e:
        print(f"❌ Error downloading NLTK data: {e}")
        return False

def main():
    """Main setup function"""
    print("🏥 Health Assistant Chatbot Setup")
    print("=" * 40)
    
    # Install requirements
    if not install_requirements():
        print("Setup failed. Please check your Python environment and try again.")
        return
    
    # Download NLTK data
    if not download_nltk_data():
        print("Setup completed with warnings. NLTK data will be downloaded on first run.")
    
    print("\n🎉 Setup completed successfully!")
    print("\nYou can now run the chatbot using:")
    print("  • Command line: python health_chatbot.py")
    print("  • GUI: python gui_chatbot.py")
    print("  • Web app: python web_chatbot.py")
    print("\n⚠️  Remember: This chatbot provides general health information only.")
    print("   Always consult healthcare professionals for medical advice.")

if __name__ == "__main__":
    main()
