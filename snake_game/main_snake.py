import turtle
import time
import random
import os
from PIL import Image
import pygame

pygame.mixer.init()

"""CONFIGURAR A TRILHA SONORA DO MENU E DA PARTIDA"""
"""CONFIGURAR AS IMAGENS DO MAPA: INFERNO DE MAGMA"""
"""ACRESCENTAR EFEITOS SONOROS NA PARTIDA(AO COMER A FOOD, ETC)"""
"""ACRESCENTAR OBJETOS NOS MAPAS"""


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "imagens_snake")
RECORDS_DIR = os.path.join(BASE_DIR, "records_maps_mode")
MUSIC_DIR = os.path.join(BASE_DIR, "music_snake") 
os.chdir(BASE_DIR)

MUSICS_OPTIONS_GAME = {
    "MOS 6581": "Carbon B. L. -MOS 6581.mp3",
    "Resonance": "HOME - Resonance.mp3",
    "Ruins": "Ruins - Toby Fox.mp3"
}

selected_music = None

def play_music(path, loop=True):
    pygame.mixer.music.load(path)
    pygame.mixer.music.set_volume(0.05)
    pygame.mixer.music.play(-1 if loop else 0)


def generate_size(imagem_base, name):
    img_path = os.path.join(IMAGE_DIR, imagem_base)
    if not os.path.exists(img_path):
        found = False
        for folder in os.listdir(IMAGE_DIR):
            possible_path = os.path.join(IMAGE_DIR, folder, imagem_base)
            if os.path.exists(possible_path):
                img_path = possible_path
                found = True
                break
        if not found:
            raise FileNotFoundError(f"A imagem base {imagem_base} não existe.")
    
    img = Image.open(img_path)
    sizes = [20 + i * 10 for i in range(14)]
    imagens = []

    for s in sizes:
        new = os.path.join(IMAGE_DIR, f"{name}_{s}x{s}.gif")
        new_img = img.resize((s, s), Image.Resampling.LANCZOS)
        new_img.save(new)
        turtle.addshape(new)
        imagens.append(new)

    return imagens

def delete_image(imagens, maintain):
    for img in imagens:
        if os.path.basename(img) == maintain:
            continue
        try:
            os.remove(img)
        except FileNotFoundError:
            pass

def time_partida(start_time):
    elapsed = int(time.time() - start_time)
    minutes = elapsed // 60
    seconds = elapsed % 60
    tempo = f"{minutes:02}:{seconds:02}"

    return tempo

def music_choice(mode, choice_map):
    global selected_music, wn 

    wn.clear()
    wn.bgcolor("#101820")
    wn.title("Snake Game - Música")
    
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.color("white")
    pen.penup()
    pen.goto(0, 200)
    pen.write("Escolha a Trilha Sonora", align="center", font=("Arial", 22, "bold"))

    buttons = []
    y_positions= [-70, 0, 70]

    for (name, file), y in zip(MUSICS_OPTIONS_GAME.items(), y_positions):
        btn = turtle.Turtle()
        btn.shape("square")
        btn.shapesize(stretch_wid=3, stretch_len=12)
        btn.fillcolor("#1DB954")
        btn.penup()
        btn.goto(0, y)

        txt = turtle.Turtle()
        txt.hideturtle()
        txt.color("Black")
        txt.penup()
        txt.goto(0, y - 10)
        txt.write(name, align="center", font=("Arial", 16, "bold"))

        buttons.append((y, file))
    
    def check_click(x, y):
        global selected_music
        for by, file in buttons:
            if -120 < x < 120 and by -30 < y < by + 30:
                selected_music = os.path.join(MUSIC_DIR, file)
                start_game(mode, choice_map)
    
    wn.onclick(check_click)
                

