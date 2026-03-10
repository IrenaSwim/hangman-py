import random
import os

def random_word_setter(file):
    with open(file,'r', encoding = 'utf-8') as f:
        reader = f.readlines()
        while True:
            random_word = (random.choice(reader))
            if len(random_word) > 2:
                return random_word
            else:
                continue
    
def get_letter():
    while True:
        try:
            letter = input('Введите букву: ').lower()
            if not letter.isalpha() or len(letter) > 1:
                raise ValueError("Необходимо ввести ОДНУ БУКВУ")
            return letter
        except ValueError as e:
            print(f"Ошибка: {e}. Попробуйте снова.")


def game_step(word, strike = 8):
    st = '☆'
    mask = st*len(word)
    print(f'Ваше слово: {mask}')
    counter = 1
    game_mask = mask
    wrong_letters = ''
    
    while strike > 0:
        letter_int = get_letter()
        ind = 0
        count_iter = 0 #считает ходы цикла, чтобы проверить наличие буквы в слове
        
        for letter in word:    
            if letter == letter_int:
                game_mask = mask[:ind] + letter_int + mask[ind+1:]
                ind += 1
                counter += 1 #считает попытки
                mask = game_mask
            else:
                count_iter += 1
                ind += 1
                
        if count_iter == len(word):
            strike -= 1
            wrong_letters_info = letter_int + ' '
            wrong_letters += wrong_letters_info
            print(f'Oops! Такой буквы в слове {game_mask} нет. Ошибок в запасе: {strike}, неверные буквы: {wrong_letters}') 
            print()
            counter += 1
        else:
            if game_mask == word:
               print(f'Вы выиграли! Вы угадали слово "{word}" с {counter}-й попытки')
               return [1, 0, 10] 
               break
            else:
                print(f'Бинго! Слово: {game_mask}, ошибок в запасе: {strike}, неверные буквы: {wrong_letters}')
                print()
    
    if strike == 0:
        print(f'Очень жаль, вы проиграли:( Ваше слово: {word}')   
        return [0, 1, 0]

script_dir = os.path.dirname(os.path.abspath(__file__))
input_path = os.path.join(script_dir, "C:/Users/irena/python study/project 1", "words.txt")

data = {}
try:
    print('Добро пожаловать в игру "Виселица"')
    print()
    player_name = input('Введите имя игрока ')
    print( f'Привет, {player_name}!')
    print()
    print('♤ Вам нужно угадать слово\n♡ Вы можете допустить 8 ошибок\n♧ За каждое угаданное слово вы получаете 10 очков')
    print()
    total_score = 0
    total_win = 0
    total_loose = 0
    while True:
        game_word = random_word_setter(input_path)
        game_word_stripped = game_word.strip()
        game = game_step(game_word_stripped)
        total_win += game[0]
        total_loose += game[1]
        total_score += game[2] 
        while True:
            accept = input('Хотите сыграть ещё? Введите "да" или "нет" ').lower()
            if accept == 'нет' or accept == 'да':
                break
            else:
                print('Ooops! Вы написали что-то не то. Попробуйте снова')
        print()
        if accept == 'нет':
            data.setdefault(player_name, [total_win, total_loose, total_score])
            print(f'◇ количество выигрышей: {data[player_name][0]}')
            print(f'♤ количество проигрышей: {data[player_name][1]}')
            print(f'♡ общее количество очков: {data[player_name][2]}')
            break 
        else:
            continue
except FileNotFoundError as err:
    print(f'Ошибка чтения файла со словами: {err}')
except ModuleNotFoundError as err:
    print(f'Отсутствуют необходимые библиотеки: {err}')