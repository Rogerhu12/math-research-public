# The whole odd first-level quotient and two exact Kummer determinant lifts

Use the first-level cross-study norm theorem, its unnormalized R99 row $W_1$, and the original R42–R43 signed Taylor sections. This supplement gives an exact reduction on a sifted prime family, with no asserted nonzero sample outside an arbitrary set of excluded study primes.

**One full odd quotient on a shifted norm family.** For any finite exceptional set $S$ containing all small study primes, take $A=1,B=8,f=x^2+y^2,D=-4$ in Fuchs–Hsu–Rickards–Schindler–Stange, *Primes represented by shifted quadratic forms: on primitivity and congruence classes*, [Acta Arithmetica 222 (2026), no. 4](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/222/4/116332/primes-represented-by-shifted-quadratic-forms-on-primitivity-and-congruence-classes), [author PDF](https://www.math.ucdavis.edu/~efuchs/PrimitiveShiftedPrimes.pdf), Prop. 3.8 and its definition $S_{\rm sq}$ in §3.1. Prescribe $q=-1\bmod \prod_{l\in S,\ l>2}l$. The residue and its difference from $A$ are coprime to this modulus and the modulus is coprime to $2DB$. The genus is the single sum-of-two-squares class. This yields $\gg_S X/(\log X)^{3/2}$ primes $q\le X$ with $q=1+8(x^2+y^2)$, $\gcd(x,y)=1$ and $x^2+y^2$ squarefree outside 2 and 3. Primitivity excludes every inert prime including 3 and gives $v_2(x^2+y^2)\le1$. Thus $M=(q-1)_{\rm odd}$ is squarefree, all its prime factors are split and outside $S$, and $q-1=8M$ or $16M$. On this family let $w^{\rm odd}$ be the ordinary pushforward to $C_M$, with coefficients bounded by 16 times the fixed R99 alphabet bound. If all study primes outside $S$ have both usual groups infinite, then
$$
                  w^{\rm odd}\in I^4\mathbf Z[i][C_M].
$$
For each $l\mid M$, the split $l$-adic group algebra decomposes via the averaging idempotent of the factor of order $M/l$. Off the trivial factor $I$ is the whole summand. On it the unweighted quotient identifies the vector with $w$ at $C_l$, where the first three binomial moments vanish modulo $l$. In $\mathbf Z_l[C_l]/I^4$ one has constant coefficients over $\mathbf Z_l$ and all three positive coordinates over $\mathbf F_l$, by the group relation $(1+T)^l-1$, since $l>3$. Away from $M$ augmentation zero suffices. This proves ordinary global integral membership. Equivalently the true two tensors $\sum_c W_1(c)[c_{\rm odd}]^{\otimes k}$, $k=2,3$, vanish in $C_M^{\otimes k}\otimes_{\mathbf Z}\mathbf Z[i]$. The first tensor vanishes without the infinitude assumption on this family.

**An exact finite determinant lift for the moving local tensors.** In the original $q$-adic frame, for $1\le n\le q-2$, additive moments reduced at $\alpha$ give
$$
 \sum_{c\in U}c^nW_1(c)\equiv C_0\bar\alpha\,\Omega_q^{q-1}
           P_{137,q-1-n}P_{219,n}
        \equiv C_0 P_{137,q-1-n}P_{219,n}\pmod\alpha .
$$
Here $\Omega_q^{-(q-1)}\equiv a_q(E_1)\equiv\bar\alpha\bmod\alpha$ by R42/R43, and replacing cell weights by the moment over all $\mathbf Z_q$ is valid mod $q$ for the two strictly positive exponents. For $n=0$ the unit masses vanish exactly. Since both sequences have support on multiples of four, $\binom{q-1}n\equiv (-1)^n=1$ on their common support. Thus on $U$
$$
 W_1(c)\bmod\alpha=H_q(c^{-1}),\qquad
 H_q(X)=-C_0\left.\partial_z^{q-1}\big(P_{137}(z)P_{219}(Xz)\big)\right|_{z=0}
                      \ \in\mathbf Z[X]\quad\bmod\alpha.               
$$
The terms at the two ends of this derivative are zero since each section vanishes at zero. For all sufficiently large $q$, reduction at one $\alpha$ is injective on the fixed Gaussian alphabet $\mathscr W$, by excluding prime divisors of the nonzero differences. For $w\in\mathscr W$ set $L_w(Y)=\prod_{v\ne w}(Y-v)/(w-v)$ in $K[Y]$; these denominators are fixed. Write $d_0=(q-1)/M$, choose any generator $b$ of the order $M$ subgroup of $\mathbf F_q^\times$, and let $D_{2,b}$ be the finite-field polynomial
$$
         D_{2,b}(X)=
         \frac{\sum_{s=0}^{M-1}b^{-s^2/4}X^s}
              {\sum_{s=0}^{M-1}b^{-s^2/4}} .
$$
All exponent divisions here are modulo odd $M$. The denominator is nonzero: its product with the sum of opposite signs is $M$ by the invertible change from $s,t$ to $s-t,s+t$ and character orthogonality. Completing the square gives $D_{2,b}(b^k)=b^{k^2}$. Likewise let $D_{3,b}$ be constructed by finite Fourier interpolation of $k\mapsto b^{k^3}$ at $X=b^k$, with its only forced denominator the unit $M$. This interpolation uses integer powers of $b$, without any discrete logarithm of a cell label.

Choose integral lifts of their coefficients. Put $S$ equal to multiplication by $X$ on $K[X]/(X^{q-1}-1)$. The following are nonzero numbers in the single field $K=\mathbf Q(i)$, integral away from fixed old denominators:
$$
 B_{k,w,q}=\det\!\left(1+(D_{k,b}(S^{d_0})-1)L_w(H_q(S^{-1}))\right),
       \qquad k\in\{2,3\}.
$$
Reduction at $\alpha$ diagonalizes $S$ with each $c\in U$ occurring once. The factor on the $c$-eigenspace is $1$ if $W_1(c)\ne w$, and $b^{k_c^k}$ if $W_1(c)=w$, with $c^{d_0}=b^{k_c}$. Consequently the two products $\prod_w B_{k,w,q}^{\Re w}$, $\prod_w B_{k,w,q}^{\Im w}$ reduce to the two components of the genuine order-$k$ tensor, under the isomorphism $C_M^{\otimes k}\to\mu_M(\mathbf F_q)$ taking the chosen normalized generator to $b$. Here $c\mapsto c^{d_0}$ identifies the ordinary odd quotient with $\mu_M$. Changing $b$ scales this identification by an invertible power and changes neither the order nor vanishing. Coefficient lifts can change the global numbers, but never their reductions at the *same* $\alpha$. This determinant does not show that a reduction is nontrivial for any prime outside an arbitrary exceptional set. A non-power at a different prime of the global lift would not establish that assertion.
