# Extending an isolating set by a matching

Let $G$ be finite, simple and cubic. Fix an isolating set $S$ of size $s$. Write $B=N[S]\setminus S$ and $A=V(G)\setminus N[S]$, with sizes $b$ and $a$. For $j=0,1,2$, let $b_j$ count vertices of $B$ with $j$ neighbours in $A$. Each vertex of $B$ has a neighbour in $S$, so these three classes exhaust $B$.

Construct a loopless multigraph $K$ on $A$. For every vertex of $B$ with two neighbours in $A$, put one edge between those neighbours. An edge remembers its corresponding vertex of $B$. Multiplicities allow two vertices of $B$ to see the same pair. For $U\subseteq A$ set $\delta(U)=\sum_{v\in U}(3-d_K(v))$. Then $\delta(A)=b_1$ and $3a=b_1+2b_2$. These identities follow because $A$ is independent, and every neighbour of a vertex of $A$ lies in $B$.

## Exact formula with prescribed vertices

The minimum cardinality of a dominating set containing $S$ is

$$
\gamma_S(G)=s+a-\nu(K),
$$

where $\nu(K)$ denotes the maximum matching size. Indeed, select the vertex of $B$ representing each matching edge, and add each unmatched vertex of $A$. This dominates $A$, while $S$ already dominates $S\cup B$.

For the reverse inequality, assign every vertex of $A$ to one selected vertex outside $S$ that dominates it. An added vertex of $A$ is assigned at most itself. An added vertex of $B$ is assigned at most two vertices of $A$. Each assignment of two vertices gives an edge of $K$, and these edges have disjoint endpoints. Thus at most $\nu(K)$ added vertices can account for an extra assignment beyond one per added vertex, and at least $a-\nu(K)$ additions are needed.

## Restrictions on the matching obstruction

For $X\subseteq A$, let $L_X$ count odd components $U$ of $K-X$ satisfying

$$
e_K(U,X)+\delta(U)=1.
$$

For each odd component $U$ the left side is $3|U|-2|E(K[U])|$, a positive odd integer. It is therefore at least three for all $o(K-X)-L_X$ other odd components. Summing over all odd components gives

$$
3o(K-X)-2L_X\le 3|X|+b_1.
$$

The right side counts at most $3|X|$ edges out of $X$ and at most $b_1$ units of deficiency. All edge counts include multiplicity. The Tutte–Berge formula gives a set $X$ for which $a-2\nu(K)=o(K-X)-|X|$. A matching size is unaffected by merging parallel edges, so the formula for simple graphs applies to $K$ as well. For any such maximizing $X$ we obtain

$$
\gamma_S(G)\le s+\left\lfloor\frac{b-b_0+L_X}{3}\right\rfloor.
$$

The arithmetic is $a-\nu(K)=\big(a+(a-2\nu(K))\big)/2$ and $3a+b_1=2(b_1+b_2)$. In particular, $b\le 3s$ gives $\gamma(G)\le 2s$ whenever $L_X\le 3s-b+b_0+2$ for some maximizing $X$.

An odd component counted by $L_X$ either has no degree deficiency and attaches by one bridge of $K$, or is an entire component of $K$ with total degree deficiency one. Hence if a minimum isolating set gives a bridgeless $K$ whose components have total deficiency zero or at least two, the conjectured inequality follows. Conversely a counterexample must have at least $3s-b+b_0+3$ such disjoint odd components for every minimum isolating set and every maximizing $X$.

## Why extension alone can fail

Start with a cubic multigraph $K$ on ten vertices. Take three disjoint triples $(a_i,b_i,c_i)$, with edges $a_ib_i$, $a_ic_i$ and two parallel $b_ic_i$ edges in each triple. Add $h$ with edges $ha_i$ for $i=1,2,3$. Subdivide each of the fifteen edges once. Add five vertices $s_1,s_2,s_3,p,q$. Make $s_i$ adjacent to the three subdivision vertices of $ha_i$, $a_ib_i$, and $a_ic_i$. For each $i$, make $p$ and $q$ adjacent to one distinct subdivision vertex of the two $b_ic_i$ edges. The result is a simple cubic graph on thirty vertices. The five added vertices form an isolating set $S$, and $K$ is its auxiliary multigraph.

For any isolating set in a cubic graph, $b\le3s$ and $a\le2b/3\le2s$, hence $|V(G)|\le6s$. The displayed $S$ is therefore minimum. Removing $h$ from $K$ leaves three odd components, so $\nu(K)\le4$. The edge $ha_1$ and one $b_ic_i$ edge from each triple give equality. Thus $\gamma_S(G)=11>2|S|$. A dominating set of size nine consists of $h,a_1,s_1,q,b_2,b_3$ together with the subdivision vertex of the edge $b_1c_1$ adjacent to $p$ and the subdivision vertices of $a_2c_2,a_3c_3$. Each branch is dominated directly by these choices, and the selected subdivision vertices dominate $p,s_2,s_3$.

This example shows that the remaining work may have to replace selected vertices of the isolating set. The general conjecture remains open in this note.
