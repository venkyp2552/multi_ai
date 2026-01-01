import logging

logger = logging.getLogger(__name__)

try:
    from transformers import pipeline
    # Using distilgpt2 for fast text generation
    generator_pipeline = pipeline("text-generation", model="distilgpt2")
    logger.info("Generation model loaded successfully.")
except ImportError:
    generator_pipeline = None
    logger.warning("Transformers library not found. Using mock generator.")
except Exception as e:
    generator_pipeline = None
    logger.error(f"Error loading generation model: {e}")

def generate_ideas(topic: str) -> str:
    """
    Generates creative ideas based on a given topic/keyword.
    
    Args:
        topic (str): The input topic.
        
    Returns:
        str: A formatted string of generated ideas.
    """
    if not topic or not topic.strip():
        return "Please enter a topic to generate ideas for."

    if generator_pipeline:
        try:
            prompt = f"List 5 creative ideas for {topic}:\n1."
            # diverse decoding
            result = generator_pipeline(
                prompt, 
                max_length=150, 
                num_return_sequences=1, 
                temperature=0.9, 
                top_k=50, 
                top_p=0.95, 
                truncation=True
            )
            generated_text = result[0]['generated_text']
            
            # Clean up the output to ensure it looks like a list
            # Steps: Remove the prompt part if needed, ensure newlines
            # distilgpt2 often repeats or continues. We'll present the raw output but cleaned slightly.
            
            clean_output = generated_text.replace(prompt, "1.")
            if not clean_output.startswith("1."):
                 clean_output = "1. " + clean_output
                 
            return f"**Ideas for '{topic}':**\n\n{generated_text}"
        except Exception as e:
            return f"An error occurred during idea generation: {str(e)}"
    else:
        # Fallback Mock logic
        return f"""**[MOCK] Ideas for {topic}:**
1. Automated {topic} system.
2. AI-driven {topic} analytics.
3. {topic} as a service platform.
4. Community-based {topic} hub.
5. Smart {topic} assistant."""
