from dotenv import load_dotenv

load_dotenv()

class Config:
    GEMINI_API_KEY = "AIzaSyCiW0PMUEN54rMzDOdsomQAsy5d97sguik"
    if not GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY environment variable is required")
    
    # Gemini model configuration
    GEMINI_MODEL = "gemini-1.5-flash"
    GEMINI_VISION_MODEL = "gemini-1.5-flash"
    
    # Size categories
    SIZE_CATEGORIES = ['XS', 'S', 'M', 'L', 'XL', 'XXL']
    
    # Supported brands
    BRANDS = ['Zara', 'H&M', 'Amazon', 'Myntra', 'Flipkart', 'Meesho']