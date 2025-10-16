import random
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random

class MH:
    def __init__(self, n_trials = 0, n_sw = 0, sw_w_n = 0, sw_w = [], st_w_n = 0, st_w = []) -> None:
        self.n_doors = 3
        self.n_trials = n_trials        # num trials
        self.n_sw = n_sw                # num switches
        self.sw_w_n = sw_w_n            # num switches & wins
        self.sw_w = sw_w                # array holding switch & win freq
        self.st_w_n = st_w_n            # num stays & wins
        self.st_w = st_w                # array of stay & win freq
    
    def __str__(self) -> str:
        return f'MH problem\n  n_doors = 3\n  n_trials = {self.n_trials}\n  n_sw = {self.n_sw}\n  sw_w_n = {self.sw_w_n}\n  sw_w [{self.n_trials}] = {self.sw_w}...\n  st_w_n = {self.st_w_n}\n  st_w [{self.n_trials}] = {self.st_w}...'
    
    def trial(self, verbose=True):
        correct = random.randint(1,3)
        chosen = random.randint(1,3)
        switched = random.choice([True, False])
        sw_d = random.choice([door for door in range(1, 4) if door != chosen and door != correct])

        self.update(switched, chosen, correct, sw_d)

    
    def update(self, switched, chosen, correct, sw_d):
        self.n_trials += 1

        if switched:
            self.n_sw += 1
            if sw_d == correct:
                self.sw_w_n += 1
        else:
            if chosen == correct:
                self.st_w_n += 1
        
        self.sw_w += [(self.sw_w_n / self.n_sw) if self.n_sw != 0 else 0.0]
        self.st_w += [(self.st_w_n / (self.n_trials - self.n_sw)) if self.n_trials - self.n_sw != 0 else 0.0]

        # sw_w_freq = self.sw_w_n / self.n_sw if self.n_sw != 0 else 0
        # if len(self.sw_w) < self.n_trials:
        #     self.sw_w.append(sw_w_freq)
        # else:
        #     self.sw_w[-1] = sw_w_freq

        # # Update stay and win frequency
        # st_w_freq = self.st_w_n / (self.n_trials - self.n_sw) if (self.n_trials - self.n_sw) != 0 else 0
        # if len(self.st_w) < self.n_trials:
        #     self.st_w.append(st_w_freq)
        # else:
        #     self.st_w[-1] = st_w_freq
            
        print(self)
    

    def experiment(self, nt=10):
        for i in range(nt):
            self.trial(verbose=True)

    def plot(self):
        x = np.arange(1, self.n_trials + 1)
        plt.plot(x, self.sw_w, color='r', label='switch')
        plt.plot(x, self.st_w, color='b', label='no switch')
        plt.xlabel('n')
        plt.ylabel('prob')
        plt.legend()
        plt.grid(True)
        plt.savefig(f'mh_{self.n_trials}.png')


    def animate_plot(self):
        x = np.arange(1, self.n_trials + 1)

        def animate(frames):
            plt.plot(x, self.sw_w[:frames], color='r', label='switch')
            plt.plot(x, self.st_w[:frames], color='b', label='no switch')
            plt.xlabel('n')
            plt.ylabel('prob')
            plt.legend()
            plt.grid(True)


        fig, ax = plt.subplots()
        ani = FuncAnimation(fig, animate, frames=self.n_trials, interval=30, repeat=False)
        plt.show()
        plt.savefig(f'mh_{self.n_trials}.png')

                    
    
if __name__ == "__main__":
    random.seed(42)
    mh = MH()
    print(mh)

    # mh.trial()
    # print(mh)
    # mh.trial()
    # print(mh)
    # mh.trial()
    # print(mh)
    mh.experiment(1000)
    print(mh)

    mh.plot()

    mh.animate_plot()
