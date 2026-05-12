import pygame
import random
import asyncio

TITLE = "Holssee Protocol"

WIDTH, HEIGHT = 1000, 1000
FPS = 60
ICON_SIZE = 150
ICON_RADIUS = ICON_SIZE // 2

COLORS = [
    (255, 240, 120, 150),
    (255, 180, 220, 150),
    (190, 255, 140, 150),
    (230, 228, 255, 150),
    (217, 255, 249, 150),
    (255, 254, 197, 150),
    (255, 125, 164, 150),
    (255, 214, 117, 150),
]


def random_icon_position():
    margin = ICON_RADIUS + 45
    return (
        random.randint(margin, WIDTH - margin),
        random.randint(margin, HEIGHT - margin),
    )


def load_icons():
    icons = []
    for i in range(1, 22):
        filename = f"icon{i:02}.png"
        icon = pygame.image.load(filename).convert_alpha()
        icon = pygame.transform.scale(icon, (ICON_SIZE, ICON_SIZE))
        icons.append(icon)
    return icons


async def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    background = pygame.image.load("정방형밤하늘.png")
    background = pygame.transform.scale(background, (WIDTH, HEIGHT))
    particle_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

    icons = load_icons()
    particles = []
    icon_x, icon_y = random_icon_position()
    current_icon = random.choice(icons)
    running = True

    while running:
        screen.blit(background, (0, 0))
        particle_surface.fill((0, 0, 0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                distance = ((mx - icon_x) ** 2 + (my - icon_y) ** 2) ** 0.5

                if distance < ICON_RADIUS:
                    for _ in range(120):
                        particles.append([
                            icon_x,
                            icon_y,
                            random.uniform(-8, 8),
                            random.uniform(-8, 8),
                            random.randint(2, 5),
                            random.choice(COLORS),
                        ])

                    icon_x, icon_y = random_icon_position()
                    current_icon = random.choice(icons)

        screen.blit(current_icon, (icon_x - ICON_RADIUS, icon_y - ICON_RADIUS))

        for particle in particles:
            particle[0] += particle[2]
            particle[1] += particle[3]
            particle[4] -= 0.08

            pygame.draw.circle(
                particle_surface,
                particle[5],
                (int(particle[0]), int(particle[1])),
                int(max(particle[4], 0)),
            )

        particles = [p for p in particles if p[4] > 0]
        screen.blit(particle_surface, (0, 0))

        pygame.display.flip()
        clock.tick(FPS)
        await asyncio.sleep(0)

    pygame.quit()


asyncio.run(main())
