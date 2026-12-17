from datetime import datetime
import os

from django.http import HttpResponse
from django.urls import reverse

def home_view(request):
    html = f"""
    <h1>Помощник разработчика</h1>
    <ul>
        <li><a href="{reverse('about')}">О проекте</a></li>
        <li><a href="{reverse('time')}">Текущее время</a></li>
        <li><a href="{reverse('workdir')}">Список файлов</a></li>
    </ul>
    """
    return HttpResponse(html)

def time_view(request):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return HttpResponse(f"<h2>Текущее время:</h2><p>{now}</p>")

def workdir_view(request):
    # BASE_DIR — путь к папке проекта (из settings.py)
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    files = os.listdir(base_dir)
    html = "<h2>Список файлов:</h2><ul>"
    for f in files:
        html += f"<li>{f}</li>"
    html += "</ul>"
    return HttpResponse(html)

def convert_view(request):
    from_curr = request.GET.get('from')
    to_curr = request.GET.get('to')
    amount = request.GET.get('amount')

    if not all([from_curr, to_curr, amount]):
        return HttpResponse("Укажите все параметры: from, to, amount")

    EXCHANGE_RATES = {
        'USD_RUB': 90.5,
        'EUR_RUB': 98.0,
        'USD_EUR': 0.92,
        'EUR_USD': 1.09,
        'RUB_USD': 0.011,
        'RUB_EUR': 0.010,
    }

    rate = EXCHANGE_RATES.get(f"{from_curr}_{to_curr}")

    if rate is None:
        return HttpResponse(f"Курс для пары {from_curr} → {to_curr} не найден")

    amount = float(amount)
    result = amount * rate

    return HttpResponse(f"{amount} {from_curr} = {result:.2f} {to_curr}")


def about_view(request):
    html = f"""
    <h1>О проекте</h1>
    <p>Это простое веб-приложение для конвертации валют.</p>
    <h2>Как пользоваться:</h2>
    <ul>
        <li>Перейдите на страницу /convert/</li>
        <li>Добавьте параметры в URL: <i>?from=USD&to=RUB&amount=100</i></li>
    </ul>
    <br>
    <p>Доступные валюты: USD, EUR, RUB.</p>
    """
    return HttpResponse(html)

