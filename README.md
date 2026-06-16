# AI Assignment

# Assignment 1: Tic-Tac-Toe Using Minimax Algorithm

## Objective

To implement the Minimax Algorithm for the Tic-Tac-Toe game and enable an AI player to make optimal decisions against a human player.

## Theory

The Minimax Algorithm is a decision-making algorithm used in Artificial Intelligence for two-player turn-based games. It assumes that both players play optimally.

The algorithm recursively explores all possible future game states and assigns utility values:

* +10 for AI win
* -10 for Human win
* 0 for Draw

The AI acts as the **Maximizing Player**, while the human acts as the **Minimizing Player**.

The best move is selected by maximizing the minimum possible loss.

## Algorithm

1. Initialize the Tic-Tac-Toe board.
2. Check terminal states:

   * AI wins
   * Human wins
   * Draw
3. Generate all possible moves.
4. Recursively evaluate each move using Minimax.
5. Select the move with the highest score.
6. Repeat until the game ends.

## Features

* Human vs AI gameplay
* Complete Minimax search
* Optimal move selection
* Draw detection
* Win/Loss evaluation

## Result

The AI successfully selects the optimal move using the Minimax Algorithm and never loses if implemented correctly.

---

# Assignment 2: Alpha-Beta Pruning Visualization

## Objective

To implement Alpha-Beta Pruning and visualize the search tree using Graphviz.

## Theory

Alpha-Beta Pruning is an optimization of the Minimax Algorithm.

It reduces the number of nodes evaluated by eliminating branches that cannot influence the final decision.

### Alpha (α)

Represents the best value that the maximizing player can guarantee.

### Beta (β)

Represents the best value that the minimizing player can guarantee.

### Pruning Condition

Pruning occurs when:

β ≤ α

At this point, further exploration of that branch is unnecessary.

## Algorithm

1. Start from the root node.
2. Recursively evaluate child nodes.
3. Update Alpha and Beta values.
4. Apply pruning whenever β ≤ α.
5. Record pruned branches.
6. Generate a graphical representation using Graphviz.

## Features

* Alpha-Beta Pruning implementation
* Tree visualization
* MAX and MIN node distinction
* Pruned branch highlighting
* Optimal value computation

## Output

The generated graph contains:

* MAX nodes
* MIN nodes
* Leaf values
* Alpha and Beta values
* Pruned branches

## Result

The algorithm successfully reduces the number of explored nodes while producing the same optimal result as Minimax.

---

# Assignment 3: Hidden Markov Model Using Viterbi Algorithm

## Objective

To implement the Viterbi Algorithm for determining the most probable sequence of hidden states in a Hidden Markov Model (HMM).

## Theory

A Hidden Markov Model consists of:

1. Hidden States
2. Observable Events
3. Transition Probabilities
4. Emission Probabilities

The Viterbi Algorithm is a dynamic programming approach that computes the most likely sequence of hidden states that generated a given sequence of observations.

### Components

#### Hidden States

* Sunny
* Rainy

#### Observable Events

* Walk
* Shop
* Clean

#### Transition Matrix

Represents probabilities of moving from one hidden state to another.

#### Emission Matrix

Represents probabilities of observing a particular event from a hidden state.

## Algorithm

### Initialization

Compute initial probabilities:

V(i,0) = π(i) × B(i,O₀)

### Recursion

Compute:

V(j,t) = max[V(i,t−1) × A(i,j)] × B(j,Oₜ)

### Backtracking

Trace the path with maximum probability to determine the optimal hidden state sequence.

## Features

* Hidden Markov Model implementation
* Viterbi dynamic programming
* Probability matrix generation
* State sequence prediction
* Probability visualization using Matplotlib

## Output

The program displays:

* Observation sequence
* Predicted hidden state sequence
* Viterbi probability matrix
* Probability graph

## Result

The Viterbi Algorithm successfully predicts the most probable hidden state sequence corresponding to the observed events.

---

# Software Requirements

* Python 3.x
* NumPy
* Matplotlib
* Graphviz

## Installation

Install required Python packages:

pip install numpy matplotlib graphviz

Install Graphviz Software:

https://graphviz.org/download/

---

# Conclusion

This assignment demonstrates three fundamental Artificial Intelligence techniques:

1. Minimax Algorithm for adversarial search.
2. Alpha-Beta Pruning for search optimization.
3. Viterbi Algorithm for probabilistic sequence prediction in Hidden Markov Models.

These algorithms are widely used in game playing, decision-making systems, natural language processing, speech recognition, robotics, and probabilistic reasoning.
