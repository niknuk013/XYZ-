import requests

    url = "https://i.pinimg.com/550x/76/ee/8e/76ee8e5f7bc4da2d3e3a9d2bef14ae3b.jpg" # Замените на URL вашего файла
    filename = "downloaded_file.txt"

    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Проверка на ошибки

        with open(filename, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"Файл '{filename}' успешно скачан.")
    except requests.exceptions.RequestException as e:
        print(f"Ошибка скачивания: {e}")