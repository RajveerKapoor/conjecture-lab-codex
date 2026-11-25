# Shen’s deficit conjecture is equivalent to Caccetta–Häggkvist

Let $D$ be a finite simple sinkless digraph with order $n$ and directed girth $g$. For a positive integer $r$, write

$$
t(D,r)=\sum_{v\in V(D)}\max\{0,r-d_D^+(v)\}.
$$

Shen’s deficit conjecture asks for $n+t(D,r)\ge r(g-1)+1$ for every such $D$ and $r$. The assertion is equivalent to the full Caccetta–Häggkvist conjecture. The argument fills every degree deficit at a particular threshold by making at most $t(D,r)$ vertex copies. This proves a reduction between the conjectures. Both statements remain open.

## Raising the minimum outdegree at a controlled cost

More generally, suppose every vertex $v$ with $d_D^+(v)<r$ has a directed path to a vertex whose outdegree is at least $r$. Then there is a simple digraph $G$ with the same directed girth as $D$, with minimum outdegree at least $r$, and with at most $n+t(D,r)$ vertices.

A copy of vertex $u$ duplicates its outgoing and incoming arcs, with no arcs to itself or to $u$. The original digraph is an induced subgraph of the result. Iterating gives a blow-up with independent blocks on the vertices of the original $D$. This follows inductively because every existing vertex of the block containing $u$ has the same adjacency to each other block, and there are no arcs within the block. Each directed cycle in the blow-up projects to a nonempty directed closed walk of the same length in $D$. The walk contains a directed cycle at most that long, so the directed girth is preserved.

Process deficient vertices of $D$ in increasing order of their original directed distance to the set of vertices of outdegree at least $r$. When processing $v$, one of its original successors $u$ has strictly smaller distance. The outdegree of $u$ is already at least $r$, because either it started there or it was processed earlier. If $v$ still has a positive deficit, add exactly as many copies of $u$ as its current deficit. The copies inherit outdegree at least $r$, and the arc $v\to u$ ensures that $v$ gains one outgoing arc for each copy. No degree decreases at any stage. The total added at the step for $v$ is at most its original deficit, and all original vertices and all copies have outdegree at least $r$ at the end.

In particular, the path hypothesis holds whenever the deficient vertices induce an acyclic subdigraph. A sinkless walk started in the deficient set must eventually leave it, since it cannot remain there without creating a directed cycle.

## The extremizing threshold

Write $k=g-1$ and order the outdegrees $d_1\le\cdots\le d_n$. If $g=1$, the deficit conjecture is immediate, so take $k\ge1$. For any positive integer $r$,

$$
kr-t(D,r)
\le kr-\sum_{j=1}^{k}(r-d_j)_+
=\sum_{j=1}^k\min(r,d_j)
\le\sum_{j=1}^k d_j.
$$

Both inequalities are equalities at $r_*=d_k$. At that threshold, every strictly deficient vertex is among the first $k-1$, and each of the first $k$ degrees is at most $r_*$. Thus a violation at any threshold also violates the inequality at $r_*$. The observation about the maximum over $r$ appears in UnsolvedMath entry `AIM-COMBINATORICS-0201`, which leaves the full inequality open. [UnsolvedMath research-results data](https://huggingface.co/datasets/ulamai/UnsolvedMath/blob/main/research_results.json)

## Equivalence and audit

If Shen’s inequality fails, take the threshold $r_*$. The strictly deficient set has size at most $g-2$ and hence contains no directed cycle. The copying construction gives a digraph $G$ of girth $g$ with minimum outdegree at least $r_*$ and

$$
|V(G)|\le n+t(D,r_*)\le r_*(g-1).
$$

This violates Caccetta–Häggkvist. Conversely, take $r$ to be the minimum outdegree in a counterexample to Caccetta–Häggkvist. Then $t(D,r)=0$, so the same graph violates Shen’s deficit conjecture.

The reduction uses distinct out-neighbours and introduces no parallel arcs. Every added vertex duplicates an already sufficient outdegree, so the copying process creates no new deficits. The test at $r_*$ is valid with repeated degrees because deficiency uses strict inequality. If the original orientation has no digons, the blow-up still has no digons. The argument applies at each girth separately and transfers any established Caccetta–Häggkvist bound at that girth and the selected threshold.

An independent finite check constructed the blow-ups and recomputed their girth by breadth-first search. It covered all 16,292 labelled sinkless orientations of orders three through five and all 32,426 graph-threshold pairs satisfying the reachability hypothesis. The construction used copies in 16,110 pairs. Every eligible blow-up preserved the girth and met both the outdegree threshold and the vertex budget. The reachability hypothesis held at $r_*$ in every base orientation.

## Sources and priority

The statement is attributed to Jian Shen in Conjecture 6.31 of Blair D. Sullivan’s AIM report. The report lists it separately from Shen’s edge-local average outdegree conjecture. Shen used earlier vertex-copy transformations in his work on directed girth. The copy operation is classical. The contribution here is the degree-deficit budget and its use at the extremizing threshold to establish the reverse implication. Searches on 26 November 2026 IST for this equivalence, the budget, and the order-statistic form did not locate the same reverse implication. Priority remains undetermined. [Sullivan, *A Summary of Results and Problems Related to the Caccetta–Häggkvist Conjecture*](https://arxiv.org/html/math/0605646v1) · [Shen’s 2003 paper, Section 3](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v10i1r26/pdf) · [Grzesik et al., recent work on Caccetta–Häggkvist](https://arxiv.org/abs/2611.22909)
