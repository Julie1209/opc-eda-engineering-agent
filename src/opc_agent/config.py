from pathlib import Path

from dotenv import load_dotenv

import os



ROOT_DIR = Path(__file__).resolve().parents[2]



DATA_DIR = ROOT_DIR / "data"

DOCUMENT_DIR = DATA_DIR / "documents"

UPLOAD_DIR = DATA_DIR / "uploads"

LOG_DIR = DATA_DIR / "sample_logs"

PROCESS_DATA_DIR = DATA_DIR / "sample_process_data"



VECTOR_DB_DIR = ROOT_DIR / "vector_db" / "chroma"

REPORT_DIR = ROOT_DIR / "reports"



load_dotenv(ROOT_DIR / ".env")



OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")



LANGCHAIN_TRACING_V2 = os.getenv("LANGCHAIN_TRACING_V2", "false")

LANGCHAIN_API_KEY = os.getenv("LANGCHAIN_API_KEY")

LANGCHAIN_PROJECT = os.getenv("LANGCHAIN_PROJECT", "opc-eda-engineering-agent")
