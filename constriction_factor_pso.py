import random
import math

def f(x, y):
    return x*x + y*y

class Particle:
    def __init__(self):
        self.x = random.uniform(-10, 10)
        self.y = random.uniform(-10, 10)

        self.vx = random.uniform(-1, 1)
        self.vy = random.uniform(-1, 1)

        self.best_x = self.x
        self.best_y = self.y
        self.best_value = f(self.x, self.y)

    def update_velocity(self, gbest_x, gbest_y, c1, c2, chi):
        r1 = random.random()
        r2 = random.random()

        cognitive = c1 * r1 * (self.best_x - self.x)
        social    = c2 * r2 * (gbest_x - self.x)
        self.vx = chi * (self.vx + cognitive + social)

        cognitive = c1 * r1 * (self.best_y - self.y)
        social    = c2 * r2 * (gbest_y - self.y)
        self.vy = chi * (self.vy + cognitive + social)

    def update_position(self):
        self.x += self.vx
        self.y += self.vy

        value = f(self.x, self.y)
        if value < self.best_value:
            self.best_value = value
            self.best_x = self.x
            self.best_y = self.y

def PSO_Clerc(num_particles=30, iterations=50):
    c1 = 2.05
    c2 = 2.05

    phi = c1 + c2
    chi = 2 / abs(2 - phi - math.sqrt(phi**2 - 4*phi))  # Clerc’s constriction factor

    swarm = [Particle() for _ in range(num_particles)]

    gbest_x = swarm[0].x
    gbest_y = swarm[0].y
    gbest_value = f(gbest_x, gbest_y)

    for it in range(iterations):

        for p in swarm:
            if p.best_value < gbest_value:
                gbest_value = p.best_value
                gbest_x = p.best_x
                gbest_y = p.best_y

        for p in swarm:
            p.update_velocity(gbest_x, gbest_y, c1, c2, chi)
            p.update_position()

        print(f"Iter {it+1}: best = {gbest_value:.6f}")

    return gbest_x, gbest_y, gbest_value


# Test
best = PSO_Clerc()
print("Final:", best)