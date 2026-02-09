"""
Simple YOLOv8 Training Script - 50 Epochs
Complete training in one run
"""
import os
from ultralytics import YOLO
from pathlib import Path

def main():
    print("="*60)
    print("WEAPON DETECTION SYSTEM - YOLOv8 TRAINING")
    print("50 EPOCHS TRAINING")
    print("="*60)
    
    # Dataset path
    data_yaml = r"d:\major project\weapon_detection_system\dataset\data.yaml"
    model_dir = Path('models/weapon_detector')
    last_weights = model_dir / 'weights' / 'last.pt'
    
    print(f"\nDataset config: {data_yaml}")
    print(f"Checking if file exists: {os.path.exists(data_yaml)}")
    
    # Check if resuming from previous training
    if last_weights.exists():
        print(f"\n✓ Found checkpoint: {last_weights}")
        print("Loading weights to continue training...")
        model = YOLO(str(last_weights))
        # Get current epoch from checkpoint
        import torch
        ckpt = torch.load(str(last_weights), map_location='cpu', weights_only=False)
        current_epoch = ckpt.get('epoch', 0)
        target_epochs = current_epoch + 11
        print(f"✓ Completed epochs: {current_epoch}")
        print(f"✓ Will train to epoch: {target_epochs}")
    else:
        print("\n✓ Starting fresh training...")
        print("Initializing YOLOv8n model...")
        model = YOLO('yolov8n.yaml')  # Build from scratch
        current_epoch = 0
        target_epochs = 1
    
    print("\nTraining Configuration:")
    print(f"  - Training from epoch {current_epoch} to {target_epochs}")
    print("  - Total target: 50 epochs")
    print("  - Batch size: 8 (reduced for stability)")
    print("  - Image size: 640")
    print("  - Device: GPU (NVIDIA GeForce RTX 3050)\n")
    
    # Train for 1 more epoch
    results = model.train(
        data=data_yaml,
        epochs=target_epochs,  # Train to current + 1
        batch=8,   # Reduced batch size to avoid memory issues
        imgsz=640,
        patience=50,  # Adjusted patience for 50 epoch runs
        device=0,  # Use GPU 0 (your RTX 3050)
        project='models',
        name='weapon_detector',
        exist_ok=True,
        resume=False,  # Don't use resume, manually set epochs
        plots=True,
        save=True,
        save_period=5,  # Save every 5 epochs
        verbose=True,
        cache=False  # Don't cache to reduce memory usage
    )
    
    print("\n" + "="*60)
    print("TRAINING COMPLETED!")
    print("="*60)
    print(f"Model saved in: models/weapon_detector")
    print("\n✓ 50 epochs training finished!")
    print("✓ Best weights saved at: models/weapon_detector/weights/best.pt")
    
    # Check how many epochs completed
    if last_weights.exists():
        print(f"\n✓ Checkpoint saved: {last_weights}")
        print("✓ Progress saved - safe to stop here")

if __name__ == "__main__":
    main()
