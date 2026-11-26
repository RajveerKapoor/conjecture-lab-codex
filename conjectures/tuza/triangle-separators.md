# Reducing Tuza’s conjecture across shared triangles

## A packing and transversal lemma

Let $\mathcal H_1,\mathcal H_2$ be hypergraphs on finite sets $V_1,V_2$, with no empty hyperedges. Write $\nu$ for the maximum number of pairwise disjoint hyperedges and $\tau$ for the smallest size of a subset of the ground set that meets every hyperedge. Deleting a ground element removes every hyperedge containing it. Let $S=V_1\cap V_2$ and let $c\ge1$ be an integer.

Suppose $\tau\le c\nu$ after any ground-element deletions in either side. If $|S|\le c$, or if $|S|=c+1$ and $S$ itself is a hyperedge of both sides, then $\tau\le c\nu$ in the union.

**Proof.** Put $k_i=\nu(\mathcal H_i-S)$ and $k=k_1+k_2$. A packing in one side and a packing in the other interior are disjoint. The two interiors already give $\nu\ge k$. If $\nu=k$, each side has packing number $k_i$, and the union of their transversals has size at most $ck$. If $|S|\le c$ and $\nu\ge k+1$, delete $S$ and use interior transversals at cost at most $ck+c$.

Now suppose $|S|=c+1$ and $S$ is a hyperedge, so $\nu\ge k+1$. If $\nu\ge k+2$, deleting $S$ and using interior transversals costs at most $ck+c+1\le c\nu$. It remains to take $\nu=k+1$.

Call $v\in S$ active in side $i$ if retaining it as the only shared element increases the packing number above $k_i$. The increase is exactly one. If some $v$ is inactive in both sides, delete $S\setminus\{v\}$ and take transversals in the two remaining sides at cost at most $ck+c$ in total.

Otherwise every element of $S$ is active somewhere. Distinct elements active on opposite sides would supply a combined packing of size $k+2$, since each of the two packings uses just its assigned shared element. Thus one side, say the first, has all of $S$ active. Indeed, if both sides had active elements, their active sets would both have to be the same singleton, which cannot cover $S$.

Take a transversal $X$ of the first side of size at most $c(k_1+1)$, using $\nu(\mathcal H_1)\le \nu-k_2=k_1+1$. Since it covers the shared hyperedge, choose $v\in X\cap S$. A first-side packing of size $k_1+1$ using only $v$ from $S$ is disjoint from every packing of $\mathcal H_2-(X\cap S)$. Thus the latter has packing number $k_2$, and a transversal there of size at most $ck_2$ combines with $X$ to cover the union at total cost at most $c(k+1)$.

## Triangle incidence and vertex separators

Use graph edges as ground elements and the edge sets of triangles as hyperedges. Suppose $E(G)$ is a union of two proper subsets $E_1,E_2$, every triangle has all its edges in one subset, and $S=E_1\cap E_2$ has size at most two or is the edge set of a triangle. Let $G_i$ have edge set $E_i$. Because the sides contain all triangles supported on their edges, a common triangle occurs in both sides. Ground-element deletion is ordinary edge deletion, so the lemma with $c=2$ proves Tuza’s inequality for $G$ if it holds for every subgraph of $G_1$ and $G_2$.

For the incidence formulation, use a bipartite graph whose nodes are the graph edges and the triangles. Join an edge to the triangles containing it. Removing the nodes for $S$ separates this incidence graph into components. A triangle whose edges all lie in $S$ can be ignored in taking components. Every other triangle must have all its edges outside $S$ in a single component. Thus if the remaining nodes representing graph edges lie in two or more components, split these components into two nonempty groups and add all of $S$ to both edge sets. The resulting sides satisfy the preceding conditions.

Take a counterexample with the fewest edges and then the fewest vertices. Every edge lies in a triangle, since deleting an edge contained in no triangle leaves $\nu$ and $\tau$ unchanged. There are no isolated vertices. By the incidence argument, deleting at most two edge nodes or the three edge nodes of a triangle cannot separate the remaining edge nodes. Now let $W$ be any vertex separator of size at most three in the original graph. Splitting the components of $G-W$ into two nonempty groups induces two subgraphs sharing only the edges of $G[W]$. Both have edges outside their intersection, since every vertex of $G$ is incident to an edge. All triangles lie on one side. The shared edges have size at most two or form a triangle, a contradiction. Since graphs of order at most four satisfy the inequality, the smallest counterexample must be 4-connected.

The incidence restriction also applies to separations that do not arise from a graph vertex separator. The proof uses the specific shape of the shared edge set only to ensure the presence of a common triangle when it has three edges. The general conjecture remains open.

The audit also checked the separator lemma by exhaustive enumeration for two sides with three shared elements and two private elements each. Of the 512 possible 3-uniform families per side that include the shared triple, 511 satisfied the hypothesis on every ground-element restriction. Direct packing and transversal calculations verified the bound on all 261,121 unions of admissible sides.
