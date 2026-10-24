import queue


q = queue.PriorityQueue()

while True:
        print('1.Добавить заявку'
              '\n2. Обработать заявку'
              '\n3. Показать очередь'
              '\n4. Выход')
        choice = input('enter your choice: ')
        if choice == '1':
            name = input('enter your name: ')
            problem = input('enter your problem: ')
            prioritiet = input('Enter the prioritiet: ')
            q = queue.PriorityQueue()
            q.put((prioritiet, name, problem))
            print('Заказ добавлен')


        elif choice == '2':
            if q.empty():
                print('Очередь пустая')
            else:
                prioritiet, name, problem = q.get()
                print(f'Обрабатываю {name} - {problem} (Приоритет: {prioritiet})')

        elif choice == '3':
            if q.empty():
                print('Очередь пустая')

            else:
                print(f'В очереди {q.qsize()} заявок')

        elif choice == '4':
            break

