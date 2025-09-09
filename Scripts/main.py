import requests
import json

system_prompt = ("Ты — эксперт в области психологии и психометрии."
                 " Твоя задача — корректно обрабатывать ответы на психологические тесты,"
                 " анализировать их и давать безопасные, этичные и информативные интерпретации.")

chat_url = "http://localhost:11434"

def generate_response(messages: list, model: str = "llama3.1"):
    payload = {
        "model": model,
        "messages": messages,
        "stream": True
    }

    try:
        with requests.post(f"{chat_url}/api/chat", json=payload, stream=True) as response:
            if response.status_code == 200:
                for line in response.iter_lines():
                    if line:
                        # Декодируем JSON из каждой строки
                        chunk = json.loads(line.decode('utf-8'))
                        if 'message' in chunk and 'content' in chunk['message']:
                            content = chunk['message']['content']
                            yield content  # Постепенно возвращаем части сообщения
            else:
                return "Ошибка запроса:", response.status_code, response.text
    except requests.exceptions.RequestException as e:
        return "Ошибка соединения с Ollama:", e


def get_test(test_number):
    file_path = f"../tests/test{test_number}.txt"
    questions = []
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                question = line.strip()
                if question:  # Игнорируем пустые строки
                    questions.append(question)
    except FileNotFoundError:
        print(f"Файл '{file_path}' не найден.")
    except Exception as e:
        print(f"Произошла ошибка при чтении файла: {e}")

    return questions

def get_term(term_number):
    file_path = f"../tests/test{term_number}_term.txt"
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = file.read()
    except FileNotFoundError:
        print(f"Файл '{file_path}' не найден.")
    except Exception as e:
        print(f"Произошла ошибка при чтении файла: {e}")

    return data


def main():
    questions = get_test(1)
    term = get_term(1)
    messages = []
    for quest in questions:
        messages.append({"role": "assistant", "content": quest})
        answer = input(f"{quest} ")
        messages.append({"role": "user", "content": answer})

    #messages.insert(0, {"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": term})

    print(messages)
    print("Ассистент: ", end="")
    for chunk in generate_response(messages):
        print(chunk, end='', flush=True)


if __name__ == "__main__":
    main()
