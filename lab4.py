import sys
import random
import pygame

pygame.init()

WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Чарівна Куля-Вісімка")
clock = pygame.time.Clock()

COLOR_BG = (30, 40, 50)
COLOR_BALL = (25, 25, 25)
COLOR_WHITE = (255, 255, 255)
COLOR_BLUE = (15, 32, 128)      
COLOR_WINDOW = (240, 240, 245)   
COLOR_BUTTON = (50, 150, 80)
COLOR_BUTTON_HOVER = (70, 180, 100)
COLOR_TEXT = (255, 255, 255)

font_large = pygame.font.SysFont("Arial", 80, bold=True)
font_medium = pygame.font.SysFont("Arial", 22, bold=True)
font_small = pygame.font.SysFont("Arial", 14, bold=True)

ANSWERS = [
    "Безперечно так", "Думаю, що так", "Перспективи хороші", "Обов'язково",
    "Знак каже так", "Можеш бути впевнений", "Це точно", "Здається, що так",
    "Так, 100%", "Моє серце каже так",
    "Запитай пізніше", "Зараз не можу сказати", "Краще не знати",
    "Спробуй ще раз", "Концентрація розмита",
    "Моя відповідь ні", "Не сподівайся", "Навряд чи",
    "Джерела кажуть ні", "Дуже сумнівно"
]

current_answer = ""
is_shaking = False
shake_frames = 0
shake_offset_x = 0
shake_offset_y = 0

def wrap_text(text, font, max_width):
    words = text.split(' ')
    lines = []
    current_line = []
    for word in words:
        test_line = ' '.join(current_line + [word])
        if font.size(test_line)[0] <= max_width:
            current_line.append(word)
        else:
            lines.append(' '.join(current_line))
            current_line = [word]
    lines.append(' '.join(current_line))
    return lines

running = True
while running:
    mouse_pos = pygame.mouse.get_pos()
    button_rect = pygame.Rect(WIDTH // 2 - 125, HEIGHT - 100, 250, 50)
    button_hovered = button_rect.collidepoint(mouse_pos)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and button_hovered and not is_shaking:
                is_shaking = True
                shake_frames = 25  
                current_answer = ""

    if is_shaking:
        if shake_frames > 0:
            shake_offset_x = random.randint(-10, 10)
            shake_offset_y = random.randint(-10, 10)
            shake_frames -= 1
        else:
            is_shaking = False
            shake_offset_x = 0
            shake_offset_y = 0
            current_answer = random.choice(ANSWERS)

    screen.fill(COLOR_BG)

    ball_center_x = WIDTH // 2 + shake_offset_x
    ball_center_y = HEIGHT // 2 - 50 + shake_offset_y

    #головна куля
    pygame.draw.circle(screen, COLOR_BALL, (ball_center_x, ball_center_y), 180)
    
    #обідок
    pygame.draw.circle(screen, (45, 50, 55), (ball_center_x, ball_center_y), 90, width=5)

    #внутрішнє кругле віконце кулі
    pygame.draw.circle(screen, COLOR_WINDOW, (ball_center_x, ball_center_y), 85)

    if is_shaking or current_answer == "":
        num_text = font_large.render("8", True, COLOR_BALL)
        num_rect = num_text.get_rect(center=(ball_center_x, ball_center_y - 5))
        screen.blit(num_text, num_rect)
    else:
        #режим відповіді
        p1 = (ball_center_x, ball_center_y + 65)       #нижня вершина
        p2 = (ball_center_x - 65, ball_center_y - 40)   #ліва верхня
        p3 = (ball_center_x + 65, ball_center_y - 40)   #права верхня
        pygame.draw.polygon(screen, COLOR_BLUE, [p1, p2, p3])

        lines = wrap_text(current_answer.upper(), font_small, 75)
        total_height = len(lines) * 16
        start_y = ball_center_y - 6 - (total_height // 2)
        
        for i, line in enumerate(lines):
            text_surf = font_small.render(line, True, COLOR_TEXT)
            text_rect = text_surf.get_rect(center=(ball_center_x, start_y + i * 16))
            screen.blit(text_surf, text_rect)

    current_btn_color = COLOR_BUTTON_HOVER if button_hovered else COLOR_BUTTON
    pygame.draw.rect(screen, current_btn_color, button_rect, border_radius=15)
    
    btn_text_str = "Трясти кулю..." if is_shaking else "Запитати в кулі"
    btn_text = font_medium.render(btn_text_str, True, COLOR_TEXT)
    btn_rect = btn_text.get_rect(center=button_rect.center)
    screen.blit(btn_text, btn_rect)

    #підказка знизу
    if current_answer != "":
        reset_text = pygame.font.SysFont("Arial", 14).render(
            "Натисніть кнопку знову для нового запиту", True, (140, 150, 160)
        )
        screen.blit(reset_text, (WIDTH // 2 - reset_text.get_width() // 2, HEIGHT - 35))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()