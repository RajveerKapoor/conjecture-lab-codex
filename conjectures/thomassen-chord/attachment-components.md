# Attachment components of a chordless cycle

These are partial results on [Thomassen’s chord conjecture](status.md). Contracting the components outside a putative chordless longest cycle gives an equivalent conjecture on graphs consisting of an induced cycle and an independent set. The contraction also makes it possible to rule out connected attachment incidence and some disconnected configurations.

## Contraction

Let $C$ be an induced cycle of a simple 3-connected graph $G$. Contract each component of $G-V(C)$ to a new vertex, which we call a hub. Discard loops and parallel copies of edges. Write $Q$ for the resulting graph and $I$ for its bipartite subgraph of hub–cycle edges, including all vertices.

Every hub has at least three distinct neighbors on $C$. A smaller attachment set would separate its original component from a surviving vertex of $C$ upon deletion of at most two vertices. Every vertex of $C$ has at least one hub neighbor because $C$ is induced and the original minimum degree is at least three.

The quotient $Q$ is 3-connected. Removing at most two cycle vertices leaves a connected graph by taking the quotient of the connected corresponding deletion in $G$. When at most one deleted vertex lies on $C$, the surviving cycle vertices contain a connected path or cycle. Each surviving hub has a surviving neighbor there. There is at least one hub, so $Q$ has at least four vertices.

Any cycle of $Q$ lifts to a cycle of at least the same length in $G$. Replace its two spokes through each used hub by a path through the corresponding original component, including the same cycle endpoints. The component is connected and has at least one attachment edge at each endpoint. The replacements for distinct hubs have disjoint interiors. Thus if $C$ is longest in $G$, it remains longest in $Q$. Conversely any counterexample on such a quotient is itself a counterexample to the conjecture. The quotient $I$ is connected exactly when $G-E(C)$ is connected.

## Parity and omitted cycle vertices

In a connected graph, an even set of vertices is the odd-degree set of an edge subset. For example, use a spanning tree, root it, and retain the edge from a child to its parent exactly when the child subtree contains an odd number of prescribed vertices.

For each component of $I$ with an odd number of cycle vertices, choose one of its cycle vertices that is not a cut vertex of that component. Write $S$ for the set of chosen vertices and suppose it is independent on $C$. When all components have even counts, use $S=\varnothing$. Each component of $I-S$ has an even number of cycle vertices. Apply the parity fact in each such component to select spokes making exactly the vertices of $V(C)\setminus S$ odd. Add all of $C$, and discard hubs which have degree zero. The resulting graph $F$ is connected, with odd-degree vertices exactly $V(C)\setminus S$. No two even-degree vertices are adjacent. Hubs are independent, the selected vertices in $S$ are independent on $C$, and spokes at $S$ were deleted before choosing the odd-degree set.

Thomassen’s extension of the lollipop theorem gives a cycle $C'$ in $F$ distinct from $C$ and containing every odd-degree vertex. Let $T=V(C)\setminus V(C')\subseteq S$, $t=|T|$, and let $b$ count its used hubs. Since $T$ is independent, precisely $|C|-2t$ edges of $C$ remain among surviving cycle vertices. Both edges of $C'$ at each used hub are spokes. Consequently

$$
 |C|-t+b=|C'|\le |C|-2t+2b,
$$

so $b\ge t$ and $|C'|\ge |C|$. If equality holds, then $b=t$ and every surviving edge of $C$ belongs to $C'$. In this case $t>0$, since $t=0$ and $b=0$ would give $C'=C$. Every omitted cycle vertex leaves one missing incidence at each of its two neighbors. Every used hub restores exactly two such incidences in a single component of $I$. The theorem used for finding the second cycle is from Thomassen. [Thomassen, Theorem 2 and Lemma 1](https://doi.org/10.1016/j.jctb.2026.03.001)

Two consequences follow.

- Label each cycle vertex by its component of $I$. For $s\in S$, take the vector over $\mathbb F_2$ with a contribution of one at the label of each of its cycle neighbors. If the vectors for $S$ are linearly independent, equality is impossible. Indeed the omissions would give a nonempty set of vectors with zero sum, since each restored pair contributes zero in its component. Equivalently, in the multigraph on component labels with one edge per selected gap, the edges must form a forest, with loops and parallel pairs counted as cycles. This also handles $S=\varnothing$.
- Suppose there are exactly two odd components and an independent choice $S=\{s,t\}$ for them. If, in one direction around $C$, the two neighbor labels on the sides of $s$ are $A,B$ and those on the sides of $t$ are $B,A$ for distinct $A,B$, equality is impossible. Omitting just one fails the parity check. Omitting both leaves two paths, one with both endpoints labeled $A$, the other with both labeled $B$. Each used hub would close the path of its own label. The result would be two cycles, whereas $C'$ is one cycle.

