#from zoneinfo import available_timezones

import telebot
import random
#from gigachat import GigaChat
from telebot import types
from reqwest import gpt_request
from config import *
import pickle
import os
from mathgenerator import mathgen
questions=[]
admin_id = ["1984082441"]

def load_user_data():  # загрузка данных из файла
    if os.path.exists('user_data.pkl'):
        with open('user_data.pkl', 'rb') as f:
            return pickle.load(f)
    return {}


def save_user_data(data):  # выгрзука данных в файл
    with open('user_data.pkl', 'wb') as f:
        pickle.dump(data, f)


def is_user_registered(user_id):  # проверка, что пользователь зарегестрирован
    user_data = load_user_data()
    if str(user_id) in list(user_data.keys()):
        return True
    else:
        return False

def giga(message):
    bot.send_message(message.chat.id, gpt_request(message.text))
    return

bot = telebot.TeleBot(open('api.txt').read()) #Инициализация бота
user_progres = {}
math_levels = [[1,2],[3,4],[5,6],[7,8],[9,10],[11,12],[13,14]]


# def show_menu(message):
#     markup = types. ReplyKeyboardMarkup (resize_keyboard=True)
#     markup.add(*main_menu.values())
#     bot.send_message(message.chat.id, "Выбери действие:",
#                  reply_markup=markup)

def show_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(*main_menu.values())
    bot.send_message(message.from_user.id, "Выберите действие:", reply_markup=markup)




def show_questions(message):
     markup = types. ReplyKeyboardMarkup (resize_keyboard=True)
     markup.add(*question_menu.values())
     bot.send_message(message.chat.id, "Выбери нужный:",
                  reply_markup=markup)

def show_questions_postuplenie(message):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(*question_menu_postuplenie.values())
        bot.send_message(message.chat.id, "Выбери нужный:",
                         reply_markup=markup)

def show_questions_ucheba(message):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(*question_menu_ucheba.values())
        bot.send_message(message.chat.id, "Выбери нужный:",
                         reply_markup=markup)


# def format_math_text(text):
#     """Форматирует математический текст для отображения в сообщении"""
#     replacements = {
#         r'\cdot': ' * ',
#         '$': '',
#         r'\div': ' : ',
#         # '^1': '',
#         # '^{0}': '⁰',
#         # '^{1}': '¹',
#         # '^{2}': '²',
#         # '^{3}': '³',
#         # '^{4}': '⁴',
#         # '^{5}': '⁵',
#         # '^{6}': '⁶',
#         # '^{7}': '⁷',
#         # '^{8}': '⁸',
#         # '^{9}': '⁹',
#         '+': ' + ',
#         '-': ' - ',
#         'GCD of': ' НОД ',
#         'LCM of': ' НОК ',
#         'and': ' и ',
#         '=': ' = ',
#         '%': ' остаток от деления на ',
#         r'\sqrt': 'арифметический квадратный корень из '
#     }
#
#     for pattern, replacement in replacements.items():
#         text = text.replace(pattern, replacement)
#
#     return text
#
#
# def math_game(message):
#     if message.text == "Меню":  # Возврат в меню по желанию пользователя
#         show_menu(message)
#         return
#
#     user_id = str(message.from_user.id)
#     global user_progres
#     user_progres[user_id] = [0, 0, '']
#     markup_line = types.InlineKeyboardMarkup()
#     level_math = load_user_data()[user_id]['level_math']
#
#     # Генерация задачи и форматирование
#     problem, answer = mathgen.genById(math_levels[level_math][random.randint(0, len(math_levels[level_math]) - 1)])
#     problem = format_math_text(problem)
#     answer = format_math_text(answer)
#
#     corr = random.randint(0, 3)
#
#     # Генерация вариантов ответов
#     for i in range(4):
#         _, fake = mathgen.genById(math_levels[level_math][random.randint(0, len(math_levels[level_math]) - 1)])
#         fake = format_math_text(fake)
#         btn = types.InlineKeyboardButton(
#             text=f'{answer if i == corr else fake}',  # если i и corr равны, пишется answer, иначе fake
#             callback_data=f'math_{i}_{corr}_{problem}'
#         )
#         markup_line.add(btn)
#
#     msg = bot.send_message(
#         user_id,
#         f"Реши пример:  {problem}",
#         reply_markup = markup_line
#     )
#     user_progres[user_id][2] = msg.message_id










