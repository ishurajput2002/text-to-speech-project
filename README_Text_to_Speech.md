# Text-to-Speech Application

A full-stack web application for converting user-entered text into
spoken audio. The project uses **React.js** for the frontend and
**Python Flask** for the backend.

## Project Overview

Users enter text in the web interface and submit it for speech
generation. The frontend communicates with the Flask backend, which
validates the request and connects to the configured Text-to-Speech
(TTS) engine or service. The generated audio is then made available for
playback in the browser.

## Technology Stack

-   **Frontend:** React.js
-   **Backend:** Python Flask
-   **Languages:** JavaScript and Python
-   **Communication:** HTTP API
-   **Speech generation:** The TTS engine/service configured in the
    backend

## Main Features

-   Text entry through a browser-based interface
-   Backend request handling and input validation
-   Text-to-speech generation through the configured TTS engine
-   Audio playback in the frontend
-   Error handling for invalid input or failed requests

> Voice selection, multiple languages, and audio downloading should be
> listed as available features only if they are implemented and working
> in your current version.

## Project Structure

The project is expected to use a separate frontend and backend. A
typical layout is:

``` text
text-to-speech/
├── frontend/
│   ├── package.json
│   └── ...
├── backend/
│   ├── app.py
│   └── ...
└── README.md
```

Your actual folder and file names may differ. Keep this structure
section aligned with the files in your project.

## Requirements

Install the following before running the application:

-   Node.js and npm
-   Python 3
-   pip
-   A modern web browser

The backend may also require credentials or configuration for the TTS
provider. Keep these values in backend environment variables and do not
place secret keys in frontend code or commit them to Git.

## Run the Backend

Open a terminal in the backend folder:

``` powershell
cd backend
```

Create and activate a virtual environment (Windows PowerShell):

``` powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install the backend dependencies:

``` powershell
pip install -r requirements.txt
```

Start the Flask application:

``` powershell
python app.py
```

If your project uses a different dependency file or startup command,
follow the configuration in your backend folder.

## Run the Frontend

Open a second terminal in the frontend folder:

``` powershell
cd frontend
npm install
npm run dev
```

Open the local address printed by the frontend development server in
your browser. Keep the backend terminal running while using the
application.

## How to Use

1.  Start the Flask backend.
2.  Start the React frontend in a separate terminal.
3.  Open the frontend's local development address in a browser.
4.  Enter text in the input area.
5.  Use the application's speech-generation control.
6.  Play the generated audio using the audio controls.

The exact control labels and workflow may vary depending on the
implemented interface.

## Configuration

Check the backend source code for the configured TTS provider, required
environment variables, API route names, allowed frontend origin, and
text-length limits.

Do not publish API keys, passwords, tokens, or other secrets. If
environment variables are required, document their names in a separate
example file such as `.env.example`, using placeholder values only.

## Testing Checklist

-   [ ] Application frontend starts successfully.
-   [ ] Flask backend starts successfully.
-   [ ] Valid text can be submitted.
-   [ ] Generated speech is returned successfully.
-   [ ] Audio plays in the browser.
-   [ ] Empty input is handled appropriately.
-   [ ] Backend or TTS errors are displayed clearly.
-   [ ] Any implemented voice/language options work as expected.
-   [ ] Any implemented audio download feature works as expected.

Record actual test outcomes before publishing or handing over the
project.

## Troubleshooting

**`npm` reports that `package.json` cannot be found**

Run `npm install` and `npm run dev` from the folder that contains the
frontend's `package.json`, usually `frontend`.

**Python reports that a module is missing**

Activate the backend virtual environment and install the dependencies
listed in `requirements.txt`.

**The frontend cannot connect to the backend**

Confirm that the Flask server is running, check the API base URL used by
the frontend, and verify the backend CORS configuration.

**Speech generation fails**

Check the backend terminal for errors and verify that the TTS provider
is configured correctly, including any required environment variables or
credentials.

## Security Notes

-   Keep provider API keys on the backend.
-   Do not commit `.env` files or credentials.
-   Validate user input on the server.
-   Configure CORS for trusted frontend origins.
-   Apply suitable request and text-length limits before deployment.
-   Use HTTPS when deploying publicly.

## Current Project Status

This README describes the intended application workflow and setup.
Before sharing the project, verify all commands and configuration
against the actual source code, add the exact TTS provider and API route
names, and mark only tested features as complete.

## Maintainer

**Prepared by:** Ishwari Rajput
