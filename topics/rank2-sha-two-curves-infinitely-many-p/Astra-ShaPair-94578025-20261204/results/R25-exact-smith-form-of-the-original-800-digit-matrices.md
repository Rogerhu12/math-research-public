# R25 — Exact Smith form of both original conductor-800 digit matrices

**Status: proved intermediate result. This exact first digit square does not supply a usual-primary-dependent determinant gain.**

The all-branch identities below are [R24, (3), (4), (9)](R24-all-original-weights-and-the-next-secondary-digit.md); the projective matrix is [R20 supplement, (4)](R20-supplement-hasse-reconstruction-and-fixed-cusp-transfer.md).

Use the fixed genuine based numerators $J_d$ of the common conductor-800 comparison, the unscaled Lie-period parameter $X$, and $j_{d,m}=[X^m]J_d$. Let $p$ be sufficiently large and inert, $M=p+1$, and $\lambda$ the signed unit from the projective relative Frobenius in that original chart. For each $d=137,219$ let
$$
                D_{ab}=\frac{(pa+b)!}{a!b!}j_{d,pa+b},
                        \qquad 0\le a,b<p .
$$
This is the *one-variable* matrix in the two base-$p$ digits of the index $pa+b$. Over the unramified marking integers its Smith exponents, with $v_p(p)=1$, are exactly
$$
                     0^{\,(p-4)},\quad 1,\quad 2,2,2.                \tag{1}
$$
The same list holds for the horizontal concatenation of the two physical matrices on the common chart, and the result is unchanged by replacing any of their central positions $D_{aa}$ by arbitrary multiples of $p^2$. In particular the actual extra central divisibility under usual infinitude cannot propagate into a further Smith exponent of this square. No implication for the unshifted Kronecker pivot of R4 follows.

## First digit and exact integral splitting

Drop the curve subscript within the proof. The fourth symmetry gives $j_m=0$ unless $4\mid m$, so the matrix is an exact direct sum of square blocks with $a\equiv b\bmod4$. Write $U_{a,b}=(pa+b)!/(p^aa!b!)$. Removing the multiples of $p$ and using Wilson's congruence gives $U_{a,b}\equiv(-1)^a\bmod p$. The genuine all-branch Frobenius calculation in the first-shell manuscript gives the following, which we also recall to keep track of the divisibility needed for the Schur complement. For $0<s<M$, $4\mid s$, $0\le k<p$,
$$
 p^k j_{s+kM}\equiv j_s\lambda^k{Mk+s-1\choose k}\pmod p.
$$
For $0<a<p$ its central formula gives $p^a j_{aM}\in p^2\mathcal O$; $j_0=0$. For $b>a$ use $s=b-a$, $k=a$. Then $D_{ab}\equiv(-\lambda)^a{b-1\choose a}j_{b-a}\bmod p$. For $b<a$ use $s=M+b-a$, $k=a-1$. An extra factor $p$ is already present, and for $b>0$ Lucas gives $\binom{pa+b-1}{a-1}\equiv0$, so all these $D_{ab}$ are in $p^2$. For $b=0<a$ and $4\mid a$ the reduced divided entry is
$$
                      D_{a,0}/p\equiv-\lambda^{a-1}j_{M-a}\pmod p.
$$
All formulas outside the fourth symmetry mean zero. The index $pa+b$ is always at most $p^2-1$.

For each residue $b_0\in\{0,1,2,3\}$ the entries with $b=a+4$ on its block are units: $\binom{a+3}{a}$ is a unit whenever $a+4<p$, and $j_4$ is the genuine nonzero fixed contact-four coefficient, a unit at these primes. With its last row and first column deleted, the block $P$ is upper triangular modulo $p$ with this unit diagonal. Thus $P$ is invertible integrally. Write the last-row, first-column scalar Schur complement as $W=D_{a_*,b_0}-B P^{-1}A$. For $b_0=0$, $a_*=p-3$, the first column $A$ is divisible by $p$, the remaining last row $B$ by $p^2$, and $D_{p-3,0}/p\equiv-\lambda^{p-4}j_4$ is a unit. The first scalar has exponent one. For each other residue the full first column and last row (including diagonal positions) are in $p^2$. Consequently on those **three separate** genuine scalar blocks
$$
                 W\equiv D_{a_*,b_0}\pmod{p^4}.                    \tag{2}
