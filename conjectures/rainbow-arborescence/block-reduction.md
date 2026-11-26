# Reducing the rainbow arborescence problem to blocks

Colour the arcs of each of the $n-1$ input spanning arborescences with its own colour. Let $U$ be the underlying simple undirected graph, obtained by forgetting directions and merging parallel edges. At a cut vertex $v$ of $U$, let $W_1,\ldots,W_t$ be the vertex sets of the components of $U-v$. Write $w_i=|W_i|$ and let $a_i$ be the number of input roots belonging to $W_i$, with one root counted for each input colour. Then $\sum_i w_i=n-1$ and $\sum_i a_i\le n-1$.

**Reduction.** If $w_i+a_i\le n-1$ holds for every $i$, a spanning rainbow arborescence rooted at $v$ exists. Otherwise there is exactly one exceptional $W_j$. A rainbow solution on $W_j\cup\{v\}$ using an assigned set of $w_j$ input colours extends to a rainbow solution on all of $U$ with the same root. Each assigned colour restricts to a spanning arborescence on $W_j\cup\{v\}$, so this is a smaller instance of the same conjecture.

## Proof

For any input colour, its tree restricted to $W_i\cup\{v\}$ is connected. For two vertices of this set, a simple tree path between them cannot leave and re-enter the set without visiting $v$ twice. Therefore the restriction is a spanning arborescence. If the original root lies outside $W_i$, the directed path from that root to any vertex in $W_i$ passes through $v$, so the restriction is rooted at $v$. This conclusion includes the case where the original root is $v$ itself.

We allocate $w_i$ colours to each $W_i$. For a component with $w_i+a_i\le n-1$, permit only colours whose original root lies outside $W_i$. There are at least $w_i$ eligible colours. At most one component can violate the inequality, since two violations would give $\sum_i(w_i+a_i)>2(n-1)$. If there is such an exceptional component, let it use any colour.

Make $w_i$ identical assignment slots for each component and match them to distinct eligible colours. Any set of slots from one component has enough eligible colours by the preceding bounds. A set containing slots from two different components sees all colours: no colour has its root in both components, so every colour is eligible for at least one of the two. Hall’s theorem gives an allocation covering every slot and every colour.

On each nonexceptional $W_i\cup\{v\}$, all its $w_i$ restricted inputs are rooted at $v$. Build a rainbow arborescence starting with $v$. If some vertex is outside the current tree, there is an unused colour and the directed path in that colour’s input from $v$ to the outside vertex has an arc leaving the current vertex set. Add that arc and its new head. Repeating gives a spanning arborescence rooted at $v$ with one arc of each allocated colour. This is the common-root construction already given by Yokoi. [Original report, p. 3018](https://ems.press/content/serial-article-files/46772)

For an exceptional component, take a solution of its assigned smaller instance. The union of the pieces is a tree because they share only $v$. At $v$, all nonexceptional pieces contribute outgoing arcs only. If the exceptional piece has a root different from $v$, the oriented path from its root to $v$ extends the directed reach to each other piece. If it is rooted at $v$ or there is no exceptional piece, the whole union is rooted at $v$. The colour sets are disjoint and exhaust the original colours.

## Consequences and audit

Every counterexample can be reduced to one with a 2-connected underlying graph by descending into the exceptional component whenever there is a cut vertex. Each step removes at least one vertex. A connected underlying graph on two vertices is solved by taking the one input arc. Consequently the conjecture holds for every graph whose blocks individually satisfy it for all choices of inputs and roots.

In particular, a cactus is a connected graph whose blocks are cycles or single edges. The cycle theorem of Bérczi, Király, Yamaguchi and Yokoi applies to each cycle even when the lengths and the number of cycle blocks vary. The reduction proves the conjecture for every cactus, including cacti with arbitrarily many cycles. Parallel input arcs cause no change in the restriction or gluing arguments. The common-root conclusion at a cut vertex holds regardless of the blocks whenever the displayed inequalities all hold. The general 2-connected case remains open. [Cycle theorem](https://arxiv.org/abs/2412.15457) · [Statement and source check](status.md)
