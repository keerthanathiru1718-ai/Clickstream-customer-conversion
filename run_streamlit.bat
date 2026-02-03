@echo off
echo Starting Customer Conversion Streamlit App...
echo Current directory: %CD%
echo.
if exist "Streamlit.py" (
    echo Found Streamlit.py
    python -m streamlit run Streamlit.py --server.port 8501
) else (
    echo ERROR: Streamlit.py not found in current directory!
    dir Streamlit.py
    pause
)
