import subprocess
import sys

def install_requirements():
    print("Checking and installing requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("Successfully installed all requirements.")
    except Exception as e:
        print(f"Error during installation: {e}")
        sys.exit(1)

if __name__ == "__main__":
    install_requirements()
    print("\nSnakeSense AI - Created by Ankit Kumar")
    print("Setup completed successfully. Run 'python main.py' to start the game.")
