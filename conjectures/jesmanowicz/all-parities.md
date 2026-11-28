# Jeśmanowicz’s conjecture

## Recovering both leg exponents across all parity cases

Fix a primitive Pythagorean triple $(a,b,c)$ with $b$ even. There is a finite computation of one pair of positive integers $(x,y)$ that every solution other than $(2,2,2)$ must use, or a certificate that there is no such pair. Two prime valuations determine the pair. Testing $a^x+b^y$ finishes the decision for the specified input. The [subgroup theorem](subgroup.md) excludes the extra solution uniformly on a class of triples. A proof for all triples remains open.

Scott and Styer proved the bound of two solutions, the tradeoff between exponent parities and ideal choices, and a classification of repeated solutions for a prescribed set of prime divisors. Styer also gives Scott’s related exponent bound and an algorithm. The derivation below specializes their results and gives a lattice and local-order implementation of the exponent recovery. Effective solvability, the numerical bound and the ideal method all predate this work. Priority for the specific formulas and implementation is undetermined. [Scott and Styer on fixed bases](https://arxiv.org/abs/2206.14067) · [Scott and Styer on prescribed primes, Lemmas 1 and 2](https://arxiv.org/abs/2003.06689) · [Styer, Theorem 2.5 and Observation 2.6](https://hrcak.srce.hr/en/file/470066)

## The two choices

Write $x=2X+\epsilon$, $y=2Y+\tau$, with $\epsilon,\tau\in\{0,1\}$. Factor $a^\epsilon b^\tau=D s_0^2$ with $D$ squarefree. Put $H=\langle a,b\rangle\bmod c$, $t=b/a\bmod c$. Because $t^2=-1$, $H=\langle a,t\rangle$. A solution gives

$$
        g=a^X b^{-Y}\in H,\qquad g^2=-b^\tau/a^\epsilon,\qquad
        \rho=-a^\epsilon g/s_0\pmod c .
$$

Then $\rho^2=-D\bmod c$. The kernel of evaluation $\sqrt{-D}\mapsto\rho\bmod c$ in the maximal order of $\mathbb Q(\sqrt{-D})$ is an ideal $I$ of norm $c$. Evaluation extends over half-integers since $c$ is odd. Replacing $\rho$ by $-\rho$ conjugates $I$. Every prime dividing $c$ splits and is coprime to $2D$. With $s=s_0a^Xb^Y$, the element

$$
          \gamma=a^x-b^y+2s\sqrt{-D}
$$

has norm $c^{2z}$. It vanishes under this evaluation, while its conjugate reduces to $4a^x\bmod c$, a unit. Thus $(\gamma)=I^{2z}$ by the valuations at all primes over $c$.

Let $h=|H/H^2|=|H[2]|$, by counting the kernel and image of squaring. The map $(\epsilon,\tau)\mapsto b^\tau/a^\epsilon$ onto $H/H^2$ has $4/h$ pairs mapping to the identity. These are exactly the admissible parity pairs since $-1=t^2$. Each admits $h$ values of $g$, or $h/2$ after identifying opposite signs. For fixed parity the map $g\mapsto\rho$ is injective. The product is exactly two labelled choices, even if two parities give the same field. For $(2,2,2)$ the label is $(0,0,D=1,\rho=\pm a/b)$.

The choices can be constructed without discrete logarithms. If $\ell=\operatorname{ord}_c(a)$, write $g=a^j t^k$ with $k=0,1$ up to sign. We need $a^{2j-\tau+\epsilon}=t^{\tau+2-2k}$. The right side has order dividing four. List the $\gcd(4,\ell)$ elements of $\langle a\rangle$ of order dividing four, then solve the corresponding linear congruence for $j\bmod\ell$.

## The first ideal power with the required prime divisibility

Put $S=\mathbb Z[2\sqrt{-D}]$. For the chosen $I$, let $e$ be the least positive $h$ for which $I^h$ has a generator $\eta=u+2v\sqrt{-D}$ in $S$. Such powers exist. The ideal class group of the maximal order $\mathcal O$ is finite, so some $I^h$ is principal. Its generator has odd norm and some power is $1\bmod 4\mathcal O$, hence belongs to $S$. The admissible exponents are multiples of $e$. Indeed, on dividing a generator of a larger admissible power by one for a smaller power, the quotient is integral and belongs to $S[1/c]$ by the norm identity. As $[\mathcal O:S]$ is a power of two, $\mathcal O\cap S[1/c]=S$. Two such generators at a given exponent differ by a unit of $S$, hence by a sign. Neither coordinate of $\eta^n$ vanishes for $n>0$, because its ideal is coprime to its conjugate.

The following calculation finds $e$ without a class group library. Lift $\rho^2=-D$ uniquely to $r_h\bmod C$, $C=c^h$, starting at $h=1$ and preserving the chosen root. A generator is equivalent to an integer vector $(u,v)$ with

$$
              u+2r_hv\equiv0\pmod C,\qquad u^2+4Dv^2=C.
$$

The congruence defines $I^h\cap S$ by the split prime valuations. Every lattice norm is divisible by $C$. A nonzero vector of norm $C$ therefore generates $I^h$. Compute a shortest vector of the lattice spanned by $(C,0),(-2r_h,1)$ with this norm. In two-dimensional Gauss reduction the final basis $v_1,v_2$ satisfies $\|v_1\|\le\|v_2\|$ and $2|\langle v_1,v_2\rangle|\le\|v_1\|^2$. Consequently $\|iv_1+jv_2\|^2\ge(i^2-|ij|+j^2)\|v_1\|^2$, proving the shortest-vector test. The first success gives $e,\eta$. Large ideal orders can make this reference implementation slow.

Let $Q=\operatorname{rad}(ab)/D$. For each $q\mid Q$ let $k_q$ be the first positive power of $\eta$ whose coefficient of $2\sqrt{-D}$ vanishes modulo $q$. Since $q\nmid c$, this is the order of the image of $\eta$ in $(S/qS)^\times/\mathbb F_q^\times$. For odd $q$ it divides $q-(\frac{-D}{q})$ by the split or quadratic-field structure. At $q=2$ it divides two, since the generator of the quadratic algebra squares to zero modulo two. Thus each $k_q$ is obtainable by factoring a known multiple and checking modular powers. Put

$$
      2j=\operatorname{lcm}\!\left(2,\ e\operatorname{lcm}_{q\mid Q} k_q\right),
      \qquad n=2j/e,\qquad \eta^n=U+2W\sqrt{-D}.
$$

An empty lcm is one. This is precisely the least even ideal exponent $2j$ with a generator of integer coordinates $U+V\sqrt{-D}$ such that every prime of $ab$ divides $D V^2$, as used in the proof of Scott and Styer’s Lemma 1. For odd primes outside $D$, the condition is $q\mid W$. For the prime two, if $D$ is odd the support condition forces $V$ even, and the norm $U^2+DV^2=c^{2j}\equiv1\bmod8$ forces $4\mid V$. If $D$ is even, $U$ is odd and the same norm congruence forces $2\mid V$. This verifies both the order $S$ and the factor at two in $Q$. [Scott and Styer, proof of Lemma 1, equations (2.3)–(2.7)](https://arxiv.org/pdf/2003.06689)

## Reading the two exponents from that power

For a solution on this choice, Scott and Styer’s Lemma 1 and its proof give the first pair of summands at index $j$, with product $D W^2$. The possible second pair has either a summand $1$ at $2j$ or index $3j$. Both bases exceed one, so only $j$ and $3j$ need be considered. At the latter index the coefficient of $2\sqrt{-D}$ is, up to sign,

$$
                 W'=W(3U^2-4DW^2).
$$

For any prime $q\mid ab$, $q\mid DW^2$ by construction, including $q=2$ when $D$ is even. Also $q\nmid U$ by the norm. Hence $v_q(W')=v_q(W)$ for every $q\mid ab$ other than $3$. This observation lets both possible indices use the same pair of recovered leg exponents.

Choose any prime $p\mid a$ other than three if one exists. If $a$ is a power of three, take $p=3$. In the latter case the second index $3j$ is impossible. Indeed in the cubic case Scott and Styer give the larger-index summands as

$$
 \left\{3^{2\nu+1}(3^{\nu-1}-1)/8,\ (3^{\nu+1}-1)/8\right\}
       \qquad(\nu>1\ \text{odd}).
$$

The first summand must then be a pure power of three. Its factor $(3^{\nu-1}-1)/8$ is coprime to three, so it equals one, forcing $\nu=3$. The other summand is ten, incompatible with $4\mid b^y$. This accounts for the only place where transferring the valuation at three could fail.

The product of the summands is $D W^2$ or $D(W')^2$. Coprimality of the two legs therefore gives the recovery formulas

$$
    \boxed{\displaystyle
     x=\frac{\mathbf1_{p\mid D}+2v_p(W)}{v_p(a)},\qquad
     y=\frac{\mathbf1_{2\mid D}+2v_2(W)}{v_2(b)}.}
$$

Reject a nonintegral, nonpositive or parity-incompatible answer. The valuations can be computed from $\eta^n$ modulo increasing powers of the two primes, terminating because $W\ne0$. On the known choice the formulas must return $(2,2)$. On the other choice it remains to test the one pair against $a^x+b^y=c^j$ or $c^{3j}$. Every equality returned is checked in the original integers. Independent confirmation of this specialization remains open.

## Internal audit

The reproducible check covers 217 primitive triples and all four parities of the alternative. It checks both labels by direct subgroup enumeration, the shortest-vector step in 584 lattices by enumerating norm representations, and all 434 first support returns by iterating the coefficient recurrence. It compares modular valuations with exact powers in 382 instances. Eight members of the published exceptional cubic family exercise the transfer across the two indices. In particular $3+10=13$ and $3^7+10=13^3$ exhibit the danger of transferring the three-adic valuation unconditionally. These are tests of the argument and program, with no extension of numerical verification ranges claimed. [Solver](all_parities.py) · [Audit script](all_parities_audit.py)
