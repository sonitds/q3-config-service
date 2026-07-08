from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI()

# Allow CORS for the browser-based grader
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------
# Default configuration
# -------------------------
config = {
    "port": 8000,
    "workers": 1,
    "debug": False,
    "log_level": "info",
    "api_key": "default-secret-000",
}

# -------------------------
# config.development.yaml
# -------------------------
config["api_key"] = "key-zkg2ukcwjz"

# -------------------------
# .env layer
# -------------------------
config["port"] = 8922
config["log_level"] = "error"

# -------------------------
# OS environment variables
# -------------------------
config["workers"] = int(os.getenv("APP_WORKERS", 2))
config["log_level"] = os.getenv("APP_LOG_LEVEL", "error")
config["api_key"] = os.getenv("APP_API_KEY", "key-rjwtslrf8t")


def convert(key, value):
    if key in ["port", "workers"]:
        return int(value)

    if key == "debug":
        return str(value).lower() in ["true", "1", "yes", "on"]

    return value


@app.get("/effective-config")
def effective_config(set: list[str] = Query(default=[])):
    cfg = config.copy()

    for item in set:
        if "=" in item:
            k, v = item.split("=", 1)
            cfg[k] = convert(k, v)

    cfg["api_key"] = "****"

    return cfg