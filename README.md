# CLI Pomodoro Timer

A lightweight, terminal-based Pomodoro timer with customizable work and break intervals.

## Features

- **In-Place Countdown:** Real-time minutes and seconds tracking on a single terminal line without clutter.
- **Flexible Durations:** Set custom work and break durations on the fly instead of being locked into fixed presets.
- **Input Validation:** Built-in error handling to catch non-numeric inputs gracefully.
- **Continuous Flow:** Loop-based session handling that prompts you to continue or exit after each cycle.

## How It Works

1. Run the script and input your desired work duration in minutes.
2. The countdown starts, updating dynamically every second until time runs out.
3. Enter your preferred break duration in minutes to start the break countdown.
4. Choose whether to start another Pomodoro cycle or exit the application (`Yes` / `No`).

## Requirements

- Python 3.x (Uses only the built-in `time` module; no external dependencies required).

## License

This project is open-source and available under the MIT License.
