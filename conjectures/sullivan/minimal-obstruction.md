# Restrictions on counterexamples to Sullivan’s conjecture

The following results give a smaller class in which to search for a counterexample. They apply to the entire vertex-weighted form of the conjecture, which is equivalent to the original by blow-up. See [statement, attribution, and status](status.md).

## Weighted inequality

Let $D$ be a nonempty oriented graph. For $x\ge0$, write $x(S)=\sum_{u\in S}x_u$. The weighted assertion is that some $v$ satisfies

$$
x(N^-_D(v))\le x(N^+_{2,D}(v)).
$$

A violation is strict at every vertex, so weights can be perturbed to positive rationals, then rescaled to positive integers. Replace vertex $v$ by $x_v$ independent clones, keeping all arcs between two clone classes in the direction of their original arc. In-neighbourhoods lift exactly. So do second out-neighbourhoods, since a two-edge walk cannot return to its starting class in an orientation, and a direct arc between classes makes the distance one. The new graph violates the unweighted statement, while unit weights give the opposite implication.

For two matrices with row index the tail and column index the head, define $P$ as the adjacency matrix of the arcs lying on no directed triangle, and define $Q_{vu}=1$ when $u,v$ are nonadjacent and $u$ is at directed distance two from $v$. All other entries of $Q$ are zero. The weight difference at $v$ is

$$
x(N^-_D(v))-x(N^+_{2,D}(v)) = ((P^T-Q)x)_v.
$$

An in-neighbour at distance two is exactly the tail of an incoming arc on a directed triangle, so it contributes to both weights and cancels. All remaining vertices at distance two are nonadjacent to $v$. Put $M=P^T-Q$. Reversing $D$ transposes $M$.

## Restrictions by taking induced subgraphs

Let $S$ be any source strongly connected component of the spanning arc subgraph with matrix $P$. Thus no arc of $P$ enters $S$. On taking the graph induced by $S$ in the original orientation, every arc of $P$ with both endpoints in $S$ remains an arc with no directed triangle, and additional arcs may lose their triangles. Its $Q$ can only lose entries among surviving vertices. For $v\in S$, this gives

$$
(M_{D[S]}x_S)_v\ge (M_Dx)_v.
$$

Indeed, deleting the omitted columns from $(M_Dx)_v$ deletes only nonpositive summands. Therefore a smallest weighted counterexample already has a strongly connected spanning graph formed by the arcs in no directed triangle. The same proof works for unit weights, so a smallest unweighted counterexample also has this property. In particular, every vertex in either kind of smallest counterexample lies on a directed cycle of such arcs.

If $x$ is supported on a proper subset of the vertices, restricting to its support again cannot decrease the row differences at the surviving vertices. The omitted columns contributed zero before restriction. Thus every violating distribution on a smallest weighted counterexample has full support.

The weighted condition is also preserved by lexicographic substitution. In a substitution of nonempty orientations $H_i$ into a skeleton $K$, let $q_i$ be the total weight in block $i$. Every row in that block has difference equal to the row difference of vertex $i$ in $K$ with masses $q$, plus the internal row difference in $H_i$. An external two-step path contributes precisely when its end block has distance two from $i$. Two-step paths that use an internal step and cross exactly once only reach blocks at distance one. The absence of digons rules out crossing away and then back into block $i$. Consequently, if the weighted condition holds in $K$ and each $H_i$, a row with nonpositive difference exists in the substitution. Contracting a nontrivial proper module of a smallest weighted counterexample would give a smaller skeleton and a smaller internal orientation satisfying the condition. Hence a smallest weighted counterexample has no such module.

## Two strictly positive equalizing distributions

Let $D$ be a smallest weighted counterexample, and let $\Delta$ be the probability simplex on its vertices. The finite minimax theorem gives

$$
\eta=\max_{x\in\Delta}\min_v(Mx)_v
    =\min_{p\in\Delta}\max_u(M^Tp)_u>0.
$$

The optimum $x$ is strictly positive by the support restriction. For a dual optimum $p$, every entry of $M^Tp$ is at most $\eta$ and their average with weights $x$ is $\eta$. Thus every column score equals $\eta$. Now $p$ is a violating distribution for the reverse orientation, whose order is also minimal. It must itself have full support. Averaging the primal row scores with $p$ shows they too all equal $\eta$. In particular,

$$
M x=M^Tp=\eta\mathbf 1,\qquad x,p>0.
$$

This also shows that the converse of a smallest weighted counterexample is a counterexample with the same minimax value.

## Shortest cycles of arcs lying in no directed triangle

Let $u\to v\to w$ consist of two arcs of $P$. If $u\to w$ lies on a directed triangle $u\to w\to z\to u$, then $z,v$ are nonadjacent. The arc $v\to z$ would put $u\to v$ on a triangle, and $z\to v$ would put $v\to w$ on one. The paths $v\to w\to z$ and $z\to u\to v$ therefore give a digon in the relation $Q$.

Suppose $D$ is a smallest counterexample and $C$ is a shortest directed cycle in $P$. A forward shortcut skipping exactly one vertex cannot belong to $P$, since it shortens $C$. A backward shortcut over those two arcs cannot exist in $D$, since it would put both arcs on a directed triangle. It follows that either $Q$ contains a digon or each two-edge segment of $C$ has nonadjacent ends. In the latter case, $Q$ includes every ordered pair from a cycle vertex to its second successor. If $C$ had length four, those ordered pairs would also give a digon in $Q$. Thus absence of digons in $Q$ forces $C$ to have length at least five and forces every two-edge segment of $C$ to have nonadjacent ends.

## Audit and remaining gap

The induced-subgraph argument can use a source component of $P$ because $M$ has positive entries only from $P^T$. The complement relation $Q$ counts ordered vertex pairs even when there are several two-edge paths. Its digons are compatible with the absence of digons in the orientation itself. A finite check on all 760 labelled orientations of orders one through four verified the cancellation formula and covered 24 instances of the two-arc shortcut configuration.

Strong connectivity of $P$ by itself allows a positive unweighted sum of row differences. For example, take a transitive tournament on $h\ge5$ vertices $1,\ldots,h$ oriented in increasing order, and add a directed path $h\to a\to b\to 1$ with new internal vertices. This graph has no directed triangle and is strongly connected. Its total indegree is $\binom h2+3$ and its total second outdegree is $h+1+(h-1)=2h$. For $h\ge5$ the difference is positive, even though vertex $1$ has indegree one and has $a$ as a second out-neighbour. Thus a proof from these reductions needs more than a global unweighted sum on strongly connected graphs. The existence of the prescribed two positive distributions on a smallest obstruction has not been excluded.
