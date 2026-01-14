import multiprocessing
import time


def increment_counter(counter, lock):
    for _ in range(10):
        with lock:
            value = counter.value
            time.sleep(0.001)  # Имитация работы
            counter.value = value + 1


if __name__ == '__main__':
    # Создаем общий счетчик и блокировку
    counter = multiprocessing.Value('i', 0)
    lock = multiprocessing.Lock()

    # Создаем два процесса
    p1 = multiprocessing.Process(target=increment_counter, args=(counter, lock))
    p2 = multiprocessing.Process(target=increment_counter, args=(counter, lock))

    # Запускаем процессы
    p1.start()
    p2.start()

    # Ждем завершения
    p1.join()
    p2.join()

    print(f"Финальное значение счетчика: {counter.value}")