$$
The last indices for $b_0=1,2,3$ are $p-2,p-1,p-4$. Thus $s=M+b_0-a_*$ equals $4,4,8$, respectively. For these endpoints $k=a_*-1$ is less than $p$ and is greater than $b_0+1$.

## The radial change through its second digit

Take the same strict integral angular coordinate $Z$ as in the actual projective Frobenius calculation and set $z=Z^M/p$. Since $Z$ and $X$ have the same angular character, there is a radial change $Z/X=V(z)$ of constant term one. With $t=t(Z)$ the inverse integral coordinate, the characteristic-zero projective formula yields exactly
$$
 \frac ZX=\frac Zy\,
 \frac{T^{\prime\sigma}(t^p)+(\lambda/p)yT^\sigma(t^p)}
      {B^\sigma(t^p)+(p/\lambda)B^{\prime\sigma}(t^p)/y}.             \tag{3}
$$
Here $y=y(t)$ is integral with tangent one. Through degree $L=(p-2)M=p^2-p-2$ in $Z$, every coefficient of the right side belongs to $p^{-1}\mathcal O$. Indeed the $t^p$ factors in $B,T,B',T'$ use only indices $n\le\lfloor(L+1)/p\rfloor=p-2$ before differentiation. The factorial bounds for the original periods ensure their integrality at those indices (also for the derivative, since $n+1<p$). The possible division by $y$ costs one degree and is harmless on $B^{\prime\sigma}(t^p)$ of positive order. The denominator is an integral unit series to this precision, $Z/y$ is an integral unit, and the numerator costs at most one power of $p$. The signed first-shell formula gives $[z]V\equiv\lambda\bmod p$, from $X(\pi t)/\pi\equiv t/(1+\lambda t^M)$ and $Z(\pi t)/\pi\equiv t$ in the integral parameter, with $\pi^M=p$. Equivalently $[X^{M+1}]Z=\lambda/p+O(1)$, unchanged when expressing $Z/X$ to this first radial degree in $Z$. It follows in particular that
$$
     [z^n]V\in p^{n-1}\mathcal O\quad(1\le n\le p-2),\qquad
       V\equiv1+v_1 z+p v_2 z^2\pmod{(p^2,z^{p-1})},                \tag{4}
$$
where $v_1\equiv\lambda\bmod p$. This uses the integral divided Hodge column in (3).

At an endpoint write $m=pa+b=s+kM$, with $a=a_*, b=b_0>0$, $k=a-1$. Let $c_t=p^t[Z^{s+tM}]J$. The actual norm primitive $\mathscr L_d$ of R67 is integral and agrees in $t$ through degree $p^2-1$ with $J_d$. After the integral inverse change $t=t(Z)$ this implies $c_t\in p^t\mathcal O$ for $t\le k$, and $c_0=j_s$ for $s=4,8<M$. The latter follows equally from $Z=X+O(X^{M+1})$ in the period coordinate. Lagrange inversion applied to $Z=X V(Z^M/p)$ gives
$$
      p^k j_m=\sum_{t=0}^k c_t\frac{s+tM}{m}
                               [z^{k-t}] V(z)^m,                       \tag{5}
$$
whose displayed denominator is a unit. On degrees below $p$,
$$
 V(z)^{pa}\equiv 1+p a\log(1+v_1z)\pmod {p^2}.
$$
Indeed in this truncated ring the log and exp coefficients through degree $p-1$ have unit denominators, and (4) determines $\log V\bmod p$. Multiplying by $V^b$, the terms from $pv_2z^2$ at precision $p^2$ in $V^b$ have degree at most $b+1$. For $t=1$ in (5), its $p$-factor leaves just $[z^{k-1}](1+v_1z)^b=0$, since $k>b+1$. All $t\ge2$ vanish to this precision. At $t=0$ the only term in degree $k$ is therefore the one containing the logarithm. Differentiating the binomial polynomial $\binom{x}{k}$ at $x=b$ gives
$$
  p^{k-1}j_m\equiv
   \frac{as}b\,j_s\lambda^k(-1)^{k-b-1}
                          \frac{b!(k-b-1)!}{k!}\pmod p.                \tag{6}
