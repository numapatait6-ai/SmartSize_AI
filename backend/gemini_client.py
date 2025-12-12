import google.generativeai as genai
import base64
import json
import logging
from config import Config

class GeminiClient:
    def __init__(self):
        genai.configure(api_key=Config.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(Config.GEMINI_MODEL)
        self.vision_model = genai.GenerativeModel(Config.GEMINI_VISION_MODEL)
        logging.info("Gemini client initialized")

    def analyze_body_pose(self, image_data: str) -> dict:
        """Analyze body pose and extract measurements using Gemini Vision"""
        try:
            # Prepare the prompt for body measurement analysis
            prompt = """
            Analyze this human body image and provide accurate body measurements estimation.
            Return ONLY a JSON object with the following structure:
            {
                "height_cm": estimated height in centimeters,
                "chest_cm": estimated chest circumference in centimeters,
                "waist_cm": estimated waist circumference in centimeters,
                "hip_cm": estimated hip circumference in centimeters,
                "posture_confidence": confidence score from 0-1,
                "detected_gender": "male" or "female" or "unknown"
            }
            
            Important guidelines:
            - Height: Estimate based on body proportions and reference points
            - Chest: Measure around the fullest part of the chest
            - Waist: Measure around the narrowest part of the waist
            - Hip: Measure around the fullest part of the hips
            - Be realistic and consider typical human proportions
            - If image quality is poor, provide lower confidence scores
            """
            
            image_part = {
                "mime_type": "image/jpeg",
                "data": image_data
            }
            
            response = self.vision_model.generate_content([prompt, image_part])
            response_text = response.text.strip()
            
            # Extract JSON from response
            if response_text.startswith('```json'):
                response_text = response_text[7:-3]  # Remove ```json and ```
            
            measurements = json.loads(response_text)
            return measurements
            
        except Exception as e:
            logging.error(f"Error in pose analysis: {str(e)}")
            return {
                "height_cm": 170.0,
                "chest_cm": 90.0,
                "waist_cm": 80.0,
                "hip_cm": 95.0,
                "posture_confidence": 0.5,
                "detected_gender": "unknown",
                "error": str(e)
            }

    def predict_size_category(self, measurements: dict) -> dict:
        """Predict size category based on measurements using Gemini"""
        try:
            prompt = f"""
            Based on these body measurements, predict the most suitable clothing size category (XS, S, M, L, XL, XXL).
            
            Measurements:
            - Height: {measurements.get('height_cm')} cm
            - Chest: {measurements.get('chest_cm')} cm
            - Waist: {measurements.get('waist_cm')} cm
            - Hip: {measurements.get('hip_cm')} cm
            - Gender: {measurements.get('detected_gender', 'unknown')}
            
            Return ONLY a JSON object with this structure:
            {{
                "predicted_size": "M",
                "confidence": 0.85,
                "size_reasoning": "Brief explanation of size selection",
                "fit_recommendations": ["slim fit", "regular fit", etc.]
            }}
            
            Use standard size charts and consider all measurements together.
            """
            
            response = self.model.generate_content(prompt)
            response_text = response.text.strip()
            
            if response_text.startswith('```json'):
                response_text = response_text[7:-3]
            
            size_prediction = json.loads(response_text)
            return size_prediction
            
        except Exception as e:
            logging.error(f"Error in size prediction: {str(e)}")
            return {
                "predicted_size": "M",
                "confidence": 0.5,
                "size_reasoning": "Default size due to analysis error",
                "fit_recommendations": ["regular fit"]
            }