# A 29-digit prime with at least 1,024 one-step prime endpoints

Numerical appendix to [*Arbitrarily many one-step prime endpoints in prime reincarnation*](PAPER.md).

**Proposition.** The prime $p=35333333333333333333333333333$ has at least 1,024 distinct shortest prime endpoints, all reached in one step. It also admits $2^{\aleph_0}$ infinite trajectories.

## Encoding the steps

The digits of $p$ are 35 followed by nine copies of 333. Keep the first two digits as the separate primes 3 and 5. Choose a split for each remaining block according to the following table.

| Digit | Parts of 333 | Result |
|---|---|---|
| 0 | 3, 3, 3 | 333 |
| 1 | 333 | 3337 |
| 2 | 33, 3 | 3113 |
| 3 | 3, 33 | 3311 |

The only nontrivial factorizations are $33=3\cdot11$ and $333=3^2\cdot37$. Each digit 1 in an output belongs to the decimal expansion of 11. At least one nonzero choice is necessary and sufficient for a composite part in this family of splits.

A mask $m$ with $1\le m<4^9$ encodes the choices by writing $m=\sum_{i=0}^8 e_i4^i$, where $0\le e_i\le3$. Use $e_0$ at the leftmost block, then proceed to the right. For example, $8192=2\cdot4^6$ changes only the seventh block to 3113 and gives the certified prime **353333333333333333333113333333**.

The [certificate](certificate.json) contains 1,024 pairs `[mask, endpoint]` in `edges`. The [verifier](verify.py) reconstructs each partition of the input, factors its parts by trial division, concatenates the results and compares the integer with the listed endpoint. It checks that all masks are nonzero and distinct, that each split contains a composite part, and that the endpoints are distinct primes different from the starting prime. Every path has minimum positive length. This proves a lower bound without requiring an exhaustive search over masks or over other partitions of $p$.

## Why the primality certificates suffice

The fields `head`, `sites` and `start` specify the fixed example. In `cert` the decimal string of each integer $n>2$ to be proved prime maps to a pair `[g, factors]`. The list contains the prime factors of $n-1$ with multiplicity. The base case $n=2$ has no entry.

For each $n$, the program checks the product of the factors and recursively verifies their primality. It checks $1<g<n$ and

$$
g^{n-1}\equiv1\pmod n,\qquad
\gcd\bigl(g^{(n-1)/q}-1,n\bigr)=1
\quad\text{for every prime }q\mid n-1.
$$

To see why this proves primality, let $r$ be any prime divisor of $n$. The order of $g$ modulo $r$ divides $n-1$. If it were a proper divisor, it would divide $(n-1)/q$ for some prime $q\mid n-1$, contrary to the gcd check. Hence the order equals $n-1$. It divides $r-1$, forcing $r\ge n$ and therefore $r=n$. This is the Lucas primality criterion.

The 8,611 explicit entries and the base case 2 give 8,612 distinct certified primes. Every entry occurs in the recursive verification of the start or an endpoint. All arithmetic is exact. [Reproduction instructions](README.md#verification) give the command and expected counts.

## Infinite trajectories

For a vector $k=(k_1,\ldots,k_9)$ of nonnegative integers, let $W(k)$ be 35 followed, in order, by the nine words $\mathtt{333}\mathtt{7}^{k_i}$, where the exponent counts repetitions. The initial word is $W(0)=p$. Factoring 333 at any nonempty selection of sites and retaining all other digits separately increases exactly the selected coordinates by one.

Since $p\equiv2\pmod3$, selecting just the first site gives a multiple of 3 greater than 3. At every later step choose any three sites. The digit sum increases by 21, so the output stays composite. After the initial 35, read three threes and then all consecutive sevens at each site to recover $k$ uniquely. Thus the $\binom93=84$ choices give different successors from every such state. Two infinite choice sequences yield different trajectories at their first divergence. This gives continuum many trajectories, the upper bound for sequences of integers.

The program checks the first composite and all 84 specified second steps. The argument for arbitrary $k$ establishes the infinite continuation. $\square$
