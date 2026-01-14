import multiprocessing


def process_array_part(arr, result, lock, start_idx, end_idx, process_id):
    # Обрабатываем свою часть массива
    local_sum = 0
    for i in range(start_idx, end_idx):
        local_sum += arr[i]
        print(f"Процесс {process_id}: обработал элемент {i} = {arr[i]}")

    # Синхронизируем доступ к общему результату
    with lock:
        result.value += local_sum
        print(f"Процесс {process_id}: добавил {local_sum}, общая сумма = {result.value}")


if __name__ == '__main__':
    # Создаем исходный массив
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    # Создаем общий массив и результат
    shared_array = multiprocessing.Array('i', data)
    total_sum = multiprocessing.Value('i', 0)
    lock = multiprocessing.Lock()

    # Определяем размеры частей для процессов
    num_processes = 3
    array_size = len(data)
    chunk_size = array_size // num_processes
    remainder = array_size % num_processes

    # Создаем процессы
    processes = []
    start_idx = 0

    for i in range(num_processes):
        # Распределяем остаток между первыми процессами
        current_chunk_size = chunk_size + (1 if i < remainder else 0)
        end_idx = start_idx + current_chunk_size

        p = multiprocessing.Process(
            target=process_array_part,
            args=(shared_array, total_sum, lock, start_idx, end_idx, i)
        )
        processes.append(p)
        p.start()
        start_idx = end_idx

    # Ждем завершения всех процессов
    for p in processes:
        p.join()

    print(f"Финальная сумма: {total_sum.value}")
    print(f"Ожидаемая сумма: {sum(data)}")