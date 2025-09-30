1. Open vscode and click three dots beside the run tab and click on new terminal
on terminal paste the following commands one by one and run it
cd desktop or documents or any other directory you want to clone the repo
git clone https://github.com/acesuus/notam-decoder.git

2. Create and activate a virtual environment (PowerShell):
python -m venv venv
.\venv\Scripts\Activate.ps1
make sure (venv) appears 


If powerShell blocks script execution
paste this command and run it once 

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser


3. Install required Python packages:
paste this command and run it
pip install --upgrade pip
pip install -r requirements.txt

## Download the model from Google Drive
paste these commands one by one and run it
make sure you are in the notam-decoder directory

mkdir bart-notam
Download the following files into the `bart-notam` directory you just created:
link: https://drive.google.com/drive/folders/14WjYV-JX9iR1ID0vRW5gemWJCVpEn1rO?usp=sharing


## Run the Flask app

With the virtual environment activated and model files in place, run the app:


python app.py
The Flask app in this repo binds to the default 127.0.0.1:5000. Open your browser to:
http://127.0.0.1:5000/

and paste the input NOTAM text in the text area and click on decode button to see the output.





