# When ordinary and eternal distance domination agree on trees

The [Clow–van Bommel conjecture](status.md) asks whether equality between ordinary and eternal distance-$k$ domination on a tree forces equality with the ordinary distance-$\lfloor k/2\rfloor$ domination number. The answer is affirmative for every even $k$. For every odd $k>2$, the printed conclusion fails and the ratio between the two ordinary domination numbers can be two.

Write $\gamma_k(T)$ for the smallest number of vertices whose closed radius-$k$ balls cover $V(T)$. Write $e_k(T)$ for the all-guards-move eternal distance-$k$ domination number. In that game, guards can each move up to distance $k$ at a turn. The new positions must cover the whole tree at distance $k$ and include the requested vertex.

## Exact characterization

Let $T$ be a finite nonempty tree and $k\ge1$. Write $q=\gamma_k(T)$. A packing here means a set of $q$ vertices with pairwise disjoint closed radius-$k$ balls. At least one such packing exists. The following are equivalent.

1. $e_k(T)=q$.
2. Some packing has balls that partition $V(T)$ and each have diameter at most $k$.
3. Every packing has balls that partition $V(T)$ and each have diameter at most $k$.

All distances and diameters refer to the original tree.

### Existence of a packing

We use the transversal-packing equality for subtrees and include its short proof. Root the tree. A nonempty connected subtree has a unique vertex nearest to the root, and this vertex is an ancestor of every vertex of the subtree. In any remaining family of subtrees, choose one with its nearest vertex $x$ as deep as possible. Every remaining subtree meeting the chosen one contains $x$. In fact, for a common vertex $z$, both nearest vertices are ancestors of $z$, and the other nearest vertex is at depth at most that of $x$. The path from it to $z$ belongs to the other subtree and contains $x$.

Record the chosen subtree and the vertex $x$, and delete all subtrees containing $x$. Repeat until the family is empty. The recorded subtrees are pairwise disjoint, and the recorded vertices hit the whole family. Any hitting set must meet all the disjoint subtrees, so their common count is a maximum packing and a minimum hitting set size.

Apply this to the family of all closed radius-$k$ balls, which are connected subtrees. A set hits every ball if and only if it distance-$k$ dominates the tree by symmetry of distance. Thus the packing size is $q$. Two such balls are disjoint exactly when the distance between their centers exceeds $2k$, as can be seen by taking a midpoint on the unique path between the centers.

### Equality forces the partition and diameter bound

Assume $q$ guards can play indefinitely, and fix any packing of size $q$. Each guard configuration must have a guard in every packing ball to dominate its center. There are $q$ disjoint balls, so there is exactly one guard in each, including if multiple occupancy is allowed by the rules. If a vertex were outside all balls, a request there would be impossible. The balls therefore partition the tree.

Suppose one ball $A=B_k(c)$ contains vertices $u,v$ at distance greater than $k$. Root the tree at $c$ and write $z$ for their last common ancestor. Set $h=d(c,z)$, $a=d(z,u)$ and $b=d(z,v)$. We have $a+b>k$ and $a,b\le k-h$. Hence $a>h$, $b>h$, and $h<k/2$. In particular $u$ and $v$ lie in different child branches of $z$.

Cut the edge from $z$ toward $u$. Write $L$ for the component containing $u$ and $R$ for the component containing $v$ and $z$. Each other packing ball lies wholly in $L$ or wholly in $R$. A ball meeting both would contain the cut edge’s endpoints by connectedness, and those endpoints belong to $A$.

After a request at $u$ there is one guard at $u$ and one in each other ball. The next request at $v$ requires the only guard in $A$ in the new configuration to be at $v$. Thus the number of guards in $L$ must decrease by one. Every path from $L$ to $R$ passes through $z$. A vertex $x$ outside $A$ has $d(z,x)\ge k+1-h$. For any possible guard move from $L$ to $R$ the lower bounds on its length are as follows.

| Move | Lower bound |
| --- | --- |
| $u$ to $v$ | $a+b>k$ |
| $u$ to a vertex outside $A$ | $a+k+1-h>k$ |
| A vertex outside $A$ to $v$ | $b+k+1-h>k$ |
| Between two vertices outside $A$ | $2(k+1-h)>k$ |

