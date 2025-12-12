import pandas as pd
import numpy as np
from typing import Dict, List, Any

class SizeMapper:
    def __init__(self):
        self.brand_charts = self._load_multi_brand_charts()
        self.products = self._load_products()

    def _load_multi_brand_charts(self) -> Dict[str, Dict]:
        """Load comprehensive multi-brand size charts with consistent sizing"""
        return {
            "Zara": {
                "type": "European",
                "sizes": {
                    "XS": {"chest": 81, "chest_min": 81, "chest_max": 86, "waist": 66, "waist_min": 66, "waist_max": 71, "hip": 86},
                    "S": {"chest": 86, "chest_min": 86, "chest_max": 91, "waist": 71, "waist_min": 71, "waist_max": 76, "hip": 91},
                    "M": {"chest": 91, "chest_min": 91, "chest_max": 96, "waist": 76, "waist_min": 76, "waist_max": 81, "hip": 96},
                    "L": {"chest": 96, "chest_min": 96, "chest_max": 101, "waist": 81, "waist_min": 81, "waist_max": 86, "hip": 101},
                    "XL": {"chest": 101, "chest_min": 101, "chest_max": 106, "waist": 86, "waist_min": 86, "waist_max": 91, "hip": 106},
                    "XXL": {"chest": 106, "chest_min": 106, "chest_max": 111, "waist": 91, "waist_min": 91, "waist_max": 96, "hip": 111}
                },
                "description": "European fit, tends to run slim",
                "fit_note": "Consider going one size up for comfort"
            },
            "H&M": {
                "type": "European",
                "sizes": {
                    "XS": {"chest": 82, "chest_min": 82, "chest_max": 87, "waist": 67, "waist_min": 67, "waist_max": 72, "hip": 87},
                    "S": {"chest": 87, "chest_min": 87, "chest_max": 92, "waist": 72, "waist_min": 72, "waist_max": 77, "hip": 92},
                    "M": {"chest": 92, "chest_min": 92, "chest_max": 97, "waist": 77, "waist_min": 77, "waist_max": 82, "hip": 97},
                    "L": {"chest": 97, "chest_min": 97, "chest_max": 102, "waist": 82, "waist_min": 82, "waist_max": 87, "hip": 102},
                    "XL": {"chest": 102, "chest_min": 102, "chest_max": 107, "waist": 87, "waist_min": 87, "waist_max": 92, "hip": 107},
                    "XXL": {"chest": 107, "chest_min": 107, "chest_max": 112, "waist": 92, "waist_min": 92, "waist_max": 97, "hip": 112}
                },
                "description": "True to size, regular fit",
                "fit_note": "Most consistent sizing across collections"
            },
            "Nike": {
                "type": "US Sport",
                "sizes": {
                    "XS": {"chest": 84, "chest_min": 84, "chest_max": 89, "waist": 69, "waist_min": 69, "waist_max": 74, "hip": 89},
                    "S": {"chest": 89, "chest_min": 89, "chest_max": 94, "waist": 74, "waist_min": 74, "waist_max": 79, "hip": 94},
                    "M": {"chest": 94, "chest_min": 94, "chest_max": 99, "waist": 79, "waist_min": 79, "waist_max": 84, "hip": 99},
                    "L": {"chest": 99, "chest_min": 99, "chest_max": 104, "waist": 84, "waist_min": 84, "waist_max": 89, "hip": 104},
                    "XL": {"chest": 104, "chest_min": 104, "chest_max": 109, "waist": 89, "waist_min": 89, "waist_max": 94, "hip": 109},
                    "XXL": {"chest": 109, "chest_min": 109, "chest_max": 114, "waist": 94, "waist_min": 94, "waist_max": 99, "hip": 114}
                },
                "description": "Athletic fit, runs smaller",
                "fit_note": "Consider one size up for casual wear"
            },
            "Amazon Basics": {
                "type": "Standard US",
                "sizes": {
                    "S": {"chest": 87, "chest_min": 87, "chest_max": 92, "waist": 71, "waist_min": 71, "waist_max": 76, "hip": 92},
                    "M": {"chest": 92, "chest_min": 92, "chest_max": 97, "waist": 76, "waist_min": 76, "waist_max": 81, "hip": 97},
                    "L": {"chest": 97, "chest_min": 97, "chest_max": 102, "waist": 81, "waist_min": 81, "waist_max": 86, "hip": 102},
                    "XL": {"chest": 102, "chest_min": 102, "chest_max": 107, "waist": 86, "waist_min": 86, "waist_max": 91, "hip": 107},
                    "XXL": {"chest": 107, "chest_min": 107, "chest_max": 112, "waist": 91, "waist_min": 91, "waist_max": 96, "hip": 112},
                    "3XL": {"chest": 112, "chest_min": 112, "chest_max": 117, "waist": 96, "waist_min": 96, "waist_max": 101, "hip": 117}
                },
                "description": "Relaxed fit, true to size",
                "fit_note": "Good for casual everyday wear"
            },
            "Myntra (Roadster)": {
                "type": "Indian",
                "sizes": {
                    "S": {"chest": 86, "chest_min": 86, "chest_max": 91, "waist": 71, "waist_min": 71, "waist_max": 76, "hip": 91},
                    "M": {"chest": 91, "chest_min": 91, "chest_max": 96, "waist": 76, "waist_min": 76, "waist_max": 81, "hip": 96},
                    "L": {"chest": 96, "chest_min": 96, "chest_max": 101, "waist": 81, "waist_min": 81, "waist_max": 86, "hip": 101},
                    "XL": {"chest": 101, "chest_min": 101, "chest_max": 106, "waist": 86, "waist_min": 86, "waist_max": 91, "hip": 106},
                    "XXL": {"chest": 106, "chest_min": 106, "chest_max": 111, "waist": 91, "waist_min": 91, "waist_max": 96, "hip": 111}
                },
                "description": "Slim fit, runs small",
                "fit_note": "Consider one size up for comfort"
            },
            "Levi's": {
                "type": "Denim Specialist",
                "sizes": {
                    "XS": {"chest": 81, "chest_min": 81, "chest_max": 86, "waist": 66, "waist_min": 66, "waist_max": 71, "hip": 86},
                    "S": {"chest": 86, "chest_min": 86, "chest_max": 91, "waist": 71, "waist_min": 71, "waist_max": 76, "hip": 91},
                    "M": {"chest": 91, "chest_min": 91, "chest_max": 96, "waist": 76, "waist_min": 76, "waist_max": 81, "hip": 96},
                    "L": {"chest": 96, "chest_min": 96, "chest_max": 101, "waist": 81, "waist_min": 81, "waist_max": 86, "hip": 101},
                    "XL": {"chest": 101, "chest_min": 101, "chest_max": 106, "waist": 86, "waist_min": 86, "waist_max": 91, "hip": 106},
                    "XXL": {"chest": 106, "chest_min": 106, "chest_max": 111, "waist": 91, "waist_min": 91, "waist_max": 96, "hip": 111}
                },
                "description": "Denim fit, regular sizing",
                "fit_note": "True to size for denim wear"
            }
        }

    def _load_products(self) -> pd.DataFrame:
        """Load sample product data"""
        products = []
        brands = ['Zara', 'H&M', 'Nike', 'Amazon Basics', 'Myntra (Roadster)', "Levi's"]
        categories = ['T-Shirts', 'Jeans', 'Shirts', 'Dresses', 'Jackets', 'Activewear']
        
        for i in range(50):
            brand = np.random.choice(brands)
            category = np.random.choice(categories)
            
            # All brands now use same size system
            available_sizes = np.random.choice(['XS', 'S', 'M', 'L', 'XL', 'XXL'], 3).tolist()
            
            products.append({
                'product_id': i + 1,
                'brand': brand,
                'category': category,
                'product_name': f"{brand} {category} {i+1}",
                'available_sizes': available_sizes,
                'price': np.random.randint(499, 4999),
                'rating': round(np.random.uniform(3.5, 5.0), 1),
                'image_url': f"https://picsum.photos/200/300?random={i}",
                'brand_type': self.brand_charts[brand]['type'] if brand in self.brand_charts else 'Standard'
            })
        
        return pd.DataFrame(products)

    def get_multi_brand_sizes(self, measurements: Dict[str, float], clothing_type: str = "T-Shirts") -> Dict[str, Any]:
        """Get size predictions for ALL 6 brands automatically"""
        chest = measurements.get('chest_cm', 90)
        waist = measurements.get('waist_cm', 80)
        hip = measurements.get('hip_cm', 95)
        
        brand_predictions = {}
        
        for brand_name, brand_data in self.brand_charts.items():
            # All brands use same prediction logic
            size_prediction = self._predict_brand_size(
                chest, waist, hip, 
                brand_data['sizes'], 
                brand_name,
                clothing_type
            )
            
            brand_predictions[brand_name] = {
                "predicted_size": size_prediction['size'],
                "confidence": round(size_prediction['confidence'], 2),
                "fit_type": brand_data['description'],
                "fit_notes": brand_data['fit_note'],
                "reasoning": size_prediction.get('reasoning', ''),
                "recommended_fit": size_prediction.get('fit', 'regular fit'),
                "brand_type": brand_data['type'],
                "size_chart": brand_data['sizes'].get(size_prediction['size'], {})
            }
        
        return brand_predictions

    def _predict_brand_size(self, chest: float, waist: float, hip: float, 
                           size_chart: Dict, brand_name: str, clothing_type: str) -> Dict:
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
            best_size = self._find_closest_size(chest, waist, size_chart)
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
            "confidence": best_confidence,
            "reasoning": reasoning,
            "fit": fit_recommendation
        }

    def _find_closest_size(self, chest: float, waist: float, size_chart: Dict) -> str:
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

    def get_supported_brands(self) -> List[str]:
        """Get list of all supported brands"""
        return list(self.brand_charts.keys())

    def get_brand_info(self, brand_name: str) -> Dict:
        """Get detailed information about a specific brand"""
        if brand_name in self.brand_charts:
            return {
                "name": brand_name,
                "type": self.brand_charts[brand_name]["type"],
                "description": self.brand_charts[brand_name]["description"],
                "fit_note": self.brand_charts[brand_name]["fit_note"],
                "available_sizes": list(self.brand_charts[brand_name]["sizes"].keys())
            }
        return {}

    def get_consensus_size(self, brand_predictions: Dict) -> Dict[str, Any]:
        """Calculate consensus size from all brand predictions"""
        if not brand_predictions:
            return {"size": "M", "confidence": 0.7, "reasoning": "No predictions available"}
        
        # Count frequency of each size
        size_counts = {}
        total_confidence = 0
        
        for brand_name, prediction in brand_predictions.items():
            size = prediction["predicted_size"]
            confidence = prediction["confidence"]
            
            if size not in size_counts:
                size_counts[size] = {"count": 0, "confidence_sum": 0}
            
            size_counts[size]["count"] += 1
            size_counts[size]["confidence_sum"] += confidence
            total_confidence += confidence
        
        # Find most frequent size
        most_common = max(size_counts.items(), key=lambda x: x[1]["count"])
        avg_confidence = total_confidence / len(brand_predictions)
        
        return {
            "size": most_common[0],
            "confidence": round(avg_confidence, 2),
            "reasoning": f"Consensus from {len(brand_predictions)} brands, most recommend {most_common[0]}"
        }

    def get_recommendations(self, brand_predictions: Dict, category: str = None) -> List[Dict]:
        """Get product recommendations based on multi-brand predictions"""
        recommendations = []
        
        for brand_name, prediction in brand_predictions.items():
            predicted_size = prediction["predicted_size"]
            
            # Filter products for this brand and size
            filtered_products = self.products[
                (self.products['brand'] == brand_name) & 
                (self.products['available_sizes'].apply(lambda sizes: predicted_size in sizes))
            ]
            
            if category:
                filtered_products = filtered_products[filtered_products['category'] == category]
            
            # Get top 3 products for this brand
            top_products = filtered_products.nlargest(3, 'rating')
            
            for _, product in top_products.iterrows():
                recommendations.append({
                    "brand": brand_name,
                    "predicted_size": predicted_size,
                    "product_name": product['product_name'],
                    "category": product['category'],
                    "size_confidence": prediction["confidence"],
                    "price": product['price'],
                    "rating": product['rating'],
                    "image_url": product['image_url'],
                    "fit_recommendation": prediction["recommended_fit"]
                })
        
        # Sort by rating and return top 12 recommendations
        recommendations.sort(key=lambda x: x['rating'], reverse=True)
        return recommendations[:12]

# Singleton instance for easy import
size_mapper = SizeMapper()