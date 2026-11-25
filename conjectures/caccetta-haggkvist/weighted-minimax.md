# Weighted and minimax reformulations

**Status.** Partial progress on the Caccetta–Häggkvist conjecture. A vertex-weighted inequality with a correction for the weight of the vertex itself is equivalent to the whole unweighted assertion. This gives a minimax reformulation and a reduction to strongly connected digraphs without nontrivial modules. The universal inequality in these formulations remains open.

## The vertex-weighted formulation

Fix an integer $k\ge1$ and consider finite nonempty simple loopless digraphs with no directed cycle of length at most $k$. For such a digraph $D$ and nonnegative vertex weights $w$, write $W=\sum_v w_v$. The assertion

$$
\text{there exists }v\text{ with }\quad
w_v+k\sum_{v\to u}w_u\le W \tag{1}
$$

for every $D,w$ is equivalent to the Caccetta–Häggkvist assertion $k\delta^+(D)<|V(D)|$ at this $k$. Taking all weights equal to one gives the unweighted conclusion, since $1+k\delta^+(D)\le |V(D)|$.

For the converse, assume (1) fails for $D,w$. Then every row fails strictly. By continuity of these finitely many differences, perturb to strictly positive rational weights and rescale to positive integer weights $a_v$. Put $s=|V(D)|$ and $a=\sum_v a_v$. For an integer $t\ge s$, make a block of $m_v=kta_v+1$ vertices at each $v$. Add all arcs from the block of $v$ to the block of $u$ for every arc $v\to u$ of $D$. In the block of $v$, label vertices by residues modulo $m_v$ and give each vertex arcs forward by $1,2,\ldots,ta_v$.

Every internal directed closed walk of at most $k$ steps has a positive total forward displacement at most $kta_v=m_v-1$. Its displacement cannot be zero modulo $m_v$. A directed cycle using arcs between blocks projects, upon suppressing internal steps, to a nonempty directed closed walk in $D$ with length at most that of the cycle. A closed directed walk contains a directed cycle of length at most its own length. Thus the constructed graph still has no directed cycle of length at most $k$.

The total number of vertices is $N=kta+s$. Every vertex of the block at $v$ has an outdegree $d_v$ satisfying

$$
\begin{aligned}
k d_v-N
&= kt\left(a_v+k\sum_{v\to u}a_u-a\right)+k d_D^+(v)-s.
\end{aligned}
$$

The parenthesized integer is at least one, so the displayed expression is nonnegative. This would be an unweighted counterexample, completing the equivalence.

## Linear programming and substitution

Take $A$ to be the adjacency matrix with rows indexed by arc tails. For $M=I+kA$ and the probability simplex $\mathcal S(V(D))$, define

$$
\nu_k(D)=\max_{x\in\mathcal S(V(D))}\min_v(Mx)_v.
$$

Condition (1) is exactly $\nu_k(D)\le1$. The finite minimax theorem gives

$$
\nu_k(D)=\min_{p\in\mathcal S(V(D))}\max_u
\left(p_u+k\sum_{v\to u}p_v\right).
$$

Equivalently, for each $D$ of directed girth greater than $k$, one seeks a distribution with $p_u+k p(N^-(u))\le1$ simultaneously at all vertices. For instance, if $D$ is just a directed cycle of length $q$, the value is $(k+1)/q$. Uniform weights attain this value and the average of the row scores gives the matching upper bound.

There is also an exact substitution identity. Replace every skeleton vertex $i$ of $D$ by a nonempty digraph $H_i$ and put all arcs between blocks in the direction of each skeleton arc. Call the resulting graph $G$. Then

$$
\nu_k(G)=\max_{q\in\mathcal S(V(D))}
\min_i\left(\nu_k(H_i)q_i+k\sum_{i\to j}q_j\right). \tag{2}
$$

Indeed, fix the masses $q_i$ of the blocks. The external contribution is the same at every vertex of one block. Maximizing its least internal score gives $q_i\nu_k(H_i)$ by rescaling, or zero if $q_i=0$. These choices of internal weights can be made independently. Substituting them gives (2). In particular, if $\nu_k(D)\le1$ and $\nu_k(H_i)\le1$ for every $i$, then $\nu_k(G)\le1$.

## A smallest support for a violation

Suppose the conjecture fails and choose a digraph $D$ of smallest order among digraphs with no directed cycle of length at most $k$ and $\nu_k(D)>1$. This minimality is for the weighted obstruction.

- A sink strongly connected component has no external arcs going out. Its rows still violate (1) after restricting a violating weight vector to it. Thus the minimizing digraph is strongly connected.
- If a proper vertex set $U$ with at least two vertices is a module, then every outside vertex has the same relation in each direction to every member of $U$. Contracting $U$ to one vertex gives a skeleton which is isomorphic to an induced subgraph obtained by keeping one representative. The skeleton and $D[U]$ are smaller digraphs satisfying the directed girth hypothesis. By minimality and (2), a module would contradict $\nu_k(D)>1$.
- Any maximizing distribution $x$ has full support. Otherwise its support induces a smaller digraph whose row scores at the surviving vertices still exceed one. If $p$ is any minimizing distribution in the dual, each of its column scores is at most $\nu_k(D)$. Averaging these column scores with $x$ gives $p^TMx=\nu_k(D)$ by the saddle-point inequalities. Full support of $x$ implies that every column score of $p$ equals $\nu_k(D)$.
- The transpose graph has the same directed girth, and its row scores at $p$ are all $\nu_k(D)>1$. Thus $p$ has full support too, since otherwise restricting to its support in the transpose graph would give a smaller weighted obstruction. Averaging the row scores of $x$ with $p$ now shows that every row score of $x$ equals $\nu_k(D)$.

Consequently, with $\lambda=\nu_k(D)$, we have $M x=\lambda\mathbf 1$ and $M^Tp=\lambda\mathbf 1$ for strictly positive probability vectors $x,p$. In particular, the transpose graph has the same value, since the two vectors give the reverse primal and dual bounds. For $k\ge2$, $\det(I+kA)\equiv1\pmod k$, so the matrix is invertible and

$$
\lambda=\frac{1}{\mathbf1^T(I+kA)^{-1}\mathbf1}.
$$

This gives a reduction to strongly connected module-free digraphs for which both $(I+kA)^{-1}\mathbf1$ and $(I+kA^T)^{-1}\mathbf1$ are strictly positive. The needed estimate on that class is $\mathbf1^T(I+kA)^{-1}\mathbf1\ge1$. The argument leaves this estimate open.

## Attribution and audit

- The within-block forward-step digraph is the classical sharpness construction for the conjecture. Its use here realizes the extra term $w_v$ in (1). It is the same family of cyclic step sets discussed in Nathanson’s treatment via additive number theory. [Nathanson, arXiv:math/0603469](https://arxiv.org/abs/math/0603469)
- Vertex weights here affect both block sizes and available neighbors. This differs from previously stated generalizations based on weights on the arcs or harmonic means of unweighted outdegrees. Searches for the exact corrected vertex weights and the substitution identity found no matching primary source among those checked on 26 November 2026 IST. There is no claim of priority. [Aharoni et al.](https://arxiv.org/html/2110.11183v3)
- Between-block projection can repeat skeleton vertices. The proof only requires a nonempty closed walk, so repeated visits do not invalidate the girth claim. Inside a block the forward steps are distinct and smaller than the modulus, even for $k=1$.
- The row inequality uses the outdegree of the skeleton, while the dual column score uses incoming arcs. The comparison after passing to a smaller graph uses minimality among weighted witnesses, which permits both induced-subgraph restrictions and contraction of a module.
