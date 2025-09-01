"""
🛍️ Retail People Counter - Optimized Version (Updated)
- CLI args for model, confidence, line orientation
- Frame optimization (resize + skip frames)
- ROI mask support
- Re-identification improvement
- Alert system
- Single image support
"""

import cv2
import numpy as np
from ultralytics import YOLO
import argparse


class PeopleCounter:
    def __init__(self, model_path="yolov8n.pt", confidence_threshold=0.3,
                 line_orientation="horizontal", skip_frames=2, resize_width=640):
        """Initialize the People Counter"""
        self.model = YOLO(model_path)
        self.confidence_threshold = confidence_threshold
        self.line_orientation = line_orientation
        self.skip_frames = skip_frames
        self.resize_width = resize_width

        print(f"🎯 Line orientation: {line_orientation}")

        # Counts
        self.people_count = 0
        self.entry_count = 0
        self.exit_count = 0

        # Tracking
        self.tracked_people = {}
        self.next_id = 1

        # Line
        self.entry_line = None

        # ROI mask
        self.roi_mask = None

        # Alert system
        self.MAX_CAPACITY = 5
        self.alert_triggered = False

    def set_entry_line(self, video_width, video_height):
        """Set entry line"""
        if self.line_orientation == "horizontal":
            y = video_height // 3
            self.entry_line = {'start': (0, y), 'end': (video_width, y),
                               'coordinate': y, 'type': 'horizontal'}
            print(f"📍 Horizontal entry line at y={y}")
        else:
            x = video_width // 3
            self.entry_line = {'start': (x, 0), 'end': (x, video_height),
                               'coordinate': x, 'type': 'vertical'}
            print(f"📍 Vertical entry line at x={x}")

    def set_roi_mask(self, frame, roi_points=None):
        """Define ROI mask"""
        mask = np.zeros(frame.shape[:2], dtype=np.uint8)
        if roi_points is None:
            # default rectangle ROI
            h, w = frame.shape[:2]
            roi_points = [(w//4, h//4), (3*w//4, h//4),
                          (3*w//4, 3*h//4), (w//4, 3*h//4)]
        cv2.fillPoly(mask, [np.array(roi_points, dtype=np.int32)], 255)
        self.roi_mask = mask
        print("✅ ROI mask set")

    def calculate_center(self, bbox):
        """Center point of bbox"""
        x1, y1, x2, y2 = bbox
        return int((x1 + x2) / 2), int((y1 + y2) / 2)

    def detect_people(self, frame, apply_resize=True):
        """Detect people in frame (video or image)"""
        # Resize for performance
        if apply_resize:
            h, w = frame.shape[:2]
            ratio = self.resize_width / w
            resized = cv2.resize(frame, (self.resize_width, int(h * ratio)))
        else:
            resized = frame
            ratio = 1.0

        # ROI mask
        if self.roi_mask is not None:
            resized = cv2.bitwise_and(resized, resized,
                                      mask=cv2.resize(self.roi_mask, (resized.shape[1], resized.shape[0])))

        results = self.model(resized, verbose=False)
        detections = []

        for result in results:
            for box in result.boxes:
                if int(box.cls[0]) == 0 and float(box.conf[0]) >= self.confidence_threshold:
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    # scale back
                    x1, y1, x2, y2 = int(x1/ratio), int(y1/ratio), int(x2/ratio), int(y2/ratio)
                    detections.append([x1, y1, x2, y2])
        return detections

    def alert_system(self, frame):
        """Trigger alert if capacity exceeded"""
        if self.people_count > self.MAX_CAPACITY and not self.alert_triggered:
            self.alert_triggered = True
            cv2.putText(frame, "⚠ ALERT: Capacity Exceeded!", (50, 200),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)
            print("🚨 ALERT: Too many people inside!")
        elif self.people_count <= self.MAX_CAPACITY and self.alert_triggered:
            self.alert_triggered = False
            print("✅ Capacity back to normal")

    def draw_detections(self, frame, detections):
        """Draw bounding boxes on image"""
        for i, bbox in enumerate(detections):
            x1, y1, x2, y2 = bbox
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, f"Person {i+1}", (x1, y1-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        cv2.putText(frame, f"Total People: {len(detections)}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
        return frame

    def process_image(self, image_path, output_path=None, display=True):
        """Process a single image"""
        frame = cv2.imread(image_path)
        if frame is None:
            print("❌ Could not load image")
            return

        detections = self.detect_people(frame, apply_resize=False)
        frame = self.draw_detections(frame, detections)

        if output_path:
            cv2.imwrite(output_path, frame)
            print(f"✅ Saved result to {output_path}")

        if display:
            cv2.imshow("People Counter - Image", frame)
            cv2.waitKey(0)
            cv2.destroyAllWindows()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--video", type=str, help="Path to video file")
    parser.add_argument("--image", type=str, help="Path to image file")
    parser.add_argument("--output", type=str, help="Output file (video or image)")
    parser.add_argument("--webcam", action="store_true", help="Use webcam instead of video")
    parser.add_argument("--model", type=str, default="yolov8n.pt", help="YOLO model path")
    parser.add_argument("--confidence", type=float, default=0.3, help="Detection confidence threshold")
    parser.add_argument("--line", type=str, choices=["horizontal", "vertical"], default="horizontal", help="Line orientation")
    args = parser.parse_args()

    counter = PeopleCounter(model_path=args.model, confidence_threshold=args.confidence, line_orientation=args.line)

    if args.image:   # 👈 New image mode
        counter.process_image(args.image, args.output)
    else:
        video_path = 0 if args.webcam else args.video
        counter.process_video(video_path, args.output)


if __name__ == "__main__":
    main()
