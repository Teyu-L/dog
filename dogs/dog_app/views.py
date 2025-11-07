# dogs/dog_app/views.py
from django.shortcuts import render
import requests


def home(request):
    """Отображает главную страницу с меню."""
    return render(request, 'home.html')


def get_breeds(request):
    """Получает список всех пород собак с подпородами с API и отображает их."""
    try:
        response = requests.get('https://dog.ceo/api/breeds/list/all')
        response.raise_for_status()
        data = response.json()

        breeds = []
        count = 1

        for breed, sub_breeds in data['message'].items():
            if sub_breeds:
                for sub in sub_breeds:
                    breeds.append(f"{count}. {breed}-{sub}")
                    count += 1
            else:
                breeds.append(f"{count}. {breed}")
                count += 1

        return render(request, 'breeds.html', {'breeds': breeds})

    except requests.RequestException:
        return render(request, 'breeds.html', {'error': 'Ошибка загрузки'})


def input_breeds(request):
    """Отображает страницу для ввода пород собак."""
    return render(request, 'input.html')


def get_photos(request):
    """
    Получает фотографии собак по введённым породам.
    Обрабатывает POST-запрос, разбирает ввод, делает запросы к API.
    """
    if request.method == 'POST':
        user_input = request.POST.get('breeds', '')
        breeds_list = [breed.strip() for breed in user_input.split(',') if breed.strip()]

        results = []

        for breed in breeds_list:
            try:
                if '-' in breed:
                    main_breed, sub_breed = breed.split('-', 1)  # Разделить только по первому дефису
                    url = f'https://dog.ceo/api/breed/{main_breed}/{sub_breed}/images/random'
                else:
                    url = f'https://dog.ceo/api/breed/{breed}/images/random'

                response = requests.get(url)
                response.raise_for_status()
                data = response.json()

                if data['status'] == 'success':
                    results.append({
                        'breed': breed,
                        'photo': data['message'],
                        'error': None,
                    })

            except requests.RequestException:
                results.append({
                    'breed': breed,
                    'photo': None,
                    'error': 'Ошибка загрузки',
                })
            except ValueError:
                results.append({
                    'breed': breed,
                    'photo': None,
                    'error': 'Некорректный формат породы',
                })

        return render(request, 'photos.html', {'results': results})

    return render(request, 'input.html')
