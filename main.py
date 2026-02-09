"""
Main Launcher for Weapon Detection System
Provides a menu-driven interface for all functionalities
"""

import os
import sys

def print_banner():
    """Print application banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║          🛡️  WEAPON DETECTION SYSTEM  🛡️                    ║
    ║                                                              ║
    ║          Advanced AI-Powered Threat Detection                ║
    ║          YOLOv8 + ResNet50 Dual-Stage Architecture          ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def print_menu():
    """Print main menu"""
    menu = """
    ┌─────────────────────────────────────────────────────────────┐
    │                      MAIN MENU                              │
    ├─────────────────────────────────────────────────────────────┤
    │                                                             │
    │  📚 PREPARATION                                             │
    │    1. Setup Dataset Structure                               │
    │    2. Download Dataset Guide                                │
    │    3. Verify Dataset                                        │
    │    4. Dataset Statistics                                    │
    │                                                             │
    │  🎯 TRAINING                                                │
    │    5. Train YOLOv8 Model                                    │
    │    6. Train ResNet50 Classifier                             │
    │                                                             │
    │  🔍 DETECTION                                               │
    │    7. Launch GUI Application (Recommended)                  │
    │    8. Detect from Image                                     │
    │    9. Detect from Video                                     │
    │   10. Detect from Webcam (Live)                             │
    │   11. Detect from CCTV/RTSP Stream                          │
    │                                                             │
    │  🚀 DEPLOYMENT                                              │
    │   12. Export Models for Production                          │
    │   13. Test Alert System                                     │
    │                                                             │
    │  📖 HELP                                                    │
    │   14. View Documentation                                    │
    │   15. Run Examples                                          │
    │                                                             │
    │   0. Exit                                                   │
    │                                                             │
    └─────────────────────────────────────────────────────────────┘
    """
    print(menu)

def run_command(script_path):
    """Run a Python script"""
    os.system(f'python "{script_path}"')

def main():
    """Main application loop"""
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print_banner()
        print_menu()
        
        choice = input("\n    Enter your choice (0-15): ").strip()
        
        if choice == '0':
            print("\n    ✓ Thank you for using Weapon Detection System!")
            print("    Stay safe! \n")
            break
        
        elif choice == '1':
            dataset_dir = input("\n    Enter dataset directory path: ").strip()
            os.system(f'python utils/dataset_utils.py create "{dataset_dir}"')
            input("\n    Press Enter to continue...")
        
        elif choice == '2':
            os.system('python utils/dataset_utils.py download')
            input("\n    Press Enter to continue...")
        
        elif choice == '3':
            dataset_dir = input("\n    Enter dataset directory path: ").strip()
            os.system(f'python utils/dataset_utils.py verify "{dataset_dir}"')
            input("\n    Press Enter to continue...")
        
        elif choice == '4':
            dataset_dir = input("\n    Enter dataset directory path: ").strip()
            os.system(f'python utils/dataset_utils.py stats "{dataset_dir}"')
            input("\n    Press Enter to continue...")
        
        elif choice == '5':
            print("\n    🎯 Starting YOLOv8 Training...")
            print("    This may take several hours depending on your dataset.\n")
            run_command('scripts/train_yolov8.py')
            input("\n    Press Enter to continue...")
        
        elif choice == '6':
            print("\n    🎯 Starting ResNet50 Training...")
            print("    This may take 1-3 hours.\n")
            run_command('scripts/train_resnet50.py')
            input("\n    Press Enter to continue...")
        
        elif choice == '7':
            print("\n    🖥️  Launching GUI Application...\n")
            run_command('interface/gui_app.py')
        
        elif choice == '8':
            image_path = input("\n    Enter image path: ").strip()
            os.system(f'python scripts/detect_weapons.py --image "{image_path}"')
            input("\n    Press Enter to continue...")
        
        elif choice == '9':
            video_path = input("\n    Enter video path: ").strip()
            output_path = input("    Enter output path (optional, press Enter to skip): ").strip()
            if output_path:
                os.system(f'python scripts/detect_weapons.py --video "{video_path}" --output "{output_path}"')
            else:
                os.system(f'python scripts/detect_weapons.py --video "{video_path}"')
            input("\n    Press Enter to continue...")
        
        elif choice == '10':
            print("\n    📷 Starting Webcam Detection...")
            print("    Press 'Q' to quit\n")
            os.system('python scripts/detect_weapons.py --stream 0')
        
        elif choice == '11':
            rtsp_url = input("\n    Enter RTSP URL: ").strip()
            os.system(f'python scripts/detect_weapons.py --stream "{rtsp_url}"')
        
        elif choice == '12':
            print("\n    🚀 Model Export Options...\n")
            run_command('scripts/deploy_yolov5.py')
            input("\n    Press Enter to continue...")
        
        elif choice == '13':
            print("\n    🚨 Testing Alert System...\n")
            os.system('python utils/alert_system.py')
            input("\n    Press Enter to continue...")
        
        elif choice == '14':
            print("\n    📖 Opening Documentation...\n")
            if os.path.exists('README.md'):
                if os.name == 'nt':
                    os.system('start README.md')
                else:
                    os.system('xdg-open README.md || open README.md')
            input("\n    Press Enter to continue...")
        
        elif choice == '15':
            print("\n    📝 Running Examples...\n")
            run_command('example_usage.py')
        
        else:
            print("\n    ⚠️  Invalid choice! Please try again.")
            input("\n    Press Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n    ⚠️  Program interrupted by user.")
        print("    Goodbye! 🛡️\n")
    except Exception as e:
        print(f"\n    ✗ Error: {str(e)}")
        print("    Please check the logs for details.\n")
