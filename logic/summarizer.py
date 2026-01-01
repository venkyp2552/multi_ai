import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

try:
    from transformers import pipeline
    # Initialize the summarization pipeline globally to load it once
    # Using distilbart-cnn-12-6 for a good balance of speed and quality
    summarizer_pipeline = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")
    logger.info("Summarization model loaded successfully.")
except ImportError:
    summarizer_pipeline = None
    logger.warning("Transformers library not found. Using mock summarizer.")
except Exception as e:
    summarizer_pipeline = None
    logger.error(f"Error loading summarization model: {e}")

def summarize_text(text: str) -> str:
    """
    Summarizes the input text using a pre-trained transformer model.
    
    Args:
        text (str): The text to summarize.
        
    Returns:
        str: The summary of the text.
    """
    if not text or not text.strip():
        return "Please enter some text to summarize."
    
    if len(text.split()) < 30:
        return "Input text is too short to summarize. Please provide a longer text."

    if summarizer_pipeline:
        try:
            # Generate summary
            # max_length and min_length can be adjusted based on input size
            # For a generic tool, we use relative lengths or sensible defaults
            input_length = len(text.split())
            max_len = max(30, int(input_length * 0.5))
            min_len = max(10, int(input_length * 0.1))
            
            summary = summarizer_pipeline(text, max_length=max_len, min_length=min_len, do_sample=False)
            return summary[0]['summary_text']
        except Exception as e:
            return f"An error occurred during summarization: {str(e)}"
    else:
        # Fallback Mock logic
        sentences = text.split('.')
        summary = ". ".join(sentences[:2]) + "."
        return f"[MOCK] Transformers not installed or failed. First 2 sentences: {summary}"
