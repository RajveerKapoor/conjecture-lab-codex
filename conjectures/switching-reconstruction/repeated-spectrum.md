# A counterexample to Stanley’s conjecture needs many repeated Seidel eigenvalues

**Partial result, internally audited.** Let $S$ be the Seidel matrix of an $n$-vertex simple graph, $n\ge5$. Define $d=n-\#\{\text{distinct eigenvalues of }S\}$. If the graph has a nonisomorphic mate with the same single-vertex switching deck, then

$$n\le 24+32d\log_2(2n).$$

In particular, every family with $d=o(n/\log n)$ is switching-reconstructible at all sufficiently large orders. The sharper bound below can be checked from the characteristic polynomial of any card, since switching preserves the Seidel spectrum. The full conjecture and independent review remain open.

Stanley introduced the conjecture and settled orders indivisible by four. The switching-count input here is Jane Tan’s Theorem 5.17. The finite rational matrix-group bound is Minkowski’s theorem. The signed character argument extends the lab’s simple-spectrum proof. Searches on 27 November 2026 for the conjecture, Seidel multiplicities, spectral defect, and signed permutation symmetries found no earlier unrestricted resolution or earlier statement of this bound. Priority remains uncertain. [Stanley](https://math.mit.edu/~rstan/pubs/pubfiles/63.pdf) · [Tan](https://ora.ox.ac.uk/objects/uuid%3A5b6d514c-241f-4a77-8fa2-55fd069df278/files/dbg257f65g) · [Minkowski’s theorem in Serre, §1.1](https://www.college-de-france.fr/media/jean-pierre-serre/UPL3821667391778701726_6___Bounds_for_the_orders.pdf) · [Recent account of the conjecture](https://arxiv.org/abs/2611.13901) · [Earlier lab argument](simple-spectrum.md)

## Removing the symmetry on the repeated eigenspaces

Factor the characteristic polynomial over $\mathbb Q$. For each distinct monic irreducible factor $f$ with exponent $m_f\ge2$, set $e_f=\deg f$, $b_f=m_f e_f$. The rational space $W_f=\ker f(S)$ has dimension $b_f$ because $S$ is symmetric and diagonalizable. Write $M$ for the finite group of signed permutation matrices commuting with $S$. Let $E$ be the subgroup acting by a scalar on each $W_f$ and put $I=[M:E]$. An empty list of factors gives $E=M$. We first prove

$$ n\le24+8\lfloor\log_2 I\rfloor. \tag{1} $$

Every scalar above is a sign, and the remaining real eigenspaces of $S$ are lines. Thus $E$ acts by signs in one eigenbasis and is elementary abelian. It contains $-1$ acting on every coordinate. The map from $E$ to its permutation image $P$ has kernel $\{\pm1\}$, since a diagonal sign matrix commuting with $S$ must have equal signs across every off-diagonal pair. Write $|P|=2^r$. Tan gives at least $2^{n/2-1}$ subsets whose switch returns an isomorphic graph. Each gives a distinct signed permutation in $M$ by composing its sign matrix with an isomorphism. We may assume $4\mid n$ by Stanley. From $|M|=I\,2^{r+1}$ we obtain

$$ n/2-r\le T,\qquad T=2+\lfloor\log_2 I\rfloor. $$

## Bounding the order from the orbit structure

Write $2^{a_i}$ for the sizes of the coordinate orbits of $P$. The permutation image on each orbit acts regularly there, since it is faithful and abelian. Let $U_i$ be the pullback of its binary character group to the dual of $P$. It has dimension $a_i$, and the $U_i$ together span the dual of $P$ by faithfulness. Let $\delta=\sum_i a_i-r$ be the dimension of the kernel of the sum map from the external direct sum of the $U_i$. Then

$$ \sum_i(2^{a_i}/2-a_i)\le T-\delta. $$

Single vertices and orbits of size at least eight together account for at most $8(T-\delta)$ vertices. Indeed $t\le8(t/2-\log_2 t)$ for $t=1$ and for powers of two $t\ge8$. At $8$ there is equality, and doubling $t\ge8$ preserves the inequality. It remains to bound the vertices on orbits of size two and four.

In the signed representation of $E$ on orbit $i$ the characters form a translate $F_i$ of $U_i$ in the dual of $E$, each with multiplicity one. To see this, extend the sign character of a coordinate stabilizer to $E$ and twist by it. The transported coordinate vectors then carry the regular representation of the orbit quotient. Undoing the twist translates its set of characters. Every two flats meet because the nonzero block of $S$ between their two orbits preserves characters.

A character occurring in exactly one orbit gives a global character line, so $S$ acts on it by a real eigenvalue. **This eigenvalue is simple even if other eigenvalues repeat.** If it were a root of a repeated factor $f$, its whole eigenspace would carry the same sign character of $E$, because $E$ acts by scalars on $W_f$. Its multiplicity would therefore be at most the dimension of the character line, a contradiction. A vector spanning the line has entries of equal absolute value on its supporting orbit and zero elsewhere. The eigenvector equation on an orbit of size two or four shows that its eigenvalue belongs to $\{-3,-1,1,3\}$. Thus at most four characters confined to single orbits of these sizes can occur.

**If the flats share a point**, translate that point to zero to count shared characters. Any nonzero vector common to two direction spaces gives a relation in the external direct sum supported on those two blocks. The span of all such pair relations has dimension at most $\delta$. Choose a basis from the pair relations themselves. Their supports cover at most $2\delta$ blocks, and every pair relation is zero off this union. Consequently at most $2\delta$ orbits share a nonzero direction with another orbit. These orbits contribute at most $8\delta$ vertices of orbit sizes two and four. On every other such orbit of size $t$, the $t-1$ directions away from the common point all give private characters. Together these orbits contribute at most eight vertices, since $t\le 2(t-1)$ and there are at most four such characters. Including the previously counted sizes yields $n\le8T+8$.

**If there is no common point**, the number $k$ of flats is at most $\delta+2$. Here is the argument for arbitrary defect. Take a maximal collection of $p$ direction spaces whose sum is direct. There are no singleton flats in this case. Every other direction overlaps their span nontrivially by maximality. If $p=1$, that fact gives $\delta\ge k-1$. If $p\ge2$, the corresponding flats meet at a unique common point $\omega$. For three flats their pairwise intersection points have successive differences in three independent directions and these differences sum to zero, so they vanish. Applying this to a fixed pair proves the assertion for all $p$.

Some omitted flat avoids $\omega$. Its intersections with the chosen flats give points $\omega+v_i$ for independent nonzero $v_i\in U_i$. Its direction overlaps the accumulated span in dimension at least $p-1$, witnessed by the differences $v_i-v_1$ for $i>1$. Add this omitted flat first. Each of the other $k-p-1$ directions costs at least one further dimension of defect. Thus $\delta\ge(p-1)+(k-p-1)=k-2$. Orbits of size two or four now contribute at most $4(\delta+2)$ vertices. Adding the other sizes yields $n\le8(T-\delta)+4(\delta+2)\le8T+8$. This proves (1) in both cases.

## Bounds from the characteristic polynomial

Let $L(b)$ be Minkowski’s integer, with prime valuations

$$v_p(L(b))=\sum_{j\ge0}\left\lfloor\frac{b}{(p-1)p^j}\right\rfloor.$$

The image of $M$ on each rational space $W_f$ is a finite subgroup of $\mathrm{GL}_{b_f}(\mathbb Q)$, so its order divides $L(b_f)$. The image contains both scalar signs. The kernel of the simultaneous action modulo these signs is precisely $E$. Hence the explicit factorwise estimate is

$$I\le\prod_{m_f\ge2}\bigl(L(b_f)/2\bigr),$$

In particular $I\le(2b)!$ for $b=\sum b_f$. Indeed $p/(p-1)\le2$ bounds every term in $v_p(L(b_f))$ by the corresponding term in $v_p((2b_f)!)$. The product of these factorials divides $(2b)!$. As $b=\sum m_f e_f\le2\sum(m_f-1)e_f=2d$ and $b\le n$, we have $\log_2 I\le 4d\log_2(2n)$. For $b=0$ the index is one directly. Equation (1) now gives the opening inequality.

For example, if there is exactly one double eigenvalue and all other eigenvalues are simple, it is rational by conjugacy. The image on its rational plane preserves a positive definite form. Its rotation subgroup is cyclic, generated by a rotation whose trace is a rational algebraic integer between $-2$ and $2$. The five possible traces give orders $1,2,3,4,6$, so the whole image has order at most twelve, including reflections. Modulo both scalar signs its order is at most six. Equation (1) forces $n\le40$ for any counterexample with this spectrum.

## A stronger conclusion for bounded multiplicities

Let $c$ be the number of **distinct rational irreducible factors** that occur more than once. In any infinite sequence of counterexamples of increasing order with eigenvalue multiplicities bounded by a constant $k$, the ratio $c/n$ is bounded away from zero by a constant depending only on $k$. Thus even a high-degree repeated irreducible factor cannot by itself account for arbitrarily large counterexamples of bounded multiplicity.

To see this, view $W_f$ as an $m_f$-dimensional vector space over $K=\mathbb Q[x]/(f)$ by letting $x$ act as $S$. Every symmetry acts $K$-linearly. Choose a real embedding of $K$ corresponding to a root of $f$. Under that embedding the representation is faithful on the image group on $W_f$ (entrywise embedding is injective). It is equivalent to the group's action on the real $S$-eigenspace at that root, by extension of scalars and diagonalizability. In particular it is an orthogonal representation after a real change of basis.

Put $m=m_f$, $e=e_f$, and $B=2(me)^2$. An eigenvalue of an element of this finite group is a root of unity $\zeta$ with $[\mathbb Q(\zeta):\mathbb Q]\le me$, by its degree over $K$. If its order is $t$, the cyclotomic degree formula and $\varphi(t)^2\ge t/2$ give $t\le B$. The totient inequality follows by multiplying $p^{a-2}(p-1)^2$ over prime powers $p^a$ exactly dividing $t$. Every factor is at least one except possibly $p^a=2$, which contributes $1/2$. Across all such orders there are at most $\sum_{t\le B}t\le B^2$ roots. The number of possible matrix traces is at most $B^{2m}$.

Choose a basis $h_1,\ldots,h_u$ from the group for its real matrix span, $u\le m^2$. In orthonormal coordinates the list $\operatorname{tr}(g h_i)$ determines $g$. Indeed, equality for $g,g'$ gives $\operatorname{tr}((g-g')X)=0$ throughout that span. It contains $X=(g-g')^T=g^{-1}-(g')^{-1}$, forcing the squared Frobenius norm of the difference to vanish. Since each $g h_i$ is a group element, the image on $W_f$ has order at most $B^{2m^3}$.

Taking products, using $m_f\le k$ and the concavity of the logarithm, gives for $c\ge1$

$$\log_2 I\le 2k^3 c\left(\log_2(2k^2)+2\log_2(n/c)\right),$$

because $\sum_f e_f\le n$. If $c/n$ tended to zero along a subsequence, the right side divided by $n$ would tend to zero, contradicting (1). When $c=0$, (1) already bounds $n$.

The orbit argument is uniform in $n$. The companion program checks the two incidence bounds directly on small binary affine spaces and checks the arithmetic against the listed Minkowski values. This is an internal audit. [Reproducible checks](incidence_audit.py)
