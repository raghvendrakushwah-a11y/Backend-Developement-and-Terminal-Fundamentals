import os 
from pathlib import Path

# Create a requirements.txt
if not Path('requirements.txt').exists():
    os.system('type nul > requirements.txt')
        
    modules = ['sqlalchemy\n','pydantic\n', 'python-dotenv\n','pymysql']
    with open('requirements.txt', 'w') as f:
        f.writelines(modules)
    
# Check modules in requirements.txt
print(os.system('type requirements.txt'))

# Create virtual Enviroment.
if not Path('venv').exists():
    os.system('python -m venv venv')

# Activate Virtual Enviroment and install dependencies.
activate_and_install = 'venv\\Scripts\\activate && pip install -r requirements.txt'
os.system(activate_and_install)

# Create .env file
os.system('type .env')

# Create .gitignore file
os.system('type .gitignore')

# Write .gitignore file
files = ['venv\n','.env\n','__pycache__\n',"*/__pycache__\n","**/__pycache__/\n"]
with open('.gitignore', 'w') as f:
    f.writelines(files)

print("Setup complete.")
