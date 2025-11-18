import uvicorn
import traceback

from backend.main import app

if __name__ == '__main__':
    try:
        uvicorn.run(app, host='127.0.0.1', port=8000, log_level='debug')
    except Exception:
        with open('backend_error.log', 'w', encoding='utf-8') as f:
            traceback.print_exc(file=f)
        raise
