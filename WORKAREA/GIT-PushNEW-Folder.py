import os
import sys

def main():
    # 1. Check if the folder argument was provided
    if len(sys.argv) < 2:
        print("Error: Please provide a folder name.")
        print("Usage: python generate_git_commands.py <folder_name>")
        sys.exit(1)
        
    folder_name = sys.argv[1]
    
    # 2. Check if the folder exists locally
    if not os.path.isdir(folder_name):
        print(f"Error: The local folder '{folder_name}' does not exist.")
        sys.exit(1)
        
    # 3. Define the configuration variables
    email = "vijay.gururaja@gmail.com"
    username = "Vijay Gururaja"
    repo_url = "https://github.com/gvjtest/AITesterBlueprint5x"
    
    # 4. Generate the sequential list of Git commands
    commands = [
        "git init",
        f'git config --global user.email "{email}"',
        f'git config --global user.name "{username}"',
        f'git add "{folder_name}"',
        'git commit -m "first commit"',
        "git branch -M main",
        "git remote remove origin",
        f"git remote add origin {repo_url}",
        "git push -u origin main"
    ]
    
    # 5. Print out the instructions cleanly for manual execution
    print("\n" + "="*60)
    print(f" MANUAL GIT COMMANDS TO PUSH FOLDER: {folder_name}")
    print("="*60)
    print("Copy and run these commands in your PowerShell terminal:\n")
    
    for cmd in commands:
        print(cmd)
        
    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()
