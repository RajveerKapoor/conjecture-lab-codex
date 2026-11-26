# Complement symmetry and vertex reductions for directed cycle packing

For a finite loopless digraph $D$ without parallel arcs, write $\nu(D)$ for the maximum number of arc-disjoint directed cycles and $\tau(D)$ for the minimum size of a feedback arc set. An opposite pair of arcs forms a digon. A $k$-regular digraph has both indegree and outdegree $k$ at every vertex. This note gives partial progress on the [Alon–McDiarmid–Molloy conjecture](status.md).

## Exact complement symmetry

Let $b(D)$ be the number of digons and let $R$ result from deleting their arcs. Then

\[
  \nu(D)=b(D)+\nu(R),\qquad \tau(D)=b(D)+\tau(R).
\]

For the packing equality, choose a maximum packing. A digon missing from the packing has one or both arcs in other cycles, since otherwise it could be added. If just one arc occurs, replace its cycle by the digon. If both occur, they belong to distinct cycles because a simple cycle containing both opposite arcs is the digon itself. Removing one arc from each of those cycles leaves a path in each direction between the endpoints. The two paths are arc-disjoint and form a nonempty closed directed trail when concatenated. Replace the two original cycles with the digon and at least one cycle from the trail. The operation preserves all digons already in the packing. Iteration produces a maximum packing containing every digon, which proves the equality. The feedback equality holds because each pair needs one arc deleted, and any linear order of the vertices contributes exactly one backward arc from each digon. Taking a minimum-backward-arc order of $R$ realizes the upper bound for $D$.

On the same $n$ vertices define $D^*$ by putting $u\to v$ in $D^*$ precisely when $u\ne v$ and $v\to u$ is absent from $D$. On each unordered pair it preserves a solitary arc and interchanges digons with empty pairs. In particular $D$ and $D^*$ have the same oriented remainder $R$. If $D$ is $k$-regular then $D^*$ is $(n-1-k)$-regular. Counting arcs gives $b(D)-b(D^*)=nk-\binom n2$. With $r=n-1-k$ this equals $\binom{k+1}{2}-\binom{r+1}{2}$. Hence

\[
  \nu(D)-\binom{k+1}{2}
  =\nu(D^*)-\binom{r+1}{2}.
\]

It therefore suffices to prove the conjecture when $n\ge2k+1$. The same equality holds with $\tau$ in place of $\nu$, and $\tau-\nu$ is invariant under this operation even without regularity.

## Reducing the degree and the order

Take a counterexample with $k$ minimum, then $n$ minimum. It has $n\ge2k+1$ by the preceding symmetry. The undirected graph of its digon pairs has no positive-degree regular spanning subgraph. Indeed, a $t$-regular spanning subgraph of digon pairs supplies $tn/2$ arc-disjoint cycles and leaves a $(k-t)$-regular digraph. Minimality gives another $\binom{k-t+1}{2}$ cycles in the remainder. Their sum is at least $\binom{k+1}{2}$ because $n\ge 2k-t+1$.

There is also a local obstruction at every vertex $v$. Make a bipartite graph with copies of $N^-(v)$ and $N^+(v)$ on the two sides. A pair $(x,y)$ is allowed if $x\ne y$ and $x\to y$ is absent in $D$. If this graph has a perfect matching, delete $v$ and replace the matched pairs of arcs $x\to v\to y$ by new arcs $x\to y$. The result is loopless, simple as a digraph, and $k$-regular. After a cycle packing is found in the reduced graph, expand each new arc to the original two arcs. The resulting trails are closed and mutually arc-disjoint, even when a single trail visits $v$ several times. Each nonempty closed trail contains a directed cycle. Minimality of $n$ therefore rules out a perfect matching at any $v$. Equivalently, by Hall’s theorem, there must be sets $X\subseteq N^-(v)$ and $Y\subseteq N^+(v)$ with $|X|+|Y|\ge k+1$ such that every pair $(x,y)\in X\times Y$ is either equal or already joined by the arc $x\to y$.

In an oriented counterexample of this kind the sets $X,Y$ are disjoint. Both have size at least two. If $|X|=1$, its only vertex would send arcs to all $k$ vertices of $Y$ and also to $v$. The case $|Y|=1$ violates the indegree bound in the same way. Therefore $|X||Y|\ge2(k-1)$. All these pairs give distinct transitive triangles with $v$ as the middle vertex. Since a transitive triangle has exactly one middle vertex, an oriented counterexample of minimum degree and order has at least $2n(k-1)$ such triangles.

## Rigidity at the feedback-arc bound

Alon, McDiarmid and Molloy’s feedback-arc lower bound is attained by the $k$th power of a directed cycle. In the regular class this is the only equality graph for a given order $n$ and degree $k$. Here the power has vertices in cyclic order, and each vertex sends an arc to each of its next $k$ successors. We take $0\le k<n$.

To prove uniqueness, pick a linear order $v_1,\dots,v_n$ with exactly $\binom{k+1}{2}$ backward arcs. For each of the last $k$ tails, its number of backward arcs is at least $k$ minus the number of available later vertices. Summing gives the stated bound. Equality implies every one of the last $k$ tails sends an arc to every later vertex, and no earlier tail sends a backward arc. Applying the same count to heads shows that every one of the first $k$ heads receives an arc from every earlier vertex, and the remaining heads receive no backward arc.

It follows inductively that the forward arcs into $v_j$ come from exactly its previous $\min(k,j-1)$ vertices. This is already proved for $j\le k$. For $j>k$, a potential tail $v_i$ with $i<j-k$ has already used its entire outdegree on its next $k$ vertices by the preceding induction steps. The head $v_j$ has $k$ incoming arcs and all must come from the preceding $k$ positions.

The backward arcs form a zero–one matrix with row sums $1,2,\dots,k$ for the last $k$ tails in increasing order, and column sums $k,k-1,\dots,1$ for the first $k$ heads. The last row is full. Delete it and the column that then becomes zero, and repeat. This forces the arc from tail $v_{n-k+i}$ to head $v_j$ precisely when $1\le j\le i\le k$. This is the wraparound part of the cycle power. The argument also covers overlapping sets of tails and heads when $n<2k$.

For completeness, the cycle power attains the conjectured packing for all $n\ge k+1$. For $n=k+1$ take all digons. Each of these winds once around the cyclic order, counting a step to the next successor as one unit. In a larger power, insert a vertex in a gap of the cyclic order. The old arcs that stop being valid are exactly the $k$ arcs of step $k$ crossing that gap. Subdivide each with the new vertex. Their tails and heads are distinct, and the subdivision supplies every required arc incident to the new vertex. Every old cycle winding once crosses the gap exactly once, so the subdivision keeps each cycle simple and it still winds once. Starting with the complete digraph and repeating gives a decomposition into $\binom{k+1}{2}$ cycles. The original authors also prove sharpness using a reduction in the degree. [Alon–McDiarmid–Molloy](https://www.cs.tau.ac.il/~nogaa/PDFS/cycles6.pdf)

Thus a counterexample must have $\tau(D)>\binom{k+1}{2}$, and one of least degree and order must satisfy the two reduction obstructions above. The remaining cases of the conjecture are open.

An independent enumeration of all 333 labelled regular loopless digraphs through order five checked complement symmetry by direct cycle packing. It checked all 95 feedback-bound equality instances by testing all vertex orders, and all 1,380 admissible vertex splits by computing the reduced degrees and packing numbers.
