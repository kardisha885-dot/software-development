VIRTUAL ENVIRONMENT SETUP

Step 1: Create a virtual environment.

python -m venv .venv

Step 2: Activate the virtual environment.

Windows:
.venv\Scripts\activate

Linux or macOS:
source .venv/bin/activate

Step 3: Install dependencies.

pip install -r requirements.txt

Step 4: Run the application.

python main.py --topic crime

OR

python main.py --topic healthcare

Step 5: Execute unit tests.

python -m pytest tests/ -v

Google Colab provides a managed Python environment.
A separate virtual environment is not required in Colab.
