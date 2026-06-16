import numpy as np
import matplotlib.pyplot as plt


def viterbi(obs_seq, states, start_p, trans_p, emit_p):

    num_states = len(states)
    num_obs = len(obs_seq)

    viterbi_matrix = np.zeros((num_states, num_obs))
    path_tracker = np.zeros((num_states, num_obs), dtype=int)

    # Initialization
    first_obs = obs_seq[0]
    viterbi_matrix[:, 0] = start_p * emit_p[:, first_obs]

    # Recursion
    for t in range(1, num_obs):

        current_obs = obs_seq[t]

        for current_state in range(num_states):

            transition_probs = (
                viterbi_matrix[:, t - 1]
                * trans_p[:, current_state]
                * emit_p[current_state, current_obs]
            )

            viterbi_matrix[current_state, t] = np.max(transition_probs)
            path_tracker[current_state, t] = np.argmax(transition_probs)

    # Backtracking
    best_path = np.zeros(num_obs, dtype=int)

    best_path[-1] = np.argmax(viterbi_matrix[:, -1])

    for t in range(num_obs - 2, -1, -1):
        best_path[t] = path_tracker[best_path[t + 1], t + 1]

    optimal_state_sequence = [states[i] for i in best_path]

    return optimal_state_sequence, viterbi_matrix


def visualize_probabilities(viterbi_matrix,
                            states,
                            observations,
                            obs_labels):

    time_steps = range(len(observations))

    plt.figure(figsize=(10, 6))

    for i, state in enumerate(states):

        plt.plot(
            time_steps,
            viterbi_matrix[i, :],
            marker='o',
            label=state
        )

    plt.title("Viterbi State Probabilities")
    plt.xlabel("Time Step")
    plt.ylabel("Probability")

    plt.xticks(
        time_steps,
        [
            f"T{t}\n({obs_labels[obs]})"
            for t, obs in enumerate(observations)
        ]
    )

    plt.legend()
    plt.grid(True)

    plt.tight_layout()

    output_filename = "hmm_probability_plot.png"

    plt.savefig(output_filename)

    print(f"\nGraph saved as: {output_filename}")

    plt.close()


def main():

    # Hidden states
    hidden_states = [
        "Sunny",
        "Rainy"
    ]

    # Observable events
    observable_events = [
        "Walk",
        "Shop",
        "Clean"
    ]

    # Initial probabilities
    start_probabilities = np.array([
        0.8,  # Sunny
        0.2   # Rainy
    ])

    # Transition matrix
    transition_matrix = np.array([
        [0.7, 0.3],  # Sunny -> Sunny, Rainy
        [0.4, 0.6]   # Rainy -> Sunny, Rainy
    ])

    # Emission matrix
    emission_matrix = np.array([
        [0.6, 0.3, 0.1],  # Sunny
        [0.1, 0.4, 0.5]   # Rainy
    ])

    # Observation sequence
    # Walk -> Shop -> Clean -> Walk -> Shop
    obs_sequence = [0, 1, 2, 0, 1]

    predicted_states, prob_matrix = viterbi(
        obs_sequence,
        hidden_states,
        start_probabilities,
        transition_matrix,
        emission_matrix
    )

    print("\nHIDDEN MARKOV MODEL - VITERBI ALGORITHM")
    print("-" * 60)

    print(
        f"{'Time':<10}"
        f"{'Observation':<15}"
        f"{'Predicted State':<15}"
    )

    print("-" * 60)

    for t in range(len(obs_sequence)):

        observation = observable_events[obs_sequence[t]]

        print(
            f"{t:<10}"
            f"{observation:<15}"
            f"{predicted_states[t]:<15}"
        )

    print("-" * 60)

    print("\nOptimal State Sequence:")
    print(" -> ".join(predicted_states))

    final_probability = np.max(prob_matrix[:, -1])

    print(
        f"\nProbability of Optimal Sequence: "
        f"{final_probability:.8f}"
    )

    print("\nViterbi Probability Matrix:")
    print(prob_matrix)

    visualize_probabilities(
        prob_matrix,
        hidden_states,
        obs_sequence,
        observable_events
    )


if __name__ == "__main__":
    main()