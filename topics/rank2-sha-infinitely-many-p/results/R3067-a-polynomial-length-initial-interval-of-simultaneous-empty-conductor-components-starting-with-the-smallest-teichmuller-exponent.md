# R3067 — A polynomial-length initial interval of simultaneous empty conductor components starting with the smallest Teichmüller exponent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-polynomial-length-initial-interval-of-simultaneous-empty-conductor-components-starting-with-the-smallest-teichmuller-exponent.md)。以下保留全部证明正文。

# A polynomial-length initial interval of simultaneous empty conductor components starting with the smallest Teichmüller exponent

Fix $2/3<\beta<0.6759$ and $0<\epsilon<\beta-1/2$. There are $\gg_{\beta,\epsilon}X/\log X$ retained split conductors $q\asymp X$ with $p=P^+(q-1)>X^\beta$ for which **every** index
$$
                      1\le j\le X^{\beta-1/2-\epsilon}                 \tag{1}
$$
satisfies
$$
                         h_A(\chi_j)=h_C(\chi_j)=0.                    \tag{2}
$$
Here $A:y^2=x^3+225$, $C:y^2=x^3+25$, and these are the actual usual $q$-primary component lengths of the two augmentation varieties in [the simultaneous conductor theorem](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md). At the canonical conductor place label the character $\chi_j$ by the genuine Teichmüller exponent $j(q-1)/p$ in the rational Dirichlet twist. Thus (1) begins at the least positive exponent in the order-$p$ subgroup. There is no angular relabeling to choose a favorable position. The two actual local Heegner point lattices coincide at all these indices by the relative-index formula in that theorem. In particular these pairs contain $\gg X^\beta/\log X$ distinct study primes.

More precisely (1) holds after deleting only $O(X^{1-2\epsilon})$ conductors from a retained positive-proportion family in one fixed progression $q\equiv1\bmod D$. Without imposing this progression, the same deletion bound gives simultaneous emptiness on the terms of one fixed arithmetic progression of $j$ in the window (1), for the entire original retained family and sufficiently large $X$. The fixed progression of conductors in the stronger assertion guarantees that *all* of the initial indices work. The estimates concern the conductor prime $q$. They do not assert absence of the original primary at the different prime $p$.

## Fixed old CM derivatives and a common nonvanishing progression

For the horizontal construction there are finitely many possible old marked CM points and old Fourier components. Regard each such choice $\mathcal P$ as fixed algebraic data. Retain only types occurring at arbitrarily large retained conductors; after a finite initial set all are of this kind. Write
$$
               b_n(\mathcal P)=\delta^n F_B(P),\qquad
               c_n(\mathcal P)=\delta^n F_C(P)
$$
in a fixed algebraic generating differential, using the old forms of this type. By [the exact ordinary differential criterion](../notes/2026-12-13-exact-conductor-lengths-and-ordinary-cm-differential-values-for-every-character-of-the-horizontal-heegner-quotient.md), at an associated $q$ the two lengths at $\chi_j$ vanish exactly when both derivatives of order $j(q-1)/p$ are units.

Choose once one large split prime $\ell$ admitting a generator $\rho$ congruent to one at the full old torsion and the conductors of all the old CM orders and characters. Enlarge the old modulus, if necessary, for all the finitely many types. Require good reduction for all fixed models. Such a prime exists by the prime ideal theorem in ray classes. Write $L=\ell-1$. We claim there is $n_0$ such that for every retained type,
$$
       b_n(\mathcal P)c_n(\mathcal P)\ne0
                          \quad(n\ge n_0,\ L\mid n).                   \tag{3}
$$

For each type choose one retained witness $q_0$ with $p_0=P^+(q_0-1)>\ell$, so $p_0^2\nmid q_0-1$. The two-curve conductor theorem has a simultaneously empty character at each such witness. Its exponent has the form $d_0=j_0(q_0-1)/p_0$. The ordinary differential criterion gives units for both $d_0$th derivatives at a place over $q_0$. The same is true for every positive $n\equiv d_0\bmod(q_0-1)$: in the ordinary Igusa differential the positive Fourier multipliers $(m\theta)^n$ and $(m\theta)^{d_0}$ agree modulo $q_0$, since both kill the multiples of $q_0$ there. The common old width $m$ and changes of generating differential are units. In particular both algebraic derivatives are nonzero in characteristic zero for every such $n$. Now $\gcd(L,q_0-1)$ divides $(q_0-1)/p_0$, hence divides $d_0$. There exists a positive such witness index $n$ divisible by $L$.

We pass from this single positive witness index to (3). At the fixed split prime $\ell$ choose a place where $(\rho)$ is the connected CM factor and use a compatible Igusa differential on $P$. The two old forms $f$ have the split good eigenvalues $2$ and determinant one at $\ell$: their respective representations are the cubic Artin theta and the split Eisenstein theta, and $\rho$ is trivial on all the fixed old data. Prime-to-$\ell$ pullback preserves this local spherical vector. Therefore the ordinary $\ell$-depletion is
$$
                          f^{[\ell]}=(1-V_\ell)^2 f
