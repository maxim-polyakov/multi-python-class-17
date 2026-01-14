import multiprocessing
import time


def fill_array(arr, lock, process_id):
    for i in range(10):  # Каждый процесс заполняет 10 элементов
        with lock:
            # Записываем квадрат индекса в массив
            arr[i] = i * i
            print(f"Процесс {process_id}: записал {i}^2 = {i * i} в индекс {i}")
        time.sleep(0.01)  # Имитация работы


if __name__ == '__main__':
    # Создаем общий массив из 10 элементов
    array_size = 10
    shared_array = multiprocessing.Array('i', array_size)
    lock = multiprocessing.Lock()

    # Создаем 3 процесса
    processes = []
    for i in range(3):
        p = multiprocessing.Process(target=fill_array, args=(shared_array, lock, i))
        processes.append(p)
        p.start()

    # Ждем завершения всех процессов
    for p in processes:
        p.join()

    # Выводим результат
    print("Финальный массив:", list(shared_array))