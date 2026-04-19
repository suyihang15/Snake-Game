import pygame, random

pygame.init()
W, H = 600, 400
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("贪吃蛇")
clock = pygame.time.Clock()

# 颜色
BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255,0,0)
GREEN = (0,255,0)

# 基础设置
block = 10
speed = 12

def main():
    x, y = W//2, H//2
    dx, dy = block, 0
    snake = [[x, y]]
    food = [random.randrange(0, W, block), random.randrange(0, H, block)]
    score = 0

    while True:
        # 退出事件
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                return
            # 方向控制，防止直接反向
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_LEFT and dx == 0:
                    dx, dy = -block, 0
                elif e.key == pygame.K_RIGHT and dx == 0:
                    dx, dy = block, 0
                elif e.key == pygame.K_UP and dy == 0:
                    dx, dy = 0, -block
                elif e.key == pygame.K_DOWN and dy == 0:
                    dx, dy = 0, block

        # 移动蛇头
        x += dx
        y += dy
        snake.append([x, y])

        # 吃到食物，加分；没吃到就去掉尾巴
        if [x, y] == food:
            score += 1
            food = [random.randrange(0, W, block), random.randrange(0, H, block)]
        else:
            snake.pop(0)

        # 撞墙/撞自己，游戏结束
        if x < 0 or x >= W or y < 0 or y >= H or [x, y] in snake[:-1]:
            print("游戏结束！得分：", score)
            pygame.quit()
            return

        # 绘制
        screen.fill(BLACK)
        pygame.draw.rect(screen, RED, (food[0], food[1], block, block))
        for pos in snake:
            pygame.draw.rect(screen, GREEN, (pos[0], pos[1], block, block))
        pygame.display.update()
        clock.tick(speed)

if __name__ == "__main__":
    main()