import time
import csv
import random 
import sys 
import copy
import math 
import numpy as np 
import pandas as pd 
import networkx as nx 
from tabulate import tabulate 
from tkinter import * 
import matplotlib.pyplot as plt


def application(file):
    minadder, minmulti,minsub = 1,1,1                                                    #r1min r2min  
    maxadder, maxmulti,maxsub = 0,0,0                                                         #initialized with 0
    arAdder,arMulti,arSub, arRegister, delayAdder, delayMulti,delaySub = 0,0,0,0,0,0,0                 #initialized with 0
    for i in file:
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
    #print(arAdder,arMulti, arRegister, delayAdder, delayMulti)
    return (minadder, minmulti,minsub, maxadder, maxmulti,maxsub, arAdder,arMulti,arSub, arRegister, delayAdder,delaySub, delayMulti)

class Node:
    def __init__(self, s):
        self.operator = s[0]
        self.operand_1 = int(s[1])
        self.operand_2 = int(s[2])
        self.id = int(s[3])
        self.control_step = None

def read_file(s):
    file = open(s)
    fir = file.read()
    file.close()
    fir_dfg = ""
    for i in fir:
        if i != '\n':
            fir_dfg += i
    fir_dfg = fir_dfg.split(",")
    return fir_dfg

# def read_file(s):
#     with open(s) as file:
#         fir_dfg = []
#         for line in file:
#             line = line.strip()
#             if line:  # skip empty lines
#                 parts = [p.strip() for p in line.split(",")]
#                 fir_dfg.append(parts)
#     return fir_dfg

def resource_constraint(sign, resources):
    list_of_nodes = []
    for i in range(int(len(sign)/4)):
        # print(sign[i*4:i*4+4])
        list_of_nodes.append(Node(sign[i*4:i*4+4]))
    operators = {}
    for i in list_of_nodes:
        operators[i.operator] = None
    for i in operators:
        if i == '+':
            operators[i] = resources[0]
        if i == '*':
            operators[i] = resources[1]
        if i=='-':
            operators[i]=resources[2]
    return operators, list_of_nodes

def scheduling(operators, list_of_nodes):
    c_oper = {}
    t_op = {}
    count = len(list_of_nodes)
    #print("count",count)
    for i in range(count):
        t_oper = {}
        for j in operators:
            t_oper[j] = operators[j]
        t_op[i] = t_oper
    for i in operators:
        c_oper[i] = 1
    # print(t_op)
    #print(c_oper)
    t_oper = {}
    for i in operators:
        t_oper[i] = operators[i]
    #print(t_oper)
    for node in list_of_nodes:
        if node.operand_1 == 0 and node.operand_2 == 0:
            if t_oper[node.operator] == 0:
                c_oper[node.operator] += 1
                t_oper[node.operator] = operators[node.operator]
            node.control_step = c_oper[node.operator]
            t_oper[node.operator] -= 1
            t_op[node.control_step-1][node.operator] -= 1
            count -= 1
            #print(node.operator," ",node.id," ",node.control_step)
    #print(t_oper)
    #print(c_oper)
    #print(t_op)
    #print(count)
    while count != 0:
        for node in list_of_nodes:
            if node.control_step == None:
                if node.operand_1 == 0 and node.operand_2 != 0:
                    if list_of_nodes[node.operand_2 - 1].control_step != None:
                        max_c = max(0, list_of_nodes[node.operand_2 - 1].control_step)
                        #if t_oper[node.operator] == 0:
                        #    c_oper[node.operator] += 1
                        #    t_oper[node.operator] = operators[node.operator]
                        while((t_op[max_c][node.operator]) == 0) :
                            max_c += 1
                        if (((1 + max_c) > c_oper[node.operator]) or (t_op[max_c][node.operator]) != 0):
                                c_oper[node.operator] = 1 + max_c
                                t_oper[node.operator] = t_op[max_c][node.operator]
                                node.control_step = c_oper[node.operator]
                        node.control_step = c_oper[node.operator]
                        t_oper[node.operator] -= 1
                        t_op[node.control_step-1][node.operator] -= 1
                        count -= 1
                        #print(node.operator," ",node.id," ",node.control_step)
                elif node.operand_1 != 0 and node.operand_2 == 0:
                    if list_of_nodes[node.operand_1 - 1].control_step != None:
                        max_c = max(0, list_of_nodes[node.operand_1 - 1].control_step)
                        #if t_oper[node.operator] == 0:
                        #    c_oper[node.operator] += 1
                        #    t_oper[node.operator] = operators[node.operator]
                        while((t_op[max_c][node.operator]) == 0) :
                            max_c += 1
                        if (((1 + max_c) > c_oper[node.operator]) or (t_op[max_c][node.operator]) != 0):
                                c_oper[node.operator] = 1 + max_c
                                t_oper[node.operator] = t_op[max_c][node.operator]
                                node.control_step = c_oper[node.operator]
                        node.control_step = c_oper[node.operator]
                        t_oper[node.operator] -= 1
                        t_op[node.control_step-1][node.operator] -= 1
                        count -= 1
                        #print(node.operator," ",node.id," ",node.control_step)
                else:
                    if list_of_nodes[node.operand_1 - 1].control_step != None and list_of_nodes[node.operand_2 - 1].control_step != None:
                        max_c = max(list_of_nodes[node.operand_1 - 1].control_step, list_of_nodes[node.operand_2 - 1].control_step)
                        #if t_oper[node.operator] == 0:
                        #    c_oper[node.operator] += 1
                        #    t_oper[node.operator] = operators[node.operator]
                        while((t_op[max_c][node.operator]) == 0) :
                            max_c += 1
                        if (((1 + max_c) > c_oper[node.operator]) or (t_op[max_c][node.operator]) != 0):
                                c_oper[node.operator] = 1 + max_c
                                t_oper[node.operator] = t_op[max_c][node.operator]
                                node.control_step = c_oper[node.operator]
                        node.control_step = c_oper[node.operator]
                        t_oper[node.operator] -= 1
                        t_op[node.control_step-1][node.operator] -= 1
                        count -= 1
                        #print(node.operator," ",node.id," ",node.control_step)
                #print(t_oper)
                #print(c_oper)
    max_con = 0
    for i in list_of_nodes:
        if i.control_step > max_con:
            max_con = i.control_step
    return list_of_nodes, max_con 


