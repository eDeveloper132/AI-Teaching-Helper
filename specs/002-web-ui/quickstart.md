# Quickstart: Web UI

**Feature**: 002-web-ui

## Prerequisites

- Python 3.10+
- OpenAI API Key set in environment
- MongoDB URI set in environment

## Running the Application

1.  **Start the Flask Server**
    ```bash
    python run.py
    ```

2.  **Access the UI**
    Open your browser to: `http://localhost:5000/`

## Development

The frontend is served from `app/static/index.html`.
*   **HTML/JS**: Edit `app/static/index.html` directly. No build step required (Tailwind Play CDN).
*   **Backend**: Routes defined in `app/routes/web_routes.py`.

## Troubleshooting

*   **404 Not Found**: Ensure `web_routes` is registered in `app/__init__.py`.
*   **API Errors**: Check the browser console (F12) Network tab and the Python server logs.
