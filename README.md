# PythonScripts

A collection of Python games and automation scripts written in 8th grade.

## Overview

PythonScripts holds small Python programs from middle school: a few games and some browser automation scripts built with Pygame and Selenium.

## Features

- Games: a number guessing game, a Wordle clone, a simple movement game and Pong
- Automation: Google sign-in, Twitter and a school portal script

## Tech Stack

- **Language:** Python 3
- **Tools:** Pygame, Selenium, Colorama, english-words

## Architecture

Two folders of standalone scripts: `games/` (`number_guess.py`, `bootleg_wordle.py`, `simple_movement.py`, `pong.py`) and `automation/` (`google_signin.py`, `twitter_auto.py`, `school_portal.py`).

## Getting Started

### Prerequisites

- Python 3 and pip
- Chrome and a matching driver for the Selenium scripts

### Installation

```sh
git clone https://github.com/aprameyak/PythonScripts.git
cd PythonScripts
pip install -r requirements.txt
```

### Usage

Run any script directly:

```sh
python games/pong.py
```

## License

MIT. See [LICENSE](LICENSE).
