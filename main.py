import random
import numpy as np
import pandas as pd
from mancala import Mancala

def play_one_random_game(pits_per_player=6, stones_per_pit=4, seed=None):
    """
    Plays one random-vs-random game.
    Returns (winner, turns) where winner is "P1" | "P2" | "Tie".
    """
    if seed is not None:
        random.seed(seed)

    g = Mancala(pits_per_player=pits_per_player, stones_per_pit=stones_per_pit)

    while not g.winning_eval():
        pit = g.random_move_generator()   # must return 1-based pit index
        if pit is None:
            break
        g.play(pit)

    p1 = g.board[g.p1_mancala_index]
    p2 = g.board[g.p2_mancala_index]
    winner = "P1" if p1 > p2 else ("P2" if p2 > p1 else "Tie")
    turns = len(g.moves)
    return winner, turns

def simulate(n_games=100, pits_per_player=6, stones_per_pit=4, seed=1234):
    rng = random.Random(seed)

    # pre make arrays for performance reasons
    winners = np.empty(n_games, dtype=object)   # store strings "P1"/"P2"/"Tie"
    turns   = np.empty(n_games, dtype=np.int32) # total turns per game

    for i in range(n_games):
        w, t = play_one_random_game(
            pits_per_player=pits_per_player,
            stones_per_pit=stones_per_pit,
            seed=rng.randrange(1 << 30),
        )
        winners[i] = w
        turns[i]   = t

    df = pd.DataFrame({
        "winner": winners,
        "turns":  turns,
    })

    # convert to simpler datatype to increase performance / reduce memory usage
    df["winner"] = df["winner"].astype("category")
    df["turns"]  = df["turns"].astype("int32")

    return df

if __name__ == "__main__":
    df = simulate(n_games=100, pits_per_player=6, stones_per_pit=4, seed=42)
    counts = df["winner"].value_counts()
    p1_w = counts.get("P1", 0)
    p2_w = counts.get("P2", 0)
    ties = counts.get("Tie", 0)
    print(f"Games: {len(df)}")
    print(f"P1 wins: {p1_w} ({p1_w/len(df)*100:.1f}%)")
    print(f"P2 wins: {p2_w} ({p2_w/len(df)*100:.1f}%)")
    print(f"Ties:    {ties} ({ties/len(df)*100:.1f}%)")
    print(f"Avg turns per game: {df['turns'].mean():.2f}")
