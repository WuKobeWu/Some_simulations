import lib.mrt_poison as mrt_poison
import math

def main():
    print("Hello from some-simulations!")


if __name__ == "__main__":
    # initialize the parameters
    n = 8
    n_poison = 4
    n_gas = 5
    n_simulation = int(math.pow(10, 5))
    theory = mrt_poison.MRTPOSION_THRORY(n, n_poison, n_gas)
    sim = mrt_poison.MRTPOSION_SIM(n, n_poison, n_gas)

    # print the result
    sim_result = sim.simulation_mrt(n_simulation)
    theory_result_float = theory.theoretical_mrt_float() 
    theory_result_fraction = theory.theoretical_mrt_fraction()
    print(f"Simulation the mrt with {n_simulation} times: ")
    print(sim_result)
    print("theoritical value of mrt is ")
    print(f"{theory_result_fraction} = {theory_result_float}")
    print("difference between simulation and theoretical value: ")
    diff = sim_result - theory_result_float 
    print(f"{diff:.6e}")
    print("percentage of difference: ")
    ratio = diff / theory_result_float
    print(f"{round(ratio, 6) * 100}%")
