# Exact path count across a bridge

**Status.** Partial progress on Gallai’s path decomposition conjecture. The rule below excludes bridges with a nontrivial odd-order side in a smallest counterexample. The proof also identifies the cases that remain when examining one bridge at a time.

Let $uv$ be a bridge of $G$ and let $A,B$ be the components of its deletion, with $u\in V(A)$ and $v\in V(B)$. Let $p_u(A)$ be the minimum size of a path decomposition of $A$ in which some nonempty path has endpoint $u$. For a singleton $A=\{u\}$ put $p_u(A)=+\infty$. Then

$$
p(G)=\min\{p(A)+p(B)+1,\ p_u(A)+p(B),\
p(A)+p_v(B),\ p_u(A)+p_v(B)-1\}. \tag{1}
$$

To prove this, any one path containing $uv$ uses the bridge exactly once. Upon deleting the bridge, it yields zero, one or two nonempty pieces. A piece surviving in $A$ has endpoint $u$, and a piece surviving in $B$ has endpoint $v$. The other paths already lie in their respective components. This proves the lower bound by considering all four ways the pieces can survive. Conversely, decompose the two sides independently. Use the bridge as its own path for the first term, extend a path from one chosen root for the second or third term, or join the two rooted paths for the fourth. All concatenations are simple because the components have disjoint vertex sets.

If a side has an edge, a rooted decomposition exists and $p_u(A)\le p(A)+1$. In a minimum decomposition, either some path ends at $u$, or a path through $u$ can be split there. Therefore (1) has a useful simpler interpretation. If both sides have a minimum decomposition with a path ending at the bridge, the count is $p(A)+p(B)-1$. If exactly one side does, the count is $p(A)+p(B)$. If neither side does, the count is $p(A)+p(B)+1$. This covers singleton sides using the convention above.

## Consequences for a smallest counterexample

Assume $G$ is a counterexample of minimum order, and write $a=|V(A)|$, $b=|V(B)|$. For each side, say it is tight when its path number equals its own conjectured bound. The two sides are smaller than $G$ and therefore satisfy the bound.

Suppose an odd-order side $A$ is tight and the other side has at least two vertices. The graph obtained from $A$ by adding one leaf at $u$ is smaller than $G$, and its conjectured bound equals $\lceil a/2\rceil$. In a decomposition attaining this bound, the new leaf edge is at one end of a path. That path contains another edge, since otherwise removing it would contradict tightness of $A$. Removing the leaf edge gives an optimal decomposition of $A$ with a path ending at $u$.

Now suppose both bridge sides have at least two vertices.

- If their orders have opposite parity, the sum of the side bounds equals $\lceil(a+b)/2\rceil$. If either side has slack, use the bridge as its own path. If both sides are tight, the tight odd side supplies a rooted endpoint and the bridge can extend that path at zero additional cost.
- If both are odd, the sum of the side bounds is $(a+b)/2+1$. When both sides are tight, add a leaf separately at each root as above and join the resulting rooted paths across the bridge. With exactly one tight side, that side supplies a rooted endpoint and the other side supplies at least one unit of slack. If both are below their bounds, their combined slack pays for the bridge.
- If both are even, their bounds sum to $(a+b)/2$. A counterexample requires both sides to be tight and neither side to have a minimum decomposition with a path ending at the bridge.

The remaining bridge type has a singleton side. When $|V(G)|$ is odd the other side is even, so adding the bridge as its own path stays within the bound. When $|V(G)|$ is even, a counterexample with a leaf requires the odd-order remainder to be tight and its attachment vertex to fail the rooted endpoint condition.

**In particular, a smallest odd-order counterexample is bridgeless. A nonpendant bridge in a smallest even-order counterexample must join two tight even-order sides, with the rooted endpoint condition failing on both.**

## Attribution and audit

- The construction of an endpoint by adding and deleting a leaf appears in related minimum-counterexample arguments for stronger path bounds. In particular, Zhang, Liu and Hong use it when joining at a shared cut vertex. The floor bound in that paper and the ceiling bound here lead to different parity cases. [Zhang, Liu and Hong, Lemma 2.2](https://arxiv.org/html/2611.21673v1) · [Botler, Sambinelli, Silva and Lee, triangle-free planar graphs](https://doi.org/10.1016/j.disc.2019.01.020)
- The bridge-containing path can meet each component in at most one piece. This gives the lower bound and handles the length-one path without adding an empty member to either decomposition.
- Adding a leaf to one side gives a smaller graph precisely when the opposite side has order at least two. The separate pendant-edge argument uses the conjectured bound for the remainder directly.
- The failed rooted endpoint conditions are structural restrictions on hypothetical counterexamples. This argument supplies neither a contradiction in the remaining cases nor a priority claim.
