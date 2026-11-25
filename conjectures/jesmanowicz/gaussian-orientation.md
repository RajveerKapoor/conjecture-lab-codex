# Restricting the Gaussian factorization in Jeśmanowicz’s conjecture

For a fixed primitive Pythagorean triple $(a,b,c)$ with $b$ even, there is **at most one possible value of $y$** for a nontrivial all-even solution $(x,y,z)$. It is computed from a single alternative primitive representation of $c^2$ as a sum of squares. In many triples the test eliminates all nontrivial all-even solutions. For a triple that survives the test the remaining exponents can be checked over an explicit finite interval.

## The restriction

Put $\alpha=a+ib$. For each rational prime $p\mid c$, let

$$
t_p=v_2(\operatorname{ord}_p(a)),\qquad T=\max_{p\mid c}t_p.
$$

If $T\le1$ or every $t_p$ equals $T$, there is no nontrivial all-even solution. Otherwise split the Gaussian prime factors of $\alpha$ into a product $\lambda$ over rational primes with $t_p=T$ and a product $\mu$ over the remaining primes. Include their full multiplicities, and choose the units so that $\alpha=\lambda\mu$ and both factors have odd real part and even imaginary part. Define $A+iB=\lambda\bar\mu$.

Every nontrivial all-even solution $(2X,2Y,2Z)$ then satisfies

$$
v_2(X-Y)=T-1,\qquad Y=\frac{v_2(B)}{v_2(b)},\qquad 1<Z<2Y.
$$

The quotient must be an odd integer at least three. For an allowed $Z$, the coordinates of $(A+iB)^Z$ must have absolute values $a^X$ and $b^Y$ in that order. Each prime dividing $A$ must divide $a$, and each prime dividing $B$ must divide $b$. In fact both of these inclusions of prime supports must be strict. This gives tests using the two Gaussian factors before taking any large powers.

## Proof

In the all-even branch write $a^{2X}+b^{2Y}=c^{2Z}$. Miyazaki’s Proposition 2.3 gives that $X,Y,Z$ are all odd. His Lemma 2.6 gives $Z<2X$ and $Z<2Y$. If $X$ or $Y$ is one, these bounds give $Z=1$, and comparing with $a^2+b^2=c^2$ then gives $X=Y=1$. Likewise $Z=1$ alone forces $X=Y=1$. Hence all three halves are at least three in a nontrivial solution. [Miyazaki](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0004972709000471)

Let $\beta=a^X+i b^Y$. Each of $\alpha$ and $\beta$ is coprime to its own conjugate in $\mathbb Z[i]$. A common prime would divide twice each coordinate, while the coordinates are relatively prime and the norm is odd. For $p\mid c$ we have $p\nmid ab$ and $(b/a)^2\equiv-1\pmod p$, so $p$ is odd and splits as $\pi\bar\pi$. Exactly one of these Gaussian primes divides $\alpha$, with multiplicity $2v_p(c)$. Exactly one divides $\beta$, with multiplicity $2Zv_p(c)$.

Choose $\pi\mid \alpha$. In $\mathbb Z[i]/(\pi)\cong\mathbb F_p$ we have $i=-a/b$. Consequently, writing $D=X-Y$, we get

$$
\pi\mid\beta\quad\Longleftrightarrow\quad
a^{X-Y}\equiv(-1)^{(Y-1)/2}\pmod p.
$$

Here $b^{Y-1}\equiv(-1)^{(Y-1)/2}a^{Y-1}\pmod p$ since $Y$ is odd. Also $a^{2D}\equiv1\pmod p$ follows from $a^{2X}\equiv-b^{2Y}\pmod p$, so every $a^D$ is either $1$ or $-1$ modulo $p$.

