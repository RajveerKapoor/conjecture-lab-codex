# The Wang–Ma conjecture

**Internally audited full proof.** In every vertex-transitive generalized Petersen graph, any two vertices at distance two have equally many vertices strictly closer to each of them. Equidistant vertices contribute to neither count.

Heyan Wang and Gang Ma posed this as Conjecture 1 and proved it for $n=k^2-1$ and $n=k^2+1$. They also credited the earlier theorem for bipartite vertex-transitive graphs. Searches on 27 November 2026 by title, DOI, author names, and “vertex-transitive generalized Petersen graphs 2-distance-balanced” found the original result and work on different distance-balancedness conjectures. No earlier complete solution was located. The proof below uses the classical Frucht–Graver–Watkins automorphism classification and the standard contraction of spokes to a circulant graph. Priority and independent review remain open. [Wang and Ma](https://doi.org/10.1016/j.disc.2026.115070) · [Frucht, Graver and Watkins](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/groups-of-the-generalized-petersen-graphs/33EC7C273E8897088CEE71060A3659CD) · [Classification including the dodecahedral exception](https://doi.org/10.1002/jgt.3190190102) · [Circulant distances and Petersen graphs](https://arxiv.org/abs/2102.10397)

## Distance formulas

The outer and inner vertices are $U_i,V_i$, indexed modulo $n$, with step sizes 1 and $k$ on their respective layers and a spoke at every index. The standard range is $1\le k<n/2$. Vertex-transitivity requires $k^2\equiv\pm1\bmod n$ or $(n,k)=(10,2)$. The latter graph is covered by the finite check below. When $k=1$, reflection of indices followed where necessary by layer exchange interchanges the two endpoints of any pair. If $n$ is even and $k^2\equiv\pm1$, then $k$ is odd and the graph is bipartite. Distances from any vertex to the two endpoints of a distance-two pair then differ by $-2,0$ or 2. Vertex-transitivity makes the two distance sums equal, so the two strict counts coincide.

Henceforth $n$ is odd, $k>1$ and $k^2\equiv\pm1$. Same-layer pairs are interchanged by reflection of indices. The mixed distance-two pairs have index difference $\pm1$ or $\pm k$. Translation, reflection and the layer-exchanging automorphism $U_i\mapsto V_{ki}$, $V_i\mapsto U_{ki}$ take these unordered pairs to the same orbit. It suffices to compare $U_0,V_1$.

Let $h(i)$ be the distance from 0 in the circulant with steps $\pm1,\pm k$. Put $l(i)=\min(i,n-i)$ on the representatives $0,\ldots,n-1$ and $f(i)=\min(l(i),h(i)+2)$. Distances from $U_0$ to $U_i,V_i$ are respectively $f(i),h(i)+1$. Project any walk to the circulant to obtain the lower bounds, distinguishing a walk with no spokes from one that changes layers. Conversely, reorder the steps of a shortest circulant walk, putting the unit steps together and the $k$-steps together. One or two spokes suffice. The inner-to-inner distance for displacement $i$ is $f(ki)$ by layer exchange, and $h(ki)=h(i)=h(-i)$.

Write $S(e)=\sum_i\operatorname{sgn}(1+h(i-e)-f(i))$. The outer-layer votes for $U_0$ against $V_1$ sum to $S(1)$. The inner votes sum to $-S(k)$, by substituting $j=k(i-1)$ and using reflection. If one replaces $f$ by $h+2$, the two sums become equal by multiplication by $k$ in the circulant. Restoring $f$ gives a correction at exactly the indices where $d=l(i)-h(i)$ equals 0 or 1. For $d=0$ it adds $1+\mathbf1_{\{h(i-e)=h(i)\}}$. For $d=1$ it adds $\mathbf1_{\{h(i-e)\ge h(i)\}}$. These identities follow by checking the three possible increments $-1,0,1$. The constant term for $d=0$ cancels.

## Four counts on a straight ray

Set $L=\{(x,y)\in\mathbb Z^2:x+ky\equiv0\bmod n\}$ and let $H(x,y)$ be the minimum Manhattan distance from $(x,y)$ to $L$. Then $H(x,y)=h(x+ky)$. Pair positive and negative indices by reflection, and take the shifts $s=(1,0),(-1,0),(0,1),(0,-1)$. On the positive ray $r\ge0$ put

$$u_s(r)=r-H((r,0)+s),\qquad T_s(t)=\min\{r\ge0:u_s(r)\ge t\}.$$

Each $u_s$ is nondecreasing and differs from $u_0$ by at most one. Write $A=T_0(1)$, $B=T_0(2)$. The cases below prove $B\le(n+1)/2$, so this infinite ray calculation includes exactly the relevant indices with $0\le r\le(n-1)/2$. A shift contributes once at $r<A$ if $u_s(r)=0$, and once at $A\le r<B$ if $u_s(r)\le1$. At $r=0$ all four contributions vanish. Consequently the count for shift $s$ is

$$K_s=\min(T_s(1),A)-T_s(0)+\min(T_s(2),B)-A.$$

Indeed $T_s(0)\le A$ and $T_s(2)\ge A$ by the one-step bound. Reflection supplies both signs of each shift. Thus the desired equality is $K_{(1,0)}+K_{(-1,0)}=K_{(0,1)}+K_{(0,-1)}$.

## Evaluating the thresholds

In diagonal coordinates $a=x+y$, $b=x-y$, translate a lattice point by subtracting $s_x+s_y$ from $a$ and $s_x-s_y$ from $b$ to obtain $a',b'$. Its contribution to $T_s(t)$ is available precisely when $\min(a',b')\ge t$, and is then

$$\max\big(0,\lceil(\max(a',b')+t)/2\rceil\big).$$

This follows directly from $|r-(x-s_x)|+|y-s_y|\le r-t$. Take the minimum over lattice points. Thresholds used only before $B$ may be capped at $B$.

If $k^2\equiv1$, write $p=\gcd(n,k-1)$, $q=\gcd(n,k+1)$. The odd factors $p,q$ are coprime and $pq=n$. Neither is 1 since $1<k<n/2$. The diagonal coordinates of $L$ are $(ip,jq)$ with $i,j$ of the same parity. Indeed modulo $p$ the congruence is $x+y=0$, and modulo $q$ it is $x-y=0$. Reflecting $y$ interchanges the diagonal coordinates and the two vertical counts, so assume $3\le p<q$. The inequalities for a usable point require each unshifted coordinate to exceed or equal a threshold in $[-1,3]$. For odd $i,j$ the coordinatewise least feasible pair is $(p,q)$. For even $i,j$ each least feasible coordinate is either 0 or twice its modulus. These five candidates suffice. At the origin the point $(p,q)$ in diagonal coordinates gives $T_0(2)\le(q+3)/2\le(n+1)/2$.

If $k^2\equiv-1$, the lattice is invariant under a quarter turn, hence an ideal in the Gaussian integers. Since these are Euclidean, the lattice is generated by two perpendicular vectors of the same length. Its index is $n$, the size of the image of $(x,y)\mapsto x+ky$. By rotation and, if needed, reflection we can use the vectors $(s,t),(t,-s)$ with $s>t\ge1$ and $n=s^2+t^2$. The coordinates have opposite parity. Equal coordinates would give even index, and a zero coordinate would put every lattice coordinate in $s\mathbb Z$, impossible since $(-k,1)\in L$ and $n>1$.

Put $M=(s+t+3)/2\le(n+1)/2$. The point $(s,t)$ gives $T_0(2)\le M$ if $s-t\ge3$. When $s-t=1$ use the sum of the two generators instead. For $s\ge7$, any lattice point contributing at an index $r\le M$ has Manhattan norm at most $2M+1=s+t+4$. Its coefficient vector in the perpendicular basis has Euclidean norm at most
$\sqrt2+4/\sqrt{s^2+t^2}<2$. Thus each coefficient belongs to $\{-1,0,1\}$. The nine resulting points suffice for every capped threshold. For $s<7$, $n\le6^2+5^2=61$ and direct BFS covers all possibilities.

Here are the threshold minima and counts. Each row uses the shifts in the order indicated in the header.

| Lattice | $A$ | $B$ | $K_{(1,0)}$ | $K_{(-1,0)}$ | $K_{(0,1)}$ | $K_{(0,-1)}$ |
| --- | --- | --- | --- | --- | --- | --- |
| Reflection | $(q+1)/2$ | $A+1$ | 1 | 1 | 1 | 1 |
| Rotation, $s-t=1$ | $(s+t+1)/2$ | $A+1$ | 2 | 1 | 1 | 2 |
| Rotation, $s-t\ge3$ | $(s+t+1)/2$ | $A+1$ | 1 | 1 | 1 | 1 |

The companion arithmetic certificate substitutes the five or nine points into the displayed formula with cutoff $M$ (or $(q+3)/2$). It checks the negation of each of the six table entries for satisfiability in quantifier-free linear integer arithmetic, with unrestricted integer parameters subject to the row hypotheses. Every negation is unsatisfiable. The proof above supplies the bound $T_0(2)\le M$ independently of the capped calculation. The two horizontal entries sum to the two vertical entries in each row. This establishes the conjecture. [Symbolic verification](thresholds.py)

## Audit

Run the symbolic check with Python and the package z3-solver. The separate standard-library program constructs the original cubic graphs, compares strict distance counts directly for every distance-two pair up to rotation, and also compares the distance formulas against BFS. It checks all 550 vertex-transitive parameter pairs through $n=250$, including the small Gaussian lattices required in the proof and the exceptional $(10,2)$. This computational audit and the symbolic check were performed within the same research project. [Direct graph audit](audit.py)
