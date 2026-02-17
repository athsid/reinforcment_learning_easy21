import numpy as np
from question1 import *
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D


N0 = 100 
Q = {}    # Valeurs (s, a)
N_s = {}  # Nombre de visites de l'état s
N_sa = {} # Nombre de visites de l'action a dans l'état s

for d in range(1, 11):
    for p in range(1, 22):
        s = (d, p)
        N_s[s] = 0
        for a in ["hit", "stick"]:
            Q[(s, a)] = 0.0
            N_sa[(s, a)] = 0

V = {0.0 for d in range(1, 11) for p in range(1, 22)}

def generate_episode(env : environment) :
    state = env.init_game()
    episodes = []
    done = False

    while not done :

        #calculer epsilon :
        n_s = N_s[state]
        epsilon = N0/(N0+n_s)

        #choisir action (epsilon-greedy)
        if(random.random())<epsilon:
            action = random.choice(["hit", "stick"])
        else:
            action = "hit" if Q[(state, "hit")] >= Q[(state, "stick")] else "stick"

        #step
        next_state, reward, done = env.step(state, action)
        episodes.append((state, action, reward))
        state = next_state

    return episodes

def monte_carlo_control(env, num_episodes = 500000) :
    for i in range(num_episodes) :
        episode = generate_episode(env)
        G = episode[-1][2]
        for s, a, r in episode :
            N_s[s] += 1
            N_sa[(s,a)] += 1

            alpha = 1/N_sa[(s, a)]
            Q[(s, a)] += alpha * (G-Q[(s, a)])


if __name__ == "__main__":
    env = environment()
    # Augmenter pour une meilleure convergence
    monte_carlo_control(env, num_episodes=500000)

    #données pour le graphique
    dealer_range = np.arange(1, 11)
    player_range = np.arange(1, 22)
    X, Y = np.meshgrid(dealer_range, player_range)
    
    # Calculer V*(s) = max_a Q(s, a) pour chaque état
    Z = np.zeros((21, 10))
    for i, p in enumerate(player_range):
        for j, d in enumerate(dealer_range):
            s = (d, p)
            Z[i, j] = max(Q[(s, "hit")], Q[(s, "stick")])

    # Affichage 3D
    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection='3d')
    surf = ax.plot_surface(X, Y, Z, cmap='viridis', edgecolor='none')
    
    ax.set_xlabel('Carte du Croupier')
    ax.set_ylabel('Somme du Joueur')
    ax.set_zlabel('Valeur V*')
    ax.set_title('Fonction de Valeur Optimale Easy21 (Monte-Carlo)')
    fig.colorbar(surf, shrink=0.5, aspect=5)
    
    plt.show()
