# Calogero-XVII

A Python 2D top-down shooter AI trained using **neuroevolution** (genetic algorithm + feedforward neural network), built on top of Zelle's `graphics.py`.

## Overview

- Agents navigate a 2D arena, aim, and shoot using a compact feedforward neural network (`inputN = 8`, `nodeN = 4`, `outputN = 4`) evolved across generations (`genomaN = 30`).
- Includes a pretrained genome (`Anassimene.pkl`) so you can immediately watch or resume from an evolved agent.

## Requirements

- Python 3
- `tkinter` (standard GUI backend required by `graphics.py`; on Debian/Ubuntu: `sudo apt install python3-tk`)

## Run

```bash
python3 CalogeroXVII.py
```
