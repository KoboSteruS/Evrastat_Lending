"""
Инициализация Flask приложения для лендинга юриста.
"""
from flask import Flask
from loguru import logger
import os
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()


def create_app(config_name: str = "development") -> Flask:
    """
    Фабрика приложения Flask.
    
    Args:
        config_name: Название конфигурации (development, production, testing)
    
    Returns:
        Экземпляр Flask приложения
    """
    app = Flask(__name__)
    
    # Базовая конфигурация
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production")
    app.config["DEBUG"] = os.getenv("DEBUG", "True").lower() == "true"
    app.config["ENV"] = os.getenv("FLASK_ENV", "development")
    
    # Регистрируем blueprints
    from app.views import main_bp
    app.register_blueprint(main_bp)
    
    logger.info(f"Приложение создано с конфигурацией: {config_name}")
    
    return app



