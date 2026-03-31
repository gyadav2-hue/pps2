```python
import random
import tkinter as tk

WINDOW_WIDTH = 420
WINDOW_HEIGHT = 640
PLAYER_WIDTH = 50
PLAYER_HEIGHT = 90
OBSTACLE_MIN_WIDTH = 50
OBSTACLE_MAX_WIDTH = 110
OBSTACLE_MIN_HEIGHT = 20
OBSTACLE_MAX_HEIGHT = 24
PLAYER_MOVE_STEP = 22
INITIAL_OBSTACLE_SPEED = 6
OBSTACLE_ACCELERATION = 0.04
SPAWN_INTERVAL = 1100


class CarDodgeGame(tk.Canvas):
    def __init__(self, root):
        super().__init__(root, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg="#0B1020", highlightthickness=0)
        self.root = root
        self.pack()

        self.score = 0
        self.game_over_flag = False
        self.obstacle_speed = INITIAL_OBSTACLE_SPEED
        self.obstacles = []
        self.spawn_timer = None
        self.update_timer = None

        self._create_ui()
        self._reset_game()
        self._bind_keys()
        self._start_loop()

    def _create_ui(self):
        self.score_text = self.create_text(
            WINDOW_WIDTH - 20,
            20,
            text="Score: 0",
            fill="#F8F8F8",
            font=("Consolas", 16, "bold"),
            anchor="ne",
        )

        self.title_text = self.create_text(
            WINDOW_WIDTH // 2,
            WINDOW_HEIGHT // 2 - 80,
            text="CAR DODGE",
            fill="#F8F8F8",
            font=("Consolas", 32, "bold"),
        )

        self.hint_text = self.create_text(
            WINDOW_WIDTH // 2,
            WINDOW_HEIGHT // 2 - 40,
            text="Press ENTER to start",
            fill="#B0B7D1",
            font=("Consolas", 14),
        )

    def _reset_game(self):
        self.delete("player")
        for obstacle_id, _ in self.obstacles:
            self.delete(obstacle_id)
        self.obstacles.clear()
        self.score = 0
        self.obstacle_speed = INITIAL_OBSTACLE_SPEED
        self.game_over_flag = False
        self.player_x = WINDOW_WIDTH // 2
        self.player_y = WINDOW_HEIGHT - PLAYER_HEIGHT - 20
        self.player = self.create_rectangle(
            self.player_x - PLAYER_WIDTH // 2,
            self.player_y - PLAYER_HEIGHT // 2,
            self.player_x + PLAYER_WIDTH // 2,
            self.player_y + PLAYER_HEIGHT // 2,
            fill="#3EA8FF",
            outline="#B1E0FF",
            width=3,
            tags=("player",),
        )
        self.itemconfigure(self.score_text, text=f"Score: {self.score}")
        self.itemconfigure(self.title_text, state="hidden")
        self.itemconfigure(self.hint_text, state="hidden")
        self._spawn_obstacle()

    def _bind_keys(self):
        self.root.bind("<Left>", lambda event: self._move_player(-PLAYER_MOVE_STEP))
        self.root.bind("<Right>", lambda event: self._move_player(PLAYER_MOVE_STEP))
        self.root.bind("<Return>", lambda event: self._start_game())

    def _start_game(self):
        if self.game_over_flag or not self.obstacles:
            self._reset_game()

    def _move_player(self, dx):
        if self.game_over_flag:
            return
        new_x = self.player_x + dx
        half = PLAYER_WIDTH // 2
        new_x = max(half, min(WINDOW_WIDTH - half, new_x))
        dx = new_x - self.player_x
        if dx != 0:
            self.player_x = new_x
            self.move("player", dx, 0)

    def _spawn_obstacle(self):
        if self.game_over_flag:
            return
        width = random.randint(OBSTACLE_MIN_WIDTH, OBSTACLE_MAX_WIDTH)
        height = random.randint(OBSTACLE_MIN_HEIGHT, OBSTACLE_MAX_HEIGHT)
        x = random.randint(16, WINDOW_WIDTH - width - 16)
        obstacle = self.create_rectangle(
            x,
            -height,
            x + width,
            0,
            fill="#FF4E4D",
            outline="#FFB3B3",
            width=2,
        )
        self.obstacles.append(obstacle)
        self.spawn_timer = self.after(SPAWN_INTERVAL, self._spawn_obstacle)

    def _start_loop(self):
        self.update_timer = self.after(24, self._game_loop)

    def _game_loop(self):
        if self.game_over_flag:
            return
        self._move_obstacles()
        self._check_collisions()
        self.obstacle_speed += OBSTACLE_ACCELERATION
        self.update_timer = self.after(24, self._game_loop)

    def _move_obstacles(self):
        for obstacle_id in list(self.obstacles):
            self.move(obstacle_id, 0, self.obstacle_speed)
            x1, y1, x2, y2 = self.coords(obstacle_id)
            if y1 > WINDOW_HEIGHT:
                self.delete(obstacle_id)
                self.obstacles.remove(obstacle_id)
                self.score += 1
                self.itemconfigure(self.score_text, text=f"Score: {self.score}")

    def _check_collisions(self):
        player_coords = self.coords(self.player)
        for obstacle_id in self.obstacles:
            if self._collides(player_coords, self.coords(obstacle_id)):
                self._end_game()
                return

    @staticmethod
    def _collides(a, b):
        return a[0] < b[2] and a[2] > b[0] and a[1] < b[3] and a[3] > b[1]

    def _end_game(self):
        self.game_over_flag = True
        self.create_text(
            WINDOW_WIDTH // 2,
            WINDOW_HEIGHT // 2,
            text=f"GAME OVER\nScore: {self.score}\nPress ENTER to restart",
            fill="#FFFFFF",
            font=("Consolas", 18, "bold"),
            justify="center",
            tags=("game_over",),
        )
        if self.spawn_timer:
            self.after_cancel(self.spawn_timer)
        if self.update_timer:
            self.after_cancel(self.update_timer)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Car Dodge Game")
    root.resizable(False, False)
    game = CarDodgeGame(root)
    root.mainloop()
```

Run with:

`python main.py`   