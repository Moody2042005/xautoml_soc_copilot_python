from pathlib import Path
import sys
import streamlit.web.cli as stcli

if __name__ == "__main__":
    app = str(Path(__file__).parent / "app" / "Home.py")
    sys.argv = ["streamlit", "run", app, "--server.address=127.0.0.1"]
    raise SystemExit(stcli.main())
