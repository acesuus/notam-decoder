1. Open VS Code and click the three dots beside the Run tab and choose "New Terminal".

2. In the terminal, run the following commands one by one to clone the repo:

   ```bash
   cd Desktop  # or Documents or any other directory you want to clone the repo into
   git clone https://github.com/acesuus/notam-decoder.git
   ```

3. Create and activate a virtual environment (PowerShell):

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
   Make sure "(venv)" appears in the prompt.

   If PowerShell blocks script execution, run this once:

   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

4. Install required Python packages:

   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

## Download the model from Google Drive

Make sure you are in the notam-decoder directory, then create a folder for the model and download the files into it:

```bash
mkdir bart-notam
# Download the following files into the `bart-notam` directory you just created:
# link: https://drive.google.com/drive/folders/14WjYV-JX9iR1ID0vRW5gemWJCVpEn1rO?usp=sharing
```

## Run the Flask app

With the virtual environment activated and model files in place, run the app:

```bash
python app.py
```

The Flask app in this repo binds to the default 127.0.0.1:5000. Open your browser to:

http://127.0.0.1:5000/

Paste the input NOTAM text in the text area and click the "Decode" button to see the output.