def register_allocation(list_of_nodes, max_con):
    graph_node = {}
    registers = {}
    node_c = {}
    counter = 0
    node_c[0] = 0
    for node in list_of_nodes:
        node_c[node.id] = node.control_step
    for i in list_of_nodes:
        if i.operand_1 == 0 and i.operand_2 == 0:
            graph_node[counter] = []
            registers[counter] = []
            graph_node[counter].append(0)
            registers[counter].append(0)
            registers[counter].append(0)
            counter += 1
    for i in list_of_nodes:
        if i.operand_1 == 0 and i.operand_2 == 0:
            graph_node[counter] = []
            registers[counter] = []
            graph_node[counter].append(0)
            registers[counter].append(0)
            registers[counter].append(0)
            counter += 1
    for i in list_of_nodes:
        if i.operand_1 == 0 and i.operand_2 != 0 or i.operand_1 != 0 and i.operand_2 == 0:
            graph_node[counter] = []
            registers[counter] = []
            graph_node[counter].append(0)
            registers[counter].append(i.operand_1)
            registers[counter].append(i.operand_2)
            counter += 1
            
    temp = counter - 1
    for i in list_of_nodes:
        graph_node[counter] = []
        registers[counter] = []
        graph_node[counter].append(i.control_step)
        if i.operand_1 != 0:
            registers[counter].append(i.operand_1+temp)
        else:
            registers[counter].append(i.id-1)
        if i.operand_2 != 0:
            registers[counter].append(i.operand_2+temp)
        else:
            registers[counter].append(i.id-1)
        for j in range(node_c[i.operand_1], i.control_step):
            if i.operand_1 != 0:    
                graph_node[i.operand_1+temp].append(j)
                graph_node[i.operand_1+temp] = list(set(graph_node[i.operand_1+temp]))
            else:
                graph_node[i.id-1].append(j)
                graph_node[i.id-1] = list(set(graph_node[i.id-1]))
        for j in range(node_c[i.operand_2], i.control_step):
            if i.operand_2 != 0:    
                graph_node[i.operand_2+temp].append(j)
                graph_node[i.operand_2+temp] = list(set(graph_node[i.operand_2+temp]))
            else:
                graph_node[i.id-1].append(j)
                graph_node[i.id-1] = list(set(graph_node[i.id-1]))
        counter += 1
    graph_node
    graph_node_c = {}
    for i in range(max_con+1):
        graph_node_c[i] = []
        for j in graph_node:
            if i in graph_node[j]:
                graph_node_c[i].append(j)
                
    graph_nodes = {}
    for i in range(len(graph_node)):
        graph_nodes[i] = []
        for j in range(len(graph_node)):
            if i!=j:
                if len(set(graph_node[j]).intersection(set(graph_node[i])))>0:
                    graph_nodes[i].append(j)
    edges = []
    for i in graph_nodes:
        for j in graph_nodes[i]:
            edges.append((i,j))
   
    return edges, graph_node_c, graph_nodes, temp, registers

