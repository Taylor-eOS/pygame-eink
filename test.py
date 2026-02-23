import pygame

pygame.init()
WIDTH, HEIGHT = 400, 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pygame e-ink demo")
FONT_SIZE = 20
font = pygame.font.SysFont(None, FONT_SIZE)
LINE_HEIGHT = FONT_SIZE + 4
menu_items = [
    "Read Book 1",
    "Read Book 2 with a very long title that should wrap around when the line is long enough",
    "Settings",
    "About",
    "Exit"
]

selected_index = 0

def wrap_text(text, font, max_width):
    words = text.split(' ')
    lines = []
    current_line = ''
    for word in words:
        test_line = current_line + (' ' if current_line else '') + word
        if font.size(test_line)[0] <= max_width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word
    if current_line:
        lines.append(current_line)
    return lines

running = True
while running:
    screen.fill((255, 255, 255))
    y = 10
    for i, item in enumerate(menu_items):
        lines = wrap_text(item, font, WIDTH - 20)
        for line in lines:
            text_surf = font.render(line, True, (0, 0, 0))
            rect = text_surf.get_rect(topleft=(10, y))
            if i == selected_index:
                pygame.draw.rect(screen, (200, 200, 200), rect)
            screen.blit(text_surf, (10, y))
            y += LINE_HEIGHT
        y += 5
    pygame.display.flip()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                selected_index = min(selected_index + 1, len(menu_items) - 1)
            elif event.key == pygame.K_UP:
                selected_index = max(selected_index - 1, 0)

pygame.quit()

