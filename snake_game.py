#!/usr/bin/env python3
"""
贪吃蛇游戏 - Snake Game
使用 curses 库实现的经典贪吃蛇游戏
"""

import curses
import random
import time

class SnakeGame:
    def __init__(self, stdscr):
        self.stdscr = stdscr
        self.height, self.width = stdscr.getmaxyx()
        self.cell_height = self.height - 2  # 留出边界
        self.cell_width = self.width - 2
        
        # 初始化颜色
        curses.start_color()
        curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)  # 蛇身
        curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)    # 食物
        curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK) # 蛇头
        curses.init_pair(4, curses.COLOR_WHITE, curses.COLOR_BLACK)  # 边界
        
        # 游戏状态
        self.reset_game()
    
    def reset_game(self):
        """重置游戏状态"""
        # 蛇的初始位置（中心）
        start_y = self.cell_height // 2
        start_x = self.cell_width // 2
        
        self.snake = [
            [start_y, start_x],
            [start_y, start_x - 1],
            [start_y, start_x - 2]
        ]
        self.direction = curses.KEY_RIGHT
        self.food = self.generate_food()
        self.score = 0
        self.game_over = False
        self.speed = 0.1  # 初始速度
    
    def generate_food(self):
        """生成食物位置"""
        while True:
            food = [
                random.randint(1, self.cell_height - 1),
                random.randint(1, self.cell_width - 1)
            ]
            if food not in self.snake:
                return food
    
    def draw_border(self):
        """绘制游戏边界"""
        # 上边界
        self.stdscr.attron(curses.color_pair(4))
        for x in range(self.width):
            self.stdscr.addch(0, x, '─')
        # 下边界
        for x in range(self.width):
            self.stdscr.addch(self.height - 1, x, '─')
        # 左右边界
        for y in range(1, self.height - 1):
            self.stdscr.addch(y, 0, '│')
            self.stdscr.addch(y, self.width - 1, '│')
        # 四个角
        self.stdscr.addch(0, 0, '┌')
        self.stdscr.addch(0, self.width - 1, '┐')
        self.stdscr.addch(self.height - 1, 0, '└')
        self.stdscr.addch(self.height - 1, self.width - 1, '┘')
        self.stdscr.attroff(curses.color_pair(4))
    
    def draw_snake(self):
        """绘制蛇"""
        for i, segment in enumerate(self.snake):
            y, x = segment
            if 0 < y < self.height - 1 and 0 < x < self.width - 1:
                if i == 0:
                    # 蛇头
                    self.stdscr.attron(curses.color_pair(3))
                    self.stdscr.addch(y, x, '●')
                    self.stdscr.attroff(curses.color_pair(3))
                else:
                    # 蛇身
                    self.stdscr.attron(curses.color_pair(1))
                    self.stdscr.addch(y, x, '○')
                    self.stdscr.attroff(curses.color_pair(1))
    
    def draw_food(self):
        """绘制食物"""
        y, x = self.food
        self.stdscr.attron(curses.color_pair(2))
        self.stdscr.addch(y, x, '★')
        self.stdscr.attroff(curses.color_pair(2))
    
    def draw_score(self):
        """绘制分数"""
        score_text = f" 分数：{self.score} | 速度：{self.speed:.2f}s | 按 Q 退出 "
        self.stdscr.addstr(self.height - 1, 2, score_text[:self.width-4])
    
    def move_snake(self):
        """移动蛇"""
        head = self.snake[0].copy()
        
        if self.direction == curses.KEY_UP:
            head[0] -= 1
        elif self.direction == curses.KEY_DOWN:
            head[0] += 1
        elif self.direction == curses.KEY_LEFT:
            head[1] -= 1
        elif self.direction == curses.KEY_RIGHT:
            head[1] += 1
        
        # 检查碰撞
        if (head[0] <= 0 or head[0] >= self.height - 1 or
            head[1] <= 0 or head[1] >= self.width - 1 or
            head in self.snake):
            self.game_over = True
            return
        
        self.snake.insert(0, head)
        
        # 检查是否吃到食物
        if head == self.food:
            self.score += 10
            self.food = self.generate_food()
            # 加速
            self.speed = max(0.03, self.speed - 0.005)
        else:
            self.snake.pop()
    
    def run(self):
        """运行游戏主循环"""
        curses.curs_set(0)  # 隐藏光标
        self.stdscr.nodelay(1)  # 非阻塞输入
        self.stdscr.timeout(int(self.speed * 1000))
        
        while True:
            self.stdscr.clear()
            self.draw_border()
            self.draw_food()
            self.draw_snake()
            self.draw_score()
            self.stdscr.refresh()
            
            if self.game_over:
                self.show_game_over()
                break
            
            # 处理输入
            key = self.stdscr.getch()
            if key == ord('q') or key == ord('Q'):
                break
            elif key == ord('r') or key == ord('R'):
                self.reset_game()
            elif key in [curses.KEY_UP, curses.KEY_DOWN, curses.KEY_LEFT, curses.KEY_RIGHT]:
                # 防止反向移动
                if (key == curses.KEY_UP and self.direction != curses.KEY_DOWN or
                    key == curses.KEY_DOWN and self.direction != curses.KEY_UP or
                    key == curses.KEY_LEFT and self.direction != curses.KEY_RIGHT or
                    key == curses.KEY_RIGHT and self.direction != curses.KEY_LEFT):
                    self.direction = key
            
            self.move_snake()
            self.stdscr.timeout(int(self.speed * 1000))
    
    def show_game_over(self):
        """显示游戏结束画面"""
        self.stdscr.nodelay(0)
        msg1 = "游戏结束!"
        msg2 = f"最终分数：{self.score}"
        msg3 = "按 R 重新开始，按 Q 退出"
        
        y = self.height // 2
        x = self.width // 2
        
        self.stdscr.addstr(y - 1, max(0, x - len(msg1)//2), msg1, curses.A_BOLD)
        self.stdscr.addstr(y, max(0, x - len(msg2)//2), msg2, curses.A_BOLD)
        self.stdscr.addstr(y + 1, max(0, x - len(msg3)//2), msg3)
        self.stdscr.refresh()
        
        while True:
            key = self.stdscr.getch()
            if key == ord('q') or key == ord('Q'):
                break
            elif key == ord('r') or key == ord('R'):
                self.reset_game()
                self.stdscr.nodelay(1)
                self.run()
                break


def main(stdscr):
    """主函数"""
    game = SnakeGame(stdscr)
    game.run()


if __name__ == "__main__":
    print("正在启动贪吃蛇游戏...")
    print("控制方式：方向键移动，Q 退出，R 重新开始")
    time.sleep(1)
    curses.wrapper(main)