def register_coloring(graph_nodes):
    res = [-1 for x in range(len(graph_nodes))]
    available = [False for x in range(len(graph_nodes))]
    cn = 0
    for each_node in graph_nodes:
        for adj_node in graph_nodes[each_node]:
            if res[adj_node] != -1:
                available[res[adj_node]] = True
    
        cr = 0
        for no in range(len(available)):
            if available[no] == False:
                cr = no
                break
        res[each_node] = cr
        cn = max(cn,cr+1)
    
        for adj_node in graph_nodes[each_node]:
            if res[adj_node] != -1:
                available[res[adj_node]] = False
    return cn, res

def register_recoloring(cn, register_c, graph_nodes, graph_node_c, temp, registers):
    register_c = [-1 for i in range(len(graph_nodes))]
    for cycle in graph_node_c:
        cc = 0
        cl = []
        if cycle == 0:
            for i in range(temp+1):
                register_c[i] = cc
                cc += 1
            continue
        for reg in graph_node_c[cycle]:
            if register_c[reg] == -1:
                if register_c[min(registers[reg])] not in cl:
                    register_c[reg] = register_c[min([register_c[each] for each in registers[reg] ])]
                    cl.append(register_c[min([register_c[each] for each in registers[reg] ])])
                else:
                    k = register_c[min(registers[reg])]
                    while k not in cl:
                        k += 1
                        if k == cn:
                            k /= cn
                    register_c[reg] = k
                    cl.append(k)
   
    return register_c

def find_max1_max_0(register_c):
    n_e = int(len(register_c)/2) + 1
    n_o = len(register_c) - n_e 
    max_0 = int((n_e*(n_e-1))/2)
    max_1 = int((n_o*(n_o-1))/2)
   
    return max_0, max_1

def no_of_digits(max_0, max_1, digital_template):
    total_count = max_0 + max_1
    point_count = 0
    for i in range(total_count):
        if i <len(digital_template) and digital_template[i] == '.':
            point_count += 1
    total_count += point_count
    
    return total_count, point_count

def final_count(max_1,max_0,total_count, digital_template):
    no_of_zeros = 0
    no_of_ones = 0
    for i in range(total_count):
        if i< len(digital_template) and digital_template[i] == '1':
            no_of_ones += 1
        elif i < len(digital_template) and digital_template[i] == '0':
            no_of_zeros += 1
    #print(no_of_ones, no_of_zeros, point_count)
    ones = min(no_of_ones, max_1)
    zeros = min(no_of_zeros, max_0)
    
    return ones, zeros

def adding_edges(register_c, ones, zeros, graph_nodes, point_count,zRule,oRule):
    constraints = []

    def even(count):
        z_count=0
        for i in range(0,len(register_c),2):
            if z_count == count:
                break
            for j in range(i,len(register_c),2):
                if i!=j:
                    graph_nodes[i].append(j)
                    graph_nodes[j].append(i)
                    graph_nodes[j] = list(set(graph_nodes[j]))
                    z_count += 1
                    constraints.append((i,j))
                if z_count == count:
                    break
            graph_nodes[i] = list(set(graph_nodes[i]))
    def odd(count):
        o_count=0
        for i in range(1,len(register_c),2):
            if o_count == count:
                break
            for j in range(i,len(register_c),2):
                if i!=j:
                    graph_nodes[i].append(j)
                    graph_nodes[j].append(i)
                    graph_nodes[j] = list(set(graph_nodes[j]))
                    constraints.append((i,j))
                    o_count += 1
                if o_count == count:
                    break
            graph_nodes[i] = list(set(graph_nodes[i]))
    if zRule==0:
        even(zeros)
    if oRule==0:
        even(ones)
    if zRule==1:
        odd(zeros)
    if oRule==1:
        odd(ones)
    for i in range(1,len(register_c),2):
        #graph_nodes[0].append(i)
        #graph_nodes[i].append(0)
        #graph_nodes[0] = list(set(graph_nodes[0]))
        #graph_nodes[i] = list(set(graph_nodes[i]))
        #constraints.append((0,i))
        #p_count += 1
        edges = []
        for i in graph_nodes:
            for j in graph_nodes[i]:
                edges.append((i,j))
    return edges, constraints, graph_nodes


