import random
print('Вгадай число')
tries = 3
num = int(random.randint(1,10))
answer = int(input('Введіть число від 1 до десяти: '))

if tries == 0:
    print('Вітаю. Ви програли!')
else:
    pass

if answer == num:
    print('Вітаю! Ти вгадав число.')
elif answer < num:
    print('Це число є більшим за ваше. Спробуйте ще раз')
    tries = tries - 1 #2
    answer1 = int(input('Введіть число від 1 до десяти: '))
    if answer == num:
        print('Вітаю! Ти вгадав число.')
    elif answer < num:
        print('Це число є більшим за ваше. Спробуйте ще раз')
        tries = tries - 1 # 1
        answer1 = int(input('Введіть число від 1 до десяти: '))
        if answer == num:
            print('Вітаю! Ти вгадав число.')
        else: 
            print('Вітаю! Ви програли...:')
    elif answer > num:
        print('Це число є меншим за ваше. Спробуйте ще раз.')
        tries = tries - 1 # 1
        answer = int(input('Введіть число від 1 до десяти: '))
        if answer == num:
            print('Вітаю! Ти вгадав число.')
        else: 
            print('Вітаю! Ви програли...:')

elif answer > num:
    print('Це число є меншим за ваше. Спробуйте ще раз.')
    tries = tries - 1 # 2
    answer = int(input('Введіть число від 1 до десяти: '))
    if answer == num:
        print('Вітаю! Ти вгадав число.')
    elif answer < num:
        print('Це число є більшим за ваше. Спробуйте ще раз')
        tries = tries - 1 # 1
        answer1 = int(input('Введіть число від 1 до десяти: '))
        if answer == num:
            print('Вітаю! Ти вгадав число.')
        else: 
            print('Вітаю! Ви програли...:')
    elif answer > num:
        print('Це число є меншим за ваше. Спробуйте ще раз.')
        tries = tries - 1 # 1
        answer = int(input('Введіть число від 1 до десяти: '))
        if answer == num:
            print('Вітаю! Ти вгадав число.')
        else: 
            print('Вітаю! Ви програли...')
            