$$
with $V_\ell f(z)=f(\ell z)$. This includes removal of the constant term in the Eisenstein case. On the canonical horizontal edge multiplication by $\rho$ identifies the quotient and all the old markings with the same $P$. The classical degeneracy on a weight-$k$ value contributes $(\rho/\ell)^k$. The same holds for the algebraic nearly holomorphic CM derivatives by functoriality of the CM splitting. Using $\delta^n V_\ell=\ell^n V_\ell\delta^n$ yields, in an algebraic differential,
$$
 \delta^n f^{[\ell]}(P)
        =\{1-\ell^n(\rho/\ell)^{1+2n}\}^{\,2}\delta^n f(P).
                                                                         \tag{4}
$$
The two canonical markings at the fixed prime $\ell$ are represented by the cyclic CM kernels of $\rho,\rho^2$. Since $\rho/\ell$ is an $\ell$-adic unit at the selected place, the scalar in braces is a unit for all $n>0$.

Here is the needed one-variable analyticity explicitly. On $\ell$-depleted Fourier series put $\mathcal D=(m\theta)^L$ in the ordinary Igusa algebra. All multipliers of $\mathcal D-1$ at $\ell$-unit indices are divisible by $\ell$. Hence $(\mathcal D-1)^t f^{[\ell]}$ is divisible by $\ell^t$ in the integral ordinary algebra by the componentwise Fourier expansion principle, after the fixed old normalization. Consequently
$$
 s\ \longmapsto\
       \sum_{t\ge0}\binom{s}{t}
                  ((\mathcal D-1)^t f^{[\ell]})(P)
$$
is a restricted analytic function on $\mathbf Z_\ell$; the Gauss norm of the $t$th term tends to zero since $v_\ell(t!)\le t/(\ell-1)$. At a nonnegative integer $s$ it is $(m\theta)^{Ls}f^{[\ell]}(P)$. The ordinary CM comparison identifies its nonvanishing with that of the algebraic derivative of the same index. By (4) and the preceding witness the analytic function for each of $F_B,F_C$ is nonzero. Strassmann's theorem gives only finitely many zeros on the disk. Taking all the finitely many old types proves (3).

## Bounding all exceptional conductor primes at once

For the fixed algebraic data the heights of the individual derivatives have the uniform bound
$$
             h(b_n(\mathcal P)),\ h(c_n(\mathcal P))
                            \ll (n+1)\log(n+2).                         \tag{5}
$$
We recall why derivative order is the only variable. On the enhanced modular curve with a de Rham frame (the Hodge differential and a normalized complement), the Gauss–Manin derivative is an algebraic vector field. Iteration followed by evaluation at the fixed CM frame gives the algebraic Maass–Shimura derivatives by the CM splitting comparison. One may use the affine frame space with its discriminant inverted; on an affine chart at the given frame this vector field acts on finitely many ring generators by fixed polynomials in generators, including any needed localized generator. The fixed old forms are regular on such a chart. The degrees of polynomial representatives after $n$ differentiations grow at most linearly. At an archimedean embedding each step multiplies the sum of absolute coefficients by at most a fixed constant times the current degree. At finite places outside a fixed set one has integral generators, polynomials and evaluated coordinates; at the remaining places the coefficient denominators grow at most exponentially (a fixed factor per differentiation, and coordinate denominators at most a fixed factor per degree). All values lie in the same fixed number field, and there are finitely many embeddings. These facts give (5) and also apply after a fixed normalization of the operator.

Put $k=(q-1)/p\ll X^{1-\beta}$ and $Y=X^{\beta-1/2-\epsilon}$. For any type and any positive $n=kj$ covered by (3), a failure of (2) at $j$ forces one of the two nonzero old algebraic derivatives to have positive valuation at a place over $q$. By (5) the number of rational primes $q\asymp X$ which can do so for this fixed pair of derivatives is $O(n\log(n+2)/\log X)=O(n)$ in the range considered. This counts divisors of their numerator ideals in the fixed number field, so no uniformity in a choice of place is required. Summing even over every $k\ll X^{1-\beta}$ and $1\le j\le Y$, and then over the finite old types, bounds the total exceptional count by
$$
                O\!\left(\sum_{k\ll X^{1-\beta}}\sum_{j\le Y}kj\right)
                         =O(X^{2-2\beta}Y^2)=O(X^{1-2\epsilon}).        \tag{6}
$$

On the original retained family apply (6) to those $j$ divisible by $L$ and at least $n_0$, so all products $kj$ satisfy (3). For the full interval choose a fixed multiple $D$ of $3L$ greater than $n_0$. The [large-factor Fourier estimate](../notes/2026-12-12-power-saving-fourier-moments-of-the-actual-central-values-on-large-prime-order-angular-orbits.md) gives $\gg_{\beta,D}X/\log X$ retained $q\equiv1\bmod D$; its Fourier exceptions have power saving and the simultaneous two-curve estimate uses the same short angular geometry. For all sufficiently large $X$ the prime $p$ does not divide $D$, so $D\mid k$. Every $kj$ in (1) satisfies (3). Removing (6) proves the main assertion. Finally at most $O(X^{1-\beta})$ numbers $q\asymp X$ can have any one specified $p>X^\beta$ dividing $q-1$, which gives the distinct-prime count.
