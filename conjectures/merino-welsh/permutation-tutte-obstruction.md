# An obstruction to bounding each spanning tree separately

**Status.** Partial progress on the Merino–Welsh conjecture. The result concerns the contribution of a single spanning tree to two Tutte evaluations. The inequality for the graph remains open.

For a spanning tree $T$ of a connected multigraph $G$, its local basis exchange graph $H(G,T)$ has parts $T$ and $E(G)\setminus T$. A tree edge $e$ is adjacent to a non-tree edge $f$ precisely when $e$ belongs to the tree path between the endpoints of $f$. In a bipartite graph $H$ with ordered parts $A,B$, independently label each vertex uniformly in $[0,1]$ and call a vertex active if its label exceeds all its neighbors' labels. Write $i_A$ and $i_B$ for the two activity counts and $P_H(x,y)=\mathbb E[x^{i_A}y^{i_B}]$, with $0^0=1$. For the exchange graphs of $G$, with the tree part first, the ordinary Tutte polynomial is the sum of $P_{H(G,T)}$ over all spanning trees $T$. This is the permutation Tutte polynomial of Beke, Csáji, Csikvári and Pituk. [Permutation Tutte polynomial, Lemma 3.1 and Lemma 5.4](https://arxiv.org/html/2311.01936v3)

The result below gives 2-vertex-connected planar loopless multigraphs $G$ and trees $T$ for which **both** $P_{H(G,T)}(2,0)$ and $P_{H(G,T)}(0,2)$ tend to zero. In every case $P_{H(G,T)}(1,1)=1$. A [second construction](permutation-tutte-simple.md) gives the same endpoint behavior in 2-connected simple graphs. This rules out a universal per-tree lower bound at either endpoint, even allowing the choice of endpoint to depend on the tree. Any route through these summands must account for contributions from other trees.

## An exchange graph with a small product

