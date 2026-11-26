# Feedback arcs and sparse directed cuts under vertex substitution

Let $D$ be a finite oriented graph. Write $\beta(D)$ for its minimum feedback arc set size and $\gamma(D)$ for its number of unordered nonadjacent pairs. For weights $w_v>0$, give each arc or nonadjacent pair with ends $u,v$ weight $w_uw_v$. Write $\beta_w,\gamma_w$ for the resulting totals, minimizing over feedback arc sets for $\beta_w$. These results give partial progress on the [feedback-arc and directed-cut conjectures](status.md).

## Exact feedback-arc formula

Form $D=K[D_1,\ldots,D_s]$ by replacing each vertex $i$ of the oriented graph $K$ with a nonempty graph $D_i$. Every arc of $K$ gives all arcs in its direction between the corresponding blocks. A missing adjacency in $K$ gives no arcs between its blocks. Set $w_i=|V(D_i)|$. Then

\[
  \beta(D)=\sum_i\beta(D_i)+\beta_w(K),\qquad
  \gamma(D)=\sum_i\gamma(D_i)+\gamma_w(K).
\tag{1}
\]

The minimum feedback cost equals the minimum backward-arc cost over all linear orders. Deleting backward arcs makes the graph acyclic, and a topological order after any feedback deletion has only deleted arcs going backward. To prove the upper bound in (1), concatenate optimal internal orders in an order of the blocks minimizing $\beta_w(K)$. For the lower bound, fix any order of $D$ and choose one vertex uniformly and independently from each block. Reading their positions gives a random order of $K$. By independence, its expected backward weight is exactly the number of interblock backward arcs in the given order of $D$. Every outcome costs at least $\beta_w(K)$. Add the internal lower bounds $\beta(D_i)$, one from each restricted order. The formula for $\gamma$ is a direct count. The same proof works with weights inside each block, with $w_i$ then its total weight and representatives sampled proportionally.

If every block is a transitive tournament on $w_i$ vertices, both internal terms vanish. Substitution preserves the absence of directed cycles of length at most three. More generally, any directed cycle traversing several blocks projects, after erasing internal steps, to a nonempty closed directed walk in $K$, which contains a directed cycle of no greater length. Thus the vertex-weighted feedback-arc conjecture is equivalent to the unweighted version. Positive integral weights use transitive tournaments, positive rationals follow by scaling, and positive real weights follow by continuity of the minimum of finitely many order costs.

Formula (1) also shows that a smallest weighted counterexample has no nontrivial proper module. Such a module is a set of at least two vertices with identical adjacency directions to each external vertex. Contracting it gives a smaller quotient, and its induced subgraph has fewer vertices as well. Both satisfy the weighted inequality by minimality. Adding their inequalities via (1) would give it in the original graph.

## Weighted cuts

For an ordered cut $X,Y$, set $F(X)=2e_w(X,Y)-\gamma_w(X,Y)$. Reed’s conjecture seeks $F(X)\le0$ with both sides nonempty. Its vertex-weighted form is also equivalent to the unweighted one. Suppose all nontrivial base cuts have $F(X)>0$. Replace base vertex $i$ by a transitive tournament on $w_i$ vertices, starting with positive integer weights. Given any nontrivial cut of the substituted graph, let $t_i$ be the fraction of block $i$ on its first side. Select each base vertex into a random subset independently with probability $t_i$. The interblock cut score is exactly the expected base score. Trivial base cuts have score zero. Since there are at least two base vertices and the substituted cut is nontrivial, there are distinct indices $i,j$ with $t_i>0$ and $t_j<1$, so a nontrivial base cut occurs with positive probability. The expected interblock score is strictly positive. Internal contributions are nonnegative because a transitive tournament has no missing pair. Thus the substituted graph violates the unweighted cut statement. Strictly positive scores survive rational approximation, and all scores scale quadratically under common scaling. Unit weights give the other implication.

### Underlying graphs without triangles

For unit weights, an oriented graph with no undirected triangle satisfies Reed’s assertion. If a vertex has undirected degree $d\le(n-1)/2$, put it alone on one side and select the direction that uses its smaller directed degree. Twice that degree is at most $d\le n-1-d$, the number of cross nonadjacencies. Otherwise every undirected degree exceeds $(n-1)/2$. Mantel’s theorem then forces even order $n=2m$ and the underlying graph $K_{m,m}$. For $m\ge2$, take one vertex from each part into the same side of the cut. Cross adjacencies and cross nonadjacencies both number $2(m-1)$, so one direction of the cut suffices. For $m=1$ use the direction with no outgoing arc.

The result extends to all multipartite tournaments without directed triangles. A nonstrong digraph has a nontrivial cut with no outgoing arc, given by a terminal strong component. A strongly connected multipartite tournament using at least three parts has a directed triangle by the result of Guo and Volkmann. The remaining case has underlying bipartite graph. Both classes are hereditary, so the cut result also gives the feedback-arc inequality on them by induction. [Primary source for the multipartite structure](https://doi.org/10.1007/S00373-003-0548-6)

### Powers of directed cycles

In the $k$th power of an $n$-vertex directed cycle, each vertex sends an arc to its next $k$ successors. If $n\ge3k+1$, split the cyclic order into two consecutive blocks of sizes $\lfloor n/2\rfloor$ and $\lceil n/2\rceil$. Each side has size at least $k$, and in each direction the crossing arc count is $b=k(k+1)/2$. For $k\ge1$ the number of cross pairs is at least

\[
   \left\lfloor\frac{(3k+1)^2}{4}\right\rfloor
     =4b+\left\lfloor\frac{(k-1)^2}{4}\right\rfloor.
\]

At least $2b$ of the cross pairs are therefore nonadjacent, which proves the cut inequality. The same cut works after arbitrary arc deletions. The case $k=0$ has no arcs and any nontrivial cut suffices when $n\ge2$. This provides a sufficient condition within the circular interval setting. The weighted cut assertion and the general unweighted conjectures remain open in the sources checked.

The audit computed exact minimum feedback costs by a subset dynamic program on 80 substitutions and their blocks. It checked the cut-score expectation and the separate internal contributions on all 3,452 nontrivial ordered cuts in those substituted graphs.
