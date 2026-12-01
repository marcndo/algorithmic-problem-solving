# Proof

We prove this using the loop invariant. The proof is based on the assumption of a 1-indexed array.

## Loop Invariant

At index $j$, the subarray

$$
A[1:j-1]
$$

is already sorted and contains the same elements as in the original array $A[1:j-1]$.

## Initialization

We prove that the algorithm is correct before the first iteration.

Before the first iteration, $j=1$, the loop starts at the second element. The subarray from $1$ through to $j-1$, which is $1$ through to $0$,

$$
A[1:0]
$$

contains no element. Since there is no element in $A[1:0]$ which was not initially there, $A[1:0]$ is vacuously sorted.

## Maintenance

We show that each iteration maintains the loop invariant.

Suppose the invariant holds before iteration $j$. That is, the array with elements $1$ through to $j-1$ is sorted, and these elements are the same elements originally in $A[1:j-1]$ before being sorted.

We consider the element at position $j$, that is, $A[j]$, the key.

### Case 1

$$
A[j]\geq A[j-1]
$$

No shifting takes place. Thus, the key $A[j]$ is written in the same position, next to $A[j-1]$.

Since

$$
A[1],\ldots,A[j-1]
$$

is sorted in non-decreasing order by the loop invariant property, and $A[j]$, which is right next to $A[j-1]$, is greater than any other element in $A[1:j-1]$, the subarray

$$
A[1:j]
$$

is also sorted.

### Case 2

$$
A[j]<A[j-1]
$$

We shift $A[j-1]$ one position to the right and compare the key with $A[j-2]$. If it is greater than $A[j-2]$, we shift $A[j-2]$ one position to the right and compare $A[j]$ with the next element, $A[j-3]$.

We continue this way until we find $A[j-k]$, where $k$ is some integer such that

$$
A[j]\geq A[j-k]
$$

At this point, $A[j]$ is greater than or equal to any element in $A[1:j-k]$ and is placed at $A[j-k+1]$, since all the elements from

$$
A[j-k+1:j-1]
$$

have been shifted one position to the right.

The subarray $A[1:j]$ is sorted because $A[j-k+1]$ is greater than any element in $A[1:j-k]$, which explains why the comparison stops at this point.

Also, the elements to the right of $A[j-k+1]$, that is,

$$
A[j-k+1],\ldots,A[j-1]
$$

are already sorted among each other by the loop invariant, and they are all greater than the key.

This means that

$$
A[1:j]
$$

is sorted.

### Preservation of Elements

Additionally, no elements are created or destroyed in both cases.

Case 1 does not move any element. Case 2 only reallocates elements in adjacent positions (a permutation of the same elements) before inserting the key into the freed space.

Thus, $A[1:j]$ is a rearrangement of exactly the same elements originally in $A[1:j]$.

## Termination

We explore what happens when the loop terminates.

For the `for` loop to terminate,

$$
j>n
$$

Since $j$ increases by $1$,

$$
j=n+1
$$

Thus,

$$
\begin{aligned}
A[1:j-1]
&=A[1:(n+1)-1]\\
&=A[1:n]
\end{aligned}
$$

By the loop invariant, the entire array is sorted and contains the same elements as the original array.

Therefore, the algorithm is correct.