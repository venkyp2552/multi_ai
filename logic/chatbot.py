import logging
import os
import google.generativeai as genai

logger = logging.getLogger(__name__)

# Configure Gemini API
API_KEY = "AIzaSyAKimlwhVltFd1dbAjX8kK93DuN-kiZbrY"
try:
    genai.configure(api_key=API_KEY)
    
    # Dynamically find a supported model
    available_models = []
    selected_model_name = None
    
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            available_models.append(m.name)
            
    # Prefer gemini-1.5, then gemini-pro, then anything else
    priorities = ['models/gemini-1.5-flash', 'models/gemini-1.5-pro', 'models/gemini-pro']
    
    for p in priorities:
        if p in available_models:
            selected_model_name = p
            break
            
    # Fallback to first available if no priority match
    if not selected_model_name and available_models:
        selected_model_name = available_models[0]
        
    if selected_model_name:
        model = genai.GenerativeModel(selected_model_name)
        logger.info(f"Gemini model configured successfully: {selected_model_name}")
    else:
        model = None
        logger.error("No suitable Gemini model found for this key.")
        
except Exception as e:
    model = None
    logger.error(f"Error configuring Gemini model: {e}")

def chat_response(message: str, history_context=None) -> str:
    """
    Generates a response using Google's Gemini Pro model.
    """
    if not message or not message.strip():
        return "Thinking..."

    if model:
        try:
            # Generate content
            # For a simple stateless call we just send the message. 
            # Ideally we would construct a chat session with history.
            response = model.generate_content(message)
            return response.text
        except Exception as e:
            return f"Gemini Error: {str(e)}"
    else:
        return "[Error] Gemini model not configured correctly."

