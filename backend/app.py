from flask import Flask, request, jsonify, render_template
from google import genai
from google.genai import types
import json
import os
import logging
from datetime import datetime
import base64

# Configure logging
logging.basicConfig(level=logging.INFO)

app = Flask(__name__)

# Get Gemini API key
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', 'AIzaSyCiW0PMUEN54rMzDOdsomQAsy5d97sguik')

# Configure Gemini client
try:
    client = genai.Client(api_key=GEMINI_API_KEY)
    gemini_available = True
    logging.info("Gemini AI client configured successfully")
except Exception as e:
    logging.error(f"Failed to configure Gemini client: {e}")
    gemini_available = False

# Multi-brand size charts for automatic comparison - UPDATED FOR CONSISTENCY
BRAND_SIZE_CHARTS = {
    "Zara": {
        "type": "European",
        "sizes": {
            "XS": {"chest_min": 81, "chest_max": 86, "waist_min": 66, "waist_max": 71},
            "S": {"chest_min": 86, "chest_max": 91, "waist_min": 71, "waist_max": 76},
            "M": {"chest_min": 91, "chest_max": 96, "waist_min": 76, "waist_max": 81},
            "L": {"chest_min": 96, "chest_max": 101, "waist_min": 81, "waist_max": 86},
            "XL": {"chest_min": 101, "chest_max": 106, "waist_min": 86, "waist_max": 91},
            "XXL": {"chest_min": 106, "chest_max": 111, "waist_min": 91, "waist_max": 96}
        },
        "description": "European fit, tends to run slim",
        "fit_note": "Consider going one size up for comfort"
    },
    "H&M": {
        "type": "European",
        "sizes": {
            "XS": {"chest_min": 82, "chest_max": 87, "waist_min": 67, "waist_max": 72},
            "S": {"chest_min": 87, "chest_max": 92, "waist_min": 72, "waist_max": 77},
            "M": {"chest_min": 92, "chest_max": 97, "waist_min": 77, "waist_max": 82},
            "L": {"chest_min": 97, "chest_max": 102, "waist_min": 82, "waist_max": 87},
            "XL": {"chest_min": 102, "chest_max": 107, "waist_min": 87, "waist_max": 92},
            "XXL": {"chest_min": 107, "chest_max": 112, "waist_min": 92, "waist_max": 97}
        },
        "description": "True to size, regular fit",
        "fit_note": "Most consistent sizing across collections"
    },
    "Nike": {
        "type": "US Sport",
        "sizes": {
            "XS": {"chest_min": 84, "chest_max": 89, "waist_min": 69, "waist_max": 74},
            "S": {"chest_min": 89, "chest_max": 94, "waist_min": 74, "waist_max": 79},
            "M": {"chest_min": 94, "chest_max": 99, "waist_min": 79, "waist_max": 84},
            "L": {"chest_min": 99, "chest_max": 104, "waist_min": 84, "waist_max": 89},
            "XL": {"chest_min": 104, "chest_max": 109, "waist_min": 89, "waist_max": 94},
            "XXL": {"chest_min": 109, "chest_max": 114, "waist_min": 94, "waist_max": 99}
        },
        "description": "Athletic fit, runs smaller",
        "fit_note": "Consider one size up for casual wear"
    },
    "Amazon Basics": {
        "type": "Standard US",
        "sizes": {
            "S": {"chest_min": 87, "chest_max": 92, "waist_min": 71, "waist_max": 76},
            "M": {"chest_min": 92, "chest_max": 97, "waist_min": 76, "waist_max": 81},
            "L": {"chest_min": 97, "chest_max": 102, "waist_min": 81, "waist_max": 86},
            "XL": {"chest_min": 102, "chest_max": 107, "waist_min": 86, "waist_max": 91},
            "XXL": {"chest_min": 107, "chest_max": 112, "waist_min": 91, "waist_max": 96},
            "3XL": {"chest_min": 112, "chest_max": 117, "waist_min": 96, "waist_max": 101}
        },
        "description": "Relaxed fit, true to size",
        "fit_note": "Good for casual everyday wear"
    },
    "Myntra (Roadster)": {
        "type": "Indian",
        "sizes": {
            "S": {"chest_min": 86, "chest_max": 91, "waist_min": 71, "waist_max": 76},
            "M": {"chest_min": 91, "chest_max": 96, "waist_min": 76, "waist_max": 81},
            "L": {"chest_min": 96, "chest_max": 101, "waist_min": 81, "waist_max": 86},
            "XL": {"chest_min": 101, "chest_max": 106, "waist_min": 86, "waist_max": 91},
            "XXL": {"chest_min": 106, "chest_max": 111, "waist_min": 91, "waist_max": 96}
        },
        "description": "Slim fit, runs small",
        "fit_note": "Consider one size up for comfort"
    },
    "Levi's": {
        "type": "Denim Specialist",
        "sizes": {
            "XS": {"chest_min": 81, "chest_max": 86, "waist_min": 66, "waist_max": 71},
            "S": {"chest_min": 86, "chest_max": 91, "waist_min": 71, "waist_max": 76},
            "M": {"chest_min": 91, "chest_max": 96, "waist_min": 76, "waist_max": 81},
            "L": {"chest_min": 96, "chest_max": 101, "waist_min": 81, "waist_max": 86},
            "XL": {"chest_min": 101, "chest_max": 106, "waist_min": 86, "waist_max": 91},
            "XXL": {"chest_min": 106, "chest_max": 111, "waist_min": 91, "waist_max": 96}
        },
        "description": "Denim fit, regular sizing",
        "fit_note": "True to size for denim wear"
    }
}

