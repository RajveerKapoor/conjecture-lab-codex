# The Tout–Dabboucy–Howalla conjecture

A finite simple 2-regular graph admits a bijection from its vertices to the integers from 1 through its order, with coprime labels at the ends of every edge, exactly when it has at most one odd cycle component.

## Proof

First take the union of all even cycles. Write their lengths as $2s_1,\ldots,2s_k$, where each $s_i\ge 2$, and put $s=\sum_i s_i$. Partition the columns of the two-row ladder of width $s$ into consecutive blocks of widths $s_i$. In each block take both horizontal rows and the two end rungs. These edges form a cycle of length $2s_i$, including when $s_i=2$. Each vertex of the ladder occurs in exactly one of these cycles. A prime labeling of this one ladder therefore gives every label from 1 to $2s$ exactly once on the desired union. Ghorbani and Kamali supply the ladder labeling in Theorem 1. An empty union uses no labels. [Prime Labeling of Ladders, version 3](https://arxiv.org/abs/1610.08849v3)

If one odd cycle of length $b$ is present, assign it the interval from $2s+1$ through $2s+b$. Theorem 3(i) of Bani Mostafa A. and Ghorbani gives a Hamilton cycle in the coprimality graph on this interval because its starting integer and its length are both odd. This is exactly the odd-component extension in Schroeder's correction. [Hamiltonicity of a coprime graph](https://arxiv.org/abs/2005.06308) · [Schroeder, §3](https://archive.intlpress.com/site/pub/files/_fulltext/journals/joc/2024/0015/0001/JOC-2024-0015-0001-e007.pdf)

Conversely, for a graph of order $N$ with $r$ odd cycle components, the independence number is $(N-r)/2$. All vertices with even labels must be independent. Their number is $\lfloor N/2\rfloor$, which exceeds $(N-r)/2$ when $r\ge2$, since $N$ and $r$ have the same parity. This proves both directions.

## An exact minimum for graphs of maximum degree two

For any nonempty finite simple graph $G$ of maximum degree at most two, let $r$ be the number of odd cycle components and $q$ the number of path components with an odd number of vertices. An isolated vertex is a path of order one. The smallest possible largest label in any injective positive coprime labeling is

$$
\operatorname{pr}(G)=N+\max(0,r-q-1).
$$

Indeed, $\alpha(G)=(N+q-r)/2$, by adding the independence numbers of the individual paths and cycles. At least $N-\alpha(G)$ labels must be odd. If the largest label is $L$, then $L\ge 2(N-\alpha(G))-1$, as well as $L\ge N$.

For the upper bound, label the even cycles together by the ladder construction. Append all even-order paths using consecutive integers along each path. The next unused integer is odd. Label the odd cycles in turn on consecutive odd-start intervals by the cited interval theorem. Between successive odd cycles, the first available integer is even. Use an unused odd-order path on consecutive labels if available, which makes the next starting integer odd. Otherwise skip this one even integer. After the last odd cycle, append the remaining paths consecutively. When there are no odd cycles, simply append all remaining paths. The construction skips exactly $\max(0,r-q-1)$ labels and makes no other gaps. The lower bound is attained.

The special case of two odd cycles appears in earlier work by Asplund and Fox. Komarullah, Wijaya, Hidayat and Krisnawati treat several infinite families of repeated odd cycles. The argument here also permits arbitrary mixed cycle lengths and arbitrary path components. [Asplund–Fox](https://math.colgate.edu/~integers/t24/t24.pdf) · [Komarullah et al.](https://doi.org/10.26554/sti.2026.11.4.1300-1310)