If the signs are mixed then $D\ne0$. The sign at $p$ is $-1$ exactly when $t_p=v_2(D)+1$. To see this, let $o=\operatorname{ord}_p(a)$. The order of $a^D$ is $o/\gcd(o,|D|)$, which is one or two. Its power of two is $2^{\max(0,t_p-v_2(D))}$. A negative sign forces $T=v_2(D)+1$. Since $X,Y$ are odd, $v_2(D)\ge1$. This gives exactly the split specified above. The common sign $(-1)^{(Y-1)/2}$ in the choice of $\pi$ may interchange the two sides, giving an overall conjugation. Unique factorization thus gives $\beta$ as a unit times $(A+iB)^Z$ or its conjugate. Both bases have odd real part and even imaginary part, as do their powers. Only the units $\pm1$ preserve these parities.

For the case where the signs all agree, the corresponding base is $\alpha$ or $\bar\alpha$, up to a sign. We show that this gives only the trivial solution. If $u,v$ are relatively prime integers, $J$ is positive and odd, and $p\mid v$, then

$$
v_p(\operatorname{Im}(u+iv)^J)=v_p(v)+v_p(J).
$$

The first imaginary term $J u^{J-1}v$ has this valuation. For a later odd index $k\ge3$, the binomial coefficient has valuation at least $v_p(J)-v_p(k)$ by $k\binom Jk=J\binom{J-1}{k-1}$. The extra $(k-1)v_p(v)$ exceeds $v_p(k)$, so the first term determines the valuation. The real-part formula when $p\mid u$ follows by interchanging the two coordinates. Since $J$ is odd, the interchange swaps the roles of real and imaginary parts up to signs.

Apply these identities to $\alpha$ with $J=Z$. They give $a^{X-1}\mid Z$ and $b^{Y-1}\mid Z$. If $M=\max(X,Y)>1$, one divisibility gives $Z\ge 2^{M-1}\ge M$. On the other hand,

$$
c^{2Z}=a^{2X}+b^{2Y}\le a^{2M}+b^{2M}<(a^2+b^2)^M=c^{2M},
$$

so $Z<M$. This rules out all nontrivial solutions with constant signs.

In the mixed case, $A$ and $B$ are relatively prime because the factorization of $A+iB$ uses just one prime above each $p\mid c$, and its norm is odd. The real coordinate is odd, the imaginary coordinate is even, and both are nonzero. For example, an imaginary coordinate zero would make $A+iB$ rational and give both Gaussian primes above every divisor of $c$. Since $Z$ is odd, the valuation identity at two gives

$$
Yv_2(b)=v_2(\operatorname{Im}(A+iB)^Z)=v_2(B).
$$

The same identities at the other coordinate primes give the claimed inclusions of prime supports. If the support of $B$ equals that of $b$, then $b^Y\mid |B|Z$. But $|B|Z<2Yc$ by the norm and the bound on $Z$. If $b=2mn$, then $b^2>2c$ and $b\ge4$, so $b^3/6>c$ and $b^Y/(2Y)\ge b^3/6$ for $Y\ge3$. This is a contradiction. For the real coordinate, $a=(m+n)(m-n)$ gives $2c=(m+n)^2+(m-n)^2\le a^2+1$. The mixed case requires at least two primes dividing $c$, which excludes $a=3$, since the only primitive triple with $a=3$ has $c=5$. Thus $a\ge5$, giving $a^X/(2X)\ge a^3/6>c$. If the real supports agree then $a^X\mid |A|Z<2Xc$, again a contradiction.

## Audit and scope

The proof uses rational prime residues to choose Gaussian primes and unique factorization to recover the full multiplicity of each chosen prime. The use of multiplicative order permits negative $D$, since $a$ is invertible modulo $p$. If $D=0$, the signs are constant and the separate argument applies. The unit and overall conjugation leave the absolute coordinate values and the two-adic valuation unchanged.

Once a triple yields a positive odd $Y\ge3$, compute the absolute imaginary coordinates for odd $3\le Z<2Y$. When one equals $b^Y$, the absolute real coordinate determines whether $X$ exists as a positive integer exponent of $a$. The original equation can then be checked exactly. The remaining gap is a uniform exclusion of these candidates over all primitive triples, along with the exponent branches that contain an odd exponent. See [sources and priority](status.md).
