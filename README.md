# MediScan Backend API

This is the FastAPI backend for the MediScan app, which uses Google's Generative AI to analyze medical images.

## Project Setup

Follow these steps to run the backend locally:

### 1. Prerequisites
- Python 3.8+ installed on your machine.

### 2. Install Dependencies
Open a terminal in the `backend` directory and set up a virtual environment:

```bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

### 3. Environment Variables
Create a file named `.env` in the `backend` directory (if not already present).
Add your Gemini API Key:

```env
GEMINI_API_KEY=your_actual_api_key_here
```

### 4. Run the Server
Start the development server using:

```bash
python main.py
```

The server will start at `http://127.0.0.0:8000`. You can test the API by navigating to `http://127.0.0.0:8000/docs` to use the Swagger UI.
