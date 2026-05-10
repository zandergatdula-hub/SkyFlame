import random
import pygame
pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((700, 700))
pygame.display.set_caption("SKY FLAME")
font = pygame.font.SysFont("Arial", 50)
clock = pygame.time.Clock()

# GAME STATE SYSTEM
MENU = "menu"
GAME = "game"
INSTRUCTIONS = "instructions"
GAME_OVER = "game_over"
PAUSE_GAME = "pause_game"

state = MENU

score = 0
high_score = 0
passed_pipes = []

charizard_gravity = 0
background_x = 0

pipes = []
pipe_speed = 4
pipe_gap = 240
pipe_width = 80

# SOUNDS
Background_music = pygame.mixer.Sound('Sounds/Background_music.mp3')
Jump_sound = pygame.mixer.Sound('Sounds/Jump_sound.mp3')
Gameover_sound = pygame.mixer.Sound('Sounds/Gameover_sound.mp3')

# BUTTONS
button_start = pygame.Rect(100, 570, 130, 50)
button_start_color = (225, 225, 225)

button_instructions = pygame.Rect(450, 570, 190, 50)
button_instructions_color = (225, 225, 225)

button_back = pygame.Rect(450, 570, 150, 50)
button_back_color = (225, 225, 225)

# TEXTS
text_title_font = pygame.font.Font('Fonts/Debrosee_font.ttf', 120)
text_title_render = text_title_font.render('Skyflame', True, (0, 0, 0))

text_start_font = pygame.font.Font('Fonts/Debrosee_font.ttf', 30)
text_start_render = text_start_font.render('Start', True, (0, 0, 0))
text_react_start = text_start_render.get_rect(center=button_start.center)

text_back_font = pygame.font.Font('Fonts/Debrosee_font.ttf', 30)
text_back_render = text_back_font.render('Back', True, (0, 0, 0))
text_react_back = text_back_render.get_rect(center=button_back.center)

text_title_instruction_font = pygame.font.Font('Fonts/Debrosee_font.ttf', 60)
text_title_instruction_render = text_title_instruction_font.render('Instructions', True, (0, 0, 0))

text_instructions_font = pygame.font.Font('Fonts/Debrosee_font.ttf', 30)
text_instructions_render = text_instructions_font.render('Instructions', True, (0, 0, 0))
text_react_instructions = text_instructions_render.get_rect(center=button_instructions.center)

text_instructions1_font = pygame.font.Font('Fonts/Debrosee_font.ttf', 50)
text_instructions1_render = text_instructions1_font.render('Press SPACE BAR to fly', True, (0, 0, 0))
text_instructions2_render = text_instructions1_font.render('Avoid the obstacle pipes', True, (0, 0, 0))

# IMAGES
main_background_surface = pygame.image.load("images/Main_background.png").convert_alpha()
main_background_surface = pygame.transform.scale(main_background_surface, (700, 700))

charizard_surface = pygame.image.load("images/Charizard.png").convert_alpha()
charizard_surface = pygame.transform.scale(charizard_surface, (90, 70))
charizard_rect = charizard_surface.get_rect(center = (350, 400))

pipe_surface = pygame.image.load("Images/Pipes.png").convert_alpha()
pipe_surface = pygame.transform.scale(pipe_surface, (80, 300))
pipe_surface_flip = pygame.transform.flip(pipe_surface, False, True)

# PIPES SETUP
for i in range(3):
    pipe_y = random.randint(150, 400)

    top_pipe = pygame.Rect(
        700 + (i * 300),
        0,
        pipe_width,
        pipe_y
    )

    bottom_pipe = pygame.Rect(
        700 + (i * 300),
        pipe_y + pipe_gap,
        pipe_width,
        700 - (pipe_y + pipe_gap)
    )

    pipes.append((top_pipe, bottom_pipe))

# SAVE THE HIGHEST SCORE HERE AND READ IT
try:
    with open("highscore.txt", "r") as file:
        high_score = int(file.read())
except:
    high_score = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # HOVER BUTTONS
        if event.type == pygame.MOUSEMOTION:
            if button_start.collidepoint(event.pos):
                button_start_color = (200, 50, 100)
            else:
                button_start_color = (173, 216, 230)

            if button_instructions.collidepoint(event.pos):
                button_instructions_color = (200, 50, 100)
            else:
                button_instructions_color = (173, 216, 230)

            if button_back.collidepoint(event.pos):
                button_back_color = (200, 50, 100)
            else:
                button_back_color = (173, 216, 230)

        # BUTTON FUNCTIONS
        if event.type == pygame.MOUSEBUTTONDOWN:
            if state == MENU:
                if button_start.collidepoint(event.pos):
                    state = GAME
                    Background_music.stop()
                elif button_instructions.collidepoint(event.pos):
                    state = INSTRUCTIONS

            elif state == INSTRUCTIONS:
                if button_back.collidepoint(event.pos):
                    state = MENU

        # MAKE CHARIZARD FLY
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                charizard_gravity =  -8
                Jump_sound.play()

        # RESTART THE GAME
            if event.key == pygame.K_r and state == GAME_OVER:
                state = GAME

                charizard_rect.center = (350, 400)
                charizard_gravity = 0

                pipes.clear()

                score = 0
                passed_pipes.clear()
                Gameover_sound.stop()

                for i in range(3):
                    pipe_y = random.randint(150, 400)

                    top_pipe = pygame.Rect(
                        700 + (i * 300),
                        0,
                        pipe_width,
                        pipe_y
                    )

                    bottom_pipe = pygame.Rect(
                        700 + (i * 300),
                        pipe_y + pipe_gap,
                        pipe_width,
                        700 - (pipe_y + pipe_gap)
                    )

                    pipes.append((top_pipe, bottom_pipe))

            if event.key == pygame.K_p:
                if state == GAME:
                    state = PAUSE_GAME
                elif state == PAUSE_GAME:
                    state = GAME


    if state == GAME:

        # CHARIZARD GRAVITY
        charizard_gravity += 0.5
        charizard_rect.y += charizard_gravity

        if charizard_gravity > 10:
            charizard_gravity = 10

        # CHARIZARD BOUNDARIES
        if charizard_rect.bottom > 700 or charizard_rect.top < 0:
            state = GAME_OVER
            Gameover_sound.play()

        background_x -= 2
        if background_x <= -700:
            background_x = 0

        # INCREASE DIFFICULTY
        if score == 20:
            pipe_gap = 230
        elif score == 30:
            pipe_gap = 220
        elif score == 40:
            pipe_gap = 210

        # REUSING THE OLD PIPES AND RANDOMIZE THE PIPES
        for top_pipe, bottom_pipe in pipes:

            top_pipe.x -= pipe_speed
            bottom_pipe.x -= pipe_speed

            top_pipe.y = 0

            if top_pipe.right < 0:

                if top_pipe in passed_pipes:
                    passed_pipes.remove(top_pipe)

                new_y = random.randint(150, 450)

                top_pipe.x += 900
                top_pipe.height = new_y

                bottom_pipe.x += 900
                bottom_pipe.y = new_y + pipe_gap
                bottom_pipe.height = 700 - bottom_pipe.y

        # COLLISION DETECTION FOR PIPES
        for top_pipe, bottom_pipe in pipes:
            if charizard_rect.colliderect(top_pipe) or charizard_rect.colliderect(bottom_pipe):
                state = GAME_OVER
                Gameover_sound.play()

        # CHECKER IF CHARIZARD PASSED THE PIPES
        for top_pipe, bottom_pipe in pipes:
            if top_pipe.right < charizard_rect.left and top_pipe not in passed_pipes:
                score += 1
                passed_pipes.append(top_pipe)

    if state == GAME_OVER:

        # SHOWING THE HIGHEST SCORE
        if score > high_score:
            high_score = score
            with open("highscore.txt", "w") as f:
                f.write(str(high_score))
        Jump_sound.stop()


    screen.fill((255, 255, 255))
    screen.blit(main_background_surface, (background_x, 0))
    screen.blit(main_background_surface, (background_x + 700, 0))

    # RENDERING THE MENU STATE
    if state == MENU:
        screen.blit(text_title_render, (100, 100))
        screen.blit(charizard_surface, charizard_rect)
        pygame.draw.rect(screen, button_start_color, button_start)
        pygame.draw.rect(screen, button_instructions_color, button_instructions)
        screen.blit(text_start_render, text_react_start)
        screen.blit(text_instructions_render, text_react_instructions)
        Background_music.play()

    # RENDERING THE GAME STATE
    if state == GAME:
        screen.blit(charizard_surface, charizard_rect)

        for top_pipe, bottom_pipe in pipes:
            top_pipe_image = pygame.transform.scale(
                pipe_surface_flip,
                (pipe_width, top_pipe.height)
            )

            bottom_pipe_image = pygame.transform.scale(
                pipe_surface,
                (pipe_width, bottom_pipe.height)
            )

            screen.blit(top_pipe_image, top_pipe)
            screen.blit(bottom_pipe_image, bottom_pipe)


        score_render = font.render(f"Score: {score}", True, (0, 0, 0))
        high_score_render = font.render(f"Highest Score: {high_score}", True, (0, 0, 0))

        screen.blit(high_score_render, (350, 10))
        screen.blit(score_render, (10, 10))

    # RENDERING THE INSTRUCTIONS STATE
    if state == INSTRUCTIONS:
        screen.blit(text_title_instruction_render, (200, 200))
        screen.blit(text_instructions1_render, (100, 300))
        screen.blit(text_instructions2_render, (100, 400))
        pygame.draw.rect(screen, button_back_color, button_back)
        screen.blit(text_back_render, text_react_back)

    # RENDERING THE PAUSE GAME STATE
    if state == PAUSE_GAME:
        pause_font = pygame.font.Font('Fonts/Debrosee_font.ttf', 80)
        pause_render = pause_font.render("PAUSED", True, (0, 0, 0))

        continue_font = pygame.font.Font('Fonts/Debrosee_font.ttf', 40)
        continue_render = continue_font.render("Press P to Continue", True, (0, 0, 0))

        screen.blit(pause_render, (220, 250))
        screen.blit(continue_render, (180, 400))

    # RENDERING THE GAME OVER STATE
    if state == GAME_OVER:
        game_over_font = pygame.font.Font('Fonts/Debrosee_font.ttf', 80)
        game_over_render = game_over_font.render("GAME OVER", True, (0, 0, 0))

        high_score_render = font.render(f"Highest Score: {high_score}", True, (0, 0, 0))

        restart_font = pygame.font.Font('Fonts/Debrosee_font.ttf', 40)
        restart_render = restart_font.render("Press R to Restart", True, (0, 0, 0))

        screen.blit(game_over_render, (170, 250))
        screen.blit(high_score_render, (170, 380))
        screen.blit(restart_render, (170, 480))


    pygame.display.update()
    clock.tick(60)

pygame.quit()