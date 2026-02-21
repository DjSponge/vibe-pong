# Agent Instructions for Pong Game Repository

This document contains instructions for AI agents operating in this repository.

## 1. Project Overview
This is a simple Pong game implemented in Python using the `pygame` library.
- **Language**: Python 3
- **Primary Library**: `pygame`
- **Architecture**: Simple script-based structure with separate modules for game entities.

## 2. Build, Run, and Test Commands

### Setup
Ensure a virtual environment is active.
```bash
# If venv doesn't exist
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install pygame pytest ruff
```

### Run the Game
```bash
python main.py
```

### Linting and Formatting
The project uses `ruff` for both linting and formatting (evidenced by `.ruff_cache`).

- **Lint**: `ruff check .`
- **Format**: `ruff format .`

### Testing
Use `pytest` for testing.
*Note: Currently, there are no tests. Agents should add tests in a `tests/` directory.*

- **Run all tests**:
  ```bash
  pytest
  ```
- **Run a specific test file**:
  ```bash
  pytest tests/test_paddle.py
  ```
- **Run a single test case**:
  ```bash
  pytest tests/test_paddle.py::test_paddle_movement
  ```

## 3. Code Style and Conventions

### Naming Conventions
- **Variables & Functions**: `snake_case` (e.g., `left_paddle`, `move_ball`)
- **Classes**: `PascalCase` (e.g., `Paddle`, `Ball`)
- **Constants**: `SCREAMING_SNAKE_CASE` (e.g., `WINDOW_WIDTH`, `PADDLE_SPEED`)
- **Filenames**: `snake_case.py` (e.g., `main.py`, `paddle.py`)

### Formatting
- Follow PEP 8 guidelines.
- Use `ruff format` to enforce style.
- Indentation: 4 spaces.
- Maximum line length: 88 characters (standard for `ruff`/`black`).

### Imports
- **Order**:
  1. Standard library imports (e.g., `random`, `sys`)
  2. Third-party imports (e.g., `pygame`)
  3. Local application imports (e.g., `from paddle import Paddle`)
- **Style**:
  - Prefer absolute imports.
  - Avoid `from module import *` generally, EXCEPT for `constants.py` which is currently imported as `from constants import *` in `main.py`.

### Type Hinting
- Existing code does not use type hints widely.
- **New Code**: strongly recommended to add type hints for function arguments and return values to improve clarity and tooling support.
  ```python
  def move(self, up: bool, down: bool) -> None:
      ...
  ```

### Documentation
- Add docstrings to classes and complex functions explaining their purpose and arguments.
- Keep comments focused on *why* logic exists, not *what* it does.

### Error Handling
- Use specific exception handling.
- Gracefully handle `pygame.error` where appropriate.

## 4. Project Structure
- `main.py`: Entry point. Initializes Pygame, handles the game loop, input, and rendering.
- `ball.py`: Contains the `Ball` class logic (movement, collision).
- `paddle.py`: Contains the `Paddle` class logic.
- `constants.py`: centralized configuration for game physics, dimensions, and colors.
- `venv/`: Virtual environment (do not commit).
- `__pycache__/`: Compiled Python files (do not commit).