@app.route('/')
def home():
    """Serve the home page"""
    return render_template('home.html')

@app.route('/features')
def features():
    """Serve the features page"""
    return render_template('features.html')

@app.route('/api/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "service": "Fashion Size Analyzer",
        "gemini_available": gemini_available,
        "supported_brands": list(BRAND_SIZE_CHARTS.keys()),
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/predict', methods=['POST'])
def predict_size():
    """Predict clothing size from image OR measurements for ALL brands"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No data provided"}), 400

        image_data = data.get('image')
        user_measurements = data.get('measurements', {})
        clothing_type = data.get('clothing_type', 'T-Shirts')
        
        # Check if we have at least one input method
        if not image_data and not user_measurements:
            return jsonify({
                "success": False,
                "error": "Please provide either a photo or manual measurements"
            }), 400

        body_measurements = {}

        # Process image if provided
        if image_data and gemini_available:
            try:
                body_measurements = analyze_image_with_gemini(image_data)
                print("\n=== Extracted Measurements from Gemini ===")
                print(body_measurements)
                print("========================================\n")
                logging.info("Image analysis completed successfully")
            except Exception as e:
                logging.error(f"Image analysis failed: {e}")
                # If image analysis fails, we can still use manual measurements
                if not user_measurements:
                    return jsonify({
                        "success": False,
                        "error": "Image analysis failed. Please try again or use manual measurements."
                    }), 500

        # Use manual measurements (override or supplement image analysis)
        if user_measurements:
            for key in ['height_cm', 'chest_cm', 'waist_cm', 'hip_cm']:
                if key in user_measurements and user_measurements[key]:
                    body_measurements[key] = float(user_measurements[key])

        # Ensure we have all required measurements
        body_measurements = ensure_required_measurements(body_measurements)

        # Get size predictions for ALL brands
        all_brand_predictions = predict_sizes_for_all_brands(
            body_measurements, 
            clothing_type
        )

        # Calculate average/consensus size from brand predictions
        consensus_prediction = calculate_consensus_size(all_brand_predictions, body_measurements)

        response = {
            "success": True,
            "body_measurements": body_measurements,
            "main_prediction": consensus_prediction,
            "brand_predictions": all_brand_predictions,
            "clothing_type": clothing_type,
            "input_method": "image" if image_data else "manual",
            "timestamp": datetime.now().isoformat(),
            "total_brands_analyzed": len(all_brand_predictions)
        }

        return jsonify(response)

    except Exception as e:
        logging.error(f"Prediction error: {str(e)}")
        return jsonify({
            "success": False,
            "error": f"Analysis failed: {str(e)}"
        }), 500

def predict_sizes_for_all_brands(measurements, clothing_type):
    """Predict size for all supported brands automatically"""
    predictions = []
    
    chest = measurements.get('chest_cm', 90)
    waist = measurements.get('waist_cm', 80)
    hip = measurements.get('hip_cm', 95)
    
    for brand_name, brand_data in BRAND_SIZE_CHARTS.items():
        # All brands now use same sizing logic (no special Levi's handling)
        size_prediction = predict_brand_size(
            chest, waist, hip, 
            brand_data['sizes'], 
            brand_name,
            clothing_type
        )
        
        prediction = {
            "brand": brand_name,
            "predicted_size": size_prediction['size'],
            "confidence": size_prediction['confidence'],
            "fit_type": brand_data['description'],
            "fit_notes": brand_data['fit_note'],
            "reasoning": size_prediction.get('reasoning', ''),
            "recommended_fit": size_prediction.get('fit', 'regular fit'),
            "brand_type": brand_data['type']
        }
        predictions.append(prediction)
    
    # Sort by confidence score
    predictions.sort(key=lambda x: x['confidence'], reverse=True)
    
    return predictions

def predict_brand_size(chest, waist, hip, size_chart, brand_name, clothing_type):
    """Predict size for a specific brand"""
    best_size = None
    best_confidence = 0
    reasoning = ""
    
    # Find the best matching size
    for size_name, size_range in size_chart.items():
        chest_match = size_range['chest_min'] <= chest <= size_range['chest_max']
        waist_match = size_range['waist_min'] <= waist <= size_range['waist_max']
        
        # Calculate confidence based on how well measurements fit
        if chest_match and waist_match:
            confidence = 0.95  # Perfect match
            reasoning = f"Perfect match for {brand_name} - chest {chest}cm and waist {waist}cm fit within {size_name} range"
            best_size = size_name
            best_confidence = confidence
            break
        elif chest_match or waist_match:
            # Partial match - calculate confidence
            chest_diff = min(abs(chest - size_range['chest_min']), abs(chest - size_range['chest_max']))
            waist_diff = min(abs(waist - size_range['waist_min']), abs(waist - size_range['waist_max']))
            
            confidence = 0.8 - (chest_diff + waist_diff) * 0.01
            confidence = max(0.6, min(0.9, confidence))
            
            if confidence > best_confidence:
                best_size = size_name
                best_confidence = confidence
                if chest_match:
                    reasoning = f"Chest measurement {chest}cm matches {brand_name} {size_name}, waist may vary"
                else:
                    reasoning = f"Waist measurement {waist}cm matches {brand_name} {size_name}, chest may vary"
    
    # If no match found, find closest size
    if not best_size:
        best_size = find_closest_size(chest, waist, size_chart)
        best_confidence = 0.7
        reasoning = f"Based on closest match to {brand_name} sizing standards"
    
    # Determine fit recommendation based on brand and clothing type
    fit_recommendation = "regular fit"
    if brand_name in ["Zara", "Myntra (Roadster)"]:
        fit_recommendation = "slim fit"
    elif brand_name == "Nike":
        fit_recommendation = "athletic fit"
    elif brand_name == "Levi's" and "Jeans" in clothing_type:
        fit_recommendation = "denim fit"
    
    return {
        "size": best_size,
        "confidence": round(best_confidence, 2),
        "reasoning": reasoning,
        "fit": fit_recommendation
    }

def find_closest_size(chest, waist, size_chart):
    """Find the closest size when no perfect match exists"""
    best_size = "M"
    min_distance = float('inf')
    
    for size_name, size_range in size_chart.items():
        chest_mid = (size_range['chest_min'] + size_range['chest_max']) / 2
        waist_mid = (size_range['waist_min'] + size_range['waist_max']) / 2
        
        distance = abs(chest - chest_mid) + abs(waist - waist_mid)
        if distance < min_distance:
            min_distance = distance
            best_size = size_name
    
    return best_size

def calculate_consensus_size(brand_predictions, measurements):
    """Calculate consensus size from all brand predictions"""
    if not brand_predictions:
        return {
            "predicted_size": "M",
            "confidence": 0.7,
            "size_reasoning": "No brand predictions available",
            "fit_recommendations": ["regular fit"]
        }
    
    # Count frequency of each size
    size_counts = {}
    total_confidence = 0
    
    for brand in brand_predictions:
        size = brand['predicted_size']
        confidence = brand['confidence']
        
        if size not in size_counts:
            size_counts[size] = {"count": 0, "confidence_sum": 0}
        
        size_counts[size]["count"] += 1
        size_counts[size]["confidence_sum"] += confidence
        total_confidence += confidence
    
    # Find most frequent size
    most_common_size = max(size_counts.items(), key=lambda x: x[1]["count"])
    avg_confidence = total_confidence / len(brand_predictions)
    
    chest = measurements.get('chest_cm', 90)
    waist = measurements.get('waist_cm', 80)
    
    # Determine reasoning based on measurements
    if chest >= 100:
        size_category = "L/XL"
    elif chest >= 96:
        size_category = "L"
    elif chest >= 91:
        size_category = "M"
    elif chest >= 86:
        size_category = "S"
    else:
        size_category = "XS"
    
    reasoning = f"Based on your measurements (Chest: {chest}cm, Waist: {waist}cm), your size falls in the {size_category} range. "
    reasoning += f"Most brands recommend {most_common_size[0]} size. "
    reasoning += "Different brands may vary due to their specific sizing standards."
    
    return {
        "predicted_size": most_common_size[0],
        "confidence": round(avg_confidence, 2),
        "size_reasoning": reasoning,
        "fit_recommendations": ["regular fit", "consider trying different brands for best fit"]
    }

def analyze_image_with_gemini(image_data):
    """Analyze image using Gemini 2.5 Flash"""
    try:
        # Decode base64 image data
        image_bytes = base64.b64decode(image_data)
        
        prompt = """
        Analyze this human body image and provide accurate body measurements estimation.
        
        IMPORTANT: Return ONLY a valid JSON object with this exact structure:
        {
            "height_cm": estimated_height_in_centimeters,
            "chest_cm": estimated_chest_circumference_in_centimeters, 
            "waist_cm": estimated_waist_circumference_in_centimeters,
            "hip_cm": estimated_hip_circumference_in_centimeters,
            "posture_confidence": confidence_score_from_0_to_1,
            "detected_gender": "male" or "female" or "unknown"
        }
        
        Guidelines:
        1. Height: Estimate based on body proportions and reference points
        2. Chest: Measure around the fullest part of the chest/bust
        3. Waist: Measure around the narrowest part of the waist
        4. Hip: Measure around the fullest part of the hips/buttocks
        5. Be realistic and consider typical human body proportions
        6. If image quality is poor, provide lower confidence scores
        7. Provide measurements in centimeters as numbers
        
        Ensure all values are reasonable for an average adult human (height: 150-200cm, chest: 70-130cm, waist: 60-120cm, hip: 80-130cm).
        """
        
        # Create image part
        image_part = types.Part.from_bytes(
            data=image_bytes,
            mime_type='image/jpeg'
        )
        
        # Generate content
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=[image_part, prompt]
        )
        
        response_text = response.text.strip()
        logging.info(f"Gemini response: {response_text}")
        
        # Clean response text
        if '```json' in response_text:
            response_text = response_text.split('```json')[1].split('```')[0].strip()
        elif '```' in response_text:
            response_text = response_text.split('```')[1].strip()
        elif response_text.startswith('{'):
            pass  # Already starts with JSON
        else:
            # Try to extract JSON from any other format
            start = response_text.find('{')
            end = response_text.rfind('}') + 1
            if start != -1 and end != 0:
                response_text = response_text[start:end]
        
        measurements = json.loads(response_text)
        return measurements
        
    except json.JSONDecodeError as e:
        logging.error(f"Failed to parse JSON response: {e}")
        logging.error(f"Raw response was: {response_text}")
        raise Exception("AI response format error - please try again with a clearer photo")
    except Exception as e:
        logging.error(f"Gemini analysis error: {str(e)}")
        raise e

def ensure_required_measurements(measurements):
    """Ensure all required measurements are present with reasonable defaults"""
    required = {
        "height_cm": 170.0,
        "chest_cm": 90.0,
        "waist_cm": 80.0,
        "hip_cm": 95.0,
        "posture_confidence": 0.7,
        "detected_gender": "unknown"
    }
    
    for key, default in required.items():
        if key not in measurements or measurements[key] is None:
            measurements[key] = default
    
    return measurements

@app.route('/api/feedback', methods=['POST'])
def submit_feedback():
    """Handle user feedback"""
    try:
        data = request.get_json()
        logging.info(f"Feedback received: {data}")
        
        # Here you would typically save to a database
        # For now, we'll just log it
        feedback_data = {
            'timestamp': datetime.now().isoformat(),
            'predicted_size': data.get('predicted_size'),
            'actual_size': data.get('actual_size'),
            'fit_rating': data.get('fit_rating'),
            'comments': data.get('comments', '')
        }
        
        logging.info(f"Storing feedback: {feedback_data}")
        
        return jsonify({
            "success": True, 
            "message": "Thank you for your feedback! This helps us improve our recommendations."
        })
    except Exception as e:
        logging.error(f"Feedback error: {str(e)}")
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/brands')
def get_brands():
    """Get supported brands info with details"""
    brand_list = []
    for brand_name, brand_data in BRAND_SIZE_CHARTS.items():
        brand_list.append({
            "name": brand_name,
            "type": brand_data['type'],
            "description": brand_data['description'],
            "sizes_available": list(brand_data['sizes'].keys())
        })
    
    return jsonify({
        "brands": brand_list,
        "total_brands": len(brand_list),
        "size_categories": ["XS", "S", "M", "L", "XL", "XXL", "3XL", "4XL"],
        "clothing_types": ["T-Shirts", "Shirts", "Jeans", "Trousers", "Dresses", "Jackets", "Sweaters", "Shorts", "Skirts", "Activewear", "Formal Wear", "Casual Wear"]
    })

if __name__ == '__main__':
    # Print debug information
    print("=" * 60)
    print("🤖 SmartSize AI - Multi-Brand Fashion Size Analyzer")
    print("=" * 60)
    
    # Check folder structure
    templates_path = os.path.join(os.path.dirname(__file__), 'templates')
    static_path = os.path.join(os.path.dirname(__file__), 'static')
    
    if os.path.exists(templates_path):
        print(f"✅ Templates folder: {templates_path}")
        print(f"✅ Files in templates: {os.listdir(templates_path)}")
    else:
        print(f"❌ Templates folder missing: {templates_path}")
        print("Creating templates folder...")
        os.makedirs(templates_path, exist_ok=True)
    
    if os.path.exists(static_path):
        print(f"✅ Static folder: {static_path}")
    else:
        print(f"❌ Static folder missing: {static_path}")
        print("Creating static folder...")
        os.makedirs(static_path, exist_ok=True)
    
    print(f"✅ Gemini AI Available: {gemini_available}")
    print(f"✅ Multi-Brand Comparison: {len(BRAND_SIZE_CHARTS)} brands supported")
    print("   • Zara, H&M, Nike, Amazon Basics, Myntra, Levi's")
    print("✅ Using Gemini 2.5 Flash model")
    print("✅ Server starting on http://localhost:5000")
    print("=" * 60)
    print("🎯 AI-Powered Features:")
    print("   • Automatic multi-brand size comparison")
    print("   • No brand selection needed - analyzes all brands")
    print("   • Brand-specific fit recommendations")
    print("   • Consensus-based main size prediction")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)