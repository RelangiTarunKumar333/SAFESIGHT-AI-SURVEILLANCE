#!/usr/bin/env python3
"""
SafeSight Face Recognition System
Startup script with dependency checking
"""

import sys
import os
import subprocess
import importlib


def check_dependency(module_name, package_name=None):
    """Check if a module is available, install if needed"""
    if package_name is None:
        package_name = module_name

    try:
        importlib.import_module(module_name)
        print(f"✓ {package_name} is available")
        return True
    except ImportError:
        print(f"✗ {package_name} not found. Installing...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
            print(f"✓ {package_name} installed successfully")
            return True
        except subprocess.CalledProcessError:
            print(f"✗ Failed to install {package_name}")
            return False


def main():
    print("SafeSight Face Recognition System")
    print("=" * 40)

    # Dependencies list
    dependencies = [
        ("flask", "flask"),
        ("flask_cors", "flask-cors"),
        ("cv2", "opencv-python"),
        ("face_recognition", "face-recognition"),
        ("numpy", "numpy"),
    ]

    print("\nChecking dependencies...")
    all_available = True

    for module, package in dependencies:
        if not check_dependency(module, package):
            all_available = False

    if not all_available:
        print("\n❌ Some dependencies could not be installed.")
        print("Install manually using:")
        print("pip install flask flask-cors opencv-python face-recognition numpy")
        return 1

    print("\n✓ All dependencies are available!")

    # Create required directories
    directories = ['face_db', 'recognized_faces']
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✓ Directory '{directory}' ready")

    print("\n🚀 Starting SafeSight server...")
    print("Open: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    print("=" * 40)

    # Start Flask app
    try:
        from app import app
        app.run(debug=False, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n🛑 SafeSight server stopped. Goodbye!")
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())