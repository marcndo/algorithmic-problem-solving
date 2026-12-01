# Proof Techniques

Here, we explore the techniques we would be using to prove an algorithm's correctness.

## Loop Invariant

A loop invariant is a technique used to prove the correctness of iterative algorithms. It is very similar to mathematical induction.

To prove correctness using this technique, we establish three things:

- **Initialization:** We show that the invariant holds before the first iteration.
- **Maintenance:** If the invariant holds before an iteration of the loop, it remains true before the next iteration. That is, each iteration maintains the loop invariant.
- **Termination:** Prove that the loop terminates and that the invariant gives us a useful result for the final answer.

### Example

Prove that the code below is correct using a loop invariant.

```python
def count_value(A, target):
    count = 0
    for i in range(len(A)):
        if A[i] == target:
            count += 1
    return count
```

### Invariant Property

At the start of loop iteration $i$, `count` contains the number of occurrences of `target` in the subarray

$$
A[0:i-1]
$$

### Proof

#### Initialization

When

$$
i=0
$$

the subarray

$$
A[0:-1]
$$

contains no elements. Thus, `count` is zero, which is correct.

#### Maintenance

Suppose that at the start of iteration $i$, `count` contains the total number of occurrences of `target` in

$$
A[0:i-1]
$$

Consider iteration $i$.

**Case 1:**

$$
A[i]=\text{target}
$$

Then `count` increases by $1$.

This means that `count` contains the total number of occurrences of `target` in

$$
A[0:i]
$$

This maintains the invariant property.

**Case 2:**

$$
A[i]\neq\text{target}
$$

Then `count` is not increased.

We move to the next iteration, meaning that `count` now contains the total number of occurrences of `target` in

$$
A[0:i]
$$

This also maintains the invariant property.

#### Termination

The loop terminates when

$$
i=n
$$

where $n$ is the length of the array.

The invariant says that at iteration $i$, `count` contains the total number of occurrences of `target` in

$$
A[0:n-1]
$$

This means that `count` contains the total number of occurrences of `target` in the entire array.

## Mathematical Induction

Two types of induction exist.

### Weak Induction (Principle)

Let $P$ be a predicate on non-negative integers.

If $P(0)$ is true, and

$$
P(n)\implies P(n+1)
$$

for all non-negative integers $n$, then $P(m)$ is true for all non-negative integers $m$.

### Strong Induction (Principle)

It is similar to weak induction except for the inductive case.

While weak induction assumes that $P(n)$ is true to establish $P(n+1)$, strong induction assumes that

$$
P(0),P(1),\ldots,P(n)
$$

are all true to establish $P(n+1)$.

### Examples

Prove the following using mathematical induction.

**Example 1:**

$$
1+3+5+\cdots+(2n-1)=n^2,
\quad n\geq 1
$$

**Example 2:**

$$
2^0+2^1+\cdots+2^n=2^{n+1}-1,
\quad n\geq 0
$$

### Proof of Example 1

We use weak induction on $n$.

Let $P(n)$ be the predicate

$$
1+3+\cdots+(2n-1)=n^2,
\quad n\geq 1
$$

#### Base Case

Consider $P(1)$.

$$
2(1)-1=1=1^2
$$

Thus, $P(1)$ is true.

#### Inductive Hypothesis

Suppose $P(n)$ is true for $n>1$, that is,

$$
1+3+\cdots+(2n-1)=n^2
$$

#### Inductive Step

Consider $P(n+1)$.

$$
\begin{aligned}
&1+3+\cdots+(2n-1)+2(n+1)-1\\
&=n^2+2n+1\\
&=(n+1)^2
\end{aligned}
$$

Thus, $P(n)$ is true for all $n\geq 1$.

### Proof of Example 2

We use weak induction on $n$.

Let $P(n)$ be the predicate

$$
2^0+2^1+\cdots+2^n=2^{n+1}-1,
\quad n\geq 0
$$

#### Base Case

$P(0)$ is true since

$$
2^0=1=2^1-1
$$

#### Inductive Hypothesis

Suppose $P(n)$ is true, that is,

$$
2^0+2^1+\cdots+2^n=2^{n+1}-1,
\quad n>0
$$

#### Inductive Step

Consider $P(n+1)$.

$$
\begin{aligned}
&2^0+2^1+\cdots+2^n+2^{n+1}\\
&=2^{n+1}-1+2^{n+1}\\
&=2\times 2^{n+1}-1\\
&=2^{n+2}-1
\end{aligned}
$$
