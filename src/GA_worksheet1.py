import random
import copy
import matplotlib.pyplot as plt


N = 20
P = 500
MUTRATE = 0.5
GENS = 1000
MUTSTEP = 0.1
MIN, MAX =-10, 10

class individual: 
    def __init__(self): 
        self.gene = [0]*N
        self.fitness = 0


def test_function(ind):
     utility = 0
     temp = 0
     for i in range(1,N):
         temp = ( (2*(ind.gene[i]*ind.gene[i])) - ind.gene[i-1])
         temp = temp * temp
         utility = utility +  (i * temp)
     temp = ind.gene[0] - 1
     temp = temp * temp
     utility = utility + temp
     return utility

population = [] 

for x in range (0, P): 
    tempgene=[] 
    for y in range (0, N): 
        tempgene.append( random.uniform(MIN,MAX)) 
    newind = individual() 
    newind.gene = tempgene.copy() 
    population.append(newind)


average_fitness = []
best_fitness = []


for g in range(0, GENS):
    offspring = []

    offspring.clear()

    for i in range (0, P): 
        parent1 = random.randint( 0, P-1 ) 
        off1 = copy.deepcopy(population[parent1]) 
        parent2 = random.randint( 0, P-1 ) 
        off2 = copy.deepcopy(population[parent2]) 
        if off1.fitness < off2.fitness: 
            offspring.append( off1 ) 
        else: 
            offspring.append( off2 )

    for i in range( 0, P, 2 ): 
        #toff1 = copy.deepcopy(offspring[i]) 
        #toff2 = copy.deepcopy(offspring[i+1]) 
        #temp = copy.deepcopy(offspring[i])
        if i + 1 < P:  # Ensure pairs exist
            toff1 = offspring[i]
            toff2 = offspring[i + 1] 
            crosspoint = random.randint(1,N -1) 
            #for j in range (crosspoint, N): 
                #toff1.gene[j] = toff2.gene[j] 
                #toff2.gene[j] = temp.gene[j]  
            #offspring[i] = copy.deepcopy(toff1) 
            #offspring[i+1] = copy.deepcopy(toff2)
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

    print("best fitness", bestfit)

    average_fitness.append(avg_fitness)
    best_fitness.append(bestfit)

plt.plot(range(GENS), average_fitness, label="Mean Fitness", color="blue")
plt.plot(range(GENS), best_fitness, label="Best Fitness", color="orange")
plt.xlabel("Generation")
plt.ylabel("Fitness")
plt.title("Mean and Best Fitness Over Generations")
plt.legend()
plt.show()