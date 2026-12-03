"""A small Tkinter game about finding a gap for an unprotected left turn."""

import math
import random
import time
import tkinter as tk
from dataclasses import dataclass


WIDTH = 900
HEIGHT = 560
LANE_CENTERS = (195, 280, 365)
CAR_COLORS = ("#e76f51", "#f4a261", "#e9c46a", "#8ecae6", "#cdb4db")


@dataclass
class TrafficCar:
    lane: int
    x: float
    speed: float
    color: str


class LeftTurnGame:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Unprotected Left Turn")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(
            root, width=WIDTH, height=HEIGHT, bg="#263238", highlightthickness=0
        )
        self.canvas.pack()
        self.turn_button = tk.Button(
            root,
            text="MAKE LEFT TURN  (SPACE)",
            command=self.start_turn,
            font=("Segoe UI", 12, "bold"),
            bg="#f4a261",
            activebackground="#e76f51",
            padx=18,
            pady=8,
        )
        self.turn_button.pack(pady=10)

        self.cars: list[TrafficCar] = []
        self.streak = 0
        self.turn_progress: float | None = None
        self.message = "Watch all three lanes, then turn when you see a gap."
        self.last_tick = time.perf_counter()
        self.root.bind_all("<space>", self._space_pressed)
        self._draw()
        self.root.after(30, self._tick)

    def _space_pressed(self, event: tk.Event) -> str:
        if event.keysym == "space":
            self.start_turn()
        return "break"

    def start_turn(self) -> None:
        if self.turn_progress is None:
            self.turn_progress = 0.0
            self.message = "Turning... keep an eye on the traffic!"

    def _traffic_rate(self) -> float:
        # A successful streak raises the per-lane arrival rate; a crash resets it.
        return 0.42 + self.streak * 0.13

    def _spawn_traffic(self, dt: float) -> None:
        spawn_chance = 1 - math.exp(-self._traffic_rate() * dt)
        minimum_gap = max(20, 115 - self.streak * 9)
        for lane in range(3):
            lane_is_clear_to_spawn = not any(
                car.lane == lane and car.x < minimum_gap for car in self.cars
            )
            if lane_is_clear_to_spawn and random.random() < spawn_chance:
                self.cars.append(
                    TrafficCar(
                        lane=lane,
                        x=-55,
                        speed=random.uniform(175, 245),
                        color=random.choice(CAR_COLORS),
                    )
                )

    def _player_position(self) -> tuple[float, float, bool]:
        if self.turn_progress is None:
            return 470, 485, True

        progress = min(self.turn_progress, 1.0)
        if progress < 0.82:
            fraction = progress / 0.82
            return 470, 485 - fraction * 365, True

        fraction = (progress - 0.82) / 0.18
        return 470 - fraction * 155, 120, False

    def _check_collision(self) -> bool:
        player_x, player_y, vertical = self._player_position()
        player_half_width, player_half_height = (10, 18) if vertical else (18, 10)
        for car in self.cars:
            car_y = LANE_CENTERS[car.lane]
            if (
                abs(player_x - car.x) < player_half_width + 27
                and abs(player_y - car_y) < player_half_height + 13
            ):
                return True
        return False

    def _tick(self) -> None:
        now = time.perf_counter()
        dt = min(now - self.last_tick, 0.06)
        self.last_tick = now

        self._spawn_traffic(dt)
        for car in self.cars:
            car.x += car.speed * dt
        self.cars = [car for car in self.cars if car.x < WIDTH + 60]

        if self.turn_progress is not None:
            self.turn_progress += dt / 2.2
            if self._check_collision():
                self.streak = 0
                self.turn_progress = None
                self.message = "CRASH! Streak reset. Wait for another gap and try again."
            elif self.turn_progress >= 1:
                self.turn_progress = None
                self.streak += 1
                self.message = "Nice turn! Traffic gets heavier with every success."

        self._draw()
        self.root.after(30, self._tick)

    def _draw_car(
        self, x: float, y: float, color: str, vertical: bool = False, player: bool = False
    ) -> None:
        half_width, half_height = (10, 18) if vertical else (27, 13)
        if player and not vertical:
            half_width, half_height = 18, 10
        self.canvas.create_rectangle(
            x - half_width,
            y - half_height,
            x + half_width,
            y + half_height,
            fill=color,
            outline="#101820",
            width=2,
        )
        if vertical:
            self.canvas.create_rectangle(
                x - 6, y - 10, x + 6, y - 2, fill="#bde0fe", outline=""
            )
        else:
            self.canvas.create_rectangle(
                x + 7, y - 8, x + 17, y + 8, fill="#bde0fe", outline=""
            )

    def _draw(self) -> None:
        self.canvas.delete("all")
        self.canvas.create_rectangle(0, 0, WIDTH, 112, fill="#17252a", outline="")
        self.canvas.create_text(
            28,
            24,
            anchor="w",
            text=f"SUCCESSFUL TURNS IN A ROW:  {self.streak}",
            fill="white",
            font=("Segoe UI", 18, "bold"),
        )
        self.canvas.create_text(
            28,
            59,
            anchor="w",
            text=f"Traffic level: {self.streak + 1}    |    Turn with SPACE or the button below",
            fill="#cfd8dc",
            font=("Segoe UI", 12),
        )
        self.canvas.create_text(
            28, 88, anchor="w", text=self.message, fill="#ffd166", font=("Segoe UI", 11)
        )

        self.canvas.create_rectangle(0, 140, WIDTH, 420, fill="#42484b", outline="")
        self.canvas.create_line(0, 140, WIDTH, 140, fill="#eeeeee", width=4)
        self.canvas.create_line(0, 420, WIDTH, 420, fill="#eeeeee", width=4)
        for y in (237, 323):
            for x in range(10, WIDTH, 70):
                self.canvas.create_line(x, y, x + 38, y, fill="#d9d9d9", width=3)

        # Dashed guide for the player's path across the oncoming lanes.
        self.canvas.create_line(
            470, 482, 470, 122, 315, 122, fill="#8bc34a", width=2, dash=(7, 7)
        )
        self.canvas.create_text(
            470, 500, text="YOUR CAR", fill="#cfd8dc", font=("Segoe UI", 9, "bold")
        )

        for car in self.cars:
            self._draw_car(car.x, LANE_CENTERS[car.lane], car.color)

        player_x, player_y, vertical = self._player_position()
        self._draw_car(player_x, player_y, "#36c9a5", vertical, player=True)


def main() -> None:
    root = tk.Tk()
    LeftTurnGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()