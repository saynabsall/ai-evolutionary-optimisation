import numpy as np
import matplotlib.pyplot as plt

# Define the fitness function
def fitness_function(position):
    d = len(position)
    utility = 0
    for i in range(1, d):
        temp = (2 * position[i]**2 - position[i - 1])**2
        utility += i * temp
    utility += (position[0] - 1)**2
    return utility

# PSO Parameters
N = 20  # number of dimentions 
n_particles = 500  # number of particles 
w = 0.5  # inertia weight
c1 = 0.5  # Cognitive coefficient
c2 = 1.5  # Social coefficient
iterations = 50
bounds = (-10, 10)  # Bounds for position

# Initialize particles
np.random.seed(42)
X = np.random.uniform(bounds[0], bounds[1], (N, n_particles))  # Positions
V = np.random.uniform(-1, 1, (N, n_particles))  # Velocities

# Initialize personal bests and global best
pbest = X.copy()
pbest_obj = np.apply_along_axis(fitness_function, 0, X)
gbest = pbest[:, np.argmin(pbest_obj)]
gbest_obj = pbest_obj.min()

# Run PSO
best_fitness = []

for it in range(iterations):
    r1, r2 = np.random.rand(N, n_particles), np.random.rand(N, n_particles)
    V = w * V + c1 * r1 * (pbest - X) + c2 * r2 * (gbest.reshape(-1, 1) - X)
    X = X + V
    X = np.clip(X, bounds[0], bounds[1])  # Keep particles within bounds

    # Evaluate fitness
    obj = np.apply_along_axis(fitness_function, 0, X)
    better_mask = obj < pbest_obj
    pbest[:, better_mask] = X[:, better_mask]
    pbest_obj[better_mask] = obj[better_mask]
    if obj.min() < gbest_obj:
        gbest = X[:, np.argmin(obj)]
        gbest_obj = obj.min()

    best_fitness.append(gbest_obj)
    print(f"Iteration {it + 1}: Best Fitness = {gbest_obj:.6f}")

# Plot PSO Results
plt.plot(range(iterations), best_fitness, label="Best Fitness", color="green")
plt.xlabel("Iteration")
plt.ylabel("Fitness")
plt.title("PSO Optimization")
plt.legend()
plt.show()
