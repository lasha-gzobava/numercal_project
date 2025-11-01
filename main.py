import numpy as np
import matplotlib.pyplot as plt



# Vector norm with by default two-norm
def vector_norm(x, p=2):
    return np.linalg.vector_norm(x, ord=p)

# Matrix norm with by default: two-norm
def matrix_norm(A, p=2):
    return np.linalg.matrix_norm(A, ord=p)


# Generate random 4-vectors
x1 = np.random.randn(4)
x2 = np.random.randn(4)

# Reshape them as 2x2 matrices
A1 = x1.reshape(2, 2)
A2 = x2.reshape(2, 2)

# Print vector
print("x1 =", x1)
print("x2 =", x2)

# Print matrix
print("\nA1 =\n", A1)
print("A2 =\n", A2)


# Compute distance for vector
def vector_distance(a, b, norm_type):
    if norm_type == "L1":
        return vector_norm(a - b, 1)
    elif norm_type == "L2":
        return vector_norm(a - b, 2)
    elif norm_type == "Linf":
        return vector_norm(a - b, np.inf)
    else:
        raise ValueError("Unsupported vector norm")

# Compute distance for matrix
def matrix_distance(A, B, norm_type):
    if norm_type == "L1":
        return matrix_norm(A - B, 1)
    elif norm_type == "L2":
        return matrix_norm(A - B, 2)
    elif norm_type == "Linf":
        return vector_norm(A - B, np.inf)
    else:
        raise ValueError("Unsupported matrix norm")

# Vector distances
d_vec_L2 = vector_distance(x1, x2, "L2")
d_vec_Linf = vector_distance(x1, x2, "Linf")

# Matrix distances
d_mat_L2 = matrix_distance(A1, A2, "L2")
d_mat_Linf = matrix_distance(A1, A2, "Linf")

print("\nVector distances:")
print(f"L2 distance = {d_vec_L2:.3f}")
print(f"Linf distance = {d_vec_Linf:.3f}")

print("\nMatrix distances:")
print(f"Induced 2-norm = {d_mat_L2:.3f}")
print(f"Induced inf-norm = {d_mat_Linf:.3f}")


# Visualization

def plot_unit_ball(norm_type="L2"):
    # creates 400 evenly spaced points between -1.5 and 1.5
    x = np.linspace(-1.5, 1.5, 400)
    y = np.linspace(-1.5, 1.5, 400)

    # turns those into a grid of coordinates
    X, Y = np.meshgrid(x, y)

    # compute the norm at each (x, y)
    if norm_type == "L2":
        Z = np.sqrt(X**2 + Y**2)
    elif norm_type == "L1":
        Z = np.abs(X) + np.abs(Y)
    elif norm_type == "Linf":
        Z = np.maximum(np.abs(X), np.abs(Y))
    else:
        raise ValueError("Unsupported norm")

    # draw the “unit ball”
    plt.contour(X, Y, Z, levels=[1], colors="green")

    plt.title(f"Visualization for {norm_type} ") #for title
    plt.gca().set_aspect("equal") # scales axes so shape isn’t stretched.
    plt.grid(True) # shows greed
    plt.show()

# Example visualizations
plot_unit_ball("L2")
plot_unit_ball("Linf")

