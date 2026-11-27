# Stanley’s conjecture for graphs with simple Seidel spectrum

**Partial result, internally audited.** Every finite simple graph on at least five vertices whose Seidel matrix has distinct eigenvalues is determined, up to isomorphism, by its vertex-switching deck. Consequently any counterexample to Stanley’s conjecture must have a repeated Seidel eigenvalue. Switching conjugates the matrix by a diagonal sign matrix, so the spectral hypothesis can be checked on any single card.

Stanley proved reconstructibility when four does not divide the order. Patrick Niesink reports exhaustive verification at orders eight and twelve. Jane Tan proved the lower bound on isomorphic switchings used below. A November 2026 search by conjecture name, switching class, simple Seidel spectrum, signed automorphisms, and distinct eigenvalues found no prior proof of the unrestricted conjecture or of this spectral criterion. Attribution for the criterion remains provisional. [Stanley](https://math.mit.edu/~rstan/pubs/pubfiles/63.pdf) · [Niesink](https://doi.org/10.20381/RUOR-12635) · [Tan, Theorem 5.17](https://ora.ox.ac.uk/objects/uuid%3A5b6d514c-241f-4a77-8fa2-55fd069df278/files/dbg257f65g) · [Cavaleri, Donno and Spessato](https://arxiv.org/abs/2611.13901)

## Rank forced by a reconstruction failure

Suppose a graph $G$ with simple Seidel spectrum has a nonisomorphic mate with the same deck. By the cited results, its order $n$ is divisible by four and $n\ge16$. Let $S$ have zero diagonal and entries $-1$ on edges, $+1$ on nonedges. Let $M$ be the group of signed permutation matrices commuting with $S$ and $P$ its permutation image. The kernel is $\{I,-I\}$ because every off-diagonal entry of $S$ is nonzero. As $S$ is real symmetric with one-dimensional eigenspaces, every element of $M$ acts by signs on an orthonormal eigenbasis. Thus $M$ and $P$ are elementary abelian 2-groups. Write $|P|=2^r$.

Tan's theorem gives at least $2^{n/2-1}$ vertex subsets whose switch produces a graph isomorphic to $G$. Each such diagonal switching matrix, followed by a suitable permutation, belongs to $M$. Distinct switching matrices give distinct signed permutations. Therefore $2^{r+1}=|M|\ge2^{n/2-1}$ and $r\ge n/2-2$.

The vertex orbits have sizes $2^{d_i}$. On each orbit the permutation image acts regularly, since it is faithful, transitive and abelian there. Its character group pulls back to a subspace $U_i$ of dimension $d_i$ in the binary dual of $P$. These subspaces span the dual because the orbits together detect every permutation. Define

$$\delta=\sum_i d_i-r,\qquad
K=\ker\!\left(\bigoplus_i U_i\longrightarrow \sum_i U_i\right),\qquad \dim K=\delta.$$

Here the arrow adds the coordinates. The rank bound gives

$$\delta+\sum_i (2^{d_i}/2-d_i)\le2.$$

The summands for sizes $1,2,4,8$ are $1/2,0,0,1$. Every larger size costs at least four. Thus all orbits have one of these four sizes. If $s$ counts singletons and $h$ counts eight-point orbits, then $s$ is even and $\delta+h+s/2\le2$.

## Characters that give integer eigenvalues

Identify sign characters of $M$ with vectors over $\mathbb F_2$, so multiplication of signs is addition. The coordinate representation on orbit $i$ contains exactly the characters in an affine flat $E_i$ parallel to $U_i$, each once. Indeed, the subgroup fixing a chosen coordinate line acts on that line by a character. Extend it to $M$ by extending a binary basis. Twisting by the extension makes the stabilizer act trivially there, and the signed translates of the coordinate vector form a basis permuted regularly by the orbit quotient. Undoing the twist translates the ordinary regular character set $U_i$. Each character vector has entries of equal absolute value on its orbit.

Every two flats intersect. The rectangular block of $S$ between the two orbits is a nonzero intertwining map, and such a map must preserve characters. Call a character *private* when it occurs in exactly one orbit. Its global character space is a line, hence an eigenspace line for $S$. In a row of its supporting orbit of size $t$, the eigenvalue is a sum of $t-1$ signs, by dividing the eigenvector equation by the nonzero entry in that row. Different private characters must have different eigenvalues since $S$ has simple spectrum. In particular, for each $b=2,4,8$ there are at most $b$ private characters on even-sized orbits of size at most $b$. The only possibilities are the odd integers from $1-b$ to $b-1$.

## When all flats contain a common point

Translate the flats by their common point. They are now the linear spaces $U_i$. Count only nonzero character incidences, with one incidence per orbit containing a character. A shared nonzero vector in $U_i\cap U_j$ produces a nonzero element of $K$ supported on the pair $i,j$. Thus at most $2(2^\delta-1)$ incidences can be shared. The others are private.

If $h=2$, the defect $\delta$ vanishes and the two eight-point orbits alone give fourteen private characters. If $h=1$, the eight-point orbit contributes seven nonzero incidences. The remaining nonsingletons contribute at least $(n-8-s)/2$. For $s=0$ at most two incidences are shared, and for $s=2$ none are shared. In either case at least nine characters are private, exceeding eight.

Now let $h=0$. If $s=2$ there are at least $(16-2)/2-2=5$ private characters. If $s=4$ there are at least $(16-4)/2=6$. Both exceed four. It remains to take $s=0$, with all orbits of size two or four.

If no two direction spaces share a plane, at most four nonzero incidences are shared. To see this, there is at most one nonzero relation supported on any given pair. If there are at most two pair relations, the assertion follows. If there are three, the dimension bound $\delta\le2$ forces any two to sum to the third. Their supports must form a triangle, with cancellation at the common coordinate. The three relations therefore identify one character across three orbits, accounting for only three incidences. There is no room for a fourth relation.

If all orbits are pairs this leaves at least $n/2-4\ge4$ private characters, exceeding two. With $q\ge1$ four-point orbits, the number of nonzero incidences is $n/2+q$, leaving at least five private characters, exceeding four. Finally, if two direction spaces do share a plane, they both have dimension two. Their pair relations exhaust $K$. All nonzero incidences on the remaining $n-8\ge8$ vertices are private. If these vertices form only pairs, they contribute at least four characters on pairs. If they include a four-point orbit they contribute at least $(n-8)/2+1\ge5$ characters on orbits of size at most four. Both alternatives contradict the eigenvalue bounds.

## When the flats have no common point

A singleton flat would give a common point since every pair meets, so $s=0$. Choose a maximal collection of $p$ direction spaces whose sum is direct. Every further space intersects their span in positive dimension, consuming at least one unit of defect. If $p\ge2$, the corresponding affine flats have a unique common point $\omega$. For two flats this follows from intersection and independent directions. For three, the three pairwise intersection points form a triangle of differences in the three independent directions, so all three differences vanish. Applying this to each further flat proves the assertion.

Some omitted flat must avoid $\omega$. Its intersections with the chosen flats are $\omega+v_i$, where the $v_i\in U_i$ are nonzero and linearly independent. The $p-1$ differences $v_i+v_1$ for $i>1$ lie in the omitted direction and in the span of the chosen directions. Adding this space therefore consumes at least $p-1$ units of defect. This also explains why independent direction spaces alone always give concurrent flats, including collections of just one or two.

If $h\ge1$, nonconcurrence requires $\delta\ge1$, hence $h=1$ and $\delta=1$. We have $p\le2$ and at most one omitted space. Since $n\ge16$, the only possible orbit sizes are $8,4,4$. On adding a new flat to a pairwise-intersecting collection, the affine hull of the earlier flats has direction equal to the sum of their directions. If the new direction overlaps this sum in dimension $e$, at most $2^e$ sites of the new flat already occur. Relative to the total number of incidences, this step can cost at most $2\cdot2^e$ private characters, counting the old and new occurrence at a shared site. Here the two overlaps have dimensions summing to one. At least $16-2(1+2)=10$ characters are private, exceeding eight.

If $h=0$, each orbit has at most four vertices. For $p\le2$ there are at most $p+\delta\le4$ orbits. For $p\ge3$ the omitted space avoiding $\omega$ consumes at least $p-1$, so $p=3$ and only one further space is possible. Since $n\ge16$, there must be four four-point orbits. We must have $p\ge2$ because three omitted spaces would cost three units.

For $p=2$, start with the two independent directions. The other two spaces each overlap the accumulated span in dimension one, by maximality and the defect bound. At least $16-2(1+2+2)=6$ characters are private. For $p=3$, the first three flats meet only at their common point. The last flat avoids that point and meets them at three sites $\omega+v_1,\omega+v_2,\omega+v_3$. Its fourth site is $\omega+v_1+v_2+v_3$, which lies in none of the first three flats by independence. Each of the first three still has two private sites. Both cases exceed four private characters on four-point orbits.

The contradictions exhaust all possible orbit structures and prove the stated criterion. The hand argument treats the entire range $n\ge16$. The orders eight and twelve use Niesink's earlier computation.

## Reproducible audit

The standard-library script independently enumerates the character arrangements permitted by the rank bound at orders sixteen and twenty. It takes the quotient of the direct sum of the orbit direction spaces by a binary relation space of dimension at most two. For each block, a map from a two-dimensional relation space has rank zero, one (three possible kernels), or two. Up to basis change in the block these are exactly the five maps in the script. Blocks of the same size may be permuted. The script rejects quotients that lower any block's dimension. Translating the first flat to its direction space then lets one enumerate every possible other flat through a point of the first. The final check counts private characters at each orbit size directly. [Python audit](spectral_audit.py)

At orders sixteen and twenty, respectively, zero of 2,203 and zero of 7,245 normalized configurations pass. At order twelve, 133 of 533 pass this necessary test, providing a control for the enumeration. Each count refers to normalized character configurations. Independent mathematical review and priority remain open.
