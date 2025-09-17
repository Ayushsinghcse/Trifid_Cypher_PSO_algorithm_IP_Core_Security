import math

from generating_constrains import main
import heapq
import random

import time

def read_file(s):
    with open(s) as file:
        fir_dfg = []
        for line in file:
            line = line.strip()
            if line:  # skip empty lines
                parts = [p.strip() for p in line.split(",")]
                fir_dfg.append(parts)
    return fir_dfg



def readPdf(file):
    minadder, minmulti,minsub = 1,1,1                                                    #r1min r2min  
    maxadder, maxmulti,maxsub = 0,0,0                                                         #initialized with 0
    arAdder,arMulti,arSub, arRegister, delayAdder, delayMulti,delaySub = 0,0,0,0,0,0,0                 #initialized with 0
    
    # print(file)
    for i in file:
        # print(i,i[-1])
        if len(i)!=0:
            if i[0] == 'adder(16)' and maxadder<int(i[-1]):
                maxadder = int(i[-1])
                arAdder = eval(i[2][:-2])
                delayAdder = eval(i[3][:-2])
            elif i[0] == 'multiplier(16)' and maxmulti<int(i[-1]):
                maxmulti = int(i[-1])
                arMulti = eval(i[2][:-2])
                delayMulti = eval(i[3][:-2])
            elif i[0]== 'subtractor(16)' and maxsub<int(i[-1]):
                maxsub=int(i[-1])
                arSub=eval(i[2][:-2])
                delaySub=eval(i[3][:-2])
            elif i[0].find("register") != -1:
                arRegister = eval(i[1][:-2])
    # print(arAdder,arMulti, arRegister, delayAdder, delayMulti)

    return maxadder,maxmulti
  
def apply_custom_rounding(value):
    if value == 0:
        return 1
    
    rounded_value = math.floor(value) if (value - math.floor(value)) < 0.5 else math.ceil(value)
    
    # Ensure the result is at least 1, if it was not 0 initially
    return int(rounded_value) if rounded_value > 0 else 1