def math_game(message):
    if message.text == "Меню": #Возврат в меню по желанию пользователя
        show_menu(message)
        return
    user_id = str(message.from_user.id)
    global user_progres
    user_progres[user_id] = [0,0,'']
    markup_line = types.InlineKeyboardMarkup()
    level_math = load_user_data()[user_id]['level_math']
    problem, answer = mathgen.genById(math_levels[level_math][random.randint(0, len(math_levels[level_math]) - 1)])
    problem = problem.replace(r'\cdot', ' * ').replace('$','').replace(r'\div',' : ').replace("_", " ").replace(r'\sqrt', 'арифметический квадратный корень из ').replace('%', 'остаток от деления на ').replace(r'^1', '').replace(r'^{0}', '⁰').replace(r'^{1}', '¹').replace(r'^{2}','²').replace(r'^{3}', '³').replace(r'^{4}', '⁴').replace(r'^{5}', '⁵').replace(r'^{6}', '⁶').replace(r'^{7}', '⁷').replace(r'^{8}', '⁸').replace(r'^{9}', '⁹').replace(r'+', ' + ').replace('-', ' - ').replace('GCD of', ' НОД ').replace('LCM of', ' НОК ').replace('and', ' и ').replace(r'=', ' = ').replace(r'%', ' остаток от деления на ').replace(r'^0', '⁰').replace('^2', '²').replace('^3', '³').replace('^4', '⁴').replace('^5', '⁵').replace('^6', '⁶').replace('^7', '⁷').replace('^8', '⁸').replace('^9', '⁹').replace(r'\sqrt', 'арифметический квадратный корень из ')
    answer = answer.replace('$', '').replace(r'^{0}', '⁰').replace(r'^{1}', '¹').replace(r'^{2}','²').replace(r'^{3}', '³').replace(r'^{4}', '⁴').replace(r'^{5}', '⁵').replace(r'^{6}', '⁶').replace(r'^{7}', '⁷').replace(r'^{8}', '⁸').replace(r'^{9}', '⁹')
    corr = random.randint(0,3)

    for i in range(4):
        _, fake = mathgen.genById(math_levels[level_math][random.randint(0,len(math_levels[level_math])-1)])
        fake = fake.replace('$', '')   #.replace(r'^{0}', '⁰').replace(r'^{1}', '¹').replace(r'^{2}','²').replace(r'^{3}', '³').replace(r'^{4}', '⁴').replace(r'^{5}', '⁵').replace(r'^{6}', '⁶').replace(r'^{7}', '⁷').replace(r'^{8}', '⁸').replace(r'^{9}', '⁹')
        btn = types.InlineKeyboardButton(
            text = f'{answer if i==corr else fake}',#если i и corr равны, пишется answer, иначе fake
            callback_data=f'math_{i}_{corr}_{problem}'
        )
        markup_line.add(btn)
    # msg = bot.send_message(user_id, f"Реши пример {problem}", reply_markup=markup_line)

    msg = bot.send_message(
                user_id,
                f"Реши пример:\n{problem}",
                reply_markup=markup_line,
                            )
    user_progres[user_id][2] = msg.message_id




def lesson_selection(message):
    if message.text == 'Меню': #если пользователь нажал меню - возвращаемся
        show_menu(message)
        return
    lesson = message.text #считываем урок, который ползователь выбрал
    lesson_folder = lessons[lesson] #считываем путь к конкретной папке
    try:
        send_materials(message, lesson_folder)
        bot.send_message(message.chat.id, f'Файлы урока {lesson} успешно отправлены')
    except BaseException:
        bot.send_message(message.chat.id, 'Ошибка при отправке файлов')
    show_menu(message)


def send_materials(message, folder_path):
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        print(file_path)
        if filename.endswith('.txt'):
            with open(file_path, 'r') as file:
            #with open(file_path, 'r', encoding='utf-8') as file:
                bot.send_message(message.from_user.id, f"Текст урока {file.read()}")
        elif filename.endswith(('.JPG', '.jpeg', '.png', "PNG", "jpg")):
            with open(file_path, 'rb') as photo:
                bot.send_photo(message.from_user.id, photo)
        elif filename.endswith(('.mp4', '.mov')):
            with open(file_path, 'rb') as video:
                bot.send_video(message.from_user.id, video)
        elif filename.endswith('.pdf'):
            with open(file_path, 'rb') as pdf:
                bot.send_document(message.from_user.id, pdf, caption='Учебный файл')
        elif filename.endswith('.mp3'):
            with open(file_path, 'rb') as audio:
                bot.send_document(message.from_user.id, audio, caption='Аудио файл')
                # можно использовать также bot.send_audio()

