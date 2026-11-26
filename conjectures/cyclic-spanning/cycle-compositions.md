# Minimum cyclomatic number in blow-ups of directed cycles

Let $t\ge2$ and partition the vertices into nonempty classes $V_0,\ldots,V_{t-1}$. The index is taken modulo $t$. For every $i$, include all arcs from $V_i$ to $V_{i+1}$, and no arcs between any other ordered pair of distinct classes. When $t=2$, this gives arcs in both directions between the two classes. Arcs inside classes may be arbitrary.

If the classes are independent and $n_i=|V_i|$, the minimum cyclomatic number of a cyclic spanning subdigraph is

$$
1+\sum_{i=0}^{t-1}(n_i-n_{i-1})_+ .
$$

The minimum is attained by a strongly connected spanning subdigraph. More generally, if $V_i$ has arbitrary internal arcs, let $p_i$ be the minimum number of vertex-disjoint directed paths partitioning its vertices, with singletons allowed. There is a strongly connected spanning subdigraph of cyclomatic number at most

$$
1+\sum_{i=0}^{t-1}(p_i-p_{i-1})_+\ \le\ \alpha(D).
$$

## Lower bound for independent classes

Let $f_i$ count selected arcs from $V_i$ to $V_{i+1}$ in any cyclic spanning subdigraph. Each vertex of $V_i$ needs an outgoing arc and each vertex of $V_{i+1}$ needs an incoming arc, since it belongs to a directed cycle. Thus $f_i\ge\max(n_i,n_{i+1})$. The cyclomatic number is at least $\sum_i f_i-\sum_i n_i+1$, giving the lower bound by summing. Arcs in opposite directions count separately.

## Construction for arbitrary internal digraphs

Choose a path partition of size $p_i$ in each class and label its paths $1,\ldots,p_i$. Put $m=\min_i p_i$. Start with a single directed cycle traversing the first path in each class in index order, then the second path in each class, and so on through path $m$ of each class before returning to the start. Between successive paths use the arc from the last vertex of one path to the first vertex of the next path. This is a single cycle on distinct vertices since the path partitions are disjoint.

For each level $j>m$, let $I_j=\{i:p_i\ge j\}$. This is a proper subset of the index cycle because some class has just $m$ paths. For each consecutive run in $I_j$, append an ear from the first cycle to itself, with the $j$th path of each successive class in the run as its interior. The starting vertex is the last vertex of the first path in the class preceding the run. The ending vertex is the first vertex of the first path in the class succeeding the run. The two may coincide, in which case the ear is a directed cycle attached at one old vertex. Every interior vertex is new, so adding the ear preserves strong connectivity and increases cyclomatic number by one. Every vertex is used either on the initial cycle or in exactly one ear interior.

At level $j$ each run begins at one index for which $p_{i-1}<j\le p_i$. Summation over levels counts $(p_i-p_{i-1})_+$ appearances of each starting index. This gives the asserted rank and, with singleton paths, attains the lower bound for independent classes.

## Comparison with independence

If $p_i$ is constant, the construction has rank one. Otherwise group the positive differences $p_i-p_{i-1}$ into increasing runs, treating constant segments as part of the same run whenever no decrease intervenes. Each run has a terminal peak before the next strict decrease. Choose one index on the peak plateau for each run. No chosen indices are consecutive on the cyclic index set because at least one strict decrease and one strict increase separate successive peaks. The contribution of a run to the sum of positive differences is its peak minus its initial trough, and the trough is at least $m\ge1$. If the selected indices are $J$, then

$$
1+\sum_i(p_i-p_{i-1})_+\le 1+\sum_{i\in J}(p_i-1)\le\sum_{i\in J}p_i.
$$

By the Gallai–Milgram theorem, $p_i\le\alpha(D[V_i])$. Since $J$ contains no consecutive indices, the union of maximum independent sets in its classes is independent in $D$. Thus $\sum_{i\in J}p_i\le\alpha(D)$. [Gallai–Milgram theorem and proof](https://www.ocw.mit.edu/courses/18-997-topics-in-combinatorial-optimization-spring-2004/b8525ddecbaf0ac6523fc9cc3f404904_co_lec7.pdf)

## Audit and scope

The explicit construction was checked independently on all 21,840 vectors with two through seven classes of sizes one through four, using forward and reverse reachability and direct enumeration of independent sets of class indices. The argument is unbounded in both the number of classes and their sizes. The general conjecture remains open in this note. Additional arcs between nonconsecutive classes can reduce the independence number below the bound supplied by the construction.