def show_end_screen(reason, color, score, high_score, start_time, imagens_temp, mode, choice_map, hero):
    tempo = time_partida(start_time)
    delete_image(imagens_temp, hero)
    wn.clear()
    wn.bgcolor("#C7F5F5")
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.color(color)
    pen.penup()
    pen.goto(0, 80)
    if score >= high_score:
        record_text = "NOVO RECORDE!! "
    else:
        record_text = "O Recorde não foi batido!!"

    if reason == "edge":
        message = "A borda te engoliu,\n      literalmente"
    elif reason == "obstacle":
        message = "       Você foi derrotado\npor um pedaço de cenário\n               Parabéns!!"
    elif reason == "enemy":
        message = "      Derrotado pelo vilão...\n            que surpresa!"
    elif reason == "win":
        message = "    O inimigo foi de base\n                   GG!"
    else:
        message = "Fim de Jogo"

    pen.write(message, align="center", font=("Arial", 28, "bold"))


    stats = (
        f"🏆 Score da partida: {score}\n"
        f"⏱️ Tempo jogado: {tempo}\n"
        f"📈 Maior Score: {high_score}\n"
        f"🎮 Modo: {mode}\n"
        f"🌎 Mapa: {choice_map}\n"
        f"{record_text}"
    )

    pen.goto(0, -80)
    pen.write(stats, align="center", font=("Arial", 16, "bold"))

    button = turtle.Turtle()
    button.penup()
    button.goto(0, -108)
    button.shape("square")
    button.shapesize(stretch_wid=1.5, stretch_len=6)
    button.fillcolor(color)
    button.showturtle()

    txt = turtle.Turtle()
    txt.hideturtle()
    txt.color("white")
    txt.penup()
    txt.goto(0, -120)
    txt.write("REINICIAR", align="center", font=("Arial", 16, "bold"))

    def on_click(x, y):
        if -60 < x < 60 and -123 < y < -93:
            wn.clear()
            home_screen()

    wn.onclick(on_click)

def setup_close_handler(wn, imagens_temp, maintain):
    root = wn.getcanvas().winfo_toplevel()

    def on_close():
        delete_image(imagens_temp, maintain)
        print("imagens temporararias excluidas")
        wn.bye()
    
    root.protocol("WM_DELETE_WINDOW", on_close)