## Connected incidence

Suppose $I$ is connected. If $|C|$ is even, $S=\varnothing$ gives a strictly longer cycle. When $|C|$ is odd, the following counting lemma supplies selectable vertices.

**Lemma.** In a connected simple bipartite graph with parts $R$ and $H$, if every vertex in $H$ has degree at least three, then strictly more than half the vertices of $R$ are non-cut vertices.

If the graph has no edges, its single vertex belongs to $R$ and the lemma holds. Otherwise use the block–cut tree with bridges as blocks and root it at a block. Give a vertex of $R$ weight $1$ if it is not a cut vertex and weight $-1$ otherwise. Give each vertex of $H$ weight zero. A branch from a cut vertex to a child block consists of the vertices in that block and all its descendants, excluding the cut vertex itself. Prove from the leaves upward that a branch from $R$ has weight at least two and one from $H$ has weight at least one.

Within a child block, every newly encountered vertex of $R$ contributes at least one together with its own descendant branches. If it is a cut vertex, it has weight $-1$ and at least one child branch of weight at least two. Each newly encountered vertex of $H$ together with its descendants contributes a nonnegative weight. A branch from $H$ has at least one newly encountered vertex of $R$. A branch from $R$ through a nonbridge block has at least two new vertices of $R$ unless the block has exactly two vertices in that part. In that exception at least two vertices of $H$ have block degree two, so each has a child block by the global degree hypothesis. They contribute at least one each. For a branch from $R$ through a bridge, the new hub has at least two other rim neighbors in its child blocks. These are distinct and each contributes at least one. This proves both inductive bounds. Finally the root block includes a vertex of $R$, contributing at least one together with descendants, and all other contributions are nonnegative. The total weight is positive, proving the lemma.

Apply the lemma with $R=V(C)$. More than half the cycle vertices are selectable, so there are two consecutive ones. If $C$ is a triangle, any hub with three neighbors already gives a longer cycle, so assume $|C|\ge4$. For each selectable vertex $s$ separately, apply the parity argument with $S=\{s\}$. If no longer cycle exists, equality forces a hub joined to both cycle neighbors of $s$.

Write the consecutive selectable vertices as $c_i,c_{i+1}$. Their hubs give two paths $c_{i-1}h_ic_{i+1}$ and $c_i h_{i+1}c_{i+2}$. The hubs are distinct, since a hub with consecutive neighbors on $C$ would replace one edge of $C$ by a two-edge path and already give a longer cycle. Remove $c_{i-1}c_i$ and $c_{i+1}c_{i+2}$ from $C$ and join the resulting two paths using the two displayed paths. This gives a single cycle of length $|C|+2$, a contradiction. The same argument applies if there is exactly one odd component and it contains two consecutive selectable cycle vertices.

## Audit and scope

- The quotient preserves 3-connectivity because a deletion involving a hub leaves at most one deleted cycle vertex. The process preserves the relevant length comparison only in the needed direction, from cycles in the quotient to cycles in the original graph.
- The parity argument first deletes spokes incident with $S$. An even vertex in $S$ on $C$ would otherwise be adjacent to an even hub. Any hub used in an equality cycle always restores two incidences of the same component label, including when one surviving cycle vertex has two omitted neighbors.
- The counting lemma needs degree at least three on the hub side. The block with exactly two rim vertices depends on simplicity, which holds in the defined quotient.
- An independent finite check tested the counting lemma on all 55,640 labeled connected simple bipartite incidence graphs with three to six rim vertices, one to three hubs, and every hub of degree at least three. It checked connectivity after deleting each rim vertex.
- The result shows every chordless cycle $C$ with $G-E(C)$ connected is strictly shorter than a longest cycle. The general conjecture still allows several odd components and choices for which the omission vectors are dependent. Searches found Thomassen’s parity method and his general result about the existence of some chorded longest cycle. Earlier priority for the exact restrictions recorded here remains open. [Thomassen, 2026](https://doi.org/10.1016/j.jctb.2026.03.001)
