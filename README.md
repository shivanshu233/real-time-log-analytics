# Real-time Log Analytics Dashboard

This project demonstrates a real-time log analytics dashboard using Python (FastAPI) for the backend and React for the frontend. It simulates incoming web server logs, processes them, and displays key metrics in an interactive web interface.

## Features

*   **Log Data Generation:** A Python script (`log_generator.py`) simulates incoming web server access logs and sends them to the backend.
*   **Real-time Analytics Backend:** A FastAPI backend receives log entries, processes them in real-time, and calculates aggregated statistics (top IP addresses, HTTP status code distribution, most requested URLs).
*   **WebSocket Communication:** The backend uses WebSockets to push updated analytics data to the connected frontend clients instantly.
*   **Interactive Frontend Dashboard:** A React application visualizes the real-time analytics using Chart.js for charts (Bar chart for Top IPs, Pie chart for Status Codes) and a dynamic table for Most Requested URLs.

## Technologies Used

*   **Backend:** Python 3.9+
    *   [FastAPI](https://fastapi.tiangolo.com/) - Web framework for building APIs.
    *   [Uvicorn](https://www.uvicorn.org/) - ASGI server for FastAPI.
    *   [Pandas](https://pandas.pydata.org/) - Data manipulation and analysis.
*   **Log Generator:** Python 3.9+
    *   [Requests](https://requests.readthedocs.io/en/latest/) - HTTP library.
    *   [Faker](https://faker.readthedocs.io/en/master/) - For generating fake data.
*   **Frontend:**
    *   [React](https://react.dev/) - JavaScript library for building user interfaces.
    *   [Vite](https://vitejs.dev/) - Fast build tool for modern web projects.
    *   [Chart.js](https://www.chartjs.org/) - Flexible JavaScript charting for designers & developers.
    *   [React Chart.js 2](https://react-chartjs-2.js.org/) - React wrapper for Chart.js.

## Setup and Installation

Follow these steps to get the project up and running on your local machine.

### 1. Clone the Repository (Simulated)

In a real scenario, you would clone a Git repository. For this project, you already have the files in the `real-time-log-analytics` directory.

### 2. Backend Setup

Navigate into the `backend` directory, create a Python virtual environment, and install the required packages.

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Log Generator Setup

The log generator uses some common Python packages. Install them in the same virtual environment you created for the backend, or create a new one if you prefer. For simplicity, we'll assume it runs in the same environment.

```bash
cd real-time-log-analytics # Go back to the root directory
source backend/venv/bin/activate # Activate the same virtual environment
pip install -r requirements_generator.txt
```

### 4. Frontend Setup

Navigate into the `frontend` directory and install the Node.js packages.

```bash
cd real-time-log-analytics/frontend
npm install
```

## How to Run the Project

You need to run three separate processes: the Backend Server, the Log Generator, and the Frontend Development Server.

### 1. Start the Backend Server

Open a new terminal, navigate to the `real-time-log-analytics/backend` directory, activate the virtual environment, and start the FastAPI application.

```bash
cd real-time-log-analytics/backend
source venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
The backend server will be running at `http://localhost:8000`.

### 2. Start the Log Generator

Open another new terminal, navigate to the `real-time-log-analytics` root directory, activate the virtual environment (if not already active), and run the generator script.

```bash
cd real-time-log-analytics
source backend/venv/bin/activate # Use the same venv as backend
python3 log_generator.py
```
This script will start sending simulated log entries to your backend. You should see "Sent log: ..." messages in this terminal.

### 3. Start the Frontend Development Server

Open a third new terminal, navigate to the `real-time-log-analytics/frontend` directory, and start the React development server.

```bash
cd real-time-log-analytics/frontend
npm run dev
```
The frontend development server will usually start at `http://localhost:5173`.

### 4. Access the Dashboard

Open your web browser and go to the address provided by the `npm run dev` command (typically `http://localhost:5173`).

You should now see the real-time log analytics dashboard updating with data as the log generator sends entries to the backend!

## Troubleshooting

*   **"WebSocket connection closed" or "WebSocket error":** Ensure your backend server (`uvicorn`) is running on `http://localhost:8000`. Check the browser's developer console for more detailed WebSocket errors.
*   **"Error sending log":** Ensure your backend server is running and accessible from the log generator script.
*   **"No data for Top IPs yet.":** It might take a few moments for the log generator to send enough data and for the frontend to receive and display it. Ensure both the backend and log generator are running correctly.
*   **`ModuleNotFoundError`:** Make sure you have activated your Python virtual environment (`source venv/bin/activate`) and installed all `requirements.txt` and `requirements_generator.txt` dependencies using `pip install -r <file>`. For the frontend, ensure `npm install` was run in the `frontend` directory.
*   **CORS Issues:** The backend is configured with `CORSMiddleware` to allow all origins (`allow_origins=["*"]`) for simplicity in this demo. If you encounter CORS issues in a different setup, you might need to adjust this.
