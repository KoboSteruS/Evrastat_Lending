"""
Маршруты для главной страницы лендинга.
"""
from flask import render_template
from loguru import logger
from . import main_bp


@main_bp.route("/")
def index():
    """
    Главная страница лендинга.
    
    Returns:
        HTML шаблон главной страницы
    """
    logger.info("Запрос главной страницы")
    return render_template("index.html")


@main_bp.route("/health")
def health():
    """
    Проверка работоспособности приложения.
    
    Returns:
        JSON с статусом приложения
    """
    return {"status": "ok", "message": "Приложение работает"}

