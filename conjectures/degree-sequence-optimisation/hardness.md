# Degree-sequence optimisation is strongly NP-complete on complete hosts

**Theorem.** Given the integer function tables and an integer threshold, deciding whether a spanning subgraph has cost at most the threshold is strongly NP-complete on complete bipartite graphs and on complete graphs. The reduction uses nonnegative cost tables whose entries and thresholds are bounded by a polynomial in the host order.

## Encoding 3-Partition by row degrees

Use the strongly NP-complete problem 3-Partition. Its input consists of $L=3m$ positive integers $a_i$ with $B/4<a_i<B/2$ and $\sum_i a_i=mB$, and its question is whether they split into $m$ triples each summing to $B$. We use the NP-hard restriction with $B$ bounded by a polynomial in the number of items. The original complexity result is due to Garey and Johnson. [Garey–Johnson](https://doi.org/10.1137/0204035)

For bin $j\in\{1,\ldots,m\}$ put $b_j=4B(m-j+1)$. The allowed degree of row $i$ when assigned to bin $j$ is $b_j+a_i$. Let $\lambda$ be the nonincreasing integer sequence of length $L$ obtained by using the block

$$\bigl(b_j+B,\ b_j+B,\ b_j-B\bigr)$$

for each $j$ in order. Put $N=\lambda_1$ and $T=\sum_i\lambda_i$. Require column $t\in\{1,\ldots,N\}$ to have degree $c_t=|\{i:\lambda_i\ge t\}|$. Thus $c$ is the conjugate partition of $\lambda$, and $\sum_t c_t=T$.

For any binary matrix with these column degrees, its nonincreasing row-degree sequence $r$ satisfies

$$\sum_{i=1}^{k} r_i\le\sum_{t=1}^N\min(k,c_t)=\sum_{i=1}^{k}\lambda_i\qquad(0\le k\le L),$$

with equality at $k=L$. The inequality counts the ones in the $k$ rows of highest degree. Conversely, those inequalities and the common total suffice by the Gale–Ryser theorem. [Gale–Ryser in the original line-sum paper, §2](https://arxiv.org/abs/2011.09932)

Let $x_+=\max(x,0)$. For any integer threshold $h$, the maximum of $\sum_{i=1}^k r_i-kh$ over $0\le k\le L$ is $\sum_i(r_i-h)_+$. The prefix bound therefore gives $\sum_i(r_i-h)_+\le\sum_i(\lambda_i-h)_+$. Use the two thresholds $h_j=b_{j+1}+B$ and $h_j+1$ for every $1\le j<m$ and define

$$g(d)=\sum_{j=1}^{m-1}\bigl((d-h_j)_++(d-h_j-1)_+\bigr),\qquad U=\sum_i g(\lambda_i).$$

Every feasible binary matrix has total row score $\sum_i g(r_i)\le U$. If equality holds, each of the individual threshold inequalities is an equality. For a list of integer degrees, the difference between the sums of the positive parts at $h_j$ and $h_j+1$ counts the degrees strictly greater than $h_j$. Both thresholds lie between the degrees allowed in bin $j+1$ and bin $j$. They also separate the corresponding blocks of $\lambda$, with its first $3j$ entries strictly above $h_j$ and all others at most $h_j$. Thus the two equalities show that the top $j$ bins contain exactly $3j$ rows and their degree sum is exactly $\sum_{s=1}^j(3b_s+B)$. Taking differences for successive bins, and using the common total for the last bin, gives exactly three rows with $a_i$-sum $B$ for every bin.

Conversely, if 3-Partition has a solution, assign the rows of each triple to one bin. The resulting row degrees are sorted by bin, since consecutive baselines differ by $4B$. Within each block, the first two entries are at most $b_j+B$, and the sum of all three equals $3b_j+B$. This gives all the required prefix inequalities, with equality at each bin boundary. Gale–Ryser supplies a binary matrix with the prescribed column degrees. Each threshold is in a gap between its bins, so the count and sum of the rows above it equal those for $\lambda$. Its row score is exactly $U$.

## Cost tables on the two host classes

For the complete bipartite host $K_{L,N}$, put $C=g(N)$, which is at least $g(d)$ for every allowed degree. Use cost $C-g(d)$ at row $i$ if $d=b_j+a_i$ for a bin $j$, and cost zero at column $t$ when its degree is $c_t$. All other table entries are $LC+1$. Set the decision threshold to $LC-U$. This is nonnegative, since $g$ is nondecreasing and every $\lambda_i\le N$. A threshold witness has allowed degrees, and its row score must be at least $U$, so the preceding argument proves the reduction.

For the complete host $K_{L+N}$, distinguish the same row vertex set $A$ and column vertex set $D$. Require each vertex $t$ of $D$ to have degree $N-1+c_t$. Let $S=\sum_{v\in A}d_G(v)$. Counting the contribution of internal edges to the difference of the two degree sums gives

$$N(N-1)+T-S=2\bigl(e(G[D])-e(G[A])\bigr)\le N(N-1).$$

In particular $S\ge T$. Equality forces $D$ to induce a clique and $A$ to induce an independent set. Their cross edges then form a binary matrix with column degrees $c_t$ and row degrees given by the vertices of $A$.

Use cost $P d+C-g(d)$ for allowed degrees at the row vertices, where $P=LC+1$. Use cost zero for the required degree at each column vertex and give every disallowed degree a penalty greater than $PT+LC$. Set the threshold to $PT+LC-U$. At any threshold witness all degrees are allowed. If $S\ge T+1$, the cost is at least $P(T+1)>PT+LC$. Therefore $S=T$ and the matrix reduction applies. In the other direction, a matrix solution gives a threshold witness by adding all edges inside $D$ and none inside $A$.

## Complexity and audit

The reduction has polynomial length because $N=4Bm+B$ and the restricted 3-Partition inputs have polynomially bounded $B$. Every allowed degree and every threshold $h_j$ is bounded by the host order. The score function adds $2(m-1)$ terms, each bounded by $N$ on allowed row degrees. This bounds $C$, $U$, $P$, $T$, and all cost table entries by polynomials in the host order. In the complete case, for example, the disallowed penalty can be $PT+LC+1$. All costs are nonnegative. Both decision problems are in NP because an edge set certifies its degrees and cost. This proves strong NP-completeness in both cases.

The converse complexity implication also holds. If P = NP, binary search on the cost yields an optimal value in polynomial time. The bounds for the search interval are obtained by summing the extreme entries of each table. Recover an optimal subgraph by fixing edges one at a time and querying the polynomial-time decision procedure for the NP language with the additional fixed-edge conditions. This gives the claimed equivalence to P = NP. The result requires per-vertex cost tables, as allowed in the original conjecture. [Statement and literature](status.md)

A finite cross-check enumerated 402,684 row assignments on 161 valid 3-Partition inputs, including 48 negative instances. It compared the threshold condition with a separate recursive triple search and constructed a binary matrix for every successful allocation using the bipartite Havel–Hakimi procedure. It also checked the complete-host penalty inequality whenever the row degree total exceeded $T$. The proof above covers all inputs. [Reproduce the cross-check](verify.py)