$$
Every multiplier other than $j_s$ is a unit at the study primes. Since $a=k+1$, we conclude $v_pD_{a,b}=2$ whenever the fixed $j_s$ is a unit. This determines (2) at its first nonzero digit before any possible Schur feedback from the other coefficients.

## The two true eighth coefficients

For $m=8$ the common conductor-800 toric formula for the actual numerator map has nonzero fixed local tests and the two primitive central factors $L_d(8)$ and $L_{5d}(7)$, with $L_D(m)=L_I(\bar\psi_D^{2m+1},m+1)$. Besides the previously proved $j_4\ne0$, both $j_8\ne0$. The fixed degree-eight check uses the same exact argument as [R67’s fourth-contact certificate](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-fourth-contact-on-the-common-conductor-800-curve.md). The normalized conductor is $32D^2$. The seventeenth power has the same complete dyadic unit character and unitarized uniformizer character as power one (the exponents agree mod eight), while power fifteen agrees with power seven. The odd quadratic tame characters remain primitive. The archimedean epsilon factors are unchanged in the respective pairs. Thus all four tested signs are the same positive signs as those in the existing common-800 sign and fourth-contact verifications.

For the exact bounds put $x=2\pi/(D\sqrt{32})$. Fricke symmetry and the incomplete gamma polynomial give
$$
 L_D(m)=2\sum_{n\ge1}\frac{a_n}{n^{m+1}} e^{-nx}
                         \sum_{k=0}^{m}\frac{(nx)^k}{k!}.
$$
The checker uses the primary Gaussian coefficients $a_n$ from the real part of $(u+iv)^{2m+1}$ for $n=u^2+v^2$, $u$ odd, $v$ even, $u+v\equiv1\bmod4$, twisted by the quadratic character of $D$. For such $n$ quadratic reciprocity gives $(D/n)=\prod_{\ell\mid D}(n/\ell)$. Bad factors are excluded. The elementary bound $|a_n|/n^{m+1}\le\tau(n)/\sqrt n\le2$ allows the tail after $74D$ to be bounded by the integral of the decreasing function $4 e^{-tx}P_m(tx)$, with $P_m(y)=\sum_{k=0}^{m}y^k/k!$. Machin's formula with alternating rational arctangent bounds certifies the two rational endpoints for $Dx$. Directed Taylor bounds for $e^{-x}$ and integer interval powers then give the following endpoints, in millionths, as reproduced by the accompanying checker.
$$
 \begin{array}{c|c|r|r}
 D&m&\text{lower}&\text{upper}\\\hline
 137&8&4544553&4544554\\
 219&8&224438&224439\\
 685&7&1279631&1279632\\
 1095&7&370532&370533
 \end{array}
$$
All four lower bounds are positive. The exact common-800 comparison therefore makes each $j_{d,8}$ nonzero in its marked chart and a unit outside finitely many fixed places. This finishes (1).

For the joint horizontal matrix all entries on the last row in each residue class are divisible by $p^{e_b}$ on both inputs, where $e_0=1$ and $e_1=e_2=e_3=2$. Its image therefore remains inside the corresponding coordinate divisibility conditions, which define a sublattice of index $p^{1+2+2+2}$ in normalized DVR length. Already one source spans a sublattice of exactly that length by (1), so the joint image equals this coordinate sublattice. The same length argument applies after independently changing any $D_{aa}$ in either matrix within $p^2\mathcal O$: the unit pivots survive, every last row retains the indicated divisibility, and the first nonzero digits (2),(6) use no central entry. Thus there are no remaining deeper positive elementary divisors in this genuine single-variable square to be altered by the bad central condition.


## Reproducible exact certificate

The [integer-interval checker](../scripts/certify-eighth-jet-central-values.py) uses only Python standard-library integer and rational arithmetic. It was read and executed by the root reviewer and independently checked by the global reviewer; both runs returned the four intervals displayed above. SHA-256: `762f8e340622e183939910a603bad28f3db48002806e0a453a024723d88315a9`. This certifies four fixed characteristic-zero nonzero values, not infinitely many prime reductions.
