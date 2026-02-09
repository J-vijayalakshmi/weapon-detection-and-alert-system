"""
Real-time Weapon Detection
Supports webcam and video file detection
"""
import cv2
import argparse
from ultralytics import YOLO
from pathlib import Path
import time

def detect_webcam(model_path, confidence=0.5):
    """Real-time detection from webcam"""
    print("\n" + "="*70)
    print(" 📹 WEBCAM WEAPON DETECTION")
    print("="*70)
    print(f"\n✓ Loading model: {model_path}")
    
    model = YOLO(model_path)
    
    print("✓ Opening webcam...")
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Error: Could not open webcam!")
        return
    
    print("✅ Webcam active!")
    print("\n🎯 Controls:")
    print("   • Press 'q' to quit")
    print("   • Press 's' to save screenshot")
    print("\n" + "="*70 + "\n")
    
    frame_count = 0
    detection_count = 0
    fps_start_time = time.time()
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        frame_count += 1
        
        # Run detection
        results = model(frame, conf=confidence, verbose=False)
        
        # Get annotated frame
        annotated_frame = results[0].plot()
        
        # Count detections
        detections = len(results[0].boxes)
        if detections > 0:
            detection_count += 1
        
        # Calculate FPS
        if frame_count % 30 == 0:
            fps = 30 / (time.time() - fps_start_time)
            fps_start_time = time.time()
        else:
            fps = 0
        
        # Add info overlay
        if fps > 0:
            cv2.putText(annotated_frame, f"FPS: {fps:.1f}", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        cv2.putText(annotated_frame, f"Detections: {detections}", (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255) if detections > 0 else (0, 255, 0), 2)
        
        if detections > 0:
            cv2.putText(annotated_frame, "⚠️ WEAPON DETECTED!", (10, 90),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        
        # Display frame
        cv2.imshow('Weapon Detection - Webcam', annotated_frame)
        
        # Handle key presses
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            filename = f"output/webcam_capture_{time.strftime('%Y%m%d_%H%M%S')}.jpg"
            cv2.imwrite(filename, annotated_frame)
            print(f"📸 Screenshot saved: {filename}")
    
    cap.release()
    cv2.destroyAllWindows()
    
    print("\n" + "="*70)
    print(" 📊 WEBCAM SESSION SUMMARY")
    print("="*70)
    print(f"  Total Frames: {frame_count}")
    print(f"  Frames with Weapons: {detection_count}")
    print(f"  Detection Rate: {detection_count/frame_count*100:.1f}%")
    print("="*70 + "\n")


def detect_video(model_path, video_path, confidence=0.5, save=True):
    """Detection from video file"""
    print("\n" + "="*70)
    print(" 🎬 VIDEO WEAPON DETECTION")
    print("="*70)
    print(f"\n✓ Video: {video_path}")
    print(f"✓ Loading model: {model_path}")
    
    model = YOLO(model_path)
    
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"❌ Error: Could not open video file: {video_path}")
        return
    
    # Get video properties
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    
    print(f"✓ Resolution: {width}x{height}")
    print(f"✓ FPS: {fps}")
    print(f"✓ Total Frames: {total_frames}")
    
    # Setup output video
    output_path = None
    out = None
    if save:
        output_dir = Path("output/video_detections")
        output_dir.mkdir(parents=True, exist_ok=True)
        video_name = Path(video_path).stem
        output_path = output_dir / f"detected_{video_name}.mp4"
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(str(output_path), fourcc, fps, (width, height))
        print(f"✓ Output will be saved to: {output_path}")
    
    print("\n🎯 Processing video...")
    print("   Press 'q' to stop early\n")
    print("="*70 + "\n")
    
    frame_count = 0
    detection_count = 0
    total_detections = 0
    start_time = time.time()
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        frame_count += 1
        
        # Run detection
        results = model(frame, conf=confidence, verbose=False)
        annotated_frame = results[0].plot()
        
        # Count detections
        detections = len(results[0].boxes)
        if detections > 0:
            detection_count += 1
            total_detections += detections
        
        # Add frame info
        cv2.putText(annotated_frame, f"Frame: {frame_count}/{total_frames}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(annotated_frame, f"Weapons: {detections}", (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255) if detections > 0 else (0, 255, 0), 2)
        
        # Save frame
        if save and out is not None:
            out.write(annotated_frame)
        
        # Display frame
        cv2.imshow('Weapon Detection - Video', annotated_frame)
        
        # Progress indicator
        if frame_count % 30 == 0:
            progress = frame_count / total_frames * 100
            print(f"  Progress: {progress:.1f}% ({frame_count}/{total_frames} frames)", end='\r')
        
        # Check for quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("\n\n⚠️  Processing stopped by user")
            break
    
    # Cleanup
    cap.release()
    if out is not None:
        out.release()
    cv2.destroyAllWindows()
    
    elapsed_time = time.time() - start_time
    
    print("\n\n" + "="*70)
    print(" 📊 VIDEO DETECTION SUMMARY")
    print("="*70)
    print(f"  Processed Frames:        {frame_count}/{total_frames}")
    print(f"  Frames with Weapons:     {detection_count}")
    print(f"  Total Weapon Detections: {total_detections}")
    print(f"  Detection Rate:          {detection_count/frame_count*100:.1f}%")
    print(f"  Processing Time:         {elapsed_time:.1f}s")
    print(f"  Processing Speed:        {frame_count/elapsed_time:.1f} fps")
    
    if save and output_path:
        print(f"\n  ✅ Output saved: {output_path}")
    
    print("="*70 + "\n")


def main():
    parser = argparse.ArgumentParser(description='Real-time Weapon Detection')
    parser.add_argument('--source', type=str, default='webcam',
                       help='Detection source: "webcam" or path to video file')
    parser.add_argument('--model', type=str, 
                       default='models/weapon_detector/weights/best.pt',
                       help='Path to trained model')
    parser.add_argument('--conf', type=float, default=0.5,
                       help='Confidence threshold (0.0-1.0)')
    parser.add_argument('--no-save', action='store_true',
                       help='Do not save output video')
    
    args = parser.parse_args()
    
    # Check if model exists
    if not Path(args.model).exists():
        print(f"❌ Model not found: {args.model}")
        return
    
    # Create output directory
    Path("output").mkdir(exist_ok=True)
    
    # Run detection
    if args.source.lower() == 'webcam':
        detect_webcam(args.model, args.conf)
    else:
        if not Path(args.source).exists():
            print(f"❌ Video file not found: {args.source}")
            return
        detect_video(args.model, args.source, args.conf, not args.no_save)


if __name__ == "__main__":
    main()
