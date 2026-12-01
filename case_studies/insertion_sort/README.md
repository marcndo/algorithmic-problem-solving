# Insertion sort

## How it works

We would use a 1-indexed based array for this analysis. Insertion sort works by considering the array as two separate regions. The left region is considered sorted while the right region is unsorted. Initially, the left region is simply the first element in the array which is trivially sorted as the only element. We repeatedly pick an element from the right region and insert it in the correct position in the left region until the entire array is sorted.

## Why it works

[See proof](proof.md)

## Time and Space complexity

### Space complexity

Since the operation is simply a reordering which is done in-place, no extra space is used. Thus the space complexity is $O(1)$.

### Time complexity

For each key we pick at $j$, we would perform $j-1$ comparisons and shiftings in the worse case scenario. For the last element, $j=n$ we would perform $n-1$ comparisons, giving

$$
\sum_{j=1}^{n}(j-1)=\frac{n(n-1)}{2}=O(n^2)
$$

time complexity.

- Best case $O(n)$: When the array is already sorted, each key requires exactly one comparison and zero shifting.
- Average case $O(n^2)$: Same order as the worse case, about half the comparisons.

Let us assume that it takes $c_i$ to execute the $i$-th line, where $c_i$ is a constant. Let $t_i$ denote the number of times the while loop test is executed.

| Pseudocode | Cost | Time |
|---|---|---|
| `Insertion_Sort(arr)` | — | — |
| `for i in range(1, len(arr)):` | $c_1$ | $n-1$ |
| `j = i - 1` | $c_2$ | $n-1$ |
| `key_val = arr[i]` | $c_3$ | $\sum_{i=2}^{n}t_i$ |
| `while j >= 0 and key_val < arr[j]:` | $c_4$ | $\sum_{i=2}^{n}t_i$ |
| `arr[j+1] = arr[j]` | $c_5$ | $\sum_{i=2}^{n}(t_i-1)$ |
| `j = j - 1` | $c_6$ | $\sum_{i=2}^{n}(t_i-1)$ |
| `arr[j+1] = key_val` | $c_7$ | $n-1$ |

To compute $T(n)$, the total running time for the algorithm, we sum the products of the cost and time columns.

$$
\begin{aligned}
T(n)={}&c_1(n-1)+c_2(n-1)+c_3(n-1)\\
&+c_4\sum_{i=2}^{n}t_i\\
&+c_5\sum_{i=2}^{n}(t_i-1)\\
&+c_6\sum_{i=2}^{n}(t_i-1)\\
&+c_7(n-1)
\end{aligned}
$$

#### Best case analysis

This occurs when the array is already sorted, thus no shifting of elements takes place. This means that $c_5=c_6=0$. We now have that,

$$
\begin{aligned}
T(n)={}&(c_1+c_2+c_3+c_4+c_7)n\\
&-(c_1+c_2+c_3+c_4+c_7)
\end{aligned}
$$

In this case, $T(n)$ is a linear function of the form

$$
T(n)=an-b
$$

with time complexity of $o(n)$, where

$$
a=c_1+c_2+c_3+c_4+c_7
$$

and

$$
b=c_1+c_2+c_3+c_4+c_7
$$

#### Worse case analysis

From discrete mathematics we know that

$$
\sum_{i=2}^{n}t_i=\frac{n(n+1)}{2}-1
$$

$$
\sum_{i=2}^{n}(t_i-1)=\frac{n(n-1)}{2}
$$

$$
\begin{aligned}
T(n)={}&c_1(n-1)+c_2(n-1)+c_3(n-1)\\
&+c_4\left(\frac{n(n+1)}{2}-1\right)\\
&+c_5\left(\frac{n(n-1)}{2}\right)\\
&+c_6\left(\frac{n(n-1)}{2}\right)\\
&+c_7(n-1)
\end{aligned}
$$

Expanding and collecting like terms,

$$
\begin{aligned}
T(n)={}&\left(\frac{c_4+c_5+c_6}{2}\right)n^2\\
&+\left(c_1+c_2+c_3+\frac{c_4}{2}
-\frac{c_5}{2}-\frac{c_6}{2}+c_7\right)n\\
&-(c_1+c_2+c_3+c_4+c_7)
\end{aligned}
$$

Therefore,

$$
T(n)=an^2+bn-c
$$

which is a quadratic function with time complexity $O(n^2)$, where

$$
a=\frac{c_4+c_5+c_6}{2}
$$

$$
b=c_1+c_2+c_3+\frac{c_4}{2}-\frac{c_5}{2}-\frac{c_6}{2}+c_7
$$

$$
c=c_1+c_2+c_3+c_4+c_7
$$
