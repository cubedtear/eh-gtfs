"""Where things live on disk: the repository root (/app in the Docker image) and the folders below it."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")        # downloaded GTFS zips + SQLite databases (runtime, not in git)
FEEDS_DIR = os.path.join(ROOT, "feeds")      # hand-typed timetables of operators that only publish PDFs
STATIC_DIR = os.path.join(ROOT, "static")    # the web app
