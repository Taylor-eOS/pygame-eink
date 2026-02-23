import pygame

pygame.init()

WIDTH, HEIGHT = 400, 300
FONT_SIZE = 20
LINE_HEIGHT = FONT_SIZE + 4
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("E-Ink Menu")
font = pygame.font.SysFont(None, FONT_SIZE)

class MenuItem:
    def __init__(self, text, action=None, submenu=None):
        self.text = text
        self.action = action
        self.submenu = submenu

class Menu:
    def __init__(self, items, parent=None):
        self.items = items
        self.selected_index = 0
        self.parent = parent

    def move_up(self):
        self.selected_index = max(self.selected_index - 1, 0)

    def move_down(self):
        self.selected_index = min(self.selected_index + 1, len(self.items) - 1)

    def select(self):
        item = self.items[self.selected_index]
        if item.submenu:
            item.submenu.parent = self
            return item.submenu
        elif item.action:
            item.action()
        return self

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

def render_menu(menu, surface):
    surface.fill((255, 255, 255))
    y = 10
    for i, item in enumerate(menu.items):
        lines = wrap_text(item.text, font, WIDTH - 20)
        for line in lines:
            text_surf = font.render(line, True, (0, 0, 0))
            rect = text_surf.get_rect(topleft=(10, y))
            if i == menu.selected_index:
                pygame.draw.rect(surface, (200, 200, 200), rect)
            surface.blit(text_surf, (10, y))
            y += LINE_HEIGHT
        y += 5
    pygame.display.flip()

def display_page(title, content):
    words = content.split(' ')
    lines = wrap_text(' '.join(words), font, WIDTH - 20)
    max_lines = HEIGHT // LINE_HEIGHT - 1
    page_lines = lines[:max_lines]
    running_page = True
    while running_page:
        screen.fill((255, 255, 255))
        y = 10
        title_surf = font.render(title, True, (0,0,0))
        screen.blit(title_surf, (10, y))
        y += LINE_HEIGHT + 5
        for line in page_lines:
            text_surf = font.render(line, True, (0, 0, 0))
            screen.blit(text_surf, (10, y))
            y += LINE_HEIGHT
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN or event.key == pygame.K_ESCAPE:
                    running_page = False

books = ["The Hobbit", "1984", "Brave New World"]
book_menu_items = [MenuItem(title, action=lambda t=title: display_page(t, f"This is test content for the book {t}. " * 10)) for title in books]
book_menu = Menu(book_menu_items)
settings_items = [
    MenuItem("Font Size", action=lambda: display_page(f"Settings", "Font size: {FONT_SIZE}.\nChange")),
    MenuItem("Theme", action=lambda: display_page("Settings", "Theme selection."))]
settings_menu = Menu(settings_items)
main_menu_items = [
    MenuItem("Open a Book", submenu=book_menu),
    MenuItem("Settings", submenu=settings_menu),
    MenuItem("About", action=lambda: display_page("About", "This menu was created in Pygame.")),
    MenuItem("Exit", action=lambda: exit())]
main_menu = Menu(main_menu_items)
current_menu = main_menu
running = True
while running:
    render_menu(current_menu, screen)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                current_menu.move_down()
            elif event.key == pygame.K_UP:
                current_menu.move_up()
            elif event.key == pygame.K_RETURN:
                next_menu = current_menu.select()
                if isinstance(next_menu, Menu):
                    current_menu = next_menu
            elif event.key == pygame.K_ESCAPE:
                if current_menu.parent:
                    current_menu = current_menu.parent
pygame.quit()

