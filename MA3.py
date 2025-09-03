""" MA3.py

Student: Bishwan Marif  
Mail: bishwan-01@live.se
Reviewed by:
Date reviewed:

"""
import random
import matplotlib.pyplot as plt
import math as m
import concurrent.futures as future
from statistics import mean 
from time import perf_counter as pc

import random
import matplotlib.pyplot as plt

def approximate_pi(n):  
    inside = 0
    for i in range(n):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        if x**2 + y**2 <= 1:
            plt.plot(x, y, "ro", markersize=1)  
            inside += 1
        else:
            plt.plot(x, y, "bo", markersize=1)  

    pi = (inside / n) * 4
    print(pi)


    plt.title(f"pi-approximation n={n}")

    plt.show()  

def sphere_volume(n, d): #Ex2, approximation

    coordinates=[]

    for i in range(n):
        
        pos=[random.uniform(-1,1) for i in range(d)]
        coordinates.append(pos)

    insidesphere= list(filter( lambda x: x<=1, list(map(lambda x:sum([ii**2 for ii in x]),coordinates)) ) )
    


    return ( (len(insidesphere)/n)*(2**d) )

def hypersphere_exact(d): #Ex2, real value
    # d is the number of dimensions of the sphere 
    return ( (m.pi**(d/2))/(m.gamma((d/2)+1)) )

#Ex3: parallel code - parallelize for loop
def sphere_volume_parallel1(n,d,np=10):
     with future.ProcessPoolExecutor() as executor:
        futures = [executor.submit(sphere_volume, n, d) for _ in range(np)]
        results = [f.result() for f in future.as_completed(futures)]

        return sum(results) / len(results)
#Ex4: parallel code - parallelize actual computations by splitting data







def _worker(sub_n, d):
    coords = []
    for _ in range(sub_n):
        pos = [random.uniform(-1, 1) for _ in range(d)]
        coords.append(pos)
    return coords

def sphere_volume_parallel2(n, d, np=10):
    sub_n = n // np  # dela upp n jämnt
    
    
    def coords(sub_n, d):
        coords = []
        for _ in range(sub_n):
            pos = [random.uniform(-1, 1) for _ in range(d)]
            coords.append(pos)
        return coords
    
    
    
    with future.ProcessPoolExecutor() as executor:
        futures = [executor.submit(coords, sub_n, d) for _ in range(np)]
        coordinates = []
        for f in future.as_completed(futures):
            coordinates.extend(f.result())
    
    insidesphere = list(filter(lambda x: x <= 1,map(lambda x: sum(ii**2 for ii in x), coordinates)))
    
    return (len(insidesphere) / n) * (2**d)

    
def main():
    #Ex1
    
    dots = [1000, 10000, 100000]
    for n in dots:
        approximate_pi(n)
    #Ex2
    n = 100000
    d = 2
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(d)}")

    n = 100000
    d = 11
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(d)}")

    #Ex3
    n = 100000
    d = 11
    start = pc()
    for y in range (10):
        print(sphere_volume(n,d))
    stop = pc()
    print(f"Ex3: Sequential time of {d} and {n}: {stop-start}")
    
    start = pc()
    avg = sphere_volume_parallel1(n, d, np=10)
    stop = pc()

    print(f"Parallel time for d={d}, n={n}: {stop - start:.4f} seconds")
    print(f"Average volume: {avg:.5f}")

    #Ex4
    n = 1000000
    d = 11
    start = pc()
    sphere_volume(n,d)
    stop = pc()
    print(f"Ex4: Sequential time of {d} and {n}: {stop-start}")
    print("What is parallel time?")
    n = 1000000
    d = 11
    start = pc()
    sphere_volume_parallel2(n,d)
    stop = pc()
    print(f"Ex4: Paralell time of {d} and {n}: {stop-start}")
    
    

if __name__ == '__main__':
	main()
