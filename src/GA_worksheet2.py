import random
import copy
import matplotlib.pyplot as plt
import math

N = 20
P = 1000
MUTRATE = 0.3   #go crazy 
GENS = 2000
MUTSTEP = 5 #change the middle of min and max
MIN, MAX =-500, 500

class individual: 
    def __init__(self): 
        self.gene = [0]*N
        self.fitness = 0


def test_function(ind):
    YOU = 56
    constant_number = 419.9829 * N
    utility = 0
    temp = 0
    for i in range (0, N):
         temp = ind.gene[i] * math.sin(math.sqrt(abs(ind.gene[i])))
         utility += temp
    utility = (constant_number - utility) + YOU
    return utility


population = [] 

for x in range (0, P): 
    tempgene=[] 
    for y in range (0, N): 
        tempgene.append(random.uniform(MIN,MAX)) 
    newind = individual() 
    newind.gene = tempgene.copy()
    newind.fitness = test_function(newind) 
    population.append(newind)


average_fitness = []
best_fitness = []


for g in range(0, GENS):
    offspring = []

    offspring.clear()

    for i in range (0, P): 
        parent1 = random.randint( 0, P-1 ) 
        parent2 = random.randint( 0, P-1 ) 

        if population[parent1].fitness < population[parent2].fitness:
            offspring.append(population[parent1])
        else:
            offspring.append(population[parent2])

    for i in range( 0, P, 2 ): 
        if i + 1 < P:  # Ensure pairs exist
            toff1 = offspring[i]
            toff2 = offspring[i + 1] 
            crosspoint = random.randint(1,N -1) 
            toff1.gene[crosspoint:], toff2.gene[crosspoint:] = toff2.gene[crosspoint:], toff1.gene[crosspoint:]
        toff1.fitness = test_function(toff1)
        toff2.fitness = test_function(toff2)



    for i in range(  0, P ): 
        newind = individual(); 
        newind.gene = [] 
        for j in range( 0, N ): 
            gene = offspring[i].gene[j] 
            mutprob = random.random() 
            if mutprob < MUTRATE:
                alter = random.uniform(-MUTSTEP, MUTSTEP)
                gene += alter
                if gene > MAX: 
                    gene = MAX 
                elif gene < MIN:
                    gene = MIN 
            newind.gene.append(gene)
        offspring[i] = copy.deepcopy(newind)
        offspring[i].fitness = test_function(offspring[i])


    population = copy.deepcopy(offspring)
    
    total = sum(ind.fitness for ind in offspring)
    avg_fitness = total / P
    print(total/P)
    
    bestfit = min(ind.fitness for ind in offspring) 

    print(bestfit)

    average_fitness.append(avg_fitness)
    best_fitness.append(bestfit)

plt.plot(range(GENS), average_fitness, label="Mean Fitness", color="blue")
plt.plot(range(GENS), best_fitness, label="Best Fitness", color="orange")
plt.xlabel("Generation")
plt.ylabel("Fitness")
plt.title("Mean and Best Fitness Over Generations")
plt.legend()
plt.show()