def kukareku_mode(message):
    if message.text == 'Меню': #если пользователь нажал меню - возвращаемся
        show_menu(message)
        return
    global questions, user_progres
    user_id = str(message.from_user.id)
    user_progres[user_id] = [0,0,'']
    markup = types.ReplyKeyboardMarkup()
    markup.add('Меню')
    lesson_name = list(lessons.keys())[int(message.text)-1]
    bot.send_message(user_id, f"Начинает тест по уроку {lesson_name}",reply_markup=markup)
    try:
        questions = open('test_'+str(message.text)+'.txt','r',encoding='utf-8').readlines()
    except BaseException:
        bot.send_message(user_id,'Ошибка чтения файла')
        show_menu(message)
        return
    send_question(message, questions[user_progres[user_id][0]])


def send_question(message, question):
    markup = types.InlineKeyboardMarkup()
    parts = question.split('_')
    user_id = str(message.from_user.id)
    #Сколько будет 2+2?_1_2_3_4_3
    #В переменной parts получим список ['Сколько..','1','2','3','4','3']
    for i, answer in enumerate(parts[1:-1]):
        btn = types.InlineKeyboardButton(
            text = answer,
            callback_data=f'answer_{user_progres[user_id][0]}_{i}_{parts[-1]}'
        )
        markup.add(btn)
    msg = bot.send_message(user_id, f'{user_progres[user_id][0]+1}. Вопрос {parts[0]}',reply_markup=markup)
    user_progres[user_id][2] = msg.message_id




@bot.callback_query_handler(func=lambda call: call.data.startswith("answer_"))
def handle_answer(message):
    _,ques,answ,corr = message.data.split('_')
    user_id = str(message.from_user.id)
    bot.edit_message_text(
        chat_id=user_id,
        message_id=user_progres[user_id][2],
        text=f'{ques} \nНомер ответа - {int(answ)+1}',
        reply_markup=None
    )
    user_progres[user_id][0]+=1
    if int(answ) == int(corr):
        user_progres[user_id][1]+=1
    if user_progres[user_id][0] != len(questions):
        bot.send_message(user_id, 'Следующий вопрос')
        send_question(message, questions[user_progres[user_id][0]])
    else:
        bot.send_message(user_id, 'Тест завершён!')
        bot.send_message(user_id, f'Ты правильно ответил на {user_progres[user_id][1]}'
                         f' из {len(questions)} вопросов')
        user_data = load_user_data()
        score = round(user_progres[user_id][1]*100/len(questions),2)
        if score >= 60:
            user_data[user_id]['level']+=1
            bot.send_message(user_id, 'Ты прошел тест по этому модулю')
        else:
            bot.send_message(user_id, 'Ты не прошел тест, попробуй снова')
        save_user_data(user_data)
        show_menu(message)




@bot.callback_query_handler(func=lambda call: call.data.startswith("math_")) #срабатывает когда пользователь отправляет отает на мат.пример
def math_answer(message):
    _,answ,corr,problem = message.data.split("_")
    user_id = str(message.from_user.id)
    bot.edit_message_text(
        chat_id=user_id,
        message_id=user_progres[user_id][2],
        text=f"Пример {problem}, ваш ответ №{answ}",
        reply_markup=None
    )


    user_data = load_user_data()
    user_id = str(message.from_user.id)
    if corr==answ:
        user_data[user_id]['score_math']+= 1
        if user_data[user_id]['score_math']>= 5:
            if user_data[user_id]['level_math'] < 7 :
                user_data[user_id]['level_math'] += 1
            user_data[user_id]['score_math'] = 0
        save_user_data(user_data)
        bot.send_message(user_id,'Правильно!')
    else:
        bot.send_message(user_id, "Неправильно")
    msg = bot.send_message(user_id, f'Снова начать? Ваши очки - {user_data[user_id]['score_math']}'
                                    f', ваш уровень - {user_data[user_id]['level_math']}')
    bot.register_next_step_handler(msg, math_game)




@bot.message_handler(commands=['start']) #определение реакции бота на /start
def send_wecome(message): #функци реакции на /star
    bot.reply_to(message, "Привет! Я учебный бот") #тело программы
    if is_user_registered(message.from_user.id):
        bot.send_message(message.chat.id, f'Зарегестрирован')
        if str(message.from_user.id) in admin_id:
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
            markup.add(*admin_menu.values())
            bot.send_message(message.chat.id, "Вы администратор, выберите действие",
                            reply_markup=markup)
        else:
            show_menu(message)
    else:
        bot.send_message(message.chat.id, 'Не зарегестрирован')
        Register_menu(message)

