# An odd-cycle interaction bound for quasi-bisections

Let $G$ be a finite simple cubic graph with a 2-factor $F$, and let $M=E(G)\setminus E(F)$ be its complementary perfect matching. Form a graph $J$ on the cycles of $F$. Join two different cycles when some edge of $M$ joins them and at least one of them is odd. For a component $Q$ of $J$, write $o(Q)$ for its number of odd cycles. Set $b=\max_Q o(Q)$, with $b=0$ if $G$ is empty.

**Theorem.** There is a two-colouring of $G$ in which each vertex has at most one same-colour neighbour and the class sizes differ by at most $2\lfloor b/2\rfloor$. The colouring can be chosen alternating on the even cycles of $F$ and with exactly one monochromatic edge on each odd cycle. In particular, the quasi-bisection conjecture holds whenever some 2-factor has at most three odd cycles in each component of its interaction graph.

## Proof

On each even cycle use an alternating colouring. On each odd cycle alternate along the path obtained by removing one cycle edge, so that the removed edge is the only monochromatic cycle edge. Choose among all these colourings one that maximizes the number of bichromatic matching edges having an endpoint on an odd cycle.

A vertex $x$ incident with a monochromatic cycle edge has one cycle neighbour of each colour. Flipping $x$ exchanges the colour statuses of those two edges. Thus the odd cycle still has exactly one monochromatic edge. The only matching edge whose status changes is the unique matching edge incident with $x$. If it were monochromatic before the flip, the objective would strictly increase. Hence both endpoints of every monochromatic cycle edge have a bichromatic matching edge. Every other vertex has two bichromatic cycle edges. This proves the local neighbour condition.

We can now independently invert all colours on all the cycles in any component $Q$ of $J$. Such an inversion preserves the edge statuses inside $Q$. Every matching edge leaving $Q$ joins two even cycles, since any edge between different cycles with an odd endpoint would have put its cycles in the same component of $J$. Every vertex of an even cycle retains its two bichromatic cycle edges. Consequently all inversions preserve the local neighbour condition.

Write $d_Q$ for the signed difference between the numbers of vertices of the two colours on the cycles in $Q$. Each even cycle contributes zero and each odd cycle contributes $1$ or $-1$, so $|d_Q|\le o(Q)$. Choose the signs of the component differences successively. At each step use the sign that opposes the current sum, so its new magnitude is the absolute difference of the old magnitude and $|d_Q|$. The magnitude stays at most $b$. Since every cubic graph has even order, the final difference is even and is at most $2\lfloor b/2\rfloor$ in absolute value.

## A bridgeless family of unbounded oddness

The oddness of a cubic graph with a 2-factor is the minimum number of odd cycles in a 2-factor. The theorem can apply even when this minimum grows arbitrarily large.

For each $i\in\{1,\ldots,k\}$ take a separate Petersen graph $P_i$ with its standard factor of two pentagons and a separate eight-vertex graph $R_i$ consisting of an 8-cycle plus the four opposite-vertex chords. Use the 8-cycle as its factor. In each $P_i$, select one of the five spokes outside its factor. Replace this spoke and one chord of $R_i$ by two edges, each joining an endpoint of the spoke to a different endpoint of the chord. For each $i<k$, repeat this operation on an unused chord of $R_i$ and an unused chord of $R_{i+1}$. There are enough chords because each $R_i$ participates at most three times. The selected factor cycles survive exactly as chosen. The graph is simple and cubic, and each step joins previously separate connected bridgeless graphs along two edges. This operation preserves bridgelessness: each used edge had an alternate path through its original graph, giving a cycle through the two new edges. Any original cycle using a removed edge can use the two new edges and an alternate path in the other graph in its place.

In the interaction graph for this factor, the only edges between different units $P_i\cup R_i$ would come from the connections between 8-cycles. Those edges are omitted because both cycles are even. Each component therefore has at most two odd cycles.

For an arbitrary 2-factor in the constructed graph, each cut around the vertices of a copy of the Petersen graph is crossed zero or two times. If it is crossed zero times, the factor induces a 2-factor of that Petersen graph. If it is crossed two times, restoring the removed spoke after deleting the two cut edges again gives a 2-factor of the Petersen graph. Every 2-factor of the Petersen graph consists of two pentagons, by its girth five and non-Hamiltonicity. At most one of the resulting pentagons uses the restored spoke, so each copy contributes at least one odd cycle contained entirely in its own vertex set. The oddness of the constructed graph is thus at least $k$.

## Audit and scope

The argument allows matching chords within a cycle. An endpoint flip changes exactly one matching edge even for a chord, and the chord qualifies for the objective whenever its cycle is odd. Matching edges between even cycles remain harmless under independent inversions because the factor already gives both endpoints two opposite-colour neighbours. The bound equals two for the Petersen graph with the displayed factor, where an exact 2-bisection is impossible by the original sources. The case of total oddness two was proved by Liu, Hao, Luo and Zhang. The interaction bound handles certain graphs of arbitrary oddness. The general conjecture remains open. [Statement and sources](status.md)
