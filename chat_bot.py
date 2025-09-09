#!/usr/bin/env python3
"""
Minimal Gemini API Console Chat
Created by Sergie Code
"""

import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

class GeminiChat:
    def __init__(self):
        # Get API key
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            print("❌ Error: GEMINI_API_KEY not found in .env file")
            exit(1)
        
        # Configure and initialize
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('models/gemini-1.5-flash')
        self.chat = self.model.start_chat(history=[])
        print("🤖 Gemini Chat ready!")
    
    def send_message(self, message):
        try:
            response = self.chat.send_message(message)
            return response.text
        except Exception as e:
            if "429" in str(e):
                return "⏳ Rate limit exceeded. Please wait and try again."
            return f"❌ Error: {str(e)}"
    
    def run(self):
        print("� Start chatting! Type 'quit' to exit.\n")
        
        while True:
            try:
                user_input = input("👤 You: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("👋 Goodbye!")
                    break
                
                if not user_input:
                    continue
                
                print("🤖 Gemini:", self.send_message(user_input))
                print()
                
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break

if __name__ == "__main__":
    bot = GeminiChat()
    bot.run()
