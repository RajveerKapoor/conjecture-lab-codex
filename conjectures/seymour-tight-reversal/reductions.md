# Acyclic neighbourhoods and modules in the reversal conjecture

Let $D$ be a finite oriented graph with $d^+(v)=d^-(v)=d^+_2(v)=k$ for every vertex. Second neighbourhoods are at directed distance exactly two. Let $P$ be the spanning arc subgraph consisting of arcs on no directed triangle. Let $Q$ contain an ordered pair $(u,v)$ when $u,v$ are nonadjacent in $D$ and there is a path of length two from $u$ to $v$. Use $p^+,p^-,q^+,q^-$ for the respective degree functions. A two-step path reaching an in-neighbour completes a directed triangle. Therefore, at each vertex,

$$
d_2^+=k-p^-+q^+,\qquad d_2^-=k-p^++q^-.
$$

In particular $p^-=q^+$ pointwise and $\sum p^+=\sum p^-=\sum q^+=\sum q^-$.

## An acyclicity criterion

For any vertex $u$, put $T=N_P^+(u)$. If $D[T]$ is acyclic and $T$ is nonempty, take a vertex $v$ with no out-neighbour in $T$. Every out-neighbour of $v$ belongs to $N_D^+(u)\cup N_Q^+(u)$. Indeed, it cannot be $u$ because there is no digon. It cannot be an in-neighbour of $u$ because the arc $uv$ is on no directed triangle. All remaining endpoints of a path $u,v,w$ are out-neighbours of $u$ or belong to its second neighbourhood among non-neighbours. Since $v$ also has no out-neighbour in $T$, its $k$ out-neighbours lie in a set of size $k-|T|+q^+(u)$. Thus $p^+(u)\le q^+(u)$. This also holds for empty $T$.

If $D[N_P^+(u)]$ is acyclic at every vertex, the degree sum forces $p^+=q^+=p^-$ pointwise. If also $D[N_P^-(u)]$ is acyclic at every vertex, applying the preceding bound to the reverse yields $p^-\le q^-$. Another degree sum gives equality, which proves the reversal conclusion. Alternatively the second acyclicity hypothesis can be replaced by $q^+=q^-$ pointwise.

### Complement consisting of a matching

Suppose each vertex has at most one non-neighbour. Then $Q$ is symmetric. To see this, for any nonadjacent $u,v$ both vertices have arcs to or from every other vertex. Partition the other vertices by the two arc directions at $u$ and $v$. The vertices in the two mixed parts are the intermediates of the paths of length two from $u$ to $v$ and from $v$ to $u$, respectively. Regularity gives equal sizes for these parts by subtracting the outdegrees at $u$ and $v$.

Also $|N_P^+(u)|\le1$. For an arc $uv$ in $P$, the set $N_D^+(v)$ lies in $(N_D^+(u)\setminus\{v\})\cup N_Q^+(u)$, which has at most $k$ elements. Equality is necessary, so $v$ points to every other out-neighbour of $u$. Two distinct vertices in $N_P^+(u)$ would point to each other in both directions. Thus the acyclicity criterion with symmetry of $Q$ proves the conclusion for this class for every $k$.

## When there are no transitive triangles

Assume that $D$ has no transitive triangle and $k>0$. For each vertex $u$, the set $N_D^+(u)$ is independent, and $N_D^+(v)$ for each $v\in N_D^+(u)$ is contained in $N_2^+(u)$. Both have size $k$, so all out-neighbours of $u$ have the same out-neighbourhood.

Partition the vertices by equality of out-neighbourhoods. Every vertex has an in-neighbour and consequently lies in a class containing all $k$ out-neighbours of some vertex. Every class has size at most $k$ because all its vertices point to the same $k$ vertices, each of indegree $k$. Thus every class has size $k$. Each class points completely to one other class, and that class can receive arcs from only one class. The quotient is a union of directed cycles of length at least three. Conversely, replacing every vertex of such a union by $k$ independent vertices and each arc by all the corresponding arcs gives a solution of both equalities. If $k=0$, the graph is edgeless.

## Modules of equal size

Suppose the vertices of $D$ are partitioned into modules $V_1,\ldots,V_m$ of the same size $h$. Between any two modules there are either all arcs in one direction or no arcs. Let $J$ be the quotient and write $a_i,b_i,c_i$ for its outdegree, indegree, and exact second outdegree at $i$.

First outdegree and indegree within the module $D[V_i]$ are constant, with values $k-ha_i$ and $k-hb_i$. Both lie in $[0,h-1]$, so by reduction modulo $h$ they are equal to the same least residue $r$ of $k$, independently of $i$. The exact second outdegree within the module is $k-hc_i$. Two steps can leave and return to the same module only if the quotient has a digon, and an external endpoint of a two-step path contributes precisely when its module is at exact distance two. The same least-residue argument now gives $k-hc_i=r$ for every $i$. It follows that each induced module and the quotient separately meet the hypotheses of the conjecture. The corresponding additive distance formula for second indegrees proves that $D$ satisfies the conclusion if and only if all the modules and the quotient satisfy it. In particular a smallest counterexample admits no such partition with $m,h>1$.

The counting arguments use degree sums only in finite digraphs, and every path of length two is counted by its endpoint when forming $Q$. The restriction on arcs of $P$ constrains only cycles through the arc in question. Directed cycles can occur inside the $P$-neighbourhoods of general tight orientations, including some products with cyclic modules. A proof for the general conjecture remains open.