@bot.message_handler(commands=['register'])
def Register_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_phone = types.KeyboardButton('Отправить номер телефона', request_contact=True)
    markup.add(btn_phone)
    bot.send_message(message.chat.id, 'Просьба пройти регистрацию.\n\n' 
                     '1. Нажмите на кнопку, чтобы отправить номер телефон\n'
                     '2. Затем введите ФИО', reply_markup=markup)

@bot.message_handler(content_types=['contact'])
def handle_contact(message):
   user_id = str(message.from_user.id)#получение ID пользователя
   phone = message.contact.phone_number #получаем номер телефона из сообщения, которое отправили
   user_data = load_user_data() #загружаем информацию о пользователях, которая уже есть
   if user_id not in user_data: #проверяем, что пользователя с таким ID нет
       user_data[user_id] = {} #если его нет, то добавляем в список пользователей
   user_data[user_id]['phone'] = phone #по ID пользователя добавляем поле номер телефона
   user_data[user_id]['level_math'] = 0  # Уровень в математике, надо приравнять к 4, чтобы открылись все уроки
   user_data[user_id]['score_math'] = 0  # Счет в математике
   user_data[user_id]['level'] = 0  # уровень урока, который пройден
   save_user_data(user_data) #сохраняем в файл полученную информацию
   msg = bot.send_message(message.chat.id, "Теперь введите ваше ФИО:")
   bot.register_next_step_handler(msg, process_name_step)

def process_name_step(message):
   user_id = str(message.from_user.id)
   full_name = message.text
   user_data = load_user_data()
   if user_id not in user_data:
       user_data[user_id] = {}
   user_data[user_id]['full_name'] = full_name
   save_user_data(user_data)
   #user_data[user_id]['registered'] = True

   bot.send_message(message.chat.id, "✅ Регистрация завершена! Теперь вам доступны все функции бота.")
   show_menu(message)