def constraints(file, file_,  list_of_nodes, maxcon, operators, test= None):
    minadder, minmulti,minsub, maxadder, maxmulti,maxsub, arAdder,arMulti,arSub, arRegister, delayAdder,delaySub, delayMulti = application(file)
  
    mx = {}
    time = 0
    area = 0
    if test == 1:
            s_i = read_file(file_)
            operators, list_of_nodes = resource_constraint(s_i, [maxadder, maxmulti,maxsub])
            # print(maxadder, maxmulti)
            
            list_of_nodes, maxcon = scheduling(operators, list_of_nodes)
    if test == 0:
            s_i = read_file(file_)
            operators, list_of_nodes = resource_constraint(s_i, [minadder, minmulti,minsub])
            
            list_of_nodes, maxcon = scheduling(operators, list_of_nodes)
    test = None
    for k in operators:
        mx[k] = 0
    for i in range(1,maxcon+1):
        resources = {}
        for k in operators:
            resources[k] = 0
        for node in list_of_nodes:
            if node.control_step == i:
                resources[node.operator] += 1
        for k in resources:
            if mx[k] < resources[k]:
                mx[k] = resources[k]
        a = 0
        b = 0
        c=0
        for k in resources:
            if k == '+' and resources[k] != 0:
                a = delayAdder
            if k == '*' and resources[k] != 0:
                b = delayMulti
            if k== '-' and resources[k]!=0:
                c=delaySub
        if a>b:
            time += a
        else:
            time += b
                
    for k in mx:
        if k == '+':
            mx[k] = mx[k]*arAdder
        elif k == '*':
            mx[k] = mx[k]*arMulti
        elif k=='-':
            mx[k]=mx[k]*arSub
    for k in mx:
        area += mx[k]
    return area, time

def table(cn, list_of_nodes, max_con, register_c):
    _, graph_node_c, _, _, _ = register_allocation(list_of_nodes, max_con)
    head = [ chr(i+65) for i in range(cn)]
    mydata = []
    for i in graph_node_c:
        temp = []
        for j in range(int(cn)):
            test = 0
            for k in graph_node_c[i]:
                if register_c[k] == j:
                    temp.append(k)
                    test = 1
            if test == 0:
                temp.append('-')
        mydata.append(temp)
   
    return mydata, head 

def AETP(position, swarm_size, dim, L, U):
    for i in range(swarm_size):
        for j in range(dim):
            while(position[i][j] < L[j]):
                position[i][j] = L[j]
            while (position[i][j] > U[j]):
                position[i][j] = U[j]
    return position

def PVC(velocity, swarm_size, dim, n_vmax, p_vmax):
    for i in range(swarm_size):
        for j in range(dim):
            if n_vmax > velocity[i][j]:
                velocity[i][j] = n_vmax
            if p_vmax < velocity[i][j]:
                velocity[i][j] = p_vmax
    return velocity

def ARM(position, swarm_size, dim):
    for i in range(swarm_size):
        if (i%2==1): # Left Rotation 
            for j in range(dim-1):
                Temp = position[i][j] 
                position[i][j]= position[i][j+1]      #j+1 i.e. dimension-1
                position[i][j+1]= Temp
                
        if(i%2==0):
            X = random.randint(-3,3)
            for j in range(dim):
                position[i][j] = position[i][j] + X #X is a random number between [1,3]   

    return position

aRRegister = 0.7864

def fitness(file, file_ ,list_of_nodes, maxcon, operators, cn, arRegister, max_reg):
    #print("world",operators)
    ATLT = []    
    fitness = 0
    AreaMax_tmr, _ = constraints(file, file_ ,list_of_nodes, maxcon, operators, 1) 
    _, TimeMax_tmr = constraints(file, file_ ,list_of_nodes, maxcon, operators, 0)
    AreaMax_tmr+=cn*aRRegister
    print(AreaMax_tmr, " ", TimeMax_tmr)    
    Area_tmr, Time_tmr = constraints(file, file_ ,list_of_nodes, maxcon, operators)
    Area_tmr+=cn*aRRegister
    # print(Area_tmr, " ", Time_tmr)   
    ATLT.append(Area_tmr)
    ATLT.append(Time_tmr)
    w_1,w_2 = 0.5,0.5
    print("Area_max"," ",AreaMax_tmr)
    fitness += (w_1 * (((Area_tmr)/(AreaMax_tmr))  ) + (w_2 * ((Time_tmr)/TimeMax_tmr)))
    #print(AreaMax_tmr)
    return fitness, ATLT

