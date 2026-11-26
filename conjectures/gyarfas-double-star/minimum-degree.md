# A minimum-degree bound for monochromatic double stars

For an edge $uv$ of a simple graph, a double star with centre edge $uv$ can cover all of $N[u]\cup N[v]$. Assign each other vertex of the union to one adjacent centre and use only the corresponding leaf edges and $uv$.

**Theorem.** Every connected simple graph on $n\ge2$ vertices with minimum degree $\delta$ contains a double star on at least

$$\min\left\{\frac43(\delta+1),\frac23n\right\}$$

vertices. The coefficient $4/3$ is sharp when the first term is the smaller term.

## Proof

Put $d=\delta+1$ and $g=\min\{4d/3,2n/3\}$. Suppose every centre edge gives a union of closed neighbourhoods of size strictly less than $g$. Every vertex has a neighbour, so each closed neighbourhood has size less than $g$. In particular, $g-d>0$. For adjacent vertices $x,y$,

$$|N[x]\setminus N[y]|=|N[x]\cup N[y]|-|N[y]|<g-d.$$

If some two vertices have distance at least three, there is a shortest path $x_0,x_1,x_2,x_3$ of length three between vertices at distance three. Its endpoints have disjoint closed neighbourhoods. The inequality for consecutive vertices and the triangle inequality for directed set differences give

$$d\le |N[x_0]\setminus N[x_3]|<3(g-d)\le d.$$

Thus every pair of vertices is at distance at most two. Choose $u$ with maximum closed-neighbourhood size $m=|N[u]|$. Double counting vertices of $N[u]$ that are outside each other closed neighbourhood gives

$$\sum_w |N[u]\setminus N[w]|=\sum_{x\in N[u]}\bigl(n-|N[x]|\bigr)\ge m(n-m).$$

For the $m-1$ neighbours of $u$ each term is less than $g-d$. For the $n-m$ vertices outside $N[u]$, a length-two path gives a bound of $2(g-d)$. The term for $w=u$ is zero. At least one neighbour exists, so

$$m(n-m)<(2n-m-1)(g-d)\le\frac g4(2n-m-1).$$

But $3g/4\le d\le m<g$. The function $h(t)=t(n-t)-(g/4)(2n-t-1)$ is concave on $[3g/4,g]$. At the two endpoints its values are $(g/4)(n+1-3g/2)$ and $(g/4)(2n+1-3g)$, both positive because $g\le2n/3$. Hence $h(m)>0$, a contradiction.

For sharpness, take a cycle of length $\ell\ge6$, replace each vertex by a clique of order $t\ge1$, and put every possible edge between consecutive cliques. Every closed neighbourhood has size $3t$. Centre edges within a clique cover $3t$ vertices and centre edges between cliques cover $4t$. Thus the maximum size is $4t=4(\delta+1)/3\le2n/3$.

## Application to Gyárfás’s conjecture

If some colour of $K_n$ is disconnected on the full vertex set, take all edges between one of its components and the remaining vertices. They form a complete bipartite graph using at most $r-1$ colours. In an edge-coloured $K_{a,b}$ with at most $q$ colours, the average double-star order over its edges is at least $(a+b)/q$. Indeed, the order for an edge is the sum of its endpoints’ degrees in its colour, and summing these orders over edges gives the sum of squared degrees over all vertex-colour pairs. Cauchy–Schwarz at each vertex gives at least $(ab^2+ba^2)/q$ for that sum. This proves the target $n/(r-1)$ in the disconnected case, as recorded in the earlier literature. [Sárközy, Lemma 3 and Problem 4](https://doi.org/10.1007/s00373-022-02481-3)

For a connected colour graph, the theorem gives the target as soon as its minimum degree $\delta_c$ satisfies $\delta_c+1\ge 3n/[4(r-1)]$, since $r\ge3$. This also applies to a connected subgraph of a colour with at least $3n/[2(r-1)]$ vertices and the same minimum-degree bound.

In particular, suppose each colour graph is regular and $r\ge4$. Some colour has degree at least $(n-1)/r$, so its closed-neighbourhood size is at least $n/r\ge 3n/[4(r-1)]$. The target follows from the disconnected case or the theorem. For general colourings, the proof leaves open the case where all colours are spanning connected and each colour has a vertex below the minimum-degree threshold. [Statement and sources](status.md)
