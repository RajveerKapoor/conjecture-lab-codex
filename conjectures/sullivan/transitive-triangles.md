# Transitive triangle counts after cancellation

Let $D$ be a nonempty oriented graph. Write $P$ for the arcs in no directed triangle and $R$ for the other arcs. Let $Q(v)$ be the nonneighbours of $v$ reachable from $v$ in two steps, and take nonnegative vertex weights $x_v$. Define

\[
a(v)=x(N_P^-(v)),\quad b(v)=x(N_P^+(v)),\quad h(v)=x(N_R^+(v)),\quad q(v)=x(Q(v)).
\]

The weighted indegree minus the weighted size of the second out-neighbourhood is $a(v)-q(v)$. An incoming arc cancels exactly when it closes a directed triangle. [Cancellation argument](minimal-obstruction.md)

Put $T_{PP}$ equal to the sum of $x_vx_ux_w$ over transitive triangles with consecutive arcs $v\to u\to w$ in $P$ and shortcut $v\to w$ in $D$. Put $W_{PR}$ equal to the sum of $x_vx_ux_w$ over paths $v\to u\to w$ whose first arc is in $P$, whose second arc is in $R$, and whose endpoints are nonadjacent. Then

\[
\sum_v x_v b(v)\bigl(a(v)-q(v)\bigr)\ \le\ T_{PP}-W_{PR}.
\tag{1}
\]

In particular, for unit weights a counterexample has $T_{PP}-W_{PR}\ge |P|$. For any fixed strictly positive weights, $T_{PP}\le W_{PR}$ guarantees a vertex satisfying the weighted inequality. The case $P=\varnothing$ is immediate from cancellation. Thus the conjecture in its weighted form holds whenever every transitive triangle has a cancelled arc as one of its two consecutive arcs. This includes orientations whose underlying graph has no triangles, which Ai et al. already handle. [Ai et al., Theorem 6 and Corollary 8](https://arxiv.org/abs/2306.03493)

## Counting two-step paths

Count all paths $v\to u\to w$ with first arc in $P$, using weight $x_vx_ux_w$. The weighted total is $\sum_u x_u a(u)(b(u)+h(u))$. Such a path cannot return to $v$, because there are no digons. Its endpoint cannot send an arc to $v$, because that would put the first arc on a directed triangle. The endpoint therefore is either a nonneighbour in $Q(v)$ or an out-neighbour giving a transitive shortcut.

For paths ending in $Q(v)$, each ordered choice of $u\in N_P^+(v)$ and $w\in Q(v)$ contributes at most $x_vx_ux_w$. The weighted number of these paths is at most $\sum_v x_v b(v)q(v)$. The remaining weighted number is $T_{PP}+T_{PR}$, where $T_{PR}$ counts transitive triangles with consecutive arcs in $P,R$, in that order. Rearranging gives

\[
\sum_v x_v b(v)(a(v)-q(v))
\le T_{PP}+T_{PR}-\sum_v x_v a(v)h(v).
\]

The last sum counts all two-step paths whose arcs belong to $P,R$, in that order, so it is exactly $T_{PR}+W_{PR}$. This proves (1). If every row deficit is strictly positive and some arc belongs to $P$, the left side is strictly positive for positive weights. With unit weights each positive deficit is at least one, giving the stronger integer threshold.

## A family beyond the total triangle count

Take four blocks arranged in cyclic order. Each block is a regular cyclic tournament on $2k+1$ vertices with arcs of steps $1,\ldots,k$, where $k\ge4$. Every internal arc lies on a directed triangle, since the two remaining steps can be chosen from $1,\ldots,k$ to complete a full revolution. Between the blocks put just one directed Hamiltonian cycle visiting the four blocks in order repeatedly. A directed triangle cannot use an interblock arc, since closing after a block change needs at least four block changes. Therefore $P$ consists exactly of the Hamiltonian cycle. Any two consecutive $P$ arcs have endpoints in opposite blocks, so $T_{PP}=0$. The weighted assertion follows for positive weights, and for arbitrary nonnegative weights by approximation on the finite vertex set.

Each internal tournament has $(2k+1)\binom{k}{2}$ transitive triangles, since every pair of out-neighbours forms a transitive triangle with its common source. Thus the total number of transitive triangles is at least $4(2k+1)\binom{k}{2}>4(2k+1)(k+1)=|A(D)|$. The general conjecture remains open for orientations beyond the sufficient conditions above.

The audit directly computed both sides of (1) on all 59,809 labelled orientations of orders one through five, using nonuniform positive integer weights and computing exact second neighbourhoods from the full arc set. The inequality held in every case, with strict inequality in 31,974 cases.
