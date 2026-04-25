from queue import Queue
queue = Queue()
def generate_request(request):
    queue.put(request)
    print(f"Запит {request} додано до черги.")
def process_request():
    if not queue.empty():
        request = queue.get()
        print(f"Обробка запиту: {request}")
    else:
        print("Немає запитів для обробки.")

def main():
    while True:
        command = input("Введіть 'add' для додавання запиту, 'process' для обробки запиту або 'exit' для виходу: ")
        if command == 'add':
            request = input("Введіть запит: ")
            generate_request(request)
        elif command == 'process':
            process_request()
        elif command == 'exit':
            print("Вихід з програми.")
            break
        else:
            print("Невідома команда. Спробуйте ще раз.")
    
if __name__ == "__main__":
    main()