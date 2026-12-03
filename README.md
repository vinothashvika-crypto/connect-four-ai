# Connect Four AI

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Algorithm](https://img.shields.io/badge/algorithm-minimax%20%2B%20alpha--beta-orange?style=flat)
![No dependencies](https://img.shields.io/badge/dependencies-none-brightgreen?style=flat)

Play Connect Four in the terminal against a computer player that thinks several moves ahead using **minimax search with alpha-beta pruning**.

## Features

- Standard 6 × 7 board. Drop pieces and get four in a row to win.
- Choose who goes first
- Adjustable difficulty: `--depth` sets how many moves ahead the AI looks
- The AI always takes a winning move and blocks yours

## How to run

```bash
python3 connect_four.py            # default depth 5
python3 connect_four.py --depth 7  # harder (slower)
```

```
1 2 3 4 5 6 7
. . . . . . .
. . . . . . .
. . . . . . .
. . . O . . .
. . X O . . .
. X X O . . .
-------------
Your move (1-7):
```

## How the AI works

1. **Minimax:** the AI plays every possible move, then every reply, and so on down to the chosen depth. It assumes you always play your best move.
2. **Alpha-beta pruning:** branches that can't change the final decision are skipped, so the AI can search deeper in the same time.
3. **Move ordering:** middle columns are tried first. They tend to be the best moves, which makes pruning more effective.
4. **Evaluation:** when the search stops before the game ends, the position is scored by counting its "windows" (all 69 lines of four cells). Three of its own pieces with a gap scores +5, two with two gaps +2, and three of yours with a gap −4. Pieces in the centre column get a bonus.
5. Wins are scored higher when they come sooner, so the AI goes for the fastest win.

## Running the tests

```bash
python3 -m unittest -v
```
