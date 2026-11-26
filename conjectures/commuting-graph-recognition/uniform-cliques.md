# Centralizer decomposition and recognition for uniform cliques

This is partial progress on the [commuting-graph recognition conjecture](status.md).

## Components after removing the centre

Write $Z=Z(G)$ for the centre of a finite nonabelian group $G$. In any finite group the graph of noncommutation on the noncentral elements is connected. For two noncentral elements $x,y$ that commute, there is a group element outside $C_G(x)\cup C_G(y)$, since two proper subgroups cannot cover a group. This supplies a common neighbour in the noncommutation graph.

Suppose the commuting graph of $G$ is a cograph. Its induced subgraph on $G\setminus Z$ is disconnected, since every cograph with at least two vertices is disconnected or has disconnected complement. Let $A$ be a component of that induced subgraph and let $H=A\cup Z$.

Then $H$ is a subgroup. Inverses of elements in $A$ lie in $A$ because an element commutes with its inverse. For $x,y\in A$, if they commute, their product commutes with $x$, which puts it in $A\cup Z$. If they do not commute, the connected cograph on $A$ is a join of the subgraphs on the components of its complement. Both $x$ and $y$ are in the same join part and any element $w$ in a different part commutes with both. Their product commutes with $w$ and again lies in $A\cup Z$. Multiplication by an element of $Z$ stays within $H$ by the same commutation test.

Moreover $Z(H)$ properly contains $Z$. For a singleton $A$, the group $H$ is abelian. Otherwise, if $Z(H)=Z$, then the noncommutation graph on $H\setminus Z(H)$ would be connected, contrary to the fact that the commuting graph on $A$ is a connected cograph. Choose $u\in Z(H)\setminus Z$. It commutes with all of $H$ and with no vertex of any other component, so $H=C_G(u)$.

Thus the components give actual centralizers. They meet pairwise in $Z$ and their quotients by $Z$ partition the nonidentity elements of $G/Z$. One can iterate inside each $H$, since its commuting graph is induced. In particular, at every step the size of each child subgroup divides the parent order, and the number of universal vertices within the child is a strictly larger multiple of the parent centre size.

## An exact rule for uniform cliques

Consider a graph consisting of $z\ge1$ universal vertices joined to $k\ge2$ disjoint cliques of a common size $s\ge1$. Such graphs are both cographs and chordal. Let $n=z+ks$ be its order. The following arithmetic conditions are necessary for it to be a commuting graph. For some prime $p$ and positive integers $t,d$,

\[
   1+s/z=p^t,\qquad n/z=p^d,\qquad t\mid d,\qquad d\ge2t.
\]

Put $e=v_p(z)$. The following conditions are exact, given those arithmetic conditions.

| Parameters | The graph is a commuting graph exactly when |
| --- | --- |
| $d=2t$ | $e\ge t$ |
| $d=3t$ and $p$ odd | $e\ge 2t$ |
| $t=1$, $d\ge3$, and either $d\ge4$ or $p=2$ | $e\ge d$ |

These conditions in particular decide all instances with $(z+s)/z$ prime. For the remaining uniform-clique instances, $e\ge d-t+1$ is necessary and $e\ge d$ is sufficient.

### Arithmetic and lower bounds

The graph of a realizing group has centre size $z$ and each noncentral element has centralizer order $z+s$. The conjugacy class sizes are exactly $1$ and $n/(z+s)$. Itô’s theorem makes the group a direct product of a nonabelian $p$-group and an abelian group of order coprime to $p$. It follows that $n/z=p^d$ and $(z+s)/z=p^t$ with $d>t\ge1$. The centralizers are cliques, and distinct ones meet only in $Z$. The class equation for the partition of $G/Z$ by these centralizers is $k(p^t-1)=p^d-1$. Reducing $p^d-1$ modulo $p^t-1$ shows $t\mid d$.

Ishikawa’s theorem restricts the nilpotency class to two or three. In either case there exists a noncentral $x$ with $[x,g]\in Z$ for all $g$. Then $g\mapsto[x,g]$ is a homomorphism into $Z$ with kernel $C_G(x)$, so its image has order $p^{d-t}$ and $e\ge d-t$. [Itô](https://www.cambridge.org/core/journals/nagoya-mathematical-journal/article/on-finite-groups-with-given-conjugate-types-i/D5DB977D7A47211E2B1D6870D29157E2) · [Ishikawa](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1228-15.pdf)

In class two, $V=G/Z$ is an abelian $p$-group partitioned into subgroups with disjoint nonidentity sets. It has exponent $p$. Indeed, suppose $x^p\ne1$ in $V$ and $U$ is the subgroup in the partition containing $x$. Every element $y$ of order $p$ has $(xy)^p=x^p$, so $xy\in U$ and $y\in U$. Every nonidentity element has a power of order $p$, which would force all of $V$ into $U$. Thus $V$ is a $d$-dimensional vector space over $\mathbb F_p$. Commutators give an alternating bilinear map $\beta:V\times V\to G'$. Since $V$ has exponent $p$, the class-two commutator identity $[x^p,y]=[x,y]^p$ makes $G'\le Z$ elementary abelian of dimension at most $e$.

If $e=d-t$, then, for each $x\ne0$, the contraction $\beta(x,-)$ has kernel of size $p^t$ and is onto the $(d-t)$-dimensional space $G'$. Every nonzero scalar form $\lambda\circ\beta$, for $\lambda\in(G')^*$, is therefore nondegenerate. In particular $d$ is even. Taking the Pfaffian gives a homogeneous polynomial of degree $d/2$ in $d-t$ variables whose only zero over $\mathbb F_p$ is the origin. This is impossible when $d>2t$. To see this directly, the number of zeros of a polynomial $P$ of degree smaller than the number of variables is $\sum_a (1-P(a)^{p-1})$ modulo $p$. Every monomial of $P^{p-1}$ has at least one exponent less than $p-1$, so its sum vanishes modulo $p$, as does the constant sum. The number of zeros cannot be one. The alternating-matrix Pfaffian identity holds also in characteristic two. Hence a class-two group with $d>2t$ requires $e\ge d-t+1$.

