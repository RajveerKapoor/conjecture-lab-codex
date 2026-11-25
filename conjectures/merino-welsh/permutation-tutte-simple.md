# A per-tree obstruction in simple graphs

**Status.** Partial progress on the Merino–Welsh conjecture. This extends the [permutation Tutte obstruction](permutation-tutte-obstruction.md) to 2-vertex-connected simple graphs. The conjecture concerns the sums over all trees, which this argument leaves open.

For arbitrarily large finite simple 2-vertex-connected graphs $G$, there is a spanning tree $T$ for which both $P_{H(G,T)}(2,0)$ and $P_{H(G,T)}(0,2)$ tend to zero along the construction. The notation and the bound for adding one vertex come from the [preceding note](permutation-tutte-obstruction.md). The per-tree polynomial and the counterexample template it adapts come from Beke, Csáji, Csikvári and Pituk. [Permutation Tutte polynomial, §4.1](https://arxiv.org/html/2311.01936v3#S4.SS1)

## A template with two neighbors per shortcut

For $b\ge2$, build a bipartite graph $M_b$ with ordered parts $A,B$. The first part contains $2b$ vertices $X$ and $b$ vertices $z_j$. The second part contains $2b$ vertices $Y$, paired into $b$ blocks. Join every $x\in X$ to every vertex of $Y$ and join each $z_j$ to its own block of two vertices.

At $(2,0)$, temporarily omit the inactivity constraint on all of $Y$ and denote the resulting expectation by $U_b$. At $(0,2)$, omit the inactivity constraint on $X$ while still requiring inactivity of every $z_j$, and denote the expectation by $V_b$. Labels are independent uniforms on $[0,1]$. The omission of constraints only increases the corresponding endpoint evaluations.

For $U_b$, let $M_j$ be the maximum of the two $Y$ labels in block $j$ and let $s$ be the largest $M_j$. Given the $Y$ labels, the $2b$ vertices of $X$ give a factor $(2-s)^{2b}$ and the $b$ shortcuts give factors $2-M_j$. Each $M_j$ has density $2m$ on $[0,1]$, and the maxima in different blocks are independent. With $F(s)=2s^2-\tfrac23s^3$, integration over the block containing the largest label gives

$$
U_b=b\int_0^1 2s(2-s)^{2b+1}F(s)^{b-1}\,ds
\le16b\left(\max_{0\le s\le1}(2-s)^2F(s)\right)^{b-1}.
$$

For $V_b$, let $t$ be the maximum $X$ label. Condition also on one shortcut label $z$. A $Y$ vertex in this block is active when its label exceeds $\max(t,z)$. Requiring the shortcut to be inactive excludes the region where both labels are below $z$, which has probability $z^2$ and unit weight before exclusion. After integrating the shortcut label, the contribution per block is

$$
Q(t)=\int_0^1\big[(2-\max(t,z))^2-z^2\big]\,dz
=2-2t^2+\tfrac23t^3.
$$

Conditional on $t$, the blocks contribute independently. The density of $t$ is $2bt^{2b-1}$, so

$$
V_b=2b\int_0^1 t^{2b-1}Q(t)^b\,dt
\le4b\left(\max_{0\le t\le1} t^2Q(t)\right)^{b-1}.
$$

Here $0\le Q(t)\le2$ throughout the integration interval. The two maxima have the following rational certificates.

- For $f(s)=(2-s)^2F(s)$, the derivative has the sign of $12-18s+5s^2$ on $(0,1)$. This expression strictly decreases and its root lies in $(883/1000,884/1000)$. At the maximum, bounding the factors of $\tfrac23s^2(3-s)(2-s)^2$ separately gives
  $\max f\le \tfrac23(884/1000)^2(3-883/1000)(2-883/1000)^2<69/50$.
- For $g(t)=t^2Q(t)$, the derivative has the sign of $4-8t^2+\tfrac{10}{3}t^3$ on $(0,1)$. This expression strictly decreases and its root lies in $(892/1000,893/1000)$. Since $Q$ decreases, $\max g\le (893/1000)^2 Q(892/1000)<71/100$.

Thus

$$
U_bV_b\le64b^2\left(\frac{4899}{5000}\right)^{b-1}. \tag{3}
$$

## Two simple realizations

Choose any positive integer $h$ and put $b=2h^2$ and $\ell=2h$, so $\ell^2=2b$. The first graph $L$ has a path of $2b$ edges from $u$ to $v$, with one shortcut across each consecutive, disjoint two-edge block. Attach $\ell$ leaves to each endpoint of the path and add all $\ell^2$ distinct edges between the left and right leaf sets. Let the tree consist of the path and the $2\ell$ attachment edges.

The path edges give the template part $Y$, the shortcuts give the vertices $z_j$, and the edges between leaf sets give $X$. In the exchange graph, each added tree vertex corresponds to one attachment edge and has neighbors only in $X$. Up to ordering the parts, the original template is an induced subgraph. With $A$ first as in the template, at $(2,0)$ the added $B$ vertices can only reduce the evaluation. At $(0,2)$ they leave the old $B$ activity and the activity of each $z_j$ unchanged. Their own weight is at most $2^{2\ell}$ and $V_b$ already omits the inactivity of $X$, the vertices they may affect. With the tree part first, this yields the bounds

$$
P_{H(L,T_L)}(2,0)\le 2^{2\ell}V_b,\qquad
P_{H(L,T_L)}(0,2)\le U_b.
$$

For the second graph $R$, take a path of $2b$ edges from $r$ to $s$. Add a new neighbor $r_j$ of $r$ for each $1\le j\le b$ and one new neighbor $s'$ of $s$. For each $j$ add the two distinct edges $r_js$ and $r_js'$. Use the long path and the edges $rr_j,ss'$ as the spanning tree. The $2b$ long-path edges now give the tree vertices $X$ and the edges $rr_j$ give tree vertices $z_j$. The non-tree edges $r_js,r_js'$ produce the paired vertices of $Y$. The extra tree vertex $ss'$ lies in $A$ and has a neighbor in each pair of $Y$. At $(2,0)$, the effect on $Y$ is already allowed by omitting its inactivity constraint in $U_b$, and the new vertex contributes at most two. At $(0,2)$, an added vertex on the zero-weight side can only reduce the evaluation. This yields

$$
P_{H(R,T_R)}(2,0)\le 2U_b,\qquad
P_{H(R,T_R)}(0,2)\le V_b.
$$

Both graphs are simple. In $L$, deletion of an interior path vertex leaves the two path ends connected through the leaf sets. Deletion of a path endpoint leaves its former leaves connected to the other side through those sets. Deletion of a leaf leaves other choices on both sides because $\ell\ge2$. In $R$, deletion of an interior long-path vertex leaves $r$ and $s$ connected via any $r_j$. Deleting $r$ leaves each $r_j$ attached to $s$. Deleting $s$ leaves $s'$ attached via an $r_j$ to $r$. Deleting $s'$ or any one $r_j$ keeps the long path and attaches all surviving auxiliary vertices. These cases prove 2-vertex-connectivity of each graph.

## Joining the realizations

Identify $u$ with $r$ and add an edge $w$ between their two distinct neighbors along the long paths. The union of the displayed trees is the spanning tree $T$ of the result $G$. The new edge has a two-edge fundamental path, and the graph stays simple. Deleting the shared vertex leaves the two pieces connected by $w$. Deleting any other vertex leaves both pieces attached at the shared vertex. Thus $G$ is 2-vertex-connected.

The two separate exchange graphs on a total of $n=10b+2\ell+1$ vertices multiply at each evaluation. Before adding $w$ the $(2,0)$ value is at most $2^{2\ell+1}U_bV_b$ and the $(0,2)$ value is at most $U_bV_b$. All old exchange vertices have neighbors. By (2) in the [preceding note](permutation-tutte-obstruction.md), the first bound remains valid, and the second changes by a factor at most $2\binom n2$. Both bounds tend to zero by (3), since $\ell=\sqrt{2b}$ and $4899/5000<1$.

## Audit and attribution

- The two-edge blocks of a path meet at endpoints only. Each shortcut has exactly the two intended tree-edge neighbors, and each cross edge spans the tree path between its two leaf attachments.
- In the second graph the fundamental path of $r_js'$ goes through $s'$'s single tree edge, and that of $r_js$ stops at $s$. This gives distinct edges in the same pair with only one additional tree vertex for all pairs.
- The inequalities for the added tree vertices use the activity constraints omitted in the two expectations. The raw endpoint evaluations of the template alone would not justify the same upper bounds.
- The polynomial maximum certificates, signs at the interval endpoints, and product of the rational bounds were verified with exact arithmetic. The graph construction and decay argument hold for the full parameter family.
- The construction is based on the permutation Tutte framework and the pendant-vertex counterexamples of Beke et al. A targeted search found no source for the simple graphic realization on 26 November 2026 IST. This note makes no priority claim. [Permutation Tutte polynomial](https://arxiv.org/html/2311.01936v3)