def firefly_algorithm(fireflies,signature, iBounds, jBounds,operation_file,hardware_file,startTime, max_generations=50, alpha=0.5, beta0=1, gamma=0.1):
    
    ith_lower_bound, ith_upper_bound = iBounds
    jth_lower_bound, jth_upper_bound = jBounds
    
    # The fixed random value as per your request
    fixed_rand_value = 1.5-(0.5)

    best_cost = float('inf')
    best_firefly_coordinate = None
    best_values_history = []

    itr = 1
    timeManaging = [time.time()-startTime]
    for gen in range(max_generations):
        print(f"\nIteration {itr}")
        itr+=1
        current_brightness = []
        for i_coord, j_coord in fireflies:
            # print(i_coord,j_coord)
            cost, latency, area = main(hardware_file, operation_file,signature, {'adder': i_coord, 'multiplier': j_coord})
            current_brightness.append((cost, latency, area))
        
        sorted_fireflies = sorted(zip(fireflies, current_brightness), key=lambda x: x[1][0])
        
        updated_fireflies = []


        found = False
        for i in range(len(sorted_fireflies)):
            firefly_i_coord, bright_i = sorted_fireflies[i]
            
            for j in range(len(sorted_fireflies)):
                firefly_j_coord, bright_j = sorted_fireflies[j]
                
                if bright_j[0] < bright_i[0]:
                    dist_sq = (firefly_j_coord[0] - firefly_i_coord[0])**2 + (firefly_j_coord[1] - firefly_i_coord[1])**2
                    r = math.sqrt(dist_sq)
                    beta = beta0 * math.exp(-gamma * r**2)
                    
                    # Update coordinates using the fixed random value
                    new_i_coord = firefly_i_coord[0] + beta * (firefly_j_coord[0] - firefly_i_coord[0]) + alpha * fixed_rand_value
                    new_j_coord = firefly_i_coord[1] + beta * (firefly_j_coord[1] - firefly_i_coord[1]) + alpha * fixed_rand_value

                    new_i_coord = apply_custom_rounding(new_i_coord)
                    new_j_coord = apply_custom_rounding(new_j_coord)

                    new_i_coord = max(ith_lower_bound, min(new_i_coord, ith_upper_bound))
                    new_j_coord = max(jth_lower_bound, min(new_j_coord, jth_upper_bound))

                    # print("current new ", new_i_coord,new_j_coord)

                    updated_fireflies.append((new_i_coord, new_j_coord))
                else:
                    ith,jth = firefly_i_coord
                    new_i_coord = apply_custom_rounding(ith)
                    new_j_coord = apply_custom_rounding(jth)

                    new_i_coord = max(ith_lower_bound, min(new_i_coord, ith_upper_bound))
                    new_j_coord = max(jth_lower_bound, min(new_j_coord, jth_upper_bound))
                    updated_fireflies.append((new_i_coord,new_j_coord))

        fireflies = list(set(updated_fireflies))
        
        if fireflies:
            brightest_coord = sorted_fireflies[0][0]
            new_firefly = (
                brightest_coord[0] + alpha * fixed_rand_value,
                brightest_coord[1] + alpha * fixed_rand_value
            )
            new_firefly = (
                max(ith_lower_bound, min(apply_custom_rounding(new_firefly[0]), ith_upper_bound)),
                max(jth_lower_bound, min(apply_custom_rounding(new_firefly[1]), jth_upper_bound))
            )
            fireflies.append(new_firefly)

        if sorted_fireflies:
            current_best_cost = sorted_fireflies[0][1][0]
            print("this is current best cost: ",current_best_cost)
            best_values_history.append(current_best_cost)
            
            if current_best_cost < best_cost:
                best_cost = current_best_cost
                best_firefly_coordinate = sorted_fireflies[0][0]

        # print(f"Generation {gen+1}: Population size = {len(fireflies)}, Current best cost = {best_cost:.4f}")
        eTime = time.time()
        # timeManaging.append(eTime-startTime)
        print(eTime)
        if gen >= 9:
            last_10_values = best_values_history[-10:]
            if len(set(last_10_values)) == 1:
                found=True
                print(f"\nStopping condition met: Best value has not changed for the last 10 generations.  iteration: {itr}")
                break
        timeManaging.append(eTime-startTime)
        

    if found:
        print(len(timeManaging))
        print("Convergence Time if converges before 50th :", timeManaging[-10])
        print(timeManaging)
    else:
        print("convergence after 50: ", timeManaging[-1])
    return best_firefly_coordinate, best_cost





def FA_DES(signature,startTime):
    # signature = "0101010101010000011111101010101010100"  #random

    #"C:\lab\HwVisualizer\Inputs\DFG\DCT_8pt_bechmark.txt"
    #"C:\lab\HwVisualizer\Inputs\DFG_LIBRARY\DCT_8pt_lib.txt"

    operation_file = "C:/Users/ayush/Downloads/sharpening_single.txt"
    hardware_file = "C:/Users/ayush/Downloads/sharpening_single_lib.txt"

    file = read_file(hardware_file)
    mxAdder, mxMultiplier = readPdf(file)
    # print(mxAdder,mxMultiplier)
    mnAdder, mnMultiplier = 1,1 

    avgAdder, avgMultiplier = math.floor((mxAdder+mnAdder)/2), math.floor((mxMultiplier+mnMultiplier)/2)   


    

    # mapp = {(cst1,latency1,Area1):(mxAdder,mxMultiplier), (cst2,latency2,Area2):(mnAdder,mnMultiplier),
    #         (cst3,latency3,Area3):(avgAdder,avgMultiplier)}
    minimumCst = [(mnAdder,mnMultiplier),(mxAdder,mxMultiplier),(avgAdder,avgMultiplier)]
    
    mul,best_cst=firefly_algorithm(minimumCst,signature,(mnAdder,mxAdder),(mnMultiplier,mxMultiplier),hardware_file,operation_file,startTime)
    
    print(mul,best_cst)

    endTime1 = time.time()

    print("exploration Time1: ", endTime1-startTime)



if __name__ == "__main__":
    FA_DES()
