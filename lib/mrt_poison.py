import random
import math
from tqdm import tqdm
from fractions import Fraction

class MRTPOSION_SIM:
    def __init__(self, length:int, n_poison:int, n_gas:int):
        if n_poison > length or n_gas > length or n_poison < 0 or n_gas < 0:
            raise ValueError("n poison and n gas must be greater than 0 and less than length")
        if n_poison > n_gas:
            raise ValueError("n poison must be less than n gas")
        self.length = length
        self.n_poison = n_poison
        self.n_gas = n_gas

    def _random_set (self, length:int, number_selected:int) -> set[int]:
        '''
        Generate a random set of integers of length length and number_selected.
        '''
        return set(random.sample(range(length), number_selected))

    def _surviving_mrt (self) -> bool:
        '''
        Generate 2 random set for poison and gas.
        check if set_gas contains set_poison 
        '''
        set_poison = self._random_set(self.length, self.n_poison)
        set_gas = self._random_set(self.length, self.n_gas)
        if set_gas >= set_poison:
            return True
        else:
            return False

    def simulation_mrt (self, n_simulation:int) -> float:
        '''
        Simulation the mrt with n_simulation times.
        '''
        n_survived = 0
        for _ in tqdm(range(n_simulation), desc="sim"):
            n_survived += self._surviving_mrt()
        return n_survived/n_simulation

class MRTPOSION_THRORY:
    def __init__(self, length:int, n_poison:int, n_gas:int):
        self.length = length
        self.n_poison = n_poison
        self.n_gas = n_gas

        # calculate n of situation
        self.total_situation = math.comb(self.length, self.n_poison)
        self.success_situation = math.comb(self.n_gas, self.n_poison)
    
    def theoretical_mrt_float (self) -> float:
        '''
        Theoretical the mrt.
        '''
        return self.success_situation / self.total_situation

    def theoretical_mrt_fraction(self) -> Fraction:
        '''
        Theoretical the mrt in fraction
        '''
        return Fraction(self.success_situation, self.total_situation)