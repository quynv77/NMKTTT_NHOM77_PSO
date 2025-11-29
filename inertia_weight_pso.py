import random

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

    def update_velocity(self, gbest_x, gbest_y, w, c1, c2):
        r1 = random.random()
        r2 = random.random()

        self.vx = (
            w * self.vx
            + c1 * r1 * (self.best_x - self.x)
            + c2 * r2 * (gbest_x - self.x)
        )

        self.vy = (
            w * self.vy
            + c1 * r1 * (self.best_y - self.y)
            + c2 * r2 * (gbest_y - self.y)
        )

    def update_position(self):
        self.x += self.vx
        self.y += self.vy

        value = f(self.x, self.y)
        if value < self.best_value:
            self.best_value = value
            self.best_x = self.x
            self.best_y = self.y


def PSO_Inertia(num_particles=30, iterations=5, c1=2.0, c2=2.0):
    # w giảm dần
    w_max = 0.9
    w_min = 0.4

    swarm = [Particle() for _ in range(num_particles)]

    gbest_x = swarm[0].x
    gbest_y = swarm[0].y
    gbest_value = f(gbest_x, gbest_y)

    for it in range(iterations):

        # Cập nhật w theo iteration
        w = w_max - (w_max - w_min) * (it / iterations)

        for p in swarm:
            if p.best_value < gbest_value:
                gbest_value = p.best_value
                gbest_x = p.best_x
                gbest_y = p.best_y

        for p in swarm:
            p.update_velocity(gbest_x, gbest_y, w, c1, c2)
            p.update_position()

        print(f"Iter {it+1}: w={w:.3f}, best={gbest_value:.6f}")

    return gbest_x, gbest_y, gbest_value


# test
best = PSO_Inertia()
print("Final:", best)