# def main(path,lib_path,signature,zRule,oRule,entry):
def main(path,lib_path,signature,entry):
    global digital_template
    digital_template=signature
    fit1 = [0]
    ATLT = [[0, 0]]
    rcs = [i for i in entry.values()]
    print("this is new ",rcs)
    file_= path
    s_i = read_file(file_)
    # print(s_i)
    operators, list_of_nodes = resource_constraint(s_i, rcs)

    lib = csv.reader(open(lib_path, 'r'))
    file1 = lib
    # print(file1)
    file = []
    for i in file1:
        file.append(i)

    # print(operators,list_of_nodes)
    list_of_nodes, maxcon = scheduling(operators, list_of_nodes)
    area, time = constraints(file, file_, list_of_nodes, maxcon, operators)
    edges_, graph_node_c, graph_nodes, temp, registers = register_allocation(list_of_nodes, maxcon)
    cn, register_c = register_coloring(graph_nodes)
    print("Register Count ",cn)
    fit1, ATLT  = fitness(file, file_, list_of_nodes, maxcon, operators, cn, aRRegister,len(registers))
    print('Cost =',fit1)
    #mydata1, head1 = table(cn, list_of_nodes, maxcon, register_c)
    # print(cn)
    print(area)
    area += cn*aRRegister

    # print(a)
    print(area, time)

    precst,preArea,preLatency = fit1,area,time
    # return precst,preArea,preLatency
    



    fit2 = [0]
    ATLT1 = [[0, 0]]

    s_i = read_file(file_)
    operators, list_of_nodes = resource_constraint(s_i, rcs)
    list_of_nodes, max_con = scheduling(operators, list_of_nodes)
    area, time = constraints(file, file_, list_of_nodes, maxcon, operators)
    edges, graph_node_c, graph_nodes, temp, registers = register_allocation(list_of_nodes, max_con)
    cn, register_c = register_coloring(graph_nodes)
    register_c = register_recoloring(cn, register_c, graph_nodes, graph_node_c, temp, registers)
    mydata1, head1 = table(cn, list_of_nodes, max_con, register_c)
    max_0, max_1 = find_max1_max_0(register_c)
    total_count, point_count = no_of_digits(max_0, max_1, digital_template)
    ones, zeros = final_count(max_1, max_0,total_count, digital_template)
    #print (ones, zeros)
    zRule=0
    oRule=1
    edges, _ , graph_nodes= adding_edges(register_c, ones, zeros, graph_nodes, point_count,zRule,oRule)
    cn1 , res1 = register_coloring(graph_nodes)
    mydata, head = table(cn1, list_of_nodes, max_con, res1)
    fit2, ATLT1  = fitness(file, file_, list_of_nodes, maxcon, operators, cn1, aRRegister,len(registers))
    print('Cost =', fit2)
    print(cn1)
    print(area)
    area += cn1*aRRegister
    print(area, time)
    postcst,postArea,postLatency = fit2,area,time

    print(precst,preArea,preLatency, " ===> ", postcst,postArea,postLatency)
    return postcst,postArea,postLatency

    # extra_edges= _
    # print(_)
    # print(len(_))
    # return mydata1,mydata,precst,preArea,preLatency,postcst,postArea,postLatency,extra_edges














