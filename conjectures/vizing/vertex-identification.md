# Restrictions on identifying vertices in a minimal counterexample

**Status.** Partial progress on Vizing’s conjecture. There is a joint constraint on how much the domination number rises on deleting edges within groups of vertices and how many points of a product dominating set collapse when those vertices are identified. It applies simultaneously to arbitrary partitions of both factors.

## From a partition quotient to a spanning subgraph

Let $\mathcal P$ be a partition of $V(G)$. Let $G/\mathcal P$ have a vertex for each part and an edge between distinct parts whenever $G$ has an edge between them. Let $G^{-\mathcal P}$ be the spanning subgraph obtained by removing every edge within a part. Set $r_{\mathcal P}=|V(G)|-|\mathcal P|$. Then

$$
\gamma(G/\mathcal P)\le\gamma(G)\le\gamma(G^{-\mathcal P})
\le\gamma(G/\mathcal P)+r_{\mathcal P}. \tag{1}
$$

The first inequality follows by projecting a dominating set to the parts. The second is spanning-subgraph monotonicity. For the last, choose a minimum dominating set of the quotient. In the selected parts, take all original vertices. Each unselected part has an edge to a selected part, and hence has at least one vertex dominated by the set already taken in $G^{-\mathcal P}$. For each unselected part choose one such vertex to omit and add all the other vertices of that part. The total number taken is $\gamma(G/\mathcal P)+r_{\mathcal P}$.

If $F\subseteq E(G)$, let $\mathcal P$ be the connected components of $(V(G),F)$, with isolated vertices as singleton parts. The graph $G-F$ contains $G^{-\mathcal P}$. Consequently

$$
0\le\gamma(G-F)-\gamma(G)\le r_{\mathcal P}-
\big(\gamma(G)-\gamma(G/\mathcal P)\big). \tag{2}
$$

In particular, if deleting $F$ raises $\gamma(G)$ by exactly $r_{\mathcal P}$, the quotient $G/\mathcal P$ has the same domination number as $G$. For a nonempty $F$, it has fewer vertices.

## Applying the bound in both factors

Suppose there is a counterexample pair $G,H$ and choose one minimizing the total number of vertices. Write $g=\gamma(G)$, $h=\gamma(H)$, and let $D$ be a minimum dominating set of $G\square H$. Define its deficit $d=gh-|D|>0$.

For partitions $\mathcal P$ of $V(G)$ and $\mathcal Q$ of $V(H)$, define

$$
\begin{aligned}
a&=g-\gamma(G/\mathcal P),& b&=h-\gamma(H/\mathcal Q),\\
\Delta_{\mathcal P}&=\gamma(G^{-\mathcal P})-g,&
\Delta_{\mathcal Q}&=\gamma(H^{-\mathcal Q})-h.
\end{aligned}
$$

Let $\pi$ map product vertices to their pair of parts and set $c=|D|-|\pi(D)|$. If at least one partition identifies two vertices, the quotient pair has smaller total order and satisfies Vizing’s inequality by the choice of pair. The projection of $D$ dominates its product. To check this, take any representative of a quotient product vertex and any element of $D$ dominating that representative. Their images are either equal or adjacent, because the original adjacency changes only one coordinate. Therefore

$$
d+c\le ah+bg-ab. \tag{3}
$$

By (1), $a\le A:=r_{\mathcal P}-\Delta_{\mathcal P}$ and $b\le B:=r_{\mathcal Q}-\Delta_{\mathcal Q}$. In particular, with $\overline A=\min\{A,g\}$ and $\overline B=\min\{B,h\}$, the right-hand side of (3) is at most

$$
\overline A h+\overline B g-\overline A\,\overline B, \tag{4}
$$

since it is increasing in each variable on $[0,g]\times[0,h]$.

Take $\mathcal Q$ to be the singleton partition. Then $b=0$. For each pair of vertices $u,v$ of $G$, the partition that merges $u,v$ has $r_{\mathcal P}=1$. Condition (3) forces $a=1$ and

$$
|D_u\cap D_v|\le h-d,\qquad D_u=\{x\in V(H):(u,x)\in D\}.
$$

If $uv$ is an edge, (1) gives $\gamma(G-uv)=\gamma(G)$. In particular, every bridge in either factor splits the domination number additively over the two components of its deletion. More generally, for every nontrivial $\mathcal P$ in either factor, (1) and (3) force $\Delta_{\mathcal P}\le r_{\mathcal P}-1$.

## Attribution and audit

- The projection argument for identifying a single vertex pair and the conclusion that all such identifications decrease $\gamma$ are due to Brešar et al. Their Corollary 6.3 also gives single-edge deletion stability by retaining one of the two endpoint choices in a minimum set. Huilgol and Kiran state the underlying single-edge deletion/contraction incompatibility. [Brešar et al., Theorem 6.1 and Corollary 6.3](https://doi.org/10.1002/jgt.20565) · [Huilgol and Kiran, Theorem 2.1](https://www.m-hikari.com/ijma/ijma-2020/ijma-5-8-2020/p/huilgolIJMA5-8-2020.pdf)
- Equation (1) uses an inter-part edge to each unselected part. The lifting works for parts of any size, including disconnected parts and singletons. Deleting edges of $F$ can delete fewer edges than $G^{-\mathcal P}$ does. The inclusion in (2) uses that direction.
- An exact implementation enumerated all labeled simple graphs of order one through five and all their vertex partitions. All 54,253 graph–partition pairs satisfied (1). This cross-check supplements the lifting argument.
- Equation (3) counts collapsed product vertices by the exact cardinality difference $c$, including when multiple points occupy a single pair of parts. Expanding $(g-a)(h-b)$ gives the term $-ab$. The estimate concerns only nontrivial identifications, for which the new pair has smaller order.
- The quantitative partition formulation leaves open whether any such constraint forces a contradiction. The literature check found the pair-identification result and single-edge case. There is no claim of priority for the extension.
