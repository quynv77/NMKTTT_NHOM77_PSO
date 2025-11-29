import random
import math

# ---- Hàm mục tiêu -------------------------------------------------
def f(x, y):
    return x*x + y*y   # muốn tìm min của x^2 + y^2

# ---- Một hạt trong PSO --------------------------------------------
class Particle:
    def __init__(self):
        # vị trí ban đầu ngẫu nhiên
        self.x = random.uniform(-10, 10)
        self.y = random.uniform(-10, 10)

        # vận tốc ban đầu
        self.vx = random.uniform(-1, 1)
        self.vy = random.uniform(-1, 1)

        # best cá nhân
        self.best_x = self.x
        self.best_y = self.y
        self.best_value = f(self.x, self.y)

    def update_velocity(self, gbest_x, gbest_y, w=0.5, c1=1.5, c2=1.5):
        r1 = random.random()
        r2 = random.random()

        # Công thức cập nhật vận tốc PSO
        self.vx = (w * self.vx
                   + c1 * r1 * (self.best_x - self.x)
                   + c2 * r2 * (gbest_x - self.x))

        self.vy = (w * self.vy
                   + c1 * r1 * (self.best_y - self.y)
                   + c2 * r2 * (gbest_y - self.y))

    def update_position(self):
        self.x += self.vx
        self.y += self.vy

        # Cập nhật best cá nhân
        value = f(self.x, self.y)
        if value < self.best_value:
            self.best_value = value
            self.best_x = self.x
            self.best_y = self.y


# ---- Thuật toán PSO -------------------------------------------------
def PSO(num_particles=20, iterations=5):
    swarm = [Particle() for _ in range(num_particles)]

    # Global best ban đầu
    gbest_x = swarm[0].x
    gbest_y = swarm[0].y
    gbest_value = f(gbest_x, gbest_y)

    for it in range(iterations):
        for p in swarm:

            # cập nhật best toàn cục
            if p.best_value < gbest_value:
                gbest_value = p.best_value
                gbest_x = p.best_x
                gbest_y = p.best_y

        # cập nhật từng hạt
        for p in swarm:
            p.update_velocity(gbest_x, gbest_y)
            p.update_position()

        print(f"Iteration {it+1}: best = {gbest_value:.6f} at ({gbest_x:.4f}, {gbest_y:.4f})")

    return gbest_x, gbest_y, gbest_value


# ---- Chạy thử PSO ---------------------------------------------------
best = PSO()
print("\nKết quả cuối cùng:")
print(f"Min tại (x, y) = ({best[0]}, {best[1]}), f = {best[2]}")