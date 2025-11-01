


# Activity Project 1

## Overview

This repo branch contains Python code that generates vectors, rewrites them as matrices, and then
applies **two of the standard norms** available in the project for both vectors and matrices.
(Current implementation supports **L1**, **L2**, and **L∞** norms).

In this example, we apply **L2** and **L∞** norms,
but it can easily be modified to use **L1** instead.
After applying the selected norms, the program computes distances using them
and finally **visualizes** the chosen norms as unit balls.

---

## Code Explanation

### Norms

At the beginning, we define two functions that globally support standard norms by default —
one for vectors and one for matrices:

```python
def vector_norm(x, p=2):
    return np.linalg.vector_norm(x, ord=p)
```

and

```python
def matrix_norm(A, p=2):
    return np.linalg.matrix_norm(A, ord=p)
```

Here:

* **`x` / `A`** stand for the vector or matrix passed to the function.
* **`p`** defines the type of norm:

  * `1` → **L1** (Manhattan norm)
  * `2` → **L2** (Euclidean norm)
  * `np.inf` → **L∞** (Infinity norm)

If `p` is not specified, the functions default to **L2 (Euclidean)** norm.

---

### Vector Generation

We generate two random 4-vectors using:

```python
x1 = np.random.randn(4)
x2 = np.random.randn(4)
```

Each vector consists of four random numbers drawn from a standard normal distribution.
Then, we reshape them into **2×2 matrices**:

```python
A1 = x1.reshape(2, 2)
A2 = x2.reshape(2, 2)
```

So:

* `x1`, `x2` are our random **4D vectors**, and
* `A1`, `A2` are their corresponding **2×2 matrix representations**.

---

### Distance Computation

We compute distances for all supported norms — both for vectors and for matrices.

Vector version:

```python
def vector_distance(a, b, norm_type):
```

Matrix version:

```python
def matrix_distance(A, B, norm_type):
```

Here:

* `a, b` (or `A, B`) are the two vectors/matrices being compared.
* `norm_type` is a string specifying which norm to use (`"L1"`, `"L2"`, or `"Linf"`).

Each function checks which norm type was passed using standard `if / elif / else` logic
and then calls the corresponding norm function.
For example, when using the two-norm (L2) on vectors:

```python
return vector_norm(a - b, 2)
```

Finally, we compute distances for our example inputs:

```python
# Vector distances
d_vec_L2   = vector_distance(x1, x2, "L2")
d_vec_Linf = vector_distance(x1, x2, "Linf")

# Matrix distances
d_mat_L2   = matrix_distance(A1, A2, "L2")
d_mat_Linf = matrix_distance(A1, A2, "Linf")
```

So we compare both **L2** and **L∞** distances for vectors and matrices.

---

### Visualization

In the final step, we visualize how each norm defines its **unit ball** in 2D space.
This helps illustrate how different norms measure “distance” differently.

The function:

```python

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
```

* We generate a grid of `(x, y)` points using `np.meshgrid`.
* For each point, we calculate its distance from the origin under the selected norm.
* The contour line `Z = 1` draws the **unit ball** — all points at distance 1.


We use `x` and `y` from **-1.5 to 1.5** to leave some space around the shape so it’s centered and doesn’t touch the plot borders.

Example visualization calls:

```python
plot_unit_ball("L2")
plot_unit_ball("Linf")
```

Each call generates a 2D plot showing how that norm’s unit ball looks.