# creating the game screen
def start_game(mode, choice_map):
    pygame.mixer.music.stop()
    if selected_music:
        play_music(selected_music)

    delay = 0.2
    score = 0
    start_time = time.time()
    wn.clear()

    record_filename = f"highscore_{choice_map.replace(' ', '_')}_{mode}.txt"
    record_path = os.path.join(RECORDS_DIR, record_filename)
    
    if os.path.exists(record_path):
        with open(record_path, "r") as  high:
            try:
                high_score = int(high.read())
            except ValueError:
                high_score = 0
    else:
        with open(record_path, "w") as high:
            high.write("0")
        high_score = 0

    MAPS_CONFIGS = {
        "Areia da Perdição": {
            "img_name": "serpente",
            "img_head": "serpente.gif",
            "img_food": "besouro.gif",
            "img_obstacle": "cacto_20x20.gif",
            "img_enemy": "escorpiao.gif",
            "img_fruit": "essencia_desertica.gif",
            "img_head_evolution": "falcao_master.gif",
            "bg_color": "#E3A857",
            "match_color": "#5C2E00"
        },
        "Abismo Azul": {
            "img_name": "golfinho",
            "img_head": "golfinho.gif",
            "img_food": "peixe.gif",
            "img_obstacle": "agua_viva.gif",
            "img_enemy": "tubarao.gif",
            "img_fruit": "essencia_orca.gif",
            "img_head_evolution": "baleia.gif",
            "bg_color": "#001F3F",
            "match_color": "#E9D37B"
        },
        "Inferno de Magma": {
            "img_name": "raposa",
            "img_head": "raposa.gif",
            "img_food": "cristais_energia.gif",
            "img_obstacle": "pocas_fogo.gif",
            "img_enemy": "dragao.gif",
            "img_fruit": "essencia_gracial.gif",
            "img_head_evolution": "pinguim.gif",
            "bg_color": "#7A0000",
            "match_color": "#E9CFA5"
        }
    }
    config = MAPS_CONFIGS.get(choice_map) 
    if not config:
        raise ValueError(f"Mapa '{choice_map}' não encontrado.")
    
    img_name = config["img_name"]
    img_head = config["img_head"]
    img_food = config["img_food"]
    img_obstacle = config["img_obstacle"]
    img_enemy = config["img_enemy"]
    img_fruit = config["img_fruit"]
    img_head_evolution = config["img_head_evolution"]
    bgolor = config["bg_color"]
    math_color = config["match_color"]

    if choice_map == "Areia da Perdição":
        map_dir = os.path.join(IMAGE_DIR, "desert_map")
        hero = "desert_map/serpente.gif"
    elif choice_map == "Abismo Azul":
        map_dir = os.path.join(IMAGE_DIR, "ocean_map")
        hero = "ocean_map/golfinho.gif"
    elif choice_map == "Inferno de Magma":
        map_dir = os.path.join(IMAGE_DIR, "volcano_map")
        hero = "volcano_map/raposa.gif"
    else:
        map_dir = IMAGE_DIR


    wn.title(f"Snake game by @tutta - {mode}")
    wn.tracer(0)


    # main turtle

    wn.bgcolor(bgolor)
    imagens = generate_size(os.path.join(os.path.basename(map_dir), img_head), img_name)
    setup_close_handler(wn, imagens, hero)
    current_size_index = 0
    
    wn.addshape(os.path.join(map_dir, img_food))
    wn.addshape(os.path.join(map_dir, img_obstacle))
    wn.addshape(os.path.join(map_dir, img_enemy))
    wn.addshape(os.path.join(map_dir, img_fruit))
    wn.addshape(os.path.join(map_dir, img_head_evolution))

    enemy = turtle.Turtle()
    enemy.speed(0)
    enemy.shape(os.path.join(map_dir, img_enemy))
    enemy.penup()
    enemy.goto(-289, 289)
    enemy.hideturtle()
    enemy_speed = 7
    enemy_active = False

    # fruit for the main

    fruit = turtle.Turtle()
    fruit.speed(0)
    fruit.shape(os.path.join(map_dir, img_fruit))
    fruit.penup()
    fruit.goto(-289, 289)
    fruit.hideturtle()
    fruit_active = False

    head = turtle.Turtle()
    head.speed(0)
    head.shape(imagens[current_size_index])
    head.penup()
    head.goto(0, 0)
    head.direction = "stop"
    head_fruit= False
    current_size_index = 0

    # main course food

    food = turtle.Turtle()
    food.speed(0)
    food.shape(os.path.join(map_dir, img_food))
    food.penup()
    food.goto(0, 100)

    # obstacle
    obstacle = []
    num_obs = 8
    obstacle_shape = os.path.join(map_dir, img_obstacle)

    for _ in range(num_obs):
        obs = turtle.Turtle()
        obs.speed(0)
        obs.shape(obstacle_shape)
        obs.penup()
        obs.goto(random.randint(-280, 280), random.randint(-280, 280))
        obstacle.append(obs)
    
    last_obstacle_move = time.time()
    obstacle_move_interval = 12

    # pen
    pen = turtle.Turtle()
    pen.speed(0)
    pen.shape("square")
    pen.color(math_color)
    pen.penup()
    pen.hideturtle()
    pen.goto(0, 260)
    
    def update_score():
        pen.clear()
        tempo = time_partida(start_time)

        pen.write(f"Tempo: {tempo}  Score: {score}  High Score: {high_score}", align="center", font=("Arial", 18, "bold"))

    update_score()

    # setting the main directions
    def go_up():
        head.direction = "up"

    def go_down():
        head.direction = "down"

    def go_right():
        head.direction = "right"

    def go_left():
        head.direction = "left"

    def move():
        if head.direction == "up":
            y = head.ycor()
            head.sety(y + 20)
        
        if head.direction == "down":
            y = head.ycor()
            head.sety(y - 20)

        if head.direction == "right":
            x = head.xcor()
            head.setx(x + 20)
        
        if head.direction == "left":
            x = head.xcor()
            head.setx(x - 20)

    mappings = (
    ("w", go_up),
    ("s", go_down),
    ("d", go_right),
    ("a", go_left),
)

    wn.listen()
    for key, handler in mappings:
        if not callable(handler):
            raise TypeError(f"handler for key {key!r} is not callable: {handler!r}")
        
        wn.onkeypress(handler, key.lower())
        wn.onkeypress(handler, key.upper())

    # loop to run the game
    gaming_running = True

    while gaming_running:
        wn.update()
        update_score()

        if time.time() - last_obstacle_move > obstacle_move_interval:
            for obs in obstacle:
                obs.goto(random.randint(-280, 280), random.randint(-280, 280))
            last_obstacle_move = time.time()

        # setting screen collision

        if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290: 
            time.sleep(1)
            show_end_screen("edge", "#BD1616", score, high_score, start_time, imagens, mode, choice_map, hero)
            gaming_running = False
            continue 

        for obs in obstacle:
            if head.distance(obs) < 20:
                time.sleep(1)
                show_end_screen("obstacle", "#700303", score, high_score, start_time, imagens, mode, choice_map, hero)
                gaming_running = False
                break
            
        if head.distance(food) < 20:
            x = random.randint(-290, 290)
            y = random.randint(-290, 290)
            food.goto(x, y)

            score += 10
            delay -= 0.002

            if current_size_index < len(imagens) -1:
                current_size_index += 1
                head.shape(imagens[current_size_index])

            else:
                len(imagens[-1])
            
            if score > high_score:
                    high_score = score
                    with open(record_path, "w") as high:
                        high.write(str(high_score))

            update_score()

        if mode == "adventure":
            if current_size_index == 1 and not enemy_active:
                x = random.randint(-290, 290)
                y = random.randint(-290, 290)
                enemy.goto(x, y)
                enemy.showturtle()
                enemy_active = True
        
            if current_size_index == 1 and not fruit_active:
                x = random.randint(-290, 290)
                y = random.randint(-290, 290)  
                fruit.goto(x, y)
                fruit.showturtle()
                fruit_active = True

            if enemy_active:
                enemy.setheading(enemy.towards(head))
                enemy.forward(enemy_speed)

            if head.distance(fruit) < 20:
                fruit.goto(1000, 1000)
                fruit.hideturtle()
                head.shape(os.path.join(map_dir, img_head_evolution))
                head_fruit = True
                food.goto(1000, 1000)

            if enemy.distance(head) < 15:
                if not head_fruit:
                    time.sleep(1)
                    show_end_screen("enemy", "#BD1818", score, high_score, start_time, imagens, mode, choice_map, hero)

                    gaming_running = False
                    continue  

            if head.distance(enemy) < 10:
                if head_fruit:
                    time.sleep(1)
                    show_end_screen("win", "#06700B", score, high_score, start_time, imagens, mode, choice_map, hero)

                    gaming_running = False
                    continue  
                 

        move()
        time.sleep(delay)


