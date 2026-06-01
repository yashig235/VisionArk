# VisionArk AI – Image Captioning System

## Project Description
VisionArk AI is a fast and accessible image captioning system powered by a fine-tuned BLIP model. The application provides an easy-to-use web interface where users can upload images and receive accurate AI-generated descriptions. The entire system is built to run locally and independently.

## Features
- **Image Upload:** Seamlessly upload local images for processing.
- **Caption Generation:** Receive fast and accurate captions using the specialized AI model.
- **Denoising Support:** Built-in image denoising algorithms to improve results on low-quality or noisy images.
- **Offline Model Support:** Runs completely offline using the bundled local `model/` directory—no external API calls.
- **Web Interface:** Clean, interactive, and modern static HTML/CSS web interface.

## Folder Structure
```text
visionark/
├── api_server.py
├── START_VISIONARK.bat
├── requirements.txt
├── model/
├── src/
│   ├── index.html
│   ├── style.css
│   └── assets/
```

## Requirements
- **Python 3.10 (MANDATORY)**
  > ⚠️ **VERY IMPORTANT:** Other versions like Python 3.12, 3.13, or 3.14 will **NOT work** due to `torch` library compatibility. You must use Python 3.10.
- Windows OS recommended.
- Internet connection required *only* for the first setup (to install necessary Python libraries).

## How to Run

1. **Install Python 3.10** if you do not already have it. Make sure to check the box "Add Python to PATH" during installation.
2. Open the main project folder.
3. Double-click the **`START_VISIONARK.bat`** file. (For a smooth running experience, always use this file to launch the project).
4. **Wait for setup:** The script will automatically create a virtual environment and install all required dependencies. (The first run may take a few minutes).
5. Your default web browser will open automatically at: **http://localhost:8000**

## Comparing Models
If you want to directly compare the outputs of our fine-tuned model against the standard, untrained baseline BLIP model, you can use the included comparison script.

1. Double-click the **`compare_models.py`** script (or run `python compare_models.py` in your terminal).
2. A window will pop up asking you to select an image from your computer.
3. The script will generate a caption using both models (without any noise reduction applied) and print them side-by-side in the terminal for a fair evaluation.

## Important Notes
- **First run takes time:** Installing the dependencies during the first launch takes a few minutes. Future launches will be almost instant.
- **Model is already included:** No additional downloading is required for the AI itself.
- **Do NOT change the folder structure:** Keep all scripts, folders, and models exactly where they are.
- **Quick Fix:** If an installation error occurs, simply delete the `venv` folder and run `START_VISIONARK.bat` again.

## Troubleshooting

- **Python not found** → Install Python 3.10 and ensure it is added to your system PATH.
- **Port already in use** → Restart your system or close any applications using port 8000.
- **Dependency errors** → Delete the generated `venv` folder and rerun the `.bat` file.
- **If UI is not loading** → Open your browser and manually visit [http://localhost:8000](http://localhost:8000).
