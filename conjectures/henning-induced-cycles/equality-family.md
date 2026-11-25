# Connected equality examples for the induced cycles conjecture

For every integer $m\ge1$, there is a connected bridgeless simple cubic graph $G_m$ on $12m$ vertices with $c_{\rm ind}(G_m)=6m$. The initial graph is the equality example in Figure 6 of Henning, Joos, Löwenstein, and Sasse. The construction uses copies of that graph with a distinguished edge deleted. [Original paper](https://arxiv.org/html/1406.0606v1)

## The three squares

Construct a graph $F$ from three disjoint squares $A,B,C$. In each square partition the four vertices into the two pairs of opposite corners. Assign one pair to each of the other squares. Between every two squares put a matching of two edges joining the pairs assigned to one another. Each vertex now has two neighbours in its square and exactly one in another square.

This describes Figure 6 up to relabelling. For an explicit labelling, number the outer hexagon $0$ through $5$ clockwise from its top vertex, and the inner hexagon $6$ through $11$ clockwise from its top vertex. Use the squares $(0,5,6,11)$, $(1,2,7,8)$ and $(3,4,9,10)$ in cyclic order within each square. The remaining edges are $01,67,45,10\,11,23,89$. Take $e=01$, and put $H=F-e$. Write $p=0$ and $q=1$ for the endpoints of the missing edge.

## Bounds for both interface configurations

In either $F$ or $H$, a vertex set inducing a $2$-regular graph contains at most six vertices. To see this, consider its intersections with the three squares.

If an entire square is selected, all its vertices already have degree two within that square. Their neighbours in both remaining squares are therefore forbidden wherever the matching edges still exist. At least one of these two matchings is intact. In the square on that intact matching the two facing corners are forbidden. The other two are opposite and each would have at most one external neighbour, so the square is empty. In the remaining square, the only possible external neighbours would be in the full square, which cannot accept an additional selected edge. That remaining square would need to be full to support degree two internally. At least one of its vertices is already forbidden by the edge or edges from the full square. This leaves only the original full square.

If a square contains exactly three selected vertices, they form an induced path inside it. The two ends are an opposite pair and must each have their external neighbour selected. The entire matching toward the facing square is thus present and used. Those two neighbours are also opposite in their square, so at least one further vertex is needed there. Four vertices would give the two facing neighbours degree three. Hence that square also contains exactly three selected vertices. Its path ends are the two facing corners, and its path centre has degree two already. In the third square, every possible edge to a selected vertex of either three-vertex path is an edge to its centre, since the two path ends face each other. None of those edges can be used. At least one such external edge still exists, because at most one was removed. It forbids a vertex in the third square. The third square would need to be full to have any selected vertices with degree two internally, so it must be empty. The two paths together contribute six.

In the only remaining case, every square contains at most two selected vertices, giving at most six in total. There is a six-vertex set in $H$ omitting both $p$ and $q$. In the explicit labelling it is $\{4,5,6,9,10,11\}$, which induces the cycle $5,6,11,10,9,4,5$.

The other configuration for $H$ requires $p$ and $q$ to be selected with internal selected degree one each, while all other selected vertices have internal selected degree two. Adding $e$ makes the selected set induce a $2$-regular graph in $F$, so its size is at most six. Equality is possible using the outer hexagon on $0,\dots,5$ with $e$ removed.

## Gluing the copies

Take $m$ disjoint copies of $H$ with their two endpoints $p_i,q_i$ and add an edge from $q_i$ to $p_{i+1}$, with indices taken modulo $m$. For $m=1$ this restores $F$. For $m\ge2$ the added edges are distinct and each endpoint has final degree three. Every square's edges are on a cycle. In $H$ each of the five edges between squares also lies on a cycle. For the single surviving edge between $A$ and $B$, a return path can use the intact matchings through $C$. For any edge in an intact matching, the other edge of the matching gives a return path via the squares at its ends. Thus $H$ is connected and bridgeless. The added edges of $G_m$ lie on the cycle obtained by joining a $p_i$–$q_i$ path in each copy. Consequently $G_m$ is connected and bridgeless.

For a set inducing a $2$-regular graph in $G_m$, its induced edges cross the cut of each copy of $H$ an even number of times, as follows by summing selected degrees in that copy. For $m\ge2$ each cut has exactly two edges. If neither is used, the first interface bound applies. If both are used, the second interface bound applies. Either way each copy contributes at most six vertices. The union of the six-vertex sets omitting both endpoints in each copy induces disjoint cycles and attains $6m$. The bound for $m=1$ is given directly by the analysis of $F$.

## Audit and scope

The interface analysis allows both external edges to belong to one cycle that visits several copies. Only the internal selected degrees are used for the upper bound. The lower-bound sets omit all endpoints of the added edges, so gluing creates no chords or edges between the exhibited cycles. An independent enumeration of the $2^{12}$ subsets of $H$ confirmed that the maximum is six in both interface configurations, including when both endpoints are required to be omitted. The construction shows sharpness in a connected bridgeless family. It leaves the general lower bound open. See [sources and priority](status.md).