def resize_button(image_name, new_name, width, height):
    img_path = os.path.join(IMAGE_DIR, image_name)
    img = Image.open(img_path)
    resized = img.resize((width, height), Image.Resampling.LANCZOS)
    new_path = os.path.join(IMAGE_DIR, new_name)
    resized.save(new_path)
    return new_path

def home_screen():
    global wn
    music_path = os.path.join(BASE_DIR, "music_snake", "trilha_sonora_menu.mp3")
    play_music(music_path)

    wn = turtle.Screen()
    wn.title("Snake Game - Seleção de modo")
    wn.bgcolor("#1E2D24")
    wn.setup(width=600, height=600)
    button_cls_path = resize_button("button_classic.gif", "button_classic_300x180.gif", 300, 180)
    button_adv_path = resize_button("button_adventure.gif", "button_adventure_280x160.gif", 280, 160)
    pen_path = resize_button("logo_game.gif", "logo_game_600x400.gif", 600, 400)
    wn.addshape(button_cls_path)
    wn.addshape(button_adv_path)
    wn.addshape(pen_path)

    pen = turtle.Turtle()
    pen.penup()
    pen.goto(0, 150)
    pen.shape(pen_path)

    button_classic = turtle.Turtle()
    button_classic.shape(button_cls_path)
    button_classic.penup()
    button_classic.goto(0, -50)

    button_adventure = turtle.Turtle()
    button_adventure.shape(button_adv_path)
    button_adventure.penup()
    button_adventure.goto(0, -135)
    

    def check_click(x, y):
        if -90 < x < 90 and -80 < y < -20:
            pen.clear()
            button_classic.hideturtle()
            button_adventure.hideturtle()
            wn.onclick(None)
            map_choice("classic")
        elif -90 < x < 90 and -165 < y < -105:
            pen.clear()
            button_classic.hideturtle()
            button_adventure.hideturtle()
            map_choice("adventure")

    wn.onclick(check_click)
    wn.mainloop()

