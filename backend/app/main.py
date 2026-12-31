
from fastapi import FastAPI

# Create the FastAPI application
app = FastAPI(
    title="Cloud Infrastructure Digital Twin",
    description="A platform to visualize, monitor and simulate cloud infrastructure.",
    version="1.0.0"
)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Cloud Infrastructure Digital Twin!",
        "status": "Running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "application": "Cloud Infrastructure Digital Twin",
        "status": "Healthy"
    }
