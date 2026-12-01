import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()


def get_setting(name, default=""):
    """Read Streamlit Cloud Secrets or local environment variables."""

    try:
        value = st.secrets[name]
        if value is not None and str(value).strip():
            return str(value).strip()
    except Exception:
        pass

    value = os.getenv(name, default)
    return str(value).strip() if value is not None else default


APP_NAME = get_setting("APP_NAME", "SQLGenPro")

GROQ_API_KEY = get_setting("GROQ_API_KEY")

GROQ_MODEL = get_setting(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)

DATABASE_URL = get_setting("DATABASE_URL")


def validate_config():

    if not DATABASE_URL:
        raise ValueError("DATABASE_URL is missing.")

    if not DATABASE_URL.startswith(
        ("postgresql://", "postgresql+psycopg://")
    ):
        raise ValueError("Invalid PostgreSQL DATABASE_URL.")

    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is missing.")
