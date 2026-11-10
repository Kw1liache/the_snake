from random import choice, randint

import pygame

# Константы для размеров поля и сетки.
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Направления движения.
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Цвета игровых объектов.
BOARD_BACKGROUND_COLOR = (0, 0, 0)
BORDER_COLOR = (93, 216, 228)
APPLE_COLOR = (255, 0, 0)
SNAKE_COLOR = (0, 255, 0)

# Скорость движения змейки.
SPEED = 10

# Настройка игрового окна.
screen = pygame.display.set_mode(
    (SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32
)
pygame.display.set_caption('Змейка')

# Настройка игрового времени.
clock = pygame.time.Clock()


class GameObject:
    """Базовый класс игровых объектов."""

    def __init__(
        self,
        position=(0, 0),
        body_color=BOARD_BACKGROUND_COLOR,
    ):
        """Инициализирует игровой объект."""
        self.position = position
        self.body_color = body_color

    def draw(self):
        """Отображает игровой объект на экране."""
        rect = pygame.Rect(
            self.position,
            (GRID_SIZE, GRID_SIZE),
        )
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)


class Snake(GameObject):
    """Класс, описывающий поведение и отображение змейки."""

    def __init__(
        self,
        position=(
            GRID_WIDTH // 2 * GRID_SIZE,
            GRID_HEIGHT // 2 * GRID_SIZE,
        ),
        body_color=SNAKE_COLOR,
        length=1,
        direction=RIGHT,
    ):
        """Инициализирует змейку."""
        super().__init__(position, body_color)

        self.positions = [
            (
                position[0] - direction[0] * GRID_SIZE * segment,
                position[1] - direction[1] * GRID_SIZE * segment,
            )
            for segment in range(length)
        ]

        self.direction = direction
        self.next_direction = None
        self.last = None

    def update_direction(self):
        """Обновляет направление движения змейки."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self):
        """Перемещает змейку на одну ячейку."""
        self.last = self.positions[-1]

        new_head = (
            (
                self.positions[0][0]
                + self.direction[0] * GRID_SIZE
            ) % SCREEN_WIDTH,
            (
                self.positions[0][1]
                + self.direction[1] * GRID_SIZE
            ) % SCREEN_HEIGHT,
        )

        self.positions.insert(0, new_head)
        self.positions.pop()

    def get_head_position(self):
        """Возвращает координаты головы змейки."""
        return self.positions[0]

    def reset(self, position):
        """Сбрасывает состояние змейки."""
        self.positions = [position]
        self.direction = choice([UP, DOWN, LEFT, RIGHT])
        self.next_direction = None
        self.last = None

    def draw(self):
        """Отображает все сегменты змейки на экране."""
        for position in self.positions:
            rect = pygame.Rect(
                position,
                (GRID_SIZE, GRID_SIZE),
            )
            pygame.draw.rect(screen, self.body_color, rect)
            pygame.draw.rect(screen, BORDER_COLOR, rect, 1)


class Apple(GameObject):
    """Класс, описывающий яблоко."""

    def __init__(
        self,
        position=(0, 0),
        body_color=APPLE_COLOR,
    ):
        """Инициализирует яблоко."""
        super().__init__(position, body_color)
        self.randomize_position()

    def randomize_position(self):
        """Случайным образом выбирает позицию яблока."""
        self.position = (
            randint(0, GRID_WIDTH - 1) * GRID_SIZE,
            randint(0, GRID_HEIGHT - 1) * GRID_SIZE,
        )

    def draw(self):
        """Отображает яблоко на экране."""
        rect = pygame.Rect(
            self.position,
            (GRID_SIZE, GRID_SIZE),
        )
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)


def handle_keys(game_object):
    """Обрабатывает события клавиатуры и закрытия окна."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

        if event.type != pygame.KEYDOWN:
            continue

        if (
            event.key == pygame.K_UP
            and game_object.direction != DOWN
        ):
            game_object.next_direction = UP

        elif (
            event.key == pygame.K_DOWN
            and game_object.direction != UP
        ):
            game_object.next_direction = DOWN

        elif (
            event.key == pygame.K_LEFT
            and game_object.direction != RIGHT
        ):
            game_object.next_direction = LEFT

        elif (
            event.key == pygame.K_RIGHT
            and game_object.direction != LEFT
        ):
            game_object.next_direction = RIGHT


def main():
    """Запускает основной игровой цикл."""
    pygame.init()

    start_position = (
        GRID_WIDTH // 2 * GRID_SIZE,
        GRID_HEIGHT // 2 * GRID_SIZE,
    )

    snake = Snake(start_position)
    apple = Apple()

    while apple.position in snake.positions:
        apple.randomize_position()

    while True:
        clock.tick(SPEED)

        handle_keys(snake)
        snake.update_direction()
        snake.move()

        head_position = snake.get_head_position()

        if head_position in snake.positions[1:]:
            snake.reset(start_position)

            while apple.position in snake.positions:
                apple.randomize_position()

        elif head_position == apple.position:
            snake.positions.append(snake.last)

            while apple.position in snake.positions:
                apple.randomize_position()

        screen.fill(BOARD_BACKGROUND_COLOR)

        apple.draw()
        snake.draw()

        pygame.display.update()


if __name__ == '__main__':
    main()
    