For $k\ge 2$, let $J_k$ consist of $K_{k,k}$ on parts $X,Y$, with one new leaf $z_j$ adjacent to each vertex $y_j$ of $Y$. Put $X$ and the leaves in the first part. This is exactly $H_{k,k,k}$ in Beke et al. Their paper establishes failures of the product bound for this family. The calculation below gives a uniform exponential upper bound. [Permutation Tutte polynomial, §4.1](https://arxiv.org/html/2311.01936v3#S4.SS1)

Write $p_k=P_{J_k}(2,0)$ and $q_k=P_{J_k}(0,2)$. For $p_k$, omit the constraint that all vertices of $Y$ be inactive. Condition on their labels $y_1,\ldots,y_k$, and let $s=\max_j y_j$. A vertex of $X$ contributes expected weight $2-s$, and leaf $z_j$ contributes expected weight $2-y_j$. Conditional on the $Y$ labels these factors are independent. Splitting according to which $y_j$ is the maximum gives

$$
p_k\le k\int_0^1 (2-s)^{k+1}(2s-s^2/2)^{k-1}\,ds
\le 4k\left(\frac{8}{3\sqrt3}\right)^{k-1}.
$$

For the last bound, the factor $(2-s)^2$ is at most $4$. The remaining base $(2-s)(2s-s^2/2)$ equals $u(4-u^2)/2$ when $u=2-s\in[1,2]$ and has maximum $8/(3\sqrt3)$ at $u=2/\sqrt3$.

For $q_k$, condition on the maximum label $t$ among the $k$ vertices of $X$. The density of $t$ is $kt^{k-1}$. Inactivity of all leaves requires $z_j<y_j$ for each $j$. Inactivity of all core vertices of $X$ requires at least one $y_j>t$. After integrating the $z_j$ labels, a vertex $y_j<t$ contributes density $y_j$ and a vertex $y_j>t$ contributes density $2y_j$, since in the latter case it is active. Subtracting the case in which every $y_j<t$ gives

$$
q_k=k\int_0^1 t^{k-1}\left[(1-t^2/2)^k-(t^2/2)^k\right]dt
\le k\left(\frac{2\sqrt2}{3\sqrt3}\right)^{k-1}.
$$

The upper bound drops the nonnegative term being subtracted and uses $1-t^2/2\le 1$. The function $t(1-t^2/2)$ attains its maximum at $t=\sqrt{2/3}$. Thus

$$
p_kq_k\le 4k^2\left(\frac{16\sqrt2}{27}\right)^{k-1}. \tag{1}
$$

## A bound for adding one vertex

Consider an ordered bipartite graph $H$ on $n$ vertices, with parts $A,B$ and no isolated vertices. Form $H'$ by adding one vertex $w$ to $B$ with neighborhood $S\subseteq A$ of size $d$. Then

$$
P_{H'}(2,0)\le P_H(2,0),\qquad P_{H'}(0,2)\le 2\binom nd P_H(0,2). \tag{2}
$$

For the first bound, keep the old relative order when dropping $w$. The activity of old $B$ vertices stays fixed. An $A$ vertex can lose activity when $w$ is added, and an active $w$ forces the $H'$ weight to zero. This gives the bound for each ordering.

For the second bound, take a uniform ordering of $H'$. Delete $w$ and move all members of $S$ to the first $d$ positions, keeping their old relative order and keeping the order of all other old vertices. This produces the uniform ordering of $H$ conditioned on $S$ lying in its first $d$ positions. Each vertex of $S$ has an old neighbor in $B$, hence is inactive after the move. The activity of $A\setminus S$ is unchanged from $H'$. Each old $B$ vertex can only gain activity when $S$ moves to the beginning. On every ordering of positive $H'$ weight at $(0,2)$, the repaired ordering has $H$ weight at least half that weight, since deleting $w$ removes a factor of at most two. The claim also holds for zero-weight orderings. Averaging, and then using that the conditioning event has probability $1/\binom nd$, proves (2).

## Planar graph realization

Construct $L_k$ from a path of $k$ edges by doubling each path edge and adding $k$ parallel edges between the endpoints of the path. Let $T_L$ use one edge from each doubled pair. Each of the $k$ closing edges meets all $k$ tree edges in its exchange neighborhood, and each unused duplicate meets exactly its tree-edge mate. So $H(L_k,T_L)$ is $J_k$ with the parts swapped.

Construct $R_k$ from two distinct vertices $r,s$ by joining them with one path of length $k$ and $k$ paths of length two, all with disjoint interiors. Let $T_R$ contain the long path and the first edge out of $r$ of each two-edge path. Every remaining edge has an exchange neighborhood consisting of the entire long path and its own first edge. So $H(R_k,T_R)$ is $J_k$ with its original parts.

Identify one endpoint of the path in $L_k$ with $r$ of $R_k$, calling the common vertex $v$. Draw the two pieces with the first tree edge of the long path of each piece bordering the common outer face. Then add an edge $w$ between the other endpoints of these two tree edges, drawing it through the common face. This gives a planar, loopless graph $G_k$. Both pieces are 2-vertex-connected, including for $k=2$. Deleting $v$ leaves the two connected pieces joined by $w$. Deleting any other vertex leaves the pieces connected through $v$. Consequently $G_k$ is 2-vertex-connected.

The tree $T=T_L\cup T_R$ spans $G_k$. Its local exchange graph starts with a disjoint union of $J_k$ and the part-swapped copy. The fundamental path of $w$ has length two, so the new vertex $w$ in the non-tree part has exactly two old tree neighbors. Before adding it, both endpoint evaluations equal $p_kq_k$ by independence across components. The disjoint union has $6k$ vertices and no isolated vertices. Equations (1) and (2) give

$$
\max\{P_{H(G_k,T)}(2,0),P_{H(G_k,T)}(0,2)\}
\le 8k^2\binom{6k}{2}\left(\frac{16\sqrt2}{27}\right)^{k-1}\longrightarrow 0.
$$

For an explicit witness, take $k=256$. Since $16\sqrt2/27<6/7$ and $(6/7)^5<1/2$, the exponential term is less than $2^{-51}$. The coefficient $8k^2\binom{6k}{2}$ is less than $2^{40}$, so the maximum is less than $2^{-11}$.

## Attribution and scope

Beke, Csáji, Csikvári and Pituk introduced the permutation Tutte polynomial, its transfer to the ordinary Tutte polynomial, and the $H_{a,b,c}$ family including its product counterexamples. The calculation here uses their family and gives an analytic decay estimate, an explicit graphic realization, and a 2-connected planar realization in which both endpoints decay. Searches for these graphic constructions found no prior source in the literature checked on 26 November 2026 IST. There is no claim of priority. The planar construction allows parallel edges, and the graph-wide sum over trees remains the open step. [Permutation Tutte polynomial](https://arxiv.org/html/2311.01936v3)

## Audit

- The integrals use distinct labels almost surely. In the first integral the factor for the maximum label includes the leaf adjacent to its vertex. In the second integral, subtraction enforces at least one core $Y$ label larger than the largest $X$ label.
- Independent exact order counting uses the fact that the first vertex in a low-to-high order is active precisely when it is isolated in the remaining induced graph. It gave $(p_k,q_k)=(23/6,1/2),(491/70,71/210),(149/12,13/60)$ for $k=2,3,4$. In all three cases the second integral and the product bound agreed with the exact check.
- The repair in (2) preserves uniformity within the two parts of the forced split in the order, and every moved vertex has an old neighbor on the other side of the bipartition. Exact order counts checked (2) on all 265 labeled $3$-by-$3$ bipartite graphs without isolated vertices and all eight possible neighborhoods of the added vertex.
- The two original tree edge counts are $k$ and $2k$. Their union spans after the identification, and the extra edge's fundamental path uses exactly the two edges incident to the identified vertex. The $k=256$ estimate was checked with exact rational comparisons.
