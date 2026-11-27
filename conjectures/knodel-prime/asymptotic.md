# The Haque–Lin–Yang–Zhao Knödel-graph conjecture

**Partial theorem.** Every sufficiently large cubic Knödel graph has a prime labeling. The proof below gives no numerical threshold connecting this conclusion to the published finite results. The whole conjecture remains open in this ledger.

Haque, Lin, Yang and Zhao posed Conjecture 2.15 in 2013. It asks for a bijection from the vertices of every cubic Knödel graph to the first $n$ positive integers with coprime labels on every edge. The authors gave prime-dependent sufficient conditions and verified all admissible even orders through 130. Schroeder's 2022 correction withdrew the general cubic bipartite theorem and explicitly reopened the Knödel conjecture. Searches on 27 November 2026 used “Knödel,” “Knodel,” the author names, the graph symbol, “coprime labeling,” and “prime labeling.” They found no subsequent full resolution or asymptotic proof. Prime *cordial* labeling allows noncoprime edges. Priority is uncertain. [Original paper, pp. 115, 127](https://combinatorialpress.com/article/ars/Volume%20109/volume-109-paper-8.pdf) · [Schroeder's correction](https://doi.org/10.1007/s00373-022-02555-2)

## Repairing the labeling by disjoint swaps

Write $n=2m$. Index the two sides by residues modulo $m$, with edges from $A_i$ to $B_i,B_{i+1},B_{i+3}$. Give $A_i$ label $2i+1$ for $0\le i<m$. Give $B_j$ label $2j$ for $1\le j\le m$, representing $B_0$ by $B_m$.

Keep the labels 2 and 4 fixed. For $3\le j\le m$ put

$$P(j)=(2j-5)(2j-1)(2j+1).$$

An even label $2r$ is safe at $B_j$ whenever $\gcd(r,P(j))=1$. The three factors are exactly the neighboring odd labels, except at $j=m$, where the factor $2m+1$ stands in for the actual label 1. This replacement only strengthens the test. In the starting assignment $\gcd(j,P(j))=\gcd(j,5)$. We repair every multiple $r$ of 5.

For each of the two conditions $3\mid r$ and $3\nmid r$, form a separate set $R$ of multiples of 5 in $[1,m]$. Take potential partners $J$ to be the integers $3\le j\le m$ satisfying the same condition at 3 and $j\equiv\pm1\pmod5$. A swap between positions $r$ and $j$ works if

$$\gcd(r,P(j))=\gcd(j,P(r))=1.$$

At 5 these conditions hold by the chosen residues. At 3 the factors defining $P(t)$ avoid 3 precisely when $3\mid t$, so both tests at 3 also hold. Disjoint successful pairs covering $R$ repair all edges. Both parts only change labels on the even side.

Write $d_r$ for the number of partners passing both tests. It suffices to show that all $d_r>0$ and $\sum_{r\in R}1/d_r<1$ in each part. Indeed, in order of increasing degree, the first $i$ summands add to at least $i/d_{(i)}$, hence $d_{(i)}>i$. The next vertex always has an unused partner. In either part $|J|/|R|\to2$.

## Counting partners

For primes $p\ge7$, the three roots of $P$ modulo $p$ are distinct and nonzero. Define

$$h(r)=\prod_{\substack{p\ge7\\p\mid r}}(1-3/p)^{-1}
       \prod_{\substack{p\ge7\\p\mid P(r)}}(1-1/p)^{-1}.$$

For each prime dividing $r$, a potential partner must avoid the three roots. For each prime dividing $P(r)$, it must avoid zero. These prime sets are disjoint. Within each of the allowed residue classes modulo 15, elementary inclusion-exclusion and the Chinese remainder theorem therefore give, uniformly for $r\in R$,

$$d_r=\frac{|J|}{h(r)}+O(4^{\omega(rP(r))}),$$

where $\omega$ counts distinct prime factors. For any chosen subset of primes and one forbidden residue at each prime, counting one progression in an interval costs an absolute error at most one. Counting all such terms gives the stated error, with an absolute factor for the classes modulo 15 and the omitted first two positions.

The integer $rP(r)$ is $O(m^4)$. A number with $k$ distinct prime factors is at least $k!$, so $\omega(rP(r))=O(\log m/\log\log m)$ uniformly. Also $h(r)\le(7/4)^{\omega(rP(r))}$. Thus the error is $m^{o(1)}$ while $|J|/h(r)=m^{1-o(1)}$. In particular all degrees are positive and $d_r=(1+o(1))|J|/h(r)$ with uniform relative error.

## Mean of the inverse densities

In either part, the average of $h(r)$ tends to

$$C=\prod_{p\ge7}\left(1+\frac3{p(p-3)}+\frac3{p(p-1)}\right),$$

where all products indexed by $p$ run over primes. For factors through a fixed $Y$, this follows by equidistribution in residue classes and the Chinese remainder theorem. The local cases have probabilities $1/p$ for $p\mid r$ and $3/p$ for $p\mid P(r)$. Both parts are unions of fixed residue classes modulo 15, coprime to these primes.

Here are details justifying passage to the infinite product. Write $E$ for averaging over the part in question and $h_Y$ for the product truncated at $Y$. Uniformly in $m$ sufficiently large, $E h^2$ is bounded. To see this, use the four linear forms $L(r)=r,2r-5,2r-1,2r+1$. Each local factor of $h$ is bounded by $1+6/p$. Hölder with four exponents equal to 4 reduces the second-moment bound to bounds for

$$E\prod_{\substack{p\ge7\\p\mid L(r)}}(1+D/p),$$

where the absolute constant $D$ can be chosen so $(1+6/p)^8\le1+D/p$ for $p\ge7$. Expand over squarefree divisors $d$ with prime factors at least 7. Every such divisor is at most $2m+1$, and $d\mid L(r)$ specifies one class modulo $d$. There are at most $m/d+1\le4m/d$ possible indices. Since $|R|\gg m$, the expansion is bounded by a constant times $\prod_{p\ge7}(1+D/p^2)<\infty$.

Likewise $E\log(h/h_Y)$ is bounded by a constant times $\sum_{p>Y}p^{-2}$, by summing $O(1/p)$ over the four forms and using the same counting bound with $d=p$. Cauchy–Schwarz and $(1-e^{-t})^2\le t$ for $t\ge0$ now imply

$$0\le E(h-h_Y)\le (Eh^2)^{1/2}\big(E\log(h/h_Y)\big)^{1/2}.$$

The right side tends to zero as $Y\to\infty$, uniformly for large $m$. This proves the asserted limit.

For clarity, $C<2$ with room to spare. Direct rational multiplication for $p=7,11,13,17,19,23,29,31,37,41,43,47$ gives a product below $71/50$. For $p>47$ the increment of each factor above 1 is at most $7/[p(p-1)]$. Summing over every integer from 50 upward bounds the logarithm of the tail by $7/49$. Hence $C<(71/50)(7/6)<2$, using $e^{1/7}\le(1-1/7)^{-1}$.

It follows that $\sum_{r\in R}1/d_r\to C/2<1$ in both parts. Disjoint swaps exist for all sufficiently large $m$, proving the partial theorem.

## Audit and remaining gap

All exceptional positions at the cyclic boundary are covered by the frozen labels or the strengthened test at $j=m$. The two partner sets are disjoint and contain no multiple of 5. The truncation estimate covers indices with unusually many prime factors. The inequality used to select partners does not assume independence between different swaps.

The accompanying script constructs swaps, checks that every label occurs once, then checks all original edges from the cyclic definition. The default orders include 256, 480, 1022, 2000, 4096 and 10000. These are reproducibility checks. No explicit threshold for the asymptotic theorem has been certified, and the argument has received internal review only. [Construction and edge verifier](swaps.py)
