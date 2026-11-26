# Reducing Jones’s conjecture across clique separators

For a finite simple graph $G$, let $\tau(G)$ be its minimum feedback vertex set size and $\nu(G)$ its maximum number of vertex-disjoint cycles. Let $G=G_1\cup G_2$ be the union of two induced subgraphs meeting in a clique $S$ of size at most three.

**Theorem.** If $\tau(H)\le 2\nu(H)$ for every induced subgraph $H$ of either $G_1$ or $G_2$, then $\tau(G)\le 2\nu(G)$. In particular a smallest planar counterexample to Jones’s conjecture has no separating triangle.

## Gluing forests and counting packings

When feedback vertex sets have been chosen on the two sides, removing their union gives a forest on each side. Their intersection is the induced graph on the remaining shared vertices. It is a clique and, because each side is a forest, it has at most two vertices. The union of two forests along an empty graph, one vertex or one common edge is a forest. In the edge case the common edge is already the unique path between its endpoints on each side, so the sides cannot combine to produce a new cycle.

Put $k_i=\nu(G_i-S)$ and $k=k_1+k_2$. Since the interiors are disjoint, $\nu(G)\ge k$. If $|S|\le2$ and $\nu(G)\ge k+1$, delete $S$ and use feedback vertex sets of size at most $2k_i$ in the interiors, with total at most $2k+2$. If $\nu(G)=k$, then $\nu(G_i)=k_i$ for each $i$, since a packing in $G_i$ can be combined with one in the other interior. Glue two feedback vertex sets of size at most $2k_1$ and $2k_2$. This covers the smaller cliques, including disjoint pieces.

## A shared triangle

Suppose $|S|=3$. A packing of $k$ cycles in the interiors together with $S$ gives $\nu(G)\ge k+1$. If $\nu(G)\ge k+2$, deleting all of $S$ and feedback vertex sets of the interiors costs at most $2k+3\le 2\nu(G)$. If one interior has a feedback vertex set of size at most $2k_i-1$, the same strategy costs at most $2k+2$. We may therefore assume $\nu(G)=k+1$ and $\tau(G_i-S)=2k_i$ for both $i$.

For $v\in S$, say that $v$ increases the packing on side $i$ if $\nu(G_i-(S\setminus\{v\}))=k_i+1$. These are the only two possibilities, because adding one vertex increases the packing by at most one. If some $v$ increases the packing on neither side, keep $v$, delete the other two vertices of $S$, and take feedback vertex sets of size at most $2k_i$ in the resulting side graphs. The forests glue at at most one vertex, giving the bound.

Otherwise every vertex of $S$ increases the packing on at least one side. If distinct vertices $v,w$ increase the packings on opposite sides, combine those two packings. They are disjoint because each uses only its own interior and its assigned vertex of $S$. This gives $k+2$ disjoint cycles, a contradiction. Thus one side has all three vertices that increase the packing and the other side has none. To see this, if both sides had at least one, the absence of a distinct pair would force their two sets to be the same singleton, which cannot cover $S$.

Without loss of generality, let side 1 have all three. Use a feedback vertex set $X$ of $G_1$ of size at most $2k_1+2$, since $\nu(G_1)\le\nu(G)-k_2=k_1+1$. The shared triangle forces $X$ to meet $S$, while the tight interior bound $\tau(G_1-S)=2k_1$ forces $|X\cap S|\le2$. If $|X\cap S|=2$, then $G_2-(X\cap S)$ has packing size $k_2$ because its only remaining shared vertex does not increase the packing on side 2. If $X\cap S=\{a\}$, then $\nu(G_2-a)=k_2$ as well. Otherwise a packing of $k_2+1$ cycles there could be combined with a packing of $k_1+1$ cycles on side 1 restricted to its interior and $a$, again contradicting $\nu(G)=k+1$.

In both cases take a feedback vertex set $Y$ of $G_2-(X\cap S)$ of size at most $2k_2$. After deleting $X\cup Y$, the two sides are forests and share a clique of size at most two. The gluing argument completes the proof with $|X\cup Y|\le 2k+2=2\nu(G)$.

## Audit and application

A separating triangle in a smallest planar counterexample gives two proper induced planar sides, and all their induced subgraphs are smaller planar graphs. The theorem would give the inequality for the original graph. The argument uses no planarity until this application and also lets one glue hereditary families satisfying the bound along cliques of size at most three. A three-vertex separator with missing edges need not provide the shared cycle or the forest gluing property used here. The general planar case remains open. [Statement and prior bounds](status.md)
