import random

class environment :
    def __init__(self) :
        self.n_state = 10*21
        self.n_action = 2


    def init_game(self) :
        """
        Permet d'initialiser le jeu avec un état de départ
        Arguments : None
        Retour : State de départ
        """

        dealer_card, _ = self.draw_card(True) 
        player_card, _ = self.draw_card(True)
        return (dealer_card, player_card)
    
    def draw_card(self, black_only = False) :
        """
        Permet de tirer une carte et une couleur au hasard. 
        Arguments : bool black_only (facultatif) : Est-ce qu'on force un tirage de carte noire ?
        Retour : entier carte entre 1 et 10, et couleur noire = 1 et rouge = -1
        """

        carte = random.randint(1,10)
        if black_only : 
            couleur = 1
        else :
            couleur = random.choice([1,1,-1])
        return carte, couleur
    

    def step(self, state, action) :

        dealer, player = state
        terminal = False
        reward = 0


        if action == "hit" :
            carte, couleur = self.draw_card()
            player += couleur*carte
            if player > 21 or player < 1 :
                terminal = True
                reward = -1
        
        if action == "stick" :
            while dealer < 17 and 1 <= dealer <= 21 :
                carte, couleur = self.draw_card()
                dealer += couleur*carte
            if dealer > 21 or dealer < 1 :
                terminal = True
                reward = +1
            else : 
                terminal = True
                if dealer == player :
                    reward = 0
                elif dealer > player :
                    reward = -1
                else :
                    reward = +1
        
        return (dealer, player), reward, terminal


if __name__ == "__main__" :
    env = environment()
    state = env.init_game()
    next_state, reward, terminal = env.step(state, action="stick")
    print(next_state, reward, terminal)