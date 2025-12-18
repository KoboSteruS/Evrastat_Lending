"""
Точка входа для запуска Flask приложения.
"""
from app import create_app
from loguru import logger
import os

app = create_app()

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5001))
    debug = os.getenv("DEBUG", "True").lower() == "true"
    
    logger.info(f"Запуск приложения на порту {port}, debug={debug}")
    app.run(host="0.0.0.0", port=port, debug=debug)



