import requests

def get_weather(city):
    url = f"https://wttr.in/{city}?format=j1&lang=ru"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()

    try:
        current = data['current_condition'][0]
    except (KeyError, IndexError):
        raise ValueError("Город не найден")

    if not current:
        raise ValueError("Город не найден")

    city_info = {
        "Temperature": current['temp_C'],
        "Feels_Like": current['FeelsLikeC'],
        "Humidity": current['humidity'],
        "Pressure": current['pressure'],
        "Wind_speed": current['windspeedKmph'],
        "Visibility": current['visibility'],
    }

    return city_info

def main():
    while True:
        city = input("Введите город: ").strip()

        if not city:
            print("Вы не ввели название города!")
            continue

        try:
            res = get_weather(city)

        except ValueError:
            print(f"Проверьте правильность названия города.")
            continue

        except requests.Timeout:
            print(f"Сервер слишком долго не отвечает. Попробуйте ещё раз.")
            continue

        except requests.ConnectionError:
            print(f"Не удалось подключиться к серверу. Проверьте интернет.")
            continue

        except requests.HTTPError as error:
            print(f"Сервер вернул HTTP-ошибку: {error}")
            continue

        except requests.RequestException as error:
            print(f"Ошибка при получении погоды: {error}")
            continue

        print("*" * 30)
        print(f"Погода в {city.upper()}".center(30))
        print("*" * 30)

        print(f"[🌡️] Температура: {res['Temperature']} °C")
        print(f"[🌡️] Ощущается как: {res['Feels_Like']} °C")
        print(f"[💧] Влажность: {res['Humidity']} %")
        print(f"[🧭] Давление: {res['Pressure']} гПа")
        print(f"[💨] Скорость ветра: {res['Wind_speed']} км/ч")
        print(f"[👁️] Видимость: {res['Visibility']} км")

        print("*" * 30)

        return

if __name__ == "__main__":
    main()