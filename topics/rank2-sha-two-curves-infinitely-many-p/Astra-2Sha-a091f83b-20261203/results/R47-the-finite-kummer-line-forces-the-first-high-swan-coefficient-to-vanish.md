# R47. The first linear-weight high Swan coefficient is forced to vanish on both original rank-two units

**已证明（中间进展）。**

Take either actual $d=137,219$ with the integral R20 cofactor comparison at a sufficiently large good inert $p\ge11$. In the strict Lubin–Tate frame of R41 put $q=p^2$, $N=q-1$, $g(n)=[w^{n-1}]\,d\log R_d/dw$ over $k=\mathbf F_q$, and $a=C(x\omega)/\omega\in\mathbf F_p^\times$. Let $J_{d,1}(z)=F_{d,1}(\exp_E z,\zeta(z))$ be the fixed horizontal function of [#17 R23](../../Astra-ShaPair-4ec5e805-20261203/results/R23-original-normal-coefficients-from-fixed-horizontal-taylor-functions.md). Then
$$
 K_1:=g(N+p)=a^{-1}\phi([z^p]J_{d,1}(z))=0\quad\bmod p.                 \tag{1}
$$
Here the Taylor coefficient displayed is integral at $p$, and $\phi$ is coefficient Frobenius. The conclusion applies whether or not the usual primary group is finite.

## Descent of every first-degree folded product to a finite Kummer class

Write $L_n=\Phi(E[p^n])$, $\Phi=\mathbf Q_{p^2}$ and $T_X=\mathcal O(\bar\psi)$. In the local free module of R20, $X_d(0)=0$ and its two linear coefficients $x_j$ are in $H^1_f(\Phi,T_X)$. Indeed for usual Selmer corank two these are the localizations of the linear cofactors in the relaxed global specialization, which equals the usual subspace by R20. In greater corank the linear cofactors vanish. The integral finite line is saturated: the residual dual and primal invariants vanish and the integral elliptic Kummer line is primitive by the weight-one comparison. Alternatively the local Kummer quotient is the Tate module of the Weil–Châtelet group, which has no $p$-torsion. Write $X_d=\sum_j(\gamma_j-1)U_j$ in the free local module. Then $U_j(0)=x_j$ independent of the decomposition.

We check this assertion on the literal R38 product, since its inertia is on $L_2$, not on the bottom field. Identify the twist of its source by the fixed basis $e$ of $\mathcal O(\psi^{-1})$ after restriction to $L_2$ and reduction modulo $p$. Write the cohomology additively there and put $A=R_d(P_2)\bmod L_2^{\times p}$. The restriction of the tame descent is
$$
 E(A)=N^{-1}\sum_{\delta\in\Delta}(\sigma_{\delta^{-1}} A)\otimes\delta e.
$$
This uses the inverse in the exponent of $\sigma$ and the character of the *first* twist. Write $v\in\Gamma/\Gamma(2)$ and let $j_m(v)$ be its $m$th exponent modulo $p$. In the residual group ring,
$$
 \Big(\sum_v j_m(v)[v^{-1}]\Big)([\gamma_j]-1)
               ={\bf1}_{m=j}\sum_v[v^{-1}].
$$
Reindex $v=v'\gamma_j$ in the first term. The principal-unit twist is trivial modulo $p$. By restriction of the corestriction from the finite wild layer, the last trace on $U_{j,2}$, the specialization of $U_j$ at that layer, is exactly $\mathrm{res}_{L_2/\Phi}U_j(0)$ once tame descent is restricted. Thus $N\sum_v j_m(v)[v^{-1}]E(A)$ equals $N\,\mathrm{res}_{L_2/\Phi}x_m$ modulo $p$. Removing $e$ and applying any $\mathbf F_p$-linear map $k\to\mathbf F_p$ to the coefficients gives coordinate projections of these exact restricted Kummer classes.

Specifically write $v=1+p[x]$ and $x=c_1 j_1(v)+c_2j_2(v)$ with $c_1,c_2$ a basis of $k/\mathbf F_p$. For R41's weight $m(\delta v)=\mathrm{Tr}(b\delta^{-p}x^p)$, $b\in k^\times$, the R38 folded exponent is
$$
 N(\delta v)m(\delta v)=\sum_j j_j(v)\,\mathrm{Tr}(b\,c_j^p\delta).
$$
Here $N(\delta)=\delta^{p+1}\in\mathbf F_p^\times$, and the displayed $N(\delta v)$ denotes the local norm character, separate from $N=|\Delta|$. The preceding calculation recovers the entire product, including its angular weight. Replacing $x^p$ by any linear functional combination in the two principal exponents gives the same descent statement for all first-order folded products.

## The exact first break of the finite line

After the scalar conjugation identifying $T_X$ with the elliptic Tate lattice, a mod-$p$ finite Kummer class comes from a point $P\in E(\Phi)/p$. The group $E(k)$ has order $(p+1)^2$, so we may take $P$ in the formal group. The formal logarithm is an isomorphism on $p\mathcal O$, with identity tangent and $p\mathcal O$ mapping onto itself. This follows, for example, by integrating the integral invariant differential and observing that the nonlinear terms on $p\mathcal O$ are strictly contracting. Hence a nonzero such $P$ has $v_\Phi(w(P))=1$. Choose $Q$ with $[-p]Q=P$ and put $W=w(Q)$, so $W^q-pW=w(P)$ and $v_\Phi(W)=1/q$. As $\gcd(q,N)=1$ and $e(L_1/\Phi)=N$, $M=L_1(Q)$ has degree $q$ over $L_1$, totally ramified, and is Galois since all translations by $E[p]$ are defined over $L_1$. For a generator $P_1$ of $E[p]$ put $t_1=w(P_1)$; in normalized $M$-valuations $v_M(t_1)=q$ and $v_M(W)=N$. For every nontrivial $\sigma\in\operatorname{Gal}(M/L_1)$ one has $v_M(\sigma W-W)=q$: the nonzero translating torsion point has that valuation, and the quotient of the formal-group difference by its increment has unit reduction. The element $t_1/W$ has valuation one and
$$
               v_M(\sigma(t_1/W)-t_1/W)=2 .
$$
The unique lower and upper break is therefore one. The $p$th roots used for scalar projections of our Kummer classes over $L_1$ cut out subextensions of $M$: the Kummer cocycle there is $\sigma Q-Q\in E[p]$ (using $p$ instead changes sign), and the scalar and Weil-root projections are $\mathbf F_p$-linear on that target. Sums of such characters have break at most one as well.

On $L_2/L_1$ the first and only positive break is $N$: on its uniformizer $w(P_2)$ every nonidentity translation by $E[p]$ gives a difference of valuation $q$. Its inverse Herbrand function is therefore the identity through one. The upper subgroup theorem now gives break at most one after restriction from $L_1$ to $L_2$, including any intersections of the two extensions. Equivalently the Hilbert character of each folded first-order product kills $U^2_{L_2}$. R38's unique reduced polynomial for the uniformizer $\varpi=Y(P_2)$ consequently has degree at most one. This holds for every linear coordinate projection just described. In particular it holds for the exact $x^p$ tester.

## The actual potentially large coefficient

Use $c=Y'(0)$ in the R41 strict frame, $v_n(B)$ for its test polynomials, and $M_0=(p+1)N+p$, which is prime to $p$. For the preceding $x^p$ weight R41 (1) reads
$$
 P_D=-\frac N2\,\operatorname{red}_{AS}
 \{\kappa_p^p( b^p S(g,v;0,1)/2+b S(v,g;1,0))\}.
$$
The exchange sign is plus since $q-p-2$ is even. For clarity $g(1)=0$: R20 (2) gives the actual smoothed weight-one zero from the central Hecke value, and its weight-one factor and the period change are nonzero, hence $d\log R_d(O)=0$. Logarithmic Cartier then gives $g(p)=g(q)=0$.

In $S(g,v;0,1)$ write $(t,i,j)$ for the indices of R41. At $t=1$ every test degree is at most $1+3N$. At $t=0$, $i=0$ dies by $g(p)=0$, while $j=1$ is a $p$th-power column of reduced degree at most $N+p$. The only remaining possibility $i=1,j=2$ has weight zero: $h=0$ in #17 R21 (1) and $X/(X+1)$ vanishes at zero. In $S(v,g;1,0)$ all $i=0$ test columns are $p$th powers of reduced degree at most $1+2N$, and $t=0$ contributes only small degree. For $t=2,i=j=1$ the source is $g(q)=0$. Thus only $t=i=j=1$ can contribute to degree $M_0$. Its exact weight is $-1$, from $-X/(X(X+1))$ at zero, and its source is $g(1+(p+1)N)=K_1^p$ by logarithmic Cartier. The tester $v_{M_0}$ has leading term $-2c^{M_0}B^{M_0}=-2c^p B^{M_0}$. Its degree is $M_0$, hence there is no higher $p$-multiple feeding this leading coefficient after Artin–Schreier reduction. All smaller reduced columns listed above have degree below $M_0$. We have proved
$$
          [B^{M_0}]P_D=-N\kappa_p^p b\,c^p K_1^p.
$$
All factors preceding $K_1^p$ are nonzero. The finite-line break bound gives $K_1=0$.

## The fixed inner critical value

Applying #17 R23 (2) to $w f_d(w)\,dw$, the coefficient in its absolute Cartier transform at $w^p$ is $K_1^{1/p}$, since $p^2+p-1=N+p$. In the actual section it is $a^{-1}(H_p^G F_{d,1})(O)$. By [#17 R25](../../Astra-ShaPair-4ec5e805-20261203/results/R25-integral-distributions-and-the-original-frobenius-primitive.md), $H_p^G=e_p aL+\mathcal Y$, where $L=\partial_u$, $LF_{d,1}(O)=f_d(O)=0$, and $\mathcal Y=-X^p/p-A L/p!$ with $X=D-x\partial_u$ in characteristic zero. Integrality of this *whole* divided operator gives
$$
  (\mathcal YF_{d,1})(O)=-(p-1)![z^p]J_{d,1}(z).
$$
Here $X^p$ is the $p$th iterate of the characteristic-zero horizontal derivative; the equality is evaluation along its actual formal leaf. Wilson and $\phi$ now give (1). This argument uses the integral distribution $\mathcal Y$, including its vertical correction; it never uses a characteristic-$p$ Leibniz rule for it.

In the [R17 complex frame](R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md) $E(\mathbf C)=\mathbf C/\beta\mathbf Z[i]$, $\beta>0$, $\lambda=(1+i)^3$, the coefficient has the exact characteristic-zero value, for every odd $n\ge3$,
$$
 [z^n]J_{d,1}(z)=
 -\frac{4\pi d^n\bar\lambda^{\,n+1}}{\lambda\beta^{n+2}}
                       L(\bar\psi_d^{\,n+2},n+1).                           \tag{2}
$$
To verify it, the marked residue polynomial of [R14](R14-fixed-characteristic-zero-functions-for-all-marked-cartier-polynomials.md) gives at each lift $v$ of a supporting point $T$ a simple-pole residue
$r_T(\zeta(v)-u_T)=r_T\pi\bar v/\beta^2$. Indeed the additive-extension torsion lift on the square lattice is the elliptic function of the point in the real-analytic splitting $u_T=\zeta(v)-\pi\bar v/\beta^2$: the square-lattice zeta quasi-periods are $\pi/\beta$ and $-i\pi/\beta$ by its rotation law and the Legendre relation; the splitting respects the zeta addition formula and its values on torsion are therefore the canonical lifts. Away from fixed disks around the lattice of poles, $J_{d,1}$ grows at most linearly under period translation since the fiber degree is one and the zeta quasi-periods grow linearly. One can choose nested period rectangles avoiding all marked fibers on their boundary by a fixed distance. The integral of $J_{d,1}(z)z^{-n-1}$ on their boundaries tends to zero. Thus the coefficient is minus the absolutely convergent sum of those residues divided by $v^{n+1}$. R17's full divisor is twice the difference of the primary points and their negatives, with $v=\beta\alpha/(d\bar\lambda)$ and coefficient $\chi_d(N\alpha)$ for $\alpha\equiv1\bmod\bar\lambda$. For odd $n$ pairing negatives gives the second factor two. As $\bar\alpha/\alpha^{n+1}=\bar\alpha^{\,n+2}/(N\alpha)^{n+1}$, these primary generators enumerate the odd ideals in the defining Hecke series, with the primes of $d$ removed by the character. This gives (2). Its Euler product is nonzero since $n+1-(n+2)/2=n/2>1$. Thus (1) is a divisibility of a nonzero, genuinely inner critical value. It follows from the first local Kummer condition shared by both curves and does not establish the required infinite-prime nonvanishing.