Class three occurs only for odd $p$. By the classification of Naik, Kitture and Yadav, for conjugacy class sizes $1,p^{2m}$, all such groups are isoclinic to their model of order $p^{5m}$ with centre of order $p^{2m}$. Isoclinism preserves the central quotient, so $d=3m$ and $d-t=2m$, giving $d=3t$ and $e\ge 2t$. [Naik–Kitture–Yadav, Main Theorem and Section 4](https://arxiv.org/abs/1708.03245)

### Realization in class two

Let $q=p^t$. For $d=2t$, take $V=\mathbb F_q^2$, $W=\mathbb F_q$ and $\beta$ equal to the determinant. More generally, when $t\mid d$ and $d\ge2t$, take $V=W=\mathbb F_{p^d}$ and set

\[
   \beta(x,y)=xy^q-x^qy.
\]

In both cases, for each nonzero $x$, the kernel of $\beta(x,-)$ is the $\mathbb F_q$-line through $x$. In the second construction this is because $(y/x)^q=y/x$ is equivalent to $y/x\in\mathbb F_q$.

To turn either alternating map into a group in every characteristic, fix a basis $u_1,\ldots,u_d$ of $V$ over $\mathbb F_p$ and put $f(x,y)=\sum_{i<j}x_i y_j\beta(u_i,u_j)$. Then $f(x,y)-f(y,x)=\beta(x,y)$. The product on $V\times W$ given by $(x,a)(y,b)=(x+y,a+b+f(x,y))$ is associative by bilinearity, has identity $(0,0)$, and the inverse of $(x,a)$ is $(-x,-a-f(x,-x))$. Its centre is $\{0\}\times W$, and two elements commute exactly when their first coordinates are proportional over $\mathbb F_q$, or one first coordinate is zero. Thus its commuting graph has $|W|$ universal vertices and each other clique has $(q-1)|W|$ vertices. A direct product with a cyclic group of order $z/|W|$ scales every clique and the centre by that factor. This realizes every allowed instance of $d=2t$ and every instance with $e\ge d$.

### Realization in class three

Let $q=p^t$ for odd $p$. In the group model of Naik, Kitture and Yadav, elements are quintuples $(a,b,c,d_0,e_0)$ over $\mathbb F_q$ and the last two coordinates run through the centre. For comparison with $(x,y,w,u,v)$, use the adjusted central-quotient coordinates $\tilde c=c-ab/2$ and $\tilde w=w-xy/2$. Comparing the two orders of multiplication in their Section 4 gives the three equations

\[
   bx-ay=0,\qquad a\tilde w-\tilde c x=0,\qquad
   \tilde c y-b\tilde w=0.
\]

They are precisely the vanishing of all $2$-by-$2$ minors of the matrix with rows $(a,b,\tilde c)$ and $(x,y,\tilde w)$. Thus the graph on noncentral cosets consists of the sets of nonzero vectors on the lines of $\mathbb F_q^3$. Lifting the cosets gives a clique of size $(q-1)q^2$ per line, and there are $q^2$ universal vertices. Taking a direct product with a cyclic group of order $z/q^2$ realizes the graph whenever $d=3t$, $p$ is odd and $e\ge 2t$. The group construction comes from Dark and Scoppola, in the coordinates used by Naik, Kitture and Yadav. [Naik–Kitture–Yadav, Section 4](https://arxiv.org/abs/1708.03245)

## Complexity and remaining cases

For an explicitly given graph, one can test the graph shape in quadratic time by finding universal vertices and checking the component sizes and edges after deleting them. The tests involving $z,s,n,p,t,d$ use integers at most $n$. Trial division and repeated division already give polynomial time in the number of vertices. For a complete graph the cyclic group of the given order is a realization. Unequal components, deeper cographs, and general chordal graphs remain beyond this recognition rule.

The audit compared the original quintuple multiplication to the line test for all 1,905,564 ordered pairs of reduced triples over the prime fields of orders 3, 5, 7 and 11. It also checked every nonzero contraction in the characteristic-two construction for extension degrees 2, 3, 4 and 6, with each admissible subfield degree. The arguments above give the unrestricted parameter ranges.
