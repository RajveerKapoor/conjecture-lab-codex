# Reconstructing arm pairings from iterated line graph orders

Consider a tree with exactly two vertices of degree three and all other degrees at most two. Let $d\ge1$ be the distance between the branch vertices. Four arms of positive lengths $\ell_1,\ell_2,\ell_3,\ell_4$ run from the branch vertices to the leaves, two at each branch vertex. The sum $d+\sum_i\ell_i$ is $a_0-1$. The two-branch shape is detectable among all trees since

$$
a_2-a_0+2=\sum_{v:d(v)\ge3}\binom{d(v)-1}{2}.
$$

For trees of order at least two this follows from $a_2=\sum_v\binom{d(v)}2$ and the degree sum. The right side equals two precisely when there are two vertices of degree three and none of higher degree. The one-vertex tree is already detected by $a_0$.

## Supports and removing arm suffixes

Label each vertex of $L^{j+1}(G)$ by its two endpoints in $L^j(G)$. Its support in $G$ is the union of the original vertices found by recursively descending the labels. The support is connected and has at most $j+1$ vertices for a vertex of $L^j(G)$. In fact, a connected set of $t$ vertices on one level corresponds to $t$ edges whose union is connected on the preceding level and has at most $t+1$ vertices. Starting with one vertex and descending proves the bound. A vertex belongs to $L^j(G[U])$ precisely when its support lies in $U$, by induction through these same labels. These are the support and antishadow observations of Cooper, Kay and Swifton. [Original support lemmas](https://people.math.sc.edu/cooper/treerecon.pdf)

For a comparison up through index $j$, enlarge all four arms to the same $M\ge\max(j,\ell_1,\ldots,\ell_4)$. Denote this reference tree by $R(d,M)$. Write $D_i$ for the vertices deeper than $\ell_i$ on the arm carrying label $i$. To count the order of the truncated tree, use inclusion–exclusion on the sets of vertices of $L^j(R(d,M))$ whose support meets $D_i$. Where an intersection first becomes possible because two suffixes are at distance $j$, the only possible support is the intervening path with $j$ edges. There is exactly one iterated vertex with that full support since $L^j$ of this path consists of one vertex.

## Exact distinction between pairings

Suppose two such trees have the same $d$ and the same multiset of four lengths. Regard a pairing as a perfect matching of the four labelled length occurrences, the matched pairs being the arms at each branch vertex. For a pairing let $s$ be the smaller of its two pair sums. Distinct pairings modulo isomorphism have distinct values of $s$. Indeed, each pair of one labelled matching shares one label with each pair of the other matching. If their smaller sums were equal, swapping the two equal-length unshared occurrences would identify the two matched pairs and hence both matchings.

Take two nonisomorphic pairings and let $s$ be the smaller of their two minima. Then their Graham sequences first differ at index $s+2$, and the tree with minimum $s$ has exactly one more vertex at that index.

To check the claim, choose $M$ strictly above all four lengths and at least $s+2$. The single-suffix terms agree by symmetry of the reference. A pair of suffixes on lengths $h,k$ has distance $h+k+2$ if attached to the same branch vertex and $d+h+k+2$ otherwise. Any pair whose arrangement changes has sum at least $s$, because it is co-located in one of the pairings. Thus the corresponding intersections vanish through index $s+1$. At index $s+2$ the only changed pair with a contribution is the pair of sum $s$ in the pairing with smaller minimum. There is only one such pair since the other pairing has both sums greater than $s$ and the total sum is fixed. Its intersection has cardinality one by the path argument. An unchanged pair has matching intersection counts by symmetry. Any set of three or four suffixes that changes its arrangement includes a changed pair. Even if the pair is at distance $s+2$, its path misses every third suffix, so no such larger intersection contributes through that index. For unchanged arrangements an automorphism of the reference matches the suffix sets. This proves the exact difference.

In particular, once the length multiset is available, the centre distance follows from $a_0$, and the sequence distinguishes all arm pairings by index $\lfloor(\sum_i\ell_i)/2\rfloor+2$ or earlier.

## Recovering lengths when the central path is long

Within the class satisfying the two conditions below, the Graham sequence alone determines the tree.

- The central path length $d$ exceeds every arm length.
- No sum of the lengths of two distinct arms is the length of a third arm.

Here are the single-suffix and central-path counts needed for the proof. For index $j\le d+1$, the value $a_j(R(d,M))-|V(R(d,M))|$ depends only on $j$ for $M\ge j$. To see this for $j\ge1$, start with a triangle core at each end of the line graph, with each of its three vertices a marked port. The two outer ports each carry the rest of a pendant path and the two central ports are linked by the remaining central path. Each update of a core attaches one leaf to each port, takes the line graph, and marks the vertices of the three newly attached leaf edges as ports. Write $C_j$ for this core at stage $j$. At stages $j<d$ the ordinary line graph contains the two independent cores and a central path of length $d-j$. At $j=d$ the two cores share their central port. This follows by tracing the first edge of each remaining path to the new port. On a central path of length one, that edge becomes a single common port for the two cores. Thus for $1\le j\le d$,

$$
a_j(R(d,M))=2|V(C_j)|+(d-j-1)+4(M-j).
$$

At $j=d+1$, counting the edges at stage $d$ gives $2|E(C_d)|+4(M-d)$. Since $|V(C_{d+1})|=|E(C_d)|+3$, this again equals the displayed expression. Subtracting $|V(R(d,M))|=1+d+4M$ yields the claimed independence. This uses the pendant-port construction of Ferudun, with a central connection between the two cores. [Ferudun, §2](https://doi.org/10.5281/zenodo.23437572)

In the same range $j\le d+1$, a support meeting a suffix cannot reach the other branch vertex since the distance is at least $d+2$. Thus the single-suffix loss depends on $j,M$ and the length $h$ at which its arm is cut. For $j\le h+1$ the loss is $M-h$. All contributing supports are the length-$j$ paths along that arm ending beyond depth $h$, with the hub allowed as the starting vertex. At $j=h+2$ the loss is $M-h+1$. One path previously counted along the arm no longer fits at depth $h+1$, but the two paths from that depth through the hub to its two other neighbours are available. A support that branches at the hub and meets the suffix would use at least $h+3$ edges. These counts include the case $j=0$ by counting deleted vertices.

Now compare two trees in the stated class with the same Graham sequence. Let $r$ be the smallest arm length with differing multiplicities, if there is one. Then $r$ is at most the largest arm length in each tree. Otherwise one tree would already use all four matching occurrences at lengths less than $r$. Both central paths are therefore longer than $r$. Through index $r+2$, cross-hub suffix intersections and intersections of at least three suffixes are impossible. The only pair intersections that can contribute by then involve two lengths less than $r$. Those shorter occurrences are identical in the two trees, and number at most three. At most one such pair in each tree can share a hub. If both trees have such a pair with the same sum, that pair has the same two lengths in both trees, since any two distinct pairs among at most three occurrences share a label. Their intersections then agree throughout this range by the local reference symmetry. Any support meeting either suffix stays on the near side of the other branch vertex.

If the smaller differing same-hub pair sum $s$ is less than $r$, the sequences differ at $s+2$. The pair at sum $s$ contributes one path there. Single-suffix losses beyond the baseline $M-h$ agree because all lengths up to $s$ agree. The normalized reference count is the same and $a_0$ is shared. The alternative $s=r$ is impossible because the shorter occurrences are shared and at least one tree has an arm of length $r$, violating its sum condition. With these possibilities excluded, the pair-intersection contributions agree through $r+2$. The two values of $a_{r+2}$ then differ by the difference in the multiplicities of $r$, with the sign from subtracting the losses. This contradiction recovers the length multiset. The exact pairing result completes the reconstruction.

## Audit and remaining gap

Direct line-graph iteration checked the exact difference on 165 comparisons of different pairings, with indices up through six and centre distances one through five. The normalized reference identity was checked at indices two through six with centre distances ranging from $j-1$ to $j+2$. All 52 distinct trees in the stated class with arms of length at most three and centre distance at most seven were distinguished through index six.

The central path can itself give a positive signal. In the all-long-arm reference it appears first at $j=d+2$ and equals one in the normalized order. At stage $d$, in a reference with central distance $d+1$, the two central ports each have full degree three. When the distance is $d$, they become one vertex of degree four. The two contributions $\binom32$ have the same sum as $\binom42$, so $a_{d+2}$ is unchanged while the reference order decreases by one. This positive signal can share an index with a negative suffix signal. The proof leaves open recovery of all length multisets without the length and sum conditions, as well as Graham’s conjecture across arbitrary tree shapes.
