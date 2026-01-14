'''
Крестики - нолик
Ф-ция 1 - отрисовка поля
Ф-ция 2 - логика игры
Ф-ция 3 -  победа
Ф-ция 4 - главная ф-ция отвечает за запуск игры
'''
list1=[1,2,3,4,5,6,7,8,9] #клетки на крестиках-ноликах

def print_board(): #ф-ция 1
    print("-" * 13)
    for i in range(0,3):
        print(f"| {list1[0+i*3]} | {list1[1+i*3]} | {list1[2+i*3]} |")
        print("-" * 13)

#print_board()#вызов ф-ции
def logic_game(user_token):#ф-ция 2 user_token - крестик или нолик
    valid = False
    while not valid: #while !False: пока Правда цикл работает:
        answer = int(input(f"Куда поставим {user_token}"))
        if 1<=answer<=9:# < =
            #Превращаем в строку 1 --> "1" not in "X0"
            if str(list1[answer-1]) not in "X0":
                list1[answer-1] = user_token
                valid = True
            else:
                print("Эта клетка занята")
        else:
            print("Введено неверное число. Введите число от 1 до 9")

def win():
    #win_coord = ((1,2,3), (4,5,6) , (7,8,9), (1,4,7),
                 #(2,5,8), (3,6,9), (1,5,9), (3,5,7))
    win_coord = ((0,1,2), (3,4,5), (6,7,8), (0,3,6),(1,4,7),(2,5,8),
                 (0,4,8),(2,4,6))
    #print(win_coord)
    for i in win_coord:
        if list1[i[0]] == list1[i[1]] == list1[i[2]]:
            #print(list1[i[0]]," - ",list1[i[1]], " - ", list1[i[2]])
            return list1[i[0]]
    return False #не выигрыш

#win()
def main():
    counter = 0 #кол-во шагов, максимум 9
    win_player = False #пока нет победителя
    while not win_player:
        print_board()
        if counter %2 ==0:
            logic_game("X")
        else:
            logic_game("0")
        counter+=1
        if counter>4:#если кол-во шагов больше 4 проверяем на поведу
            result = win()
            if result!=False: # if result:
                print_board()
                print(f"Победил {result}")
                win_player = True
                break
        if counter==9: #Проверка на ничью
            print_board()
            print("Ничья")
            break

main() #ЗАПУСК игры

