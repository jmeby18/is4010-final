import leftturn
import pytest


def make_game() -> leftturn.LeftTurnGame:
    game = leftturn.LeftTurnGame.__new__(leftturn.LeftTurnGame)
    game.cars = []
    game.streak = 0
    game.turn_progress = None
    game.message = ""
    return game


def test_start_turn_begins_and_does_not_restart_an_active_turn() -> None:
    game = make_game()

    game.start_turn()
    game.turn_progress = 0.4
    game.message = "Already turning"
    game.start_turn()

    assert game.turn_progress == 0.4
    assert game.message == "Already turning"


def test_traffic_rate_increases_with_successful_turn_streak() -> None:
    game = make_game()
    initial_rate = game._traffic_rate()

    game.streak = 3

    assert game._traffic_rate() == initial_rate + 3 * 0.13


def test_player_position_follows_straight_then_left_turn_path() -> None:
    game = make_game()

    assert game._player_position() == (470, 485, True)

    game.turn_progress = 0.41
    assert game._player_position() == (470, 302.5, True)

    game.turn_progress = 0.91
    player_x, player_y, vertical = game._player_position()
    assert player_x == pytest.approx(392.5)
    assert player_y == 120
    assert vertical is False


def test_collision_detects_car_in_players_lane_but_ignores_distant_lane() -> None:
    game = make_game()
    game.turn_progress = 0.41
    game.cars = [
        leftturn.TrafficCar(lane=1, x=470, speed=200, color="red"),
    ]

    assert game._check_collision()

    game.cars[0].lane = 0
    assert not game._check_collision()


def test_spawn_generates_random_traffic_in_all_three_lanes(monkeypatch) -> None:
    game = make_game()
    monkeypatch.setattr(leftturn.random, "random", lambda: 0.0)
    monkeypatch.setattr(leftturn.random, "uniform", lambda _low, _high: 200.0)
    monkeypatch.setattr(leftturn.random, "choice", lambda colors: colors[0])

    game._spawn_traffic(0.1)

    assert [car.lane for car in game.cars] == [0, 1, 2]
    assert all(car.x == -55 and car.speed == 200.0 for car in game.cars)


def test_spawn_keeps_following_traffic_from_overlapping(monkeypatch) -> None:
    game = make_game()
    monkeypatch.setattr(leftturn.random, "random", lambda: 0.0)
    monkeypatch.setattr(leftturn.random, "uniform", lambda _low, _high: 200.0)
    monkeypatch.setattr(leftturn.random, "choice", lambda colors: colors[0])
    game._spawn_traffic(0.1)

    game._spawn_traffic(0.1)

    assert len(game.cars) == 3


def test_higher_streak_increases_chance_of_spawning_traffic(monkeypatch) -> None:
    game = make_game()
    monkeypatch.setattr(leftturn.random, "random", lambda: 0.05)
    monkeypatch.setattr(leftturn.random, "uniform", lambda _low, _high: 200.0)
    monkeypatch.setattr(leftturn.random, "choice", lambda colors: colors[0])

    game._spawn_traffic(0.1)
    assert game.cars == []

    game.streak = 1
    game._spawn_traffic(0.1)

    assert [car.lane for car in game.cars] == [0, 1, 2]


def test_successful_turn_increments_streak(monkeypatch) -> None:
    game = make_game()
    game.streak = 2
    game.turn_progress = 0.99
    game.last_tick = 10.0
    game.root = type("Root", (), {"after": lambda *_args: None})()
    monkeypatch.setattr(leftturn.time, "perf_counter", lambda: 10.06)
    monkeypatch.setattr(game, "_spawn_traffic", lambda _dt: None)
    monkeypatch.setattr(game, "_check_collision", lambda: False)
    monkeypatch.setattr(game, "_draw", lambda: None)

    game._tick()

    assert game.streak == 3
    assert game.turn_progress is None
    assert "Nice turn" in game.message


def test_crash_resets_streak(monkeypatch) -> None:
    game = make_game()
    game.streak = 4
    game.turn_progress = 0.5
    game.last_tick = 10.0
    game.root = type("Root", (), {"after": lambda *_args: None})()
    monkeypatch.setattr(leftturn.time, "perf_counter", lambda: 10.06)
    monkeypatch.setattr(game, "_spawn_traffic", lambda _dt: None)
    monkeypatch.setattr(game, "_check_collision", lambda: True)
    monkeypatch.setattr(game, "_draw", lambda: None)

    game._tick()

    assert game.streak == 0
    assert game.turn_progress is None
    assert "CRASH" in game.message
