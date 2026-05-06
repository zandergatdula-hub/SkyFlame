import random
import pygame
pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((700, 700))
pygame.display.set_caption("Flappy Bird")
font = pygame.font.SysFont("Arial", 20)
clock = pygame.time.Clock()

# STATE SYSTEM
MENU = "menu"
GAME = "game"
INSTRUCTIONS = "instructions"

state = MENU

charizard_gravity = 0

button_start = pygame.Rect(100, 570, 130, 50)
button_start_color = (225, 225, 225)

button_instructions = pygame.Rect(450, 570, 190, 50)
button_instructions_color = (225, 225, 225)

button_back = pygame.Rect(450, 570, 150, 50)
button_back_color = (225, 225, 225)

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

main_background_surface = pygame.image.load("images/Main_background.png").convert_alpha()
main_background_surface = pygame.transform.scale(main_background_surface, (700, 700))

charizard_surface = pygame.image.load("images/Charizard.png").convert_alpha()
charizard_surface = pygame.transform.scale(charizard_surface, (90, 70))
charizard_rect = charizard_surface.get_rect(center = (300, 400))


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

        if event.type == pygame.MOUSEMOTION:
            if button_instructions.collidepoint(event.pos):
                button_instructions_color = (200, 50, 100)
            else:
                button_instructions_color = (173, 216, 230)

        if event.type == pygame.MOUSEMOTION:
            if button_back.collidepoint(event.pos):
                button_back_color = (200, 50, 100)
            else:
                button_back_color = (173, 216, 230)

        # BUTTON FUNCTIONS
        if event.type == pygame.MOUSEBUTTONDOWN:
            if state == MENU:
                if button_start.collidepoint(event.pos):
                    state = GAME
                elif button_instructions.collidepoint(event.pos):
                    state = INSTRUCTIONS

            elif state == INSTRUCTIONS:
                if button_back.collidepoint(event.pos):
                    state = MENU

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                charizard_gravity =  -8

    if state == GAME:
        charizard_gravity += 0.5
        charizard_rect.y += charizard_gravity

        if charizard_gravity > 2:
            charizard_gravity = 1

        if charizard_rect.bottom > 700:
            charizard_rect.bottom = 700

        if charizard_rect.top < 0:
            charizard_rect.top = 0







    screen.fill((255, 255, 255))
    screen.blit(main_background_surface, (0, 0))

    if state == MENU:
        screen.blit(text_title_render, (100, 100))
        screen.blit(charizard_surface, charizard_rect)
        pygame.draw.rect(screen, button_start_color, button_start)
        pygame.draw.rect(screen, button_instructions_color, button_instructions)
        screen.blit(text_start_render, (120, 580))
        screen.blit(text_instructions_render, (460, 580))

    if state == GAME:
        screen.blit(charizard_surface, charizard_rect)

    if state == INSTRUCTIONS:
        screen.blit(text_title_instruction_render, (200, 200))
        screen.blit(text_instructions1_render, (100, 300))
        screen.blit(text_instructions2_render, (100, 400))
        pygame.draw.rect(screen, button_back_color, button_back)
        screen.blit(text_back_render, (490, 580))



    pygame.display.update()
    clock.tick(60)

pygame.quit()