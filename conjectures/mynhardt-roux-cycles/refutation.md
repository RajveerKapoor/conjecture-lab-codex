# A cycle that is an irredundance graph

The simple host graph $G$ below has 12 vertices and 42 edges. Its irredundance graph is $C_{15}$. This refutes [Mynhardt and Roux’s conjecture](status.md) that no cycle of length at least five is an irredundance graph.

For a subset $S$ of the host vertices, a vertex $w$ is a private neighbor of $u\in S$ if it belongs to $N_G[u]$ and to no $N_G[v]$ for $v\in S\setminus\{u\}$. The square brackets denote closed neighborhoods, so an isolated vertex of $G[S]$ can witness itself. The set $S$ is irredundant if every member has a private neighbor. The vertices of the irredundance graph are all irredundant sets of maximum cardinality. Two are adjacent if one replaces a single member by a host neighbor.

## Host graph

Take $V(G)=\{0,\ldots,11\}$. Specify $G$ by the open neighborhoods $B(u)$ in its complement. Each row lists the vertices distinct from and nonadjacent to $u$ in $G$.

| $u$ | $B(u)$ |
| --- | --- |
| 0 | 2, 4, 5, 8, 10 |
| 1 | 3, 5, 8, 9 |
| 2 | 0, 3, 4, 8, 11 |
| 3 | 1, 2, 5, 9 |
| 4 | 0, 2, 6, 7 |
| 5 | 0, 1, 3, 6, 11 |
| 6 | 4, 5, 10 |
| 7 | 4, 8, 10 |
| 8 | 0, 1, 2, 7 |
| 9 | 1, 3, 11 |
| 10 | 0, 6, 7, 11 |
| 11 | 2, 5, 9, 10 |

## The maximum irredundant sets

For distinct $a,b,c$, the private neighbors of $a$ in $\{a,b,c\}$ are exactly $(B(b)\cap B(c))\setminus B(a)$. Apply this rule to all three vertices of a triple. The host table gives the following complete list. The witness tuple is written in the same order as the members of its triple.

| Index | Triple | Private witnesses |
| --- | --- | --- |
| 0 | 0, 1, 2 | 3, 4, 5 |
| 1 | 0, 2, 4 | 0, 2, 4 |
| 2 | 0, 2, 8 | 0, 2, 4 |
| 3 | 2, 8, 9 | 1, 3, 0 |
| 4 | 8, 9, 10 | 11, 0, 1 |
| 5 | 5, 8, 10 | 7, 6, 1 |
| 6 | 4, 5, 8 | 1, 2, 6 |
| 7 | 3, 4, 5 | 0, 1, 2 |
| 8 | 1, 3, 5 | 1, 3, 5 |
| 9 | 1, 3, 9 | 1, 3, 5 |
| 10 | 0, 1, 3 | 9, 2, 8 |
| 11 | 0, 1, 11 | 9, 2, 8 |
| 12 | 1, 7, 11 | 10, 5, 8 |
| 13 | 1, 6, 7 | 4, 8, 5 |
| 14 | 1, 2, 6 | 4, 5, 3 |

To check completeness from the host table, for each $a<b<c$ first check that all three pair intersections are nonempty. Counting by smallest member $a=0,\ldots,11$ gives $19,12,10,8,4,3,1,0,1,0,0,0$ before taking the differences. The numbers left after all three differences are $5,5,1,1,1,1,0,0,1,0,0,0$, giving the triples above. The companion verifier recomputes the list directly using closed neighborhoods.

Irredundance is hereditary, because a private neighbor for a retained member remains private after other members are discarded. In the displayed triple family, no four vertices have all four of their triples listed. Thus there is no irredundant set of size four or greater. The verifier also checks every subset independently of this hereditary argument.

## The cycle

Each pair of consecutive rows, including rows 14 and 0, swaps exactly one vertex for a host neighbor. The only other pairs with two shared members are $(0,2)$, $(0,10)$, $(0,11)$, and $(8,10)$, using the row indices. Their exchanged pairs are respectively $\{1,8\}$, $\{2,3\}$, $\{2,11\}$, and $\{0,5\}$, all host nonedges. Therefore the irredundance graph consists exactly of the 15-cycle in row order.

## Audit

- The host graph uses a symmetric off-diagonal complement table. Private witnesses use closed neighborhoods, while the swap condition uses open host adjacency. The checks include both the wraparound cycle edge and the absence of every chord.
- The [Python verifier](verify.py) tests all $2^{12}$ vertex subsets from the private-neighbor definition, obtains exactly the displayed 15 maximum sets, and compares all their unordered pairs to the cycle adjacency. Its computation uses ordinary sets and no search solver.
- [Witness.lean](Witness.lean) formalizes the complete subset audit, the upper bound of three, and both directions of the adjacency claim. With Lean 4.25.0, the checks of the largest finite tables use native evaluation and report the compiler-trust axiom. The finite adjacency theorem reports only propositional extensionality. The Python check gives a separate implementation.
- The graph was found with a Boolean search imposing upper irredundance three and requiring every maximum set to have exactly two swap neighbors. Connectivity was checked on the resulting model. The proof and independent verifier require only the explicit host graph. No minimality claim is made for the host size or the cycle length.

The same host answers the authors’ separate question about connected claw-free irredundance graphs in the negative. The cycle is claw-free and is neither complete nor a Cartesian product of complete graphs of orders at least two. The degree of such a product is two only when both factors have order two, giving $C_4$. [Mynhardt and Roux, §6, Problem 1](https://arxiv.org/pdf/1812.03382)
