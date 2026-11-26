# Fixed adjacencies in switching reconstruction

Fix a labelled simple graph $G$ on $[n]$. Its labelled switching class consists of the graphs obtained by switching at subsets of $[n]$. Let $D$ be the graph on $[n]$ whose edge $ij$ indicates that the adjacency of $i,j$ in $G$ never changes among the labelled graphs in this switching class that are isomorphic to $G$.

**Theorem.** Let $n\ge5$. If $G$ has a nonisomorphic graph with the same switching deck, then $4$ divides $n$ and $D$ has a proper two-colouring with both classes of size $n/2$. In particular, if $D$ contains an odd cycle, then $G$ is switching-reconstructible. This applies if every permutation preserving the labelled switching class fixes three specified vertices individually.

## Fourier coefficients of a deck difference

Write $\sigma_{ij}$ for the sign of the adjacency in $G$, taking the value $-1$ for an edge and $+1$ for a nonedge. For $x\in\{-1,1\}^n$ let $G_x$ be the graph in the labelled switching class with signs $\sigma_{ij}x_ix_j$. The vectors $x$ and $-x$ give the same labelled graph, and these are the only coincidences because $x_ix_j$ for all pairs determine $x$ up to a common sign.

Suppose $H$ has the same deck as $G$. Choose a labelled representative of $H$ in the switching class of $G$. Such a representative exists because switching one vertex of $H$ produces a card isomorphic to some one-vertex switch of $G$, and each switch is an involution. Write $A=\{x:G_x\cong G\}$ and $B=\{x:G_x\cong H\}$. Consider the function

$$f=\frac{\mathbf 1_A}{|A|}-\frac{\mathbf 1_B}{|B|}.$$

For $x$ in the cube let $x^{(i)}$ be obtained by flipping coordinate $i$, and set $Tf(x)=\sum_i f(x^{(i)})$. We claim $Tf=0$. The permutations of $[n]$ preserving the labelled switching class act on the cube by coordinate permutations followed by coordinate sign changes. For each such permutation take both choices of global sign, since $x$ and $-x$ produce the same graph. This action commutes with $T$, and its orbits on the cube are exactly the isomorphism classes within the switching class. Indeed, any isomorphism between two representatives maps the whole switching class to itself, because permutations commute with switching after relabelling the switched set. Thus $Tf$ is constant on each orbit. Its sum over any orbit $C$ is the number of cards in that orbit in the deck of $G$, minus the corresponding number for $H$. This follows by counting the one-coordinate transitions into $C$ and averaging over $A$ and $B$. These counts agree, proving the claim.

The Fourier characters $\chi_S(x)=\prod_{i\in S} x_i$ are eigenvectors of $T$ with eigenvalues $n-2|S|$. Hence a nonzero $f$ has all Fourier coefficients supported on subsets of size $n/2$. Also $f(-x)=f(x)$, so all nonzero coefficients have even index size. This recovers the divisibility condition $4\mid n$. The diagonalisation is the switching-class form of Stanley’s Fourier argument. [Stanley, §§2–3](https://math.mit.edu/~rstan/pubs/pubfiles/63.pdf)

## Using the fixed adjacencies

Now assume $H$ is nonisomorphic to $G$, so $f\ne0$ and $n\ge8$. For $ij\in E(D)$ the character $x_ix_j$ is constant on $A$, with value $+1$. The coefficient of $f$ at $\{i,j\}$ is zero since $2<n/2$. Its vanishing says that the averages of $x_ix_j$ on $A$ and $B$ agree. Therefore $x_ix_j$ has value $+1$ everywhere on $B$ as well. In particular $\chi_{\{i,j\}}f=f$.

Pick $S$ with a nonzero Fourier coefficient. Multiplying by $\chi_{\{i,j\}}$ moves that coefficient to $S\mathbin{\triangle}\{i,j\}$, which must also have size $n/2$. This is possible only when $S$ contains exactly one endpoint of $ij$. This holds for every $ij\in E(D)$, so $S$ and its complement form the required equal-size bipartition of $D$.

If every switching-class permutation fixes three vertices individually, then it keeps the three pair adjacencies among them unchanged in every labelled copy of $G$ in the switching class. Those pairs form a triangle in $D$. More generally any pair fixed as an unordered set by every switching-class permutation is an edge of $D$. The criterion can also apply through edge-orbits that contain several pairs with a common adjacency status.

## Scope and audit

The theorem applies at every order at least five. When $n=4$ the equality of the averages at two coordinates is unavailable, because weight two is the exceptional Fourier degree. This is consistent with the classical counterexamples. At the remaining orders a balanced bipartition of $D$ is a necessary condition for a counterexample, and the general conjecture stays open. [Statement and literature](status.md)