No guard can cross from $L$ to $R$ in this turn. The required decrease is impossible, contradicting an eternal strategy. This proves the diameter bound for the chosen packing, and the packing was arbitrary.

### A partition gives a strategy

If some packing partitions the tree into balls of diameter at most $k$, place one guard in each. On each request move the guard of that ball to the requested vertex and keep all other guards in their balls. Every position in a ball can reach and dominate every vertex of that ball within distance $k$. This is an eternal strategy with $q$ guards, and fewer than $q$ cannot distance-$k$ dominate even once.

## Rounding and sharp examples

When $e_k(T)=\gamma_k(T)$, each ball in the partition has a vertex within distance $\lceil k/2\rceil$ of all its vertices. This follows by taking a central vertex of a longest path in the subtree. Choosing such a center in every ball gives

$$
\gamma_{\lceil k/2\rceil}(T)=\gamma_k(T).
$$

For even $k$ this is the original conclusion. The converse also holds for even $k$. Assign a guard to each radius-$k/2$ ball about a minimum distance-$k/2$ dominating set. Each ball has diameter at most $k$, so its guard can respond anywhere in it. If a vertex is covered by more than one ball, use any one of their guards. The game allows multiple guards at a vertex. Alternatively assign every vertex to one of its centers and use the diameter bound on the assigned parts with guards starting at their own centers. This is the upper-bound strategy already used by Cox, Meger and Messinger. [Earlier general bounds](https://arxiv.org/abs/2104.03835)

For odd $k=2r+1$ with $r\ge1$, the two central vertices of a subtree of odd diameter at most $k$ jointly dominate it within distance $r$. Subtrees of diameter at most $2r$ need only one center. Hence $\gamma_r(T)\le 2\gamma_k(T)$ under the equality hypothesis.

The factor two is attained for every positive value of $\gamma_k(T)$. Take $t$ disjoint three-arm trees with a common junction within each block and arm lengths $r+1,r,r$. In block $i$, designate the long leaf $c_i$ and two short leaves $p_i,q_i$. Add edges between the $p_i$ along any tree on the block indices. The result is a tree. The ball $B_k(c_i)$ is exactly block $i$, because the distance from $c_i$ to $p_i$ is $k$ and an exit goes one more edge. The block has diameter $k$. The $c_i$ are pairwise at distance at least $2k+1$, so the $t$ balls certify $\gamma_k(T)=e_k(T)=t$.

All $2t$ vertices $c_i,q_i$ are pairwise at distance greater than $2r=k-1$. Within a block the distance is $k$. Across blocks the distance is at least $2(k-1)+1$, since even the smaller distance $d(q_i,p_i)$ equals $k-1$ and at least one edge joins ports. No radius-$r$ ball covers two of these vertices, so $\gamma_r(T)\ge 2t$. The upper bound just proved gives equality. In particular the absolute difference is unbounded for each fixed odd $k\ge3$.

## Audit and scope

- The proof requires a minimum ordinary distance-$k$ domination count equal to the number of guards. This forces exactly one guard per disjoint ball and permits conservation of the number of guards across the cut.
- The obstruction uses two consecutive requests, at $u$ and then $v$. If occupied sites need no response, start the second request as soon as there is a guard at $u$. The only guard in the ball is then at $u$, so $v$ is unoccupied. Endpoints on the cut all lie in $A$, and any other ball lies wholly on one side.
- Distances through $z$ bound every possible matching of old guards to new positions across the cut. The argument allows arbitrary simultaneous movements and does not assume that guards are assigned to the same balls across turns.
- An independent check compared the criterion to the finite guard game on 3,640 tree–radius pairs, using trees with up to seven vertices in which every parent has a smaller label. It computed winning configurations by iteratively removing positions without a response to every request, and checked both the existence and the universality of the claimed packing condition. All comparisons agreed.
- Clow and van Bommel prove the $k=2$ equality by a different structural characterization. The result here treats every radius and provides a direct partition criterion. It does not compute $e_k(T)$ when $e_k(T)>\gamma_k(T)$. [Clow and van Bommel](https://doi.org/10.61091/ars163-03)