@bot.message_handler(func=lambda message:True)
def handle_buttons(message):
    if message.text == 'Расписание':
        ph = open('raspisanie.png', 'rb')  # путь к фото, тип чтения. rb - читать файл
        bot.send_photo(message.chat.id, ph, 'Раписание')
        #url = "https://assets-webflow.ngcdn.ru/cdn.prod/6294b12fe96345a83876d4a5/62f953db2111dee27de30640_5d8a6802bbbcf861f83889fa_2019-09-18_15-23-56.png"
        #bot.send_photo(message.chat.id,url,"Расписание")

        # bot.reply_to(message, "Сейчас лето, занятий нет.")
        # inline_markup = types.InlineKeyboardMarkup() #создание "шаблона" для инлайн копки
        # btn = types.InlineKeyboardButton( #текст и ссылка для кнопки и её инициализация
            # text="Летние активности",
            # url="https://leto.mos.ru/"
        # )
        # inline_markup.add(btn) #добавление кнопки в "шаблон" для инлайн кнопок
        # bot.send_message(message.chat.id, "Лучше посмотри летние активности",
        #                 reply_markup=inline_markup) #отправка сообщения пользователю с кнопкой
    elif message.text == 'Путь в офис школы':
        # bot.reply_to(message, "У вас каникулы, а всё ДЗ у учителей.")
        doc = open("Путь в офис.pdf", "rb")
        bot.send_document(message.chat.id,doc, caption = "Как добраться в офис школы",visible_file_name = "Путь.pdf")


    elif message.text == 'Информация о школе':
        bot.reply_to(message, "Хочешь в классную онлайн-школу?")
        inline_markup = types.InlineKeyboardMarkup()  # создание "шаблона" для инлайн копки
        btn = types.InlineKeyboardButton(  # текст и ссылка для кнопки и её инициализация
            text="Это Фоксфорд!!!",
            url="https://foxford.ru/"
        )
        inline_markup.add(btn)  # добавление кнопки в "шаблон" для инлайн кнопок
        bot.send_message(message.chat.id, "Если хочешь, то смотри!",
                         reply_markup=inline_markup)  # отправка сообщения пользователю с кнопкой
    elif message.text == 'Успеваемость':
        bot.reply_to(message, "Успеваемость в этой школе улучшится!")
    elif str(message.text).lower() == 'привет':
        bot.reply_to(message, "Привет!")
    elif message.text == 'Фото':
        try:
            ph = open('name_file.jpg', 'rb')  # путь к фото, тип чтения. rb - читать файл
            bot.send_photo(message.chat.id, ph, 'Ваше последнее фото')
        except BaseException:
            bot.reply_to(message, "Фото отсуствует, отправьте новое.")
    elif message.text == 'Вопрос GigaChat':
        msg = bot.reply_to(message, "Нвпиши текст запроса для языковой модели")
        bot.register_next_step_handler(msg, giga)
    elif message.text == 'Общие вопросы':
        bot.reply_to(message, "Выбери категорию вопроса!")
        show_questions(message)
    elif message.text == 'Поступление':
        bot.reply_to(message, "Задай свой вопрос о поступлении в школу!")
        show_questions_postuplenie(message)
    elif message.text == 'Учеба':
        bot.reply_to(message, "Задай свой вопрос об обучении в школе!")
        show_questions_ucheba(message)
    elif message.text == 'Онлайн-школа - это настоящая учеба по школьной программе?':
        bot.reply_to(message, "Да, в Домашней школе Фоксфорда дети учатся по федеральным государственным образовательным стандартам (ФГОС).")
    elif message.text == 'В какое время и как часто проходят занятия?':
        bot.reply_to(message, """Занятия проходят в дневное время. Перед началом учебного года вы можете выбрать одну из двух сеток расписания:с 8:00 или с 10:00 по московскому времени. Все занятия можно просматривать в записи. Если ребёнок опоздал, заболел или был на кружке, он сможет посмотреть запись занятия в любое время — записи занятий появляются в личном кабинете в течение нескольких часов""")
    elif message.text == 'Как проходит аттестация?':
        bot.reply_to(message, """Ученики получают оценки в аттестационные листы — на основе этих листов школа прикрепления выдаёт официальные ведомости, которые подтверждают освоение школьной программы за учебный год и дают право переходить в следующий класс. Аттестаты за 9 и 11 классы тоже выдаёт школа прикрепления.""")
    elif message.text == 'Сколько домашки задают? Как часто ее проверяют?':
        bot.reply_to(message, """Домашняя работа открывается после каждого занятия. В базе свыше 23 000 разноплановых задач, разработанных профессиональными методистами и преподавателями. Большинство заданий — в формате теста и проверяются системой автоматически. Есть и творческие задания с ручной проверкой, которые проверяют вручную методисты и преподаватели. Задания с ручной проверкой входят в форматы обучения «Вебинары онлайн» и «Мини-классы», также эту услугу можно добавить к любому другому формату""")
    elif message.text == 'Как оплатить обучение?':
        bot.reply_to(message, """УСтоимость обучения зависит от класса и выбранного формата обучения. Оплатить обучение можно картой любого российского или зарубежного банка. Также можно использовать материнский капитал частично или полностью, подключить рассрочку от Т-Банка или разбить стоимость обучения на ежемесячные платежи. За обучение в Домашней школе можно получить налоговый вычет.""")
    elif message.text == 'Какие есть форматы обучения в школе?':
        bot.reply_to(message, "Самостоятельный, мини-классы, вебинары.")
    elif message.text == 'Что делает наставник?':
        bot.reply_to(message, """Дает обратную связь. Помогает выявить сильные стороны и создать индивидуальный подход к обучению. Каждую неделю рассказывает родителям об успеваемости и эмоциональном состоянии ребёнка.""")
    elif message.text == 'Что за опция "Наставник плюс"?':
        bot.reply_to(message, """Помимо наставника с учеником будет заниматься тьютор. Он рассказывает, как делать домашку без помощи взрослых и определять для себя комфортный темп учёбы. Проводит диагностику и подсказывает, в каком направлении развиваться""")
    elif message.text == 'Что такое формат \"Мини-классы\"- 2 предмета?':
         bot.reply_to(message, """Классы до 15 человек по 2 предметам на выбор и вебинары по остальным, домашка с автоматической проверкой, чат с учителем для любых вопросов, конспекты и записи прошедших уроков, письменная домашка с ручной проверкой, прикрепление к школе для онлайн-аттестации на платформе Фоксфорда, выбор учителей и стиля преподавания,общение с преподавателем голосом и с видео в мини-классах по 2 предметам,развёрнутый отчёт об успеваемости по 2 предметам от учителя каждую неделю.""")
    elif message.text == 'Что такое формат \"Самостоятельный\"?':
        bot.reply_to(message, """Вся школьная программа в видеоуроках на весь год сразу, домашка с автоматической проверкой, чат с учителем для любых вопросов, конспекты и презентации.""")
    elif message.text == 'Что такое формат \"Вебинары\"?':
        bot.reply_to(message, """Групповые занятия по всем предметам в реальном времени по расписанию, домашка с автоматической проверкой, чат с учителем для любых вопросов, конспекты и записи прошедших уроков, письменная домашка с ручной проверкой, прикрепление к школе для онлайн-аттестации на платформе Фоксфорда, выбор учителей и стиля преподавания по каждому предмету.""")
    elif message.text == 'Когда перерыв на обед?':
        bot.reply_to(message, "Смотри расписание")
    elif message.text == 'В меню \"Общие вопросы\"':
        bot.reply_to(message, "Выбери категорию вопроса!")
        show_questions(message)
    elif message.text == 'В главное меню':
        bot.reply_to(message, "Выбери  действие")
        show_menu(message)
    elif message.text == 'Что такое прикрепление к школе?':
        bot.reply_to(message, """Учеников 1-8 классов можно прикрепить к школе-партнёру — понадобятся только фотографии документов. По желанию можно прикрепиться к любой школе в вашем городе. В 9-11 классах родители предоставляют школе пакет документов самостоятельно — сотрудники Фоксфорда помогут со списком документов и порядком действий.""")
    elif message.text == 'Что такое формат \"Мини-классы\"- все предметы?':
        bot.reply_to(message, """Классы до 15 человек с камерой и микрофоном, домашка с автоматической проверкой, чат с учителем для любых вопросов, конспекты и записи прошедших уроков, письменная домашка с ручной проверкой, прикрепление к школе для онлайн-аттестации на платформе Фоксфорда, общение голосом и с видео с преподавателем и другими ребятами, развёрнутый отчёт об успеваемости от учителя каждую неделю, классный руководитель и персональный менеджер""")
    elif message.text == 'Игра в математику':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add("Меню", "Начать!")
        msg = bot.send_message(
            message.chat.id,
            "Добро пожаловать в математический квиз\nнажмите начать",
            reply_markup=markup
        )
        bot.register_next_step_handler(msg, math_game)
    elif message.text == "Начать обучение":
        user_data = load_user_data()
        user_id = str(message.from_user.id)
        level = user_data[user_id]['level'] #временная зависимость от уровня математики
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add("Меню")
        available_lessons = list(lessons.keys())[0:level+1] #при таком обрезании списка [0;2)
        for lesson in available_lessons:
            markup.add(types.KeyboardButton(lesson))
        msg = bot.send_message(user_id, "Выберите урок для изучения", reply_markup=markup)
        bot.register_next_step_handler(msg, lesson_selection)

    elif message.text == 'Начать тестирование':
        user_data = load_user_data()
        user_id = str(message.from_user.id)
        level = user_data[user_id]['level']
        markup = types.ReplyKeyboardMarkup()
        for i in range(level+1):
            markup.add(f' {i + 1}')
        markup.add('Меню')
        msg = bot.send_message(user_id, "Выберите тест для прохождения",
                               reply_markup=markup)
        bot.register_next_step_handler(msg, kukareku_mode)

    elif message.text == 'Меню':
         show_menu(message)
    elif message.text == 'Показать пользователей' and str(message.from_user.id) in admin_id:
        user_data = load_user_data()
        for user in user_data.keys():
            bot.send_message(message.from_user.id, f'Пользователь ID {user}, данные {user_data[user]}')
        bot.send_message(message.from_user.id, f'Всего пользователей - {len(user_data.keys())}')
    elif message.text == 'Удалить всех пользователей' and str(message.from_user.id) in admin_id:
        if os.path.exists('user_data.pkl'):
            os.remove('user_data.pkl')
            bot.send_message(message.from_user.id, f'Файл удалён и создан пустым')
            save_user_data({})
            Register_menu(message)
        else:
            bot.send_message(message.from_user.id, f'Файл отсуствует.')



@bot.message_handler(content_types=['photo'])
def photoes(message):
    file_id = message.photo[-1].file_id
    file_info = bot.get_file(file_id)
    downloaded_file = bot.download_file(file_info.file_path)
    with open('name_file.jpg', 'wb') as new_f:
        new_f.write(downloaded_file)
    bot.reply_to(message, "Фото  сохранено")





bot.polling() #отправка "настроек" в бот и его активация.
# Без него бот неактивен
