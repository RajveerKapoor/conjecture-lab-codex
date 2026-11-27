# The Miklavič–Šparl conjecture on diametral pairs

**Internally audited full proof.** In the generalized Petersen graph $GP(n,k)$, with $2\le k<n/2$, an outer vertex and an inner vertex can be at the graph diameter exactly when

$$
(n,k)\in\{(5,2),(7,2),(7,3)\}
\quad\text{or}\quad
(n,k)=(4m,2m-1),\quad m\ge3.
$$

Štefko Miklavič and Primož Šparl conjectured the forward implication. It is Conjecture 4.2 in their preprint and Conjecture 5.2 in the journal version. Their Proposition 4.3 (journal Proposition 5.3) deduces diameter-distance-balance for every generalized Petersen graph from this implication. We count the diametral-pair conjecture once. [Original preprint, pp. 10–12](https://arxiv.org/pdf/1702.05257) · [Published paper](https://doi.org/10.1016/j.dam.2018.03.011)

Gang Ma, Jianfeng Wang and Sandi Klavžar proved the implication when $n$ is sufficiently large relative to $k$, with explicit quadratic thresholds. Laila Loudiki, Mustapha Kchikech and El Hassan Essaky used contraction to the circulant, building on Beenker and van Lint, and gave a closely related diameter prediction. Its 2021 preprint formulation omits the small exceptions above. Searches on 27 November 2026 by authors, conjecture numbers, the two diameter values, and the phrase “diameter-distance-balanced generalized Petersen graphs” located these papers and later work on distances one and two. I found no earlier full proof. Priority and independent review remain open. [Ma, Wang and Klavžar, Theorem 3](https://arxiv.org/abs/2208.08305) · [Loudiki, Kchikech and Essaky](https://arxiv.org/abs/2102.10397) · [Subsequent work on distances one and two](https://doi.org/10.1016/j.disc.2025.114579)

## Four possible farthest residues

The outer and inner vertices $U_i,V_i$ have indices in $\mathbb Z/n$. The outer step is $1$, the inner step is $k$, and $U_iV_i$ is a spoke. Contract the spokes and let $h(i)$ be the distance from $0$ to $i$ in the circulant with generators $\pm1,\pm k$. Write $D=\max_i h(i)$. A *farthest residue* is an index $i$ with $h(i)=D$.

The mixed distance from $U_0$ to $V_i$ is $h(i)+1$. Every such path needs a spoke, and a shortest circulant walk can be reordered to use its unit steps, one spoke, and then its $k$-steps. A same-layer walk which uses a spoke needs at least two spokes and at least $h(i)$ other steps. Conversely every same-layer distance is at most $h(i)+2$ by the same reordering. Hence the graph diameter is either $D+1$ or $D+2$, and a mixed diametral pair exists exactly in the first case.

Suppose a mixed diametral pair exists. For **every** farthest residue, both same-layer distances must then be at most $D+1$. A shortest walk for either layer must stay on that layer. Thus each farthest residue has a pure outer and a pure inner representation of lengths $a,b\in\{D,D+1\}$. In particular there are at most four farthest residues, since a pure outer representation gives one of $\pm D,\pm(D+1)$ modulo $n$.

## The lattice and its short periods

Send $(x,y)\in\mathbb Z^2$ to $x+ky\bmod n$. Use diagonal coordinates $(u,v)=(x+y,x-y)$. The integer grid becomes $S=\{(u,v)\in\mathbb Z^2:u\equiv v\bmod 2\}$, and Manhattan length becomes $\max(|u|,|v|)$. Let $L\subset S$ be the image of the kernel in these coordinates. Then $[S:L]=n$, and distance to $L$ in the maximum norm gives $h$ on the quotient. Changing the sign of either step throughout is permitted. It reflects or swaps the diagonal coordinates and preserves distances.

Fix a farthest residue. Choose the two step signs so its representatives in $(x,y)$ coordinates are $(a,0)$ and $(0,-b)$. Both $(a,a)$ and $(b,-b)$ in diagonal coordinates are at distance $D$ from $L$, the latter by negating the inner representative. We also have

$$H=(A,B)=(a+b,a-b)\in L,\qquad 2D\le A\le2D+2,\quad |B|\le1.$$

Assume for now that $D\ge10$. We first handle the case in which $L$ has a nonzero axis vector of length at most $2D-2$. Exchange $u,v$ if needed, and let $(s,0)$ generate the horizontal periods, with $s>0$. Then $s$ is even and $s/2\le D-1$. The second coordinates of $L$ form $t\mathbb Z$ for some positive $t$. A horizontal period and a lattice point of height $t$ form a basis, so $st=[\mathbb Z^2:L]=2n$.

For any site, choose a closest lattice row and then a point on that row with horizontal difference at most $s/2$. Its distance is therefore at most the larger of $s/2$ and its vertical distance to $t\mathbb Z$, and at least that vertical distance. Since every integer height occurs in $S$ and the diameter is $D$, we obtain $\lfloor t/2\rfloor=D$. Moreover, precisely the sites on rows at vertical distance $D$ give farthest residues.

On a fixed row there are $s/2$ distinct residue classes, since the admissible first coordinates advance by two. Consider the row of height $D$ modulo $t$. Each farthest residue on it must be represented by a pure outer site $(r,r)$ for $r\in\{\pm D,\pm(D+1)\}$. When $t=2D$ only $D,-D$ can have that height. When $t=2D+1$ only $D,-(D+1)$ can. Consequently $s/2\le2$.

An axial period of length two in diagonal coordinates would give $1\equiv\pm k\bmod n$, outside the parameter range. Thus $s=4$. An axial period of length four gives $n\mid 2(k+1)$ or $n\mid 2(k-1)$. The range $2\le k<n/2$ forces $n=2(k+1)$, and $t=n/2=k+1$. If $k$ were even, $t=2D+1$ would be odd. The pure outer representatives of lengths $D$ and $D+1$ both have farthest row heights. One is an odd residue modulo the even integer $n$, whereas all pure inner residues are multiples of the even integer $k$. This contradicts the required pure inner representation. Thus $k$ is odd, giving $(n,k)=(4m,2m-1)$. The assumption $D\ge10$ in particular gives $m\ge3$.

## Excluding a lattice with no short axis period

Suppose now that every nonzero axis vector in $L$ has length greater than $2D-2$. In fact every nonzero vector in $L$ has maximum norm at least $D$. To see this, the four sites $\pm(a,a),\pm(b,-b)$ are all at distance $D$ from $L$. Their squares of radius $D-1$ exclude every lattice point with **both** absolute coordinates between $2$ and $2D-2$, in all four quadrants. Doubling any nonaxial vector of norm at most $D-1$ would give just such a point.

For each integer $t$ from $1$ to $10$ of the same parity as $a$, consider $p=(a,t)$. We claim that its distance to $L$ is $D$. Suppose $z=(u,v)\in L$ lies within $D-1$ of $p$. For $c=a,b$ write $I_c=[c-D+1,c+D-1]$. Then $u\in I_a$, so $0<u<A$. We have $2-D\le v\le a+D-1$ since $1\le t\le D\le a$. The empty square centered at $(a,a)$ gives $v\le a-D\le1$.

If $u\notin I_b$, the two intervals differ by just one unit at the relevant endpoint. For $(a,b)=(D,D+1)$ we have $u=1$, making $z$ a nonzero vector of norm less than $D$. For $(a,b)=(D+1,D)$ we have $u=2D$ and $H=(2D+1,1)$, making $z-H=(-1,v-1)$ a nonzero vector of norm less than $D$. Both are impossible.

Thus $u\in I_b$. The empty square centered at $(b,-b)$ now gives $v\ge D-b\ge-1$, using $v\ge2-D>-b-D$. Hence $|v|\le1$ and $|B-v|\le2$. The nonzero lattice vectors $z$ and $H-z$ must have norm at least $D$, which forces $u\ge D$ and $A-u\ge D$. Since $A\le2D+2$, this gives $|2u-A|\le2$. Also $|2v-B|\le3$. The lattice vector $2z-H$ has norm less than $D$ and must vanish. This would make $B$ even, hence zero, and $z=(A/2,0)$ would be an axis period of length at most $D+1\le2D-2$. This final contradiction proves the claim. [Lean check of the strip inequalities](Strip.lean)

There are five admissible values of $t$ in the interval. They represent distinct classes modulo $L$ because any difference between two of the five sites has positive norm at most eight. We have obtained five farthest residues, contradicting the bound of four. This finishes the unrestricted range $D\ge10$.

## Finite remainder and the converse

If $D\le9$, the integer Manhattan ball of radius nine maps onto all $n$ residues. It has $1+2\cdot9\cdot10=181$ points. We checked every admissible $(n,k)$ with $n\le181$ by breadth-first search in the original graph. Simultaneous index rotations make $U_0$ and $V_0$ sufficient as sources. The audit compares the maximum mixed distance with the actual graph diameter and the stated list of exceptions. It checked all 7,921 graphs in this range, including all 2,739 with $D\le9$. [Standard-library audit](audit.py)

For completeness, in the infinite listed family $n=4m$, $k=2m-1$, use the original signs. The shortest horizontal period in diagonal coordinates is four because $1+k=2m$. Therefore $t=2m$ and the largest vertical distance to a lattice row is $m$. The horizontal adjustment costs at most two in maximum norm, so for $m\ge3$ exactly the opposite row gives farthest residues, with $D=m$. Its two classes are the distinct residues $\pm m$, represented by pure outer walks of length $m$. As $km\equiv\pm m\bmod 4m$, both also have pure inner walks of length $m$. Every remaining same-layer distance is at most $(m-1)+2$. The mixed maximum $m+1$ is consequently the diameter. The three small listed graphs were checked directly above.

The Lean file verifies the local integer inequalities, and the breadth-first program verifies the entire finite remainder. The quotient construction, period argument and counting steps are proved in the text. These are internal audits of a single proposed proof.
