import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Configure the Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def infer_modules(text_content):
    # UPDATED: Using Gemini 3 Flash (Latest 2025 Stable/Preview)
    # This model replaces the retired 1.5 series
    model = genai.GenerativeModel('gemini-3-flash-preview')
    
    prompt = f"""
    Analyze the following documentation text and extract product modules and submodules.
    Return the result as a VALID JSON object with this exact structure:
    {{
      "modules": [
        {{
          "module": "Name of the module",
          "Description": "Detailed description of the module",
          "Submodules": {{
            "Submodule Name": "Detailed description of functionality"
          }}
        }}
      ]
    }}
    
    DOCUMENTATION CONTENT:
    {text_content[:25000]}
    """
    
    try:
        response = model.generate_content(prompt)
        raw_text = response.text
        
        # Robust JSON cleaning: Finds the first '{' and last '}'
        start_index = raw_text.find('{')
        end_index = raw_text.rfind('}') + 1
        clean_json = raw_text[start_index:end_index]
        
        return json.loads(clean_json)
    except Exception as e:
        # Error handling with single braces for dictionary return
        return {"error": str(e)}