import cv2
import numpy as np

class ObjectDetector:
    def __init__(self):
        # Define color ranges in HSV (widened for better detection in simulation)
        self.color_ranges = {
            "red_box": [
                {"lower": np.array([0, 50, 20]), "upper": np.array([15, 255, 255])},
                {"lower": np.array([160, 50, 20]), "upper": np.array([180, 255, 255])}
            ],
            "blue_box": [
                {"lower": np.array([90, 50, 20]), "upper": np.array([130, 255, 255])}
            ],
            "green_box": [
                {"lower": np.array([35, 50, 20]), "upper": np.array([85, 255, 255])}
            ]
        }

    def detect(self, frame, target_color):
        """
        Detect object of target_color in the frame.
        Returns: (center_x, center_y, area) or (None, None, 0)
        """
        if target_color not in self.color_ranges:
            return None, None, 0

        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = None

        for color_range in self.color_ranges[target_color]:
            current_mask = cv2.inRange(hsv, color_range["lower"], color_range["upper"])
            if mask is None:
                mask = current_mask
            else:
                mask = cv2.bitwise_or(mask, current_mask)

        # Clean up mask
        mask = cv2.erode(mask, None, iterations=2)
        mask = cv2.dilate(mask, None, iterations=2)

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        if contours:
            # Find largest contour
            largest_contour = max(contours, key=cv2.contourArea)
            area = cv2.contourArea(largest_contour)
            
            if area > 100:  # Minimum area threshold
                M = cv2.moments(largest_contour)
                if M["m00"] != 0:
                    cx = int(M["m10"] / M["m00"])
                    cy = int(M["m01"] / M["m00"])
                    return cx, cy, area

        return None, None, 0

if __name__ == "__main__":
    # Test with a dummy image if needed
    detector = ObjectDetector()
    print("Detector initialized.")