# signature = """0101001100101010111101111011001000001000001000100010010101111111000100111001100111111001011000110001001111011011010111101010110011011011001101101010111000000010001111001010011010000101111011000100110110110011010100000110000010001111100011001000001010001010101110101111010011011011101100110100100000110000000100011011011011100000001000100110001010111101100110011111000110111100111101011010010111101001011001101010111100000010010101010111111111110100101000011001101010100010110100100101000111100111011011110101001010111110100001001110101100100001011101111111000101001001010000011011110111110011101100111110111011000100111101001001110011110100100001110101010111101011100010001110100110100000011100010011101011001110111111110001010100100111111001100100100111110100110010001010000101111000101110110111011111011010110110111110111110011100100011010001110100001000011010111001010010000011000010011001001100111011100010110010001001011101110011001001000101001000000100110000111101110101011011111000001111100101100011101101001000011111110000001010001101000011111110100110110101001001111101010000000100000010011111101111110000110010011110000111010110100110111101101100011111001000001100010001111111000010011001101101101101101011010111111001101110010001010000011101011111110001010000111011011100110000110101001111100011101010101110111101001101100100001010111100111001011110000100100000001111011000000011001011001100111100000001000101110001111110100000000110110110011111000010010010011110101000100000100001001010011100111111000001001101010011011110100011001010111110000011001101100111000100111111101001111011111111110111110011110010000100000110011100111000111001010010000010010001110100111000110101001011010101111010001101110010100011011101000110110011001001101001111101110100110111011001110011111101110101111010111011010011011111000101011001011110100111000100001101000010101010011111010001101010000011101011100010110110001010110111010011111011111011010010111111010101000110111011011101001001000110011011111011110001000110010101010111011001000011110010011111110010011110001011000110010111100110111100010110011100011011110101110011101110001010010110111000000100011001000011111111110001010110
# """
# path="C:\lab\SOFTDEEP\Inputs\DFG\DCT_4pt_bechmark.txt"
# lib_path = "C:\lab\SOFTDEEP\Inputs\DFG_LIBRARY\DCT_4pt_lib.txt"
# zRule = 0
# oRule=1
# global digital_template
# digital_template=signature
# fit1 = [0]
# ATLT = [[0, 0]]
# rcs = [1,4]
# print(rcs)
# file_= path
# s_i = read_file(file_)
# print(s_i)
# operators, list_of_nodes = resource_constraint(s_i, rcs)
# lib = csv.reader(open(lib_path, 'r'))
# file1 = lib
# print(file1)
# file = []
# for i in file1:
#     file.append(i)
# print(operators,list_of_nodes)
# list_of_nodes, maxcon = scheduling(operators, list_of_nodes)
# area, time = constraints(file, file_, list_of_nodes, maxcon, operators)
# edges_, graph_node_c, graph_nodes, temp, registers = register_allocation(list_of_nodes, maxcon)
# cn, register_c = register_coloring(graph_nodes)
# #print(register_c)
# fit1, ATLT  = fitness(file, file_, list_of_nodes, maxcon, operators, cn, aRRegister,len(registers))
# print('Cost =',fit1)
# #mydata1, head1 = table(cn, list_of_nodes, maxcon, register_c)
# print(cn)
# print(area)
# area += cn*aRRegister
# print(area, time)
# precst,preArea,preLatency = fit1,area,time



# fit2 = [0]
# ATLT1 = [[0, 0]]

# s_i = read_file(file_)
# operators, list_of_nodes = resource_constraint(s_i, rcs)
# list_of_nodes, max_con = scheduling(operators, list_of_nodes)
# area, time = constraints(file, file_, list_of_nodes, maxcon, operators)
# edges, graph_node_c, graph_nodes, temp, registers = register_allocation(list_of_nodes, max_con)
# cn, register_c = register_coloring(graph_nodes)
# register_c = register_recoloring(cn, register_c, graph_nodes, graph_node_c, temp, registers)
# mydata1, head1 = table(cn, list_of_nodes, max_con, register_c)
# max_0, max_1 = find_max1_max_0(register_c)
# total_count, point_count = no_of_digits(max_0, max_1, digital_template)
# ones, zeros = final_count(max_1, max_0,total_count, digital_template)
# #print (ones, zeros)
# edges, _ , graph_nodes= adding_edges(register_c, ones, zeros, graph_nodes, point_count,zRule,oRule)
# cn1 , res1 = register_coloring(graph_nodes)
# mydata, head = table(cn1, list_of_nodes, max_con, res1)
# fit2, ATLT1  = fitness(file, file_, list_of_nodes, maxcon, operators, cn1, aRRegister,len(registers))
# print('Cost =', fit2)
# print(cn1)
# print(area)
# area += cn1*aRRegister
# print(area, time)
# postcst,postArea,postLatency = fit2,area,time
# extra_edges= _
# print(_)
# print(len(_))
# return mydata1,mydata,precst,preArea,preLatency,postcst,postArea,postLatency,extra_edges