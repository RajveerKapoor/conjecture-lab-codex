# Packing dijoins when the nonzero residues form a reachability chain

This is a partial result on [Woodall’s conjecture](status.md). The hypothesis allows arbitrary minimum dicut size and arbitrary total residue. The argument follows from an augmentation and the integrality of capacitated network flows.

## Theorem

Let $D=(V,A)$ be a finite digraph with a nonnegative integer capacity $w(a)$ on each arc. An **initial set** $U$ is a nonempty proper subset of $V$ with no entering arc of $D$, including arcs of capacity zero. Its outgoing arcs form a **dicut**. Fix a positive integer $k$ such that every dicut has total capacity at least $k$. Write $b(v)=w(\delta^+(v))-w(\delta^-(v))$.

Suppose the vertices with $b(v)\not\equiv0\pmod k$ admit a listing $v_1,\ldots,v_s$ in which $v_i$ can reach $v_{i+1}$ by a directed path for each $i<s$. Then the original capacity copies can be partitioned into $k$ classes. Each class contains either $\lfloor w(C)/k\rfloor$ or $\lceil w(C)/k\rceil$ copies from every dicut $C$. The number of copies of each individual arc in a class can simultaneously be kept between $\lfloor w(a)/k\rfloor$ and $\lceil w(a)/k\rceil$.

Every class meets every dicut. Replacing copies within each class by their underlying arcs yields a weighted packing of $k$ dijoins, since each original arc occurs in at most $w(a)$ classes. The balance on each dicut refers to copies. It gives balance of dijoin cardinalities directly for unit capacities and whenever $w(a)\le k$ for all arcs.

## Proof

Set $a_0=a_s=0$ when $s\ge1$. For $1\le i<s$, let $a_i\$ be the least nonnegative residue of $-\sum_{j=1}^i b(v_j)$ modulo $k$. Add a new auxiliary arc from $v_i$ to $v_{i+1}$ with capacity $a_i$ whenever $a_i>0$. Keep each auxiliary arc separate from any original parallel arcs. When $s=0$, no augmentation is needed.

The new divergence $b'(v_i)=b(v_i)+a_i-a_{i-1}$ is divisible by $k$. This follows from the prefix definition for $i<s$, and from $\sum_{j=1}^s b(v_j)\equiv0\pmod k$ for $i=s$. The last congruence holds because the divergences sum to zero and every unlisted vertex has divergence divisible by $k$. The unchanged divergences are already divisible by $k$.

Let $\theta$ denote the augmented arc capacity vector. It has a decomposition into $k$ nonnegative integer vectors of divergence $b'/k$, each having value $\lfloor\theta(e)/k\rfloor$ or $\lceil\theta(e)/k\rceil$ on arc $e$. To see this, assign $l(e)=\lfloor\theta(e)/k\rfloor$ copies of each arc to every class. The remaining vector $c=\theta-kl$ has integer divergence $k d$, where $d=b'/k-\operatorname{div}(l)$, and satisfies $0\le c(e)<k$. With $h\ge1$ classes still to fill, maintain divergence $h d$ and $0\le c(e)\le h$. The vector $c/h$ lies in the box

$$
\max(0,c(e)-(h-1))\ \le x(e)\ \le \min(1,c(e))
$$

and has divergence $d$. The directed incidence matrix is totally unimodular, so the feasible bounded flow polytope with this integer box and divergence has an integer point. Assign that point to the next class and subtract it. The bounds preserve the invariants for $h-1$. This proves the claimed decomposition, including the bound of at most one copy of each auxiliary arc per class.

Every initial set in the original digraph intersects the listed vertices in a prefix. Indeed $v_j\in U$ implies $v_i\in U$ for every $i<j$, since $U$ has no entering arc and the paths can be concatenated. No auxiliary arc enters $U$. At most one auxiliary arc leaves it, with capacity $a_i$ if the prefix ends at $v_i$. Write $a=0$ for the empty prefix or when no auxiliary arc leaves. Adding arcs preserves the converse implication that any augmented initial set was original.

If the original capacity leaving $U$ is $B$, then its augmented capacity is $B+a$. Every augmented class has precisely $(B+a)/k$ copies leaving $U$, by summing its divergence over $U$. This is an integer. Since $0\le a<k$, it equals $\lceil B/k\rceil$. Removing the auxiliary arc deletes a single copy from exactly $a$ classes. If $a=0$, then $B\$ is divisible by $k$. If $a>0$, the $a$ reduced counts are $\lceil B/k\rceil-1=\lfloor B/k\rfloor$. All counts are positive since $B\ge k$. The per-arc bounds for original arcs survive removal of auxiliary arcs.

## An unweighted family with unbounded total residue

Take a directed path with $2t$ stages of capacities alternating 4 and 5, starting with 4, and add a single branch of capacity 3 from its first vertex to a new sink. Replace each arc of capacity $c$ by $c$ internally disjoint directed paths of length two to obtain a simple unweighted digraph. The added internal vertices have divergence zero. The branch sink has divergence $-3$, and the other nonzero residues modulo 3 all lie at the original path vertices, which form a reachability chain.

For an initial set in the expanded digraph, each replaced arc contributes $c$ to the dicut if its original tail is inside and its original head outside, and contributes zero otherwise. In the crossing case each length-two path contributes exactly one arc, irrespective of where its internal vertex lies. The expanded graph is weakly connected, so any nonempty proper initial set has a nonempty dicut. Each nonzero contribution is at least 3. The initial set of all vertices except the branch sink has a dicut of size 3. The minimum is therefore $k=3$.

The least nonnegative residues on the main path are $1$ at the first and last vertices, $1$ at each of the $t$ internal increases in capacity, and $2$ at each of the $t-1$ decreases. Their sum is $3t$, so the residue parameter $\rho(3,D,w)=\sum_v(b(v)\bmod 3)/3$ used by Abdi, Cornuéjols and Zlatin is $t$. The auxiliary-chain argument applies with no bound on this parameter. This example illustrates the hypothesis and the size of the parameter. The graph itself also belongs to other tractable classes.

## Audit and scope

- Reachability uses the underlying topology, including zero-capacity arcs. A path between vertices in the same strongly connected component causes no issue since an initial set contains both endpoints or neither.
- The choice $a_s=0$ relies on total divergence, and the absence of graph edges from outside an initial set does not rely on their capacities. These conditions are needed separately for divisibility and preservation of cuts.
- The integral splitting uses a different box at each step. Its lower bound prevents an auxiliary arc or any remaining per-arc allowance from being concentrated into too few classes. A split with equal divergence alone would fail to provide this bound.
- An independent finite check asked an integer solver for balanced classes directly on the original cuts, with no auxiliary arcs or equal-divergence constraints. All 100 generated acyclic weighted instances on four to eight vertices met the bounds. The proof above supplies the general argument.
- Abdi, Cornuéjols and Zlatin’s Corollary 3.12 covers the divisibility case. Their residue results include general instances without the reachability-chain condition. Their definition of equitable packing uses inclusionwise-minimal dicuts. The argument here controls every dicut for the stated chain hypothesis. No priority claim is made for the chain argument. [Abdi, Cornuéjols and Zlatin](https://arxiv.org/html/2202.00392v5)
- The general conjecture remains open. For incomparable exceptional vertices, an initial set can split multiple routes used for augmentation. The proof needs to control those crossings, particularly on cuts of capacity close to $k$.
