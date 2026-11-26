# Refutation of the upper orientable total domination vertex-deletion conjecture

For each integer $d\ge 2$, there is a finite simple connected graph $G$ with a vertex $w$ of degree $d$ such that $G-w$ is connected and contains a cycle, and

$$
\operatorname{DOM}_t(G)-\operatorname{DOM}_t(G-w)=d+1.
$$

Thus the difference in the [vertex-deletion conjecture](status.md) is unbounded. The same expression $d+1$ is a sharp general upper bound for vertices of degree $d\ge2$.

An orientation is valid when every vertex has positive indegree. A total dominating set must contain an in-neighbor of every vertex, including each member of the set. Let $\gamma_t(D)$ be the minimum size of such a set in $D$, and let $\operatorname{DOM}_t(G)$ be the maximum of $\gamma_t(D)$ over all valid orientations of $G$.

## Counterexamples

Write $m=d-1$. Build a graph $H$ with $m$ vertex-disjoint triangles on $x_i,y_i,z_i$ for $1\le i\le m$. Attach a leaf $p_i$ to $x_i$, a leaf $q_i$ to $y_i$, and a leaf $b_i$ to $z_i$. Join consecutive vertices $y_i,y_{i+1}$ to form a path through the triangles. Add one more leaf $a$ at $y_1$. The graph $G$ is obtained by adding $w$ with neighbors $a,b_1,\ldots,b_m$. Then $G-w=H$, and both graphs are connected and contain a triangle.

In every valid orientation of $H$, the leaves have no outgoing arcs. Their three types force all $3m$ triangle vertices into every total dominating set. Conversely, all triangle vertices together dominate every vertex because only triangle vertices have any outgoing arcs. A valid orientation exists by directing the triangles cyclically and the leaf edges toward their leaves, with either direction on each path edge. Hence $\operatorname{DOM}_t(H)=3m$.

Use the following orientation $D$ of $G$.

- On triangle $i$, direct $z_i\to x_i$, $x_i\to y_i$, and $z_i\to y_i$.
- Direct the leaf edges as $x_i\to p_i$ and $y_i\to q_i$, and the path edges as $y_i\to y_{i+1}$.
- Direct the remaining edges as $y_1\to a\to w$ and $w\to b_i\to z_i$.

Every vertex has positive indegree. The following table gives a vertex that has the indicated sole in-neighbor.

| Vertex that needs domination | Its sole in-neighbor |
| --- | --- |
| $p_i$ | $x_i$ |
| $q_i$ | $y_i$ |
| $x_i$ | $z_i$ |
| $z_i$ | $b_i$ |
| $b_i$ | $w$ |
| $w$ | $a$ |

Thus every total dominating set contains the $4m+2$ nonleaf vertices. In any valid orientation of $G$, those vertices form a total dominating set, since a leaf has no outgoing arcs. Therefore $\operatorname{DOM}_t(G)=4m+2$, and the difference is $m+2=d+1$.

## A sharp replacement bound

Let $G$ and $H=G-w$ both admit valid orientations. We prove

$$
\operatorname{DOM}_t(G)\le \operatorname{DOM}_t(H)+d_G(w)+1.
$$

For an arbitrary orientation $F$ of $H$, define $\eta(F)$ as the minimum size of a set containing an in-neighbor of each positive-indegree vertex. The requirement ignores vertices of indegree zero, which we call sources. In a valid orientation $\eta$ equals $\gamma_t$.

Suppose $u_0$ is a source of $F$. Some vertex reachable from $u_0$ has indegree at least two. Otherwise the reachable set has no edges leaving it, and it has no edges entering it because every vertex other than $u_0$ already has an in-neighbor in it. It would be an entire connected component of $H$ with exactly one fewer edge than vertex, hence a tree. Such a component cannot have an orientation with positive indegree everywhere.

Take a shortest directed path $u_0u_1\cdots u_\ell$ to a vertex of indegree at least two. The interior vertices each have indegree one. Reversing this path produces an orientation $F'$ with one fewer source. In $F'$, each $u_j$ for $0\le j<\ell$ has sole in-neighbor $u_{j+1}$. Let $T$ attain $\eta(F')$. Then $T$ contains $u_1,\ldots,u_\ell$. In $F$, each interior vertex $u_j$ needs $u_{j-1}$, so $T\cup\{u_0\}$ meets those requirements. At $u_\ell$ the remaining in-neighborhood in $F'$ is a nonempty subset of the old one, so $T$ meets the old requirement as well. All in-neighborhoods off the path are unchanged, and $u_0$ had no requirement in $F$. Consequently $\eta(F)\le\eta(F')+1$. Iterating over the $s$ sources of $F$ gives

$$
\eta(F)\le\operatorname{DOM}_t(H)+s.
$$

Now let $D$ be a valid orientation of $G$ and let $F=D-w$. The $s$ sources that appear in $F$ are all out-neighbors of $w$ in $D$. To a set attaining $\eta(F)$, add $w$ to dominate those sources and add any in-neighbor of $w$ to dominate $w$. This proves $\gamma_t(D)\le\operatorname{DOM}_t(H)+s+2$. Since $w$ has positive indegree in $D$, we have $s\le d_G(w)-1$, giving the stated bound after maximizing over $D$. In the examples above the displayed orientation has $s=m$ and reaches equality. If $s=0$, adding just an in-neighbor of $w$ suffices.

## Audit

- The proof uses the upper orientable parameter. The value on $H$ is checked for every valid orientation, and the orientation on $G$ reaches a matching upper bound for every valid orientation of $G$.
- Path edges can add incoming arcs at $y_i$ only. No row in the sole-in-neighbor table depends on the in-neighborhood of a $y_i$. The leaves $a,b_i$ in $H$ all have degree two in $G$.
- The source-repair argument uses admissibility of $H$ to rule out a tree component. It counts sources of $D-w$, where deleting $w$ may destroy validity. The comparison at the final vertex of the reversed path needs its original indegree to be at least two.
- The companion program exhausts all orientations and all candidate total dominating sets up to the first minimum for $m=1,2$. It yields $\operatorname{DOM}_t(G),\operatorname{DOM}_t(H)$ equal to $(6,3)$ and $(10,6)$, respectively. The explicit argument establishes the result for every $m$.
