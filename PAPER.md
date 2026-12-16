# Arbitrarily many one-step prime endpoints in prime reincarnation

**Project maintainer** · Ranbaixin  
**16 December 2026** · [Contribution and AI disclosure](README.md#contributions-and-ai-use)

**Abstract.** The decimal splitting process of OEIS A401163 can take one prime to many others. For every $L\ge 2$, we construct infinitely many increasing $L$-tuples of primes in which every earlier prime can reach every later one in a single step. Each of the same primes also starts continuum many nonterminating trajectories. The proof combines a family of decimal words that can extend themselves by prescribed suffixes with the Maynard–Tao theorem for affine forms. A separate, verifiable example gives 1,024 distinct one-step prime endpoints from a single 29-digit prime.

## 1. The process and the result

Start at a prime. Partition its decimal expansion into nonempty contiguous parts, each representing an integer at least 2 without leading zeros. At least one part must be composite. Replace each part by the decimal expansions of its prime factors, with multiplicity, in nondecreasing order. Concatenate the results in the original order of the parts. This constitutes one step. A prime output ends the trajectory. At a composite output the same rule applies again.

We use the convention of [OEIS A401163](https://oeis.org/A401163) [1]. Length counts steps and must be positive. A *shortest endpoint* of $p$ is a prime attained at the minimum length among all terminating trajectories from $p$. The sequence lists primes with at least two distinct shortest endpoints. Li [2, §§2, 4, 5.4–5.7] studies both the number of endpoints reached from one prime and the number of primes reaching a common endpoint. Shortest paths in those counts may have length greater than one.

**Theorem 1.** For each integer $L\ge 2$ there are infinitely many tuples $p_1<\cdots<p_L$ of primes with the following properties.

1. Whenever $a<b$, the decimal expansion of $p_a$ is a proper prefix of that of $p_b$, and a single legal step takes $p_a$ to $p_b$.
2. For every $a$, including $a=L$, there are $2^{\aleph_0}$ distinct infinite trajectories from $p_a$, counted as sequences of integers.

Each pair in part 1 describes a separate one-step trajectory. The process stops upon reaching the later prime.

**Corollary.** Given any positive integers $u,v$, there are infinitely many configurations of $u$ starting primes and $v$ common shortest endpoints, all at distance one. Each start also admits continuum many infinite trajectories. In particular, the number of shortest endpoints is unbounded and A401163 is infinite.

*Proof.* Take $L=u+v$ and use the first $u$ primes as starts and the last $v$ as endpoints. A single step attains the minimum possible positive length. The first primes of the tuples are unbounded, as the construction below shows. Take $u=1$ and $v=2$ for the infinitude assertion. $\square$

The distinction between *some* and *every* choice of splits matters for the termination question in [1] and [2, §7, Conjecture 1]. The theorem exhibits starts for which both behaviors occur. It leaves unanswered whether every prime admitting a legal first step has **some** finite trajectory ending at a prime.

## 2. Two words that generate longer words

Juxtaposition of decimal words denotes concatenation. In word formulas, $\mathtt{2}^k$ means $k$ copies of the digit 2. A word is *preservable* if it splits into prime parts. Write $U\to V$ when one split of $U$ containing a composite part produces $V$ by the factorization rule. Every output is preservable, since the factors themselves give a prime partition. We can perform a replacement inside a preservable left and right context, or perform disjoint replacements simultaneously, by concatenating the chosen splits.

These are local identities on words. Auxiliary chains will supply splits for single steps of the actual process, so they impose no primality conditions on intermediate words.

**Lemma 2.** There are preservable words $T=\mathtt{2233}$ and $S$ with a chain of replacements from $T$ to $S$ and a single replacement $S\to ST$.

*Proof.* Begin with the following three splits.

| Input | Split | Output |
|---|---|---|
| 2233 | 2233 | 71129 |
| 71129 | 7, 112, 9 | 72222733 |
| 72222733 | 7, 2, 2, 2, 27, 3, 3 | 722233333 |

Indeed $2233=7\cdot11\cdot29$, $112=2^4\cdot7$, $9=3^2$ and $27=3^3$. Call the last word $E$. Since $333=3^2\cdot37$, the replacement $\mathtt{333}\to\mathtt{3337}$ leaves the three threes available for reuse. Apply it seven times to the same three positions at the end of $E$. The word is now $E\mathtt{7777777}$.

The equality $7777777=7\cdot239\cdot4649$ gives the suffix $\mathtt{72394649}$. Trial division through 15 and 68 respectively verifies the two larger primes. Split this suffix as $[7,2,3,9,4,64,9]$. The output of the whole word is

$$
F\mathtt{2}^{8}\mathtt{33},\qquad F=E\mathtt{72333}.
$$

In the run of eight twos select the third through fifth digits. Change just this subword as follows.

| Input | Split | Output |
|---|---|---|
| 222 | 22, 2 | 2112 |
| 2112 | 2, 112 | 222227 |
| 222227 | 2, 2, 2, 2, 27 | 2222333 |
| 2222333 | 2, 2, 2, 2, 333 | 22223337 |

The resulting word is

$$
S=F\mathtt{2}^{2}\mathtt{22223337}\mathtt{2}^{3}\mathtt{33}
  =X\mathtt{33372}T,\qquad X=F\mathtt{2}^{6}.
$$

Finally, $72=2^3\cdot3^2$. The split $[333,72]$ produces $\mathtt{3337}\mathtt{22233}=\mathtt{33372}T$. Preserving $X$ and the trailing $T$ gives $S\to ST$. $\square$

## 3. A choice of suffixes in a single step

First build preservable words $V_0=T$, $V_1=S$, $V_2,\ldots$ such that for each $k\ge1$ there is a chain from $V_{k-1}$ to $V_k$ and a single replacement

$$
V_k\to V_kV_{k-1}.
$$

Lemma 2 starts the induction. Given a chain $U_0=V_{k-1}\to U_1\to\cdots\to U_h=V_k$, put

$$
D_t=V_kU_0\cdots U_{t-1}\quad(0\le t\le h),\qquad D_0=V_k.
$$

Simultaneously replace $V_k$ by $V_kU_0$ and each displayed $U_i$ by $U_{i+1}$. This gives $D_t\to D_{t+1}$ for $t<h$ and $D_h\to D_hV_k$. Set $V_{k+1}=D_h$ to complete the induction.

For $r,j\ge0$ define

$$
B_{0,j}=V_j,\qquad B_{r+1,j}=B_{r,j+1}B_{r,j},\qquad B_r=B_{r,0}.
$$

**Lemma 3.** If $0\le s<r$, then a single replacement gives

$$
B_{r,j}\to B_{r,j}B_{r-1,j}\cdots B_{s,j}.
$$

*Proof.* First, $B_{r,j+1}\to B_{r,j+1}B_{r,j}$ for all $r,j$. At level zero this is the property of the $V_j$. For the induction step, replacing both halves of $B_{r+1,j+1}$ simultaneously gives

$$
(B_{r,j+2}B_{r,j+1})(B_{r,j+1}B_{r,j})
=B_{r+1,j+1}B_{r+1,j}.
$$

Now induct on $r$ in the assertion of the lemma. The left half $B_{r-1,j+1}$ produces the whole word $B_{r,j}$ by the identity just proved. Preserve the right half $B_{r-1,j}$ if $s=r-1$, which covers the base case $r=1$. Otherwise extend it down to $B_{s,j}$ by induction in the same step. The left half always supplies a composite part. $\square$

Each $B_r$ ends in $B_0=T$, since $B_{r-1}$ is the right half of $B_r$ for $r\ge1$. In particular all the blocks end in 3.

## 4. Simultaneously prime prefixes

An affine family is *admissible* if for each prime $\ell$ some residue of the argument modulo $\ell$ makes all forms nonzero modulo $\ell$. We use the Maynard–Tao theorem in the form stated by Banks, Freiberg and Turnage-Butterbaugh [3, p. 1, after (1)]. For each $m\ge2$ and all sufficiently large $K$ depending only on $m$, any admissible family of $K$ pairwise nonproportional integer affine forms with positive slopes takes at least $m$ prime values at infinitely many positive integer arguments. The allowance of **different slopes** is important here.

Take $m=L+1$ and fix such a $K\ge3$. Put

$$
Q=\prod_{\substack{\ell\le K,\ \ell\ \mathrm{prime}\\ \ell\nmid 10}}\ell,
\qquad N=KQ+2.
$$

For $1\le a\le KQ$ let $A_a=B_{N-1}B_{N-2}\cdots B_{N-a}$ have length $d_a$ and integer value $c_a$. Then

$$
P_a(n)=10^{d_a}n+c_a
$$

appends $A_a$ to the digits of $n$. Every $A_a$ ends in 3, so $\gcd(c_a,10^{d_a})=1$. Appending another block increases the decimal fraction $c_a/10^{d_a}$ strictly, proving pairwise nonproportionality.

Since 10 is invertible modulo $Q$, at least $K$ indices have the same residue $c_a10^{-d_a}\pmod Q$. Fix $K$ such indices. For each prime dividing $Q$ all these forms vanish at just one common residue of $n$. Neither 2 nor 5 divides any value. For any other prime $\ell>K$, at most $K<\ell$ residues are forbidden. This proves admissibility. The family is fixed before we vary $n$.

For any of the infinitely many arguments supplied by the theorem, choose indices $i_0<i_1<\cdots<i_L$ with prime values. Put $p_a=P_{i_a}(n)$ for $1\le a\le L$. The nested prefixes give strict increase. The extra prime $P_{i_0}(n)$ allows us to preserve all initial digits as one prime part, regardless of how the digits of $n$ might split.

For $1\le a<b\le L$, let $r=N-i_a$ and $s=N-i_b$, so $r>s\ge2$. In $p_a$ preserve the prime prefix $P_{i_0}(n)$ and every intervening whole block. On the final block $B_r$, apply Lemma 3 with $j=0$. This appends exactly $B_{r-1}\cdots B_s$ and yields $p_b$ in one step. Since $p_1\ge n$, the first primes are unbounded.

## 5. Infinite trajectories from the same primes

The last block of every $p_a$ ends in $B_2=V_2V_1V_1V_0$. Each of these two copies of $V_1=S$ supplies two disjoint sites $\mathtt{333}$, the final three digits of $E$ and of $F$ in Lemma 2. At either site we can insert a seven immediately after the three threes by factoring 333. The rest of $S$ consists of single prime digits, and all other blocks and the prime prefix can be preserved.

Each insertion adds 7 to the digit sum. As $p_a>3$ is prime, choose one or two sites initially so that the new digit sum is divisible by 3. The output exceeds 3 and is composite. Thereafter choose any three of the four sites each time, preserving earlier sevens. The digit sum increases by 21 each time, so all outputs remain composite.

The run of sevens following the first site in each $S$ initially has length one, and the run following the second initially has length zero. A fixed digit 2 follows each run. Thus at the first site where two choices differ, one output has an extra seven where the other has a 2. The four possible triples give distinct successors at every such step. Distinct sequences of choices give distinct trajectories at their first divergence, even if they later meet. This gives $4^{\aleph_0}=2^{\aleph_0}$ trajectories, and all integer sequences together have the same cardinality. This proves Theorem 1. $\square$

## 6. A finite example

The [numerical appendix](EXAMPLE.md) proves that the prime **35333333333333333333333333333** has at least 1,024 distinct one-step prime endpoints and continuum many infinite trajectories. The finite certificate is independent of the proof of Theorem 1.

## References

1. Li Jingtao, [A401163](https://oeis.org/A401163), *The On-Line Encyclopedia of Integer Sequences*, name and comments, revision 24 (28 October 2026).
2. Li Jingtao, [*Prime Reincarnation: A Classification System for Primes Based on Digit Splitting and Prime Factorization*](https://doi.org/10.5281/zenodo.23427778), Zenodo, English version, 2026. See §2, Definitions 3–4, §4, §§5.4–5.7 and §7. The [concept DOI](https://doi.org/10.5281/zenodo.23393923) is the one linked by [1].
3. William D. Banks, Tristan Freiberg and Caroline L. Turnage-Butterbaugh, [*Consecutive primes in tuples*](https://arxiv.org/pdf/1311.7003v3#page=1), arXiv:1311.7003v3 (2014), §1, p. 1, the unnumbered Maynard–Tao theorem following equation (1).
