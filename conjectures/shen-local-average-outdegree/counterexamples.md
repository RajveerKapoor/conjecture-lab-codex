# Counterexamples to Shen’s local average outdegree conjecture

For every integer $s\ge 2$, there is a strongly connected oriented bipartite graph $D_s$ with positive minimum outdegree and an integer $r$ such that every arc $uv$ satisfies $d^+(u)+d^+(v)=2r$, yet

$$
g(D_s)=2s>2s-1=\left\lceil\frac{|V(D_s)|}{r}\right\rceil.
$$

This disproves Conjecture 2 in Shen’s 2003 paper. See the [literature check](status.md) for attribution and priority.

## Construction

Set $m=3s-2$ and $b=4s-3$. Use the index set $\mathbb Z/m\mathbb Z$. The vertex set has one vertex $a_i$ and a disjoint block $B_i$ of $b$ vertices for each index $i$. Use only the following arcs.

- Every vertex of $B_i$ sends one arc to $a_i$.
- The vertex $a_i$ sends arcs to every vertex of $B_{i+1}$, $B_{i+2}$, and $B_{i+3}$.

Here $m\ge 4$, so the three destination blocks are distinct and exclude $B_i$. All arcs cross the bipartition between the vertices $a_i$ and the block vertices. The only arc leaving a vertex of $B_j$ ends at $a_j$, which sends no arcs into $B_j$. Thus there are no digons, loops, or multiple arcs. From $a_i$ a two-edge walk can reach $a_{i+1}$. These steps reach all vertices $a_j$, and a vertex of $B_j$ can be reached from $a_{j-1}$ and can return to $a_j$. The graph is strongly connected.

The two outdegrees are $3b$ and $1$. The degree sum on each arc is therefore $3b+1=12s-8$. Choose $r=6s-4=2m$. The order is $m(b+1)=m(4s-2)$, so its ratio to $r$ is the integer $2s-1$.

## Directed girth

Every directed cycle alternates between the two parts. Start at a vertex $a_i$ on the cycle. Each two-edge segment from $a_j$ through a block to the next vertex $a_k$ changes the index by one of $1,2,3$ modulo $m$. A cycle of length $2t$ therefore has a positive sum of $t$ such increments divisible by $m$. If $t<s$, that sum is at most $3(s-1)=m-1$, which rules out closure.

Conversely, start at index zero and take $s-1$ increments of $3$ followed by one increment of $1$. Their total is $m$, and all partial sums before the last increment lie in $[0,m-1]$ and are distinct. This gives $s$ distinct vertices of type $a_i$ followed by a return. For each index change, choose one vertex in the destination block to form the two-edge segment. The destination blocks are distinct, so the lifted directed cycle has length $2s$. This proves the claimed girth.

For $s=2$ there are four vertices of type $a_i$ and four blocks of five vertices each. The order is $24$, the outdegrees are $15$ and $1$, and the girth is $4$. The asserted bound at $r=8$ would be $3$.

## Audit

The proof uses exactly the local outdegree condition in Shen’s original Conjecture 2. It meets the positive minimum outdegree assumption, and $r$ is integral for every $s$. The family has minimum outdegree $1$ and leaves the Caccetta–Häggkvist minimum-outdegree conjecture open. The alternating-class examples in Shen’s Remark 3 send arcs to a single next class. Here the high-outdegree vertices send arcs simultaneously to three distinct blocks. The modular-step argument checks all possible directed cycles and the construction of a shortest cycle checks that a closed walk of the required length can be realized with distinct vertices.

The companion program `verify.py` constructs sample members of the family and finds their girth by breadth-first search. It checks the local degree condition on each arc, simplicity, the absence of digons, and strong connectivity. All checks passed for $2\le s\le 8$, with orders from $24$ to $660$. These finite checks complement the argument for all $s$.

[Witness.lean](Witness.lean) verifies the 24-vertex example independently in Lean 4. It proves that its vertex list is complete and has 24 distinct entries, all outdegrees are positive, the endpoint degree bound holds on every arc, and there is no positive closed walk of length at most three. It exhibits one of length four. The theorem `refutation` rejects the universal statement even with the weaker requested conclusion of a short closed walk. Every short directed cycle would supply such a walk. The witness also certifies the absence of digons. Run `lean conjectures/shen-local-average-outdegree/Witness.lean` with Lean 4.25.0 and its standard library. Lean reports only `propext` and `Quot.sound` for `refutation`.