def map_choice(mode):
    global wn

    wn.clear()
    wn.title("Snake Game - Seleção de mapa")
    wn.bgcolor("black")
    
    desert_map_path = resize_button("desert_map/desert_map.gif", "desert_map/desert_map_300x180.gif", 300, 180)
    ocean_map_path = resize_button("ocean_map/ocean_map.gif", "ocean_map/ocean_map_300x180.gif", 300, 180)
    volcano_map_path = resize_button("volcano_map/volcano_map.gif", "volcano_map/volcano_map_300x180.gif", 300, 180)
    pen_path = resize_button("map_selection.gif", "map_selection_800x800.gif", 400, 400)

    wn.addshape(desert_map_path)
    wn.addshape(ocean_map_path)
    wn.addshape(volcano_map_path)
    wn.addshape(pen_path)

    pen = turtle.Turtle()
    pen.penup()
    pen.goto(0, 200)
    pen.shape(pen_path)

    desert_map = turtle.Turtle()
    desert_map.shape(desert_map_path)
    desert_map.penup()
    desert_map.goto(0, 95)

    ocean_map = turtle.Turtle()
    ocean_map.shape(ocean_map_path)
    ocean_map.penup()
    ocean_map.goto(0, -25)

    volcano_map = turtle.Turtle()
    volcano_map.shape(volcano_map_path)
    volcano_map.penup()
    volcano_map.goto(0, -150)

    def check_click(x, y):
        # Areia da Perdição
        if -150 < x < 150 and 5 < y < 185: 
            pen.clear()
            desert_map.hideturtle()
            ocean_map.hideturtle()
            volcano_map.hideturtle()
            music_choice(mode, "Areia da Perdição")
        
        # Abismo azul
        elif -150 < x < 150 and -115 < y < 65:
            pen.clear()
            ocean_map.hideturtle()
            desert_map.hideturtle()
            volcano_map.hideturtle()
            music_choice(mode, "Abismo Azul")

        # Inferno de magma
        elif -150 < x < 150 and -240 < y < -60:
            pen.clear()
            volcano_map.hideturtle()
            desert_map.hideturtle()
            ocean_map.hideturtle()
            music_choice(mode, "Inferno de Magma")
    
    wn.onclick(check_click)
    wn.mainloop()

home_screen()
# wn = turtle.Screen()
# wn.setup(width=600, height=600)
# start_game()
# wn.mainloop()
