import cv2
import numpy as np
import mediapipe as mp
import base64
from typing import Dict, Any

class PoseAnalyzer:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            static_image_mode=True,
            model_complexity=2,
            enable_segmentation=False,
            min_detection_confidence=0.5
        )
        self.mp_drawing = mp.solutions.drawing_utils

    def extract_pose_landmarks(self, image_data: str) -> Dict[str, Any]:
        """Extract pose landmarks using MediaPipe for additional validation"""
        try:
            # Decode base64 image
            image_bytes = base64.b64decode(image_data)
            nparr = np.frombuffer(image_bytes, np.uint8)
            image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            if image is None:
                return {"error": "Could not decode image"}
            
            # Convert BGR to RGB
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            results = self.pose.process(image_rgb)
            
            landmarks_data = {}
            if results.pose_landmarks:
                landmarks = results.pose_landmarks.landmark
                
                # Extract key landmarks for body proportions
                key_points = [
                    'nose', 'left_shoulder', 'right_shoulder', 'left_elbow', 
                    'right_elbow', 'left_wrist', 'right_wrist', 'left_hip', 
                    'right_hip', 'left_knee', 'right_knee', 'left_ankle', 'right_ankle'
                ]
                
                for i, landmark in enumerate(landmarks):
                    landmark_name = self.mp_pose.PoseLandmark(i).name.lower()
                    if landmark_name in key_points:
                        landmarks_data[landmark_name] = {
                            'x': landmark.x,
                            'y': landmark.y,
                            'z': landmark.z,
                            'visibility': landmark.visibility
                        }
                
                # Calculate approximate height ratio
                if 'nose' in landmarks_data and 'left_ankle' in landmarks_data:
                    height_ratio = abs(landmarks_data['nose']['y'] - landmarks_data['left_ankle']['y'])
                    landmarks_data['height_ratio'] = height_ratio
            
            return {
                "has_pose": results.pose_landmarks is not None,
                "landmarks": landmarks_data,
                "landmark_count": len(landmarks_data)
            }
            
        except Exception as e:
            return {"error": f"Pose extraction failed: {str(e)}"}

    def validate_pose_quality(self, landmarks_data: Dict[str, Any]) -> float:
        """Validate pose quality and return confidence score"""
        if not landmarks_data.get("has_pose", False):
            return 0.1
        
        landmarks = landmarks_data.get("landmarks", {})
        required_landmarks = ['left_shoulder', 'right_shoulder', 'left_hip', 'right_hip']
        
        visible_landmarks = sum(1 for lm in required_landmarks 
                              if lm in landmarks and landmarks[lm].get('visibility', 0) > 0.5)
        
        return visible_landmarks / len(required_landmarks)