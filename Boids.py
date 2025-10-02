import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation, FFMpegWriter
import random

num_of_boids = 50
x_size = 100
y_size = 100
z_size = 100
repel_zone = 10
max_velocity = 1
neighbor_radius = 10
boid_length = 10
boid_width = 1
boids = []

# Initialize boids with random positions and velocities
for _ in range(num_of_boids):
    position_vector = np.random.uniform(0, x_size, 3)
    vector = np.random.randn(3)
    vector = vector / np.linalg.norm(vector) * max_velocity
    boids.append([position_vector, vector])

def weighted_average(vectors, weights):
    vectors = np.array(vectors)
    weights = np.array(weights)
    
    weighted_sum = np.sum(vectors.T * weights, axis=1)
    
    sum_of_weights = np.sum(weights)
    
    weighted_avg = weighted_sum / sum_of_weights
    weighted_avg = weighted_avg / np.linalg.norm(weighted_avg) * max_velocity
    
    return weighted_avg

# Function to update positions and velocities of boids
def update_boids(boids):
    new_boids = []
    for boid in boids:
        #Boundary force
        boundary = + 2 * (boid[0] + 1) ** (-2) - 2 * (boid[0] - x_size) ** (-2)

        #alignement and repulsion
        alignement_neighbors = []
        repulsion_neighbors = []
        repulsion_field = []
        for other_boid in boids:
            if np.array_equal(other_boid[0], boid[0]):
                continue
            elif np.linalg.norm(other_boid[0] - boid[0]) <= neighbor_radius:
                alignement_neighbors.append(other_boid[1])
                if np.linalg.norm(other_boid[0] - boid[0]) <= neighbor_radius:
                    repulsion_neighbors.append(other_boid[0])
        
        if len(alignement_neighbors) >= 1:
            alignement = np.sum(alignement_neighbors, axis=0) / np.linalg.norm(np.sum(alignement_neighbors, axis=0)) #weighted_average(alignement_neighbors, np.random.rand(len(alignement_neighbors)))
        else:
            alignement = boid[1]
        
        for repulsion_neighbor in repulsion_neighbors:
            vector = np.subtract(repulsion_neighbor, boid[0])
            repulsion_vector =  - vector * np.linalg.norm(vector) ** (-4)
            repulsion_field.append(repulsion_vector)

        if len(repulsion_neighbors) >= 1:
            repulsion = np.sum(repulsion_field,axis=0)
        else:
            repulsion = np.zeros(3)

        #random movement
        rand_vector = np.random.randn(3)
        rand_vector = rand_vector / np.linalg.norm(rand_vector) * max_velocity




        new_boid = [np.add.reduce([boid[0], boid[1]]),
                    weighted_average([boundary, alignement, boid[1], repulsion, rand_vector], [10, 0.4, 5, 2, 0])]
        new_boids.append(new_boid)
    
    for i in range(len(boids)):
        boids[i] = new_boids[i]

# Function to animate the plot
def animate(i):
    update_boids(boids)
    ax.cla()
    for boid in boids:
        ax.quiver(boid[0][0], boid[0][1], boid[0][2], boid[1][0], boid[1][1], boid[1][2], length=boid_length/max_velocity, color='blue')
        # Define the sphere
        u = np.linspace(0, 2 * np.pi, 5)
        v = np.linspace(0, np.pi, 5)
        x = neighbor_radius * np.outer(np.cos(u), np.sin(v)) + boid[0][0]
        y = neighbor_radius * np.outer(np.sin(u), np.sin(v)) + boid[0][1]
        z = neighbor_radius * np.outer(np.ones(np.size(u)), np.cos(v)) + boid[0][2]

        # Plot the sphere
        #ax.plot_surface(x, y, z, color='b', alpha=0.1)
    ax.set_xlim(0, x_size)
    ax.set_ylim(0, y_size)
    ax.set_zlim(0, z_size)

# Create the figure
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Animate the plot
ani = FuncAnimation(fig, animate, frames=20 * 60, interval=200)

plt.show()
ani.save("boids.mp4", writer=FFMpegWriter(fps=20))
