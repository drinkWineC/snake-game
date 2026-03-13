#!/usr/bin/env python3
"""
贪吃蛇游戏 - Snake Game (Windows 兼容版)
使用 keyboard 和 colorama 库实现
"""

import os
import sys
import random
import time
import threading

# 尝试导入必要的库
try:
    from colorama import init, Fore, Back, Style
    init()
    HAS_COLORAMA = True
except ImportError:
    HAS_COLORAMA = False
    print("提示：安装 colorama 获得彩色显示：pip install colorama")

try:
    import msvcrt
    HAS_MSCVRT = True
except ImportError:
    HAS_MSCVRT = False

class SnakeGame:
    def __init__(self):
        # 游戏区域大小
        self.height = 20
        self.width = 40
        self.reset_game()
    
    def reset_game(self):
        """重置游戏状态"""
        start_y = self.height // 2
        start_x = self.width // 2
        
        self.snake = [
            [start_y, start_x],
            [start_y, start_x - 1],
            [start_y, start_x - 2]
        ]
        self.direction = 'RIGHT'
        self.food = self.generate_food()
        self.score = 0
        self.game_over = False
        self.speed = 0.15
        self.paused = False
    
    def generate_food(self):
        """生成食物位置"""
        while True:
            food = [
                random.randint(1, self.height - 2),
                random.randint(1, self.width - 2)
            ]
            if food not in self.snake:
                return food
    
    def draw(self):
        """绘制游戏画面"""
        # 清屏
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # 标题
        print("=" * self.width)
        print(f"  🐍 贪吃蛇游戏 | 分数：{self.score} | 速度：{self.speed:.2f}s")
        print("=" * self.width)
        
        # 游戏区域
        for y in range(self.height):
            row = ""
            for x in range(self.width):
                if y == 0 or y == self.height - 1 or x == 0 or x == self.width - 1:
                    # 边界
                    if HAS_COLORAMA:
                        row += Fore.YELLOW + "█" + Style.RESET_ALL
                    else:
                        row += "█"
                elif [y, x] == self.snake[0]:
                    # 蛇头
                    if HAS_COLORAMA:
                        row += Fore.GREEN + "●" + Style.RESET_ALL
                    else:
                        row += "●"
                elif [y, x] in self.snake:
                    # 蛇身
                    if HAS_COLORAMA:
                        row += Fore.CYAN + "○" + Style.RESET_ALL
                    else:
                        row += "○"
                elif [y, x] == self.food:
                    # 食物
                    if HAS_COLORAMA:
                        row += Fore.RED + "★" + Style.RESET_ALL
                    else:
                        row += "★"
                else:
                    row += " "
            print(row)
        
        # 控制说明
        print("=" * self.width)
        print("  控制：W/↑上 S/↓下 A/←左 D/→右 | P 暂停 | Q 退出 | R 重开")
        print("=" * self.width)
    
    def move_snake(self):
        """移动蛇"""
        head = self.snake[0].copy()
        
        if self.direction == 'UP':
            head[0] -= 1
        elif self.direction == 'DOWN':
            head[0] += 1
        elif self.direction == 'LEFT':
            head[1] -= 1
        elif self.direction == 'RIGHT':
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
            self.speed = max(0.05, self.speed - 0.005)
        else:
            self.snake.pop()
    
    def get_input(self):
        """获取用户输入"""
        if HAS_MSCVRT and msvcrt.kbhit():
            key = msvcrt.getch()
            if key in [b'w', b'W', b'\xe0H']:  # W 或 上箭头
                if self.direction != 'DOWN':
                    self.direction = 'UP'
            elif key in [b's', b'S', b'\xe0P']:  # S 或 下箭头
                if self.direction != 'UP':
                    self.direction = 'DOWN'
            elif key in [b'a', b'A', b'\xe0K']:  # A 或 左箭头
                if self.direction != 'RIGHT':
                    self.direction = 'LEFT'
            elif key in [b'd', b'D', b'\xe0M']:  # D 或 右箭头
                if self.direction != 'LEFT':
                    self.direction = 'RIGHT'
            elif key in [b'q', b'Q']:
                return 'quit'
            elif key in [b'r', b'R']:
                return 'restart'
            elif key in [b'p', b'P']:
                self.paused = not self.paused
        return None
    
    def show_game_over(self):
        """显示游戏结束"""
        print("\n" + "!" * self.width)
        print(f"  💀 游戏结束！最终分数：{self.score}")
        print("!" * self.width)
        print("  按 R 重新开始，按 Q 退出")
        
        while True:
            if HAS_MSCVRT and msvcrt.kbhit():
                key = msvcrt.getch()
                if key in [b'r', b'R']:
                    self.reset_game()
                    return True
                elif key in [b'q', b'Q']:
                    return False
    
    def run(self):
        """运行游戏主循环"""
        print("正在启动贪吃蛇游戏...")
        time.sleep(1)
        
        while True:
            self.draw()
            
            if self.game_over:
                if not self.show_game_over():
                    break
                continue
            
            # 处理输入
            action = self.get_input()
            if action == 'quit':
                break
            elif action == 'restart':
                self.reset_game()
                continue
            
            if not self.paused:
                self.move_snake()
            
            time.sleep(self.speed)
        
        print("\n感谢游玩！再见！👋")


def main():
    """主函数"""
    # 检查依赖
    if not HAS_COLORAMA:
        print("\n建议安装 colorama 获得更好的显示效果:")
        print("  pip install colorama\n")
        time.sleep(1)
    
    game = SnakeGame()
    game.run()


if __name__ == "__main__":
    main()
