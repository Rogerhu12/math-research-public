# The full odd torsion product and two native dyadic values of the original Robert function

Let $d=137$ or $219$, let $E_d:y^2=x^3-d^2x$, and use its real square uniformization $\mathbf C/\Omega_d\mathbf Z[i]$ with Néron differential $dz=dx/(2y)$. Write $C_0=(0,0)$, the nonzero point killed by $1+i$, and $\chi_d=(\,\cdot\,/d)$ for the primitive quadratic Dirichlet character of odd conductor $d$ (zero off the units). Put
$$
 T_t=\Omega_d t/d,\quad
 D_d=\sum_{t\in\mathbf Z[i]/d}\chi_d(\mathrm Nt)[T_t],\qquad
 F_d(Z)=\prod_{\chi_d(\mathrm Nt)\ne0}x(Z+T_t)^{\chi_d(\mathrm Nt)}.
$$
This uses the full Gaussian odd support with the sign of its norm character, including both split components at $137$ or $73$. In this marking
$$
 F_{137}(O)=(1744+149\sqrt{137})^{32},\qquad
 F_{219}(O)=(74+5\sqrt{219})^{192}.                         \tag{1}
$$
These are values of rational functions over a fixed algebraic number field. The positivity and the choices of square root in (1) refer to the positive real embedding. At the dyadic marks of the two actual positive Robert functions $g_d$ one has precisely
$$
 \left(\frac{g_d(-P_2)}{g_d(P_2)}\right)^2
       = F_d(O)^{-2\chi_d(2)} .                              \tag{2}
$$
The mark $P_2$ and the possible reversal of its sign are specified below. This compares values of the complete multiplicative old source. Its logarithmic derivative on two new punctured torsion grids contributes a different operation.

**The Green calculation.** On the unit-area torus $\mathbf C/\mathbf Z[i]$ take the real even mean-zero Green function with local expansion $G(z)=-\log|z|+O(1)$. We write $x(z)$ for the Néron coordinate under $z\mapsto\Omega_d z$. The function $x$ has divisor $2[C_0]-2[O]$, where torsion points are written in the unit lattice for this calculation. Matching singularities and using harmonicity away from them gives
$$
 \log|x(z)|= 2G(z)-2G(z+C_0)+c_d .
$$
The sum $G(z)+G(z+C_0)$ equals $G((1+i)z)$: the logarithmic poles agree by the separable complex isogeny, the constant Laplacians agree since its degree is two, and the means vanish. On the odd grid multiplication by $1+i$ is a permutation and $\chi_d(\mathrm N(1+i))=\chi_d(2)$. The old signed mass is zero since the norm-character is nontrivial on the unit group already at each odd prime factor. Consequently
$$
  \log|F_d(O)|=(4-2\chi_d(2))
                   \sum_{t\bmod d}\chi_d(\mathrm Nt)G(t/d).  \tag{3}
$$
At $t=0$ and all nonunit residues the zero coefficient means omission of the term. An input singularity is never evaluated.

For $w\in\mathbf Z[i]$ the nonzero Fourier frequencies of $G$ are $(2\pi\mathrm Nw)^{-1}$ in the basis $\exp(2\pi i\,\mathrm{Im}(w\bar z))$, by $\Delta G=-2\pi(\delta_0-1)$. These expansions can first be smoothed by multiplying the coefficients by $e^{-\epsilon \mathrm Nw}$; away from zero the smoothed functions tend to $G$. The full old finite Fourier sum is exactly
$$
 \sum_{t\bmod d}\chi_d(\mathrm Nt)
          \exp(2\pi i\,\mathrm{Im}(w\bar t)/d)=d\,\chi_d(\mathrm Nw).
                                                                  \tag{4}
$$
To verify the constant, at each prime $r\mid d$ the $w=1$ transform, with any unit rational frequency $b$ coming from CRT, is
$$
 \sum_{y\bmod r}e^{2\pi iby/r}\sum_{x\bmod r}
                    \left(\frac{x^2+y^2}{r}\right)=r .
$$
For $y=0$ the inner sum is $r-1$. For $y\ne0$ it is $-1$ by counting $(v-x)(v+x)=y^2$. Changing any invertible Gaussian $w$ to one in this Fourier sum multiplies it by $\chi_r(\mathrm Nw)$. For inert $r$ the sole remaining frequency is zero and the mass vanishes. For split $r$, write $\mathbf Z[i]/r=\mathbf F_r\times\mathbf F_r$. The pairing in (4) is nondegenerate on the two dual axes and the old weight is the product of two Legendre characters. A nonunit $w$ deletes one frequency, and that factor sums to zero. CRT now gives (4), with neither an unspecified Gauss sign nor a removed bad Euler factor.

At nonzero frequencies the resulting real sum is conditionally convergent at exponent one: $\sum_{\mathrm Nw\le X}\chi_d(\mathrm Nw)=O_d(\sqrt X+1)$ by covering the disk by complete zero-mass $d$-grid squares and its boundary squares. Partial summation therefore permits the heat limit and recovers the ordinary value at one of the continued Dirichlet series. Unique factorization with the four generators of every nonzero ideal, followed by the split, inert and ramified Euler factors of $K=\mathbf Q(i)$, gives
$$
 \sum_{t\bmod d}\chi_d(\mathrm Nt)G(t/d)
  =\frac{2d}{\pi}\,L(\chi_d,1)L(\chi_d\chi_{-4},1).           \tag{5}
$$
The primes dividing $d$ have no Euler factor. At $2$, ramified in $K$ and prime to $d$, the factor is $(1-\chi_d(2)/2)^{-1}$ from $L(\chi_d,1)$; the other Dirichlet character is ramified there. The additional factor $4-2\chi_d(2)$ in (3) arose from the divisor of $x$ and has not been inserted into the $L$-series.

Let $\Delta_+,\Delta_-$ be the two fundamental discriminants cut out by the nontrivial quadratic characters in (5), with the signs indicated. For $d\equiv1\bmod4$ they are $d,-4d$, and for $d\equiv3\bmod4$ they are $4d,-d$. Write $h_\pm$ for ordinary ideal class numbers, $w_-$ for the number of roots of unity in the imaginary quadratic field, and $\varepsilon_d>1$ for the fundamental unit of the real field, with either norm allowed. The Dirichlet class-number formulas give
$$
 L(\chi_{\Delta_+},1)=2h_+\log\varepsilon_d/\sqrt{\Delta_+},\qquad
 L(\chi_{\Delta_-},1)=2\pi h_-/(w_-\sqrt{|\Delta_-|}).
$$
Since $\sqrt{|\Delta_+\Delta_-|}=2d$, (3) and (5) give
$$
 \log|F_d(O)|=\frac{4(4-2\chi_d(2))h_+h_-}{w_-}\log\varepsilon_d.
                                                               \tag{6}
$$
The products have positive sign. Each orbit $\{\pm T,\pm iT\}$ contributes $x(T)^4$ or its inverse; conjugate orbits come in pairs of positive product. On a conjugation-stable orbit $x(T)$ is real or purely imaginary, so its fourth power too is positive. No point of this primitive odd support is a zero or pole of $x$. Thus (6) is an equality of actual positive algebraic numbers after exponentiation. A rescaling $x\mapsto c x$ disappears because the signed mass is zero.

Here are elementary class-number checks for (1). Reduced primitive positive binary quadratic forms of discriminant $-548$ have $(a,b)$ equal to $(1,0),(2,2),(3,\pm2),(6,\pm2),(9,\pm8)$; for $-219$ the pairs are $(1,1),(3,3),(5,\pm1)$. These lists use $|b|\le a\le\sqrt{|\Delta_-|/3}$ and $c=(b^2-\Delta_-)/(4a)\ge a$, choosing $b\ge0$ at equality on the boundary. Thus $h(-548)=8,h(-219)=4$.

At discriminant $137$ the Minkowski bound $\sqrt{137}/2<6$ leaves only primes over $2$ of degree one: $3,5$ are inert. The element $(35+3\sqrt{137})/2$ has norm $-2$, so $h(137)=1$. A unit with odd numerator and denominator $2$ would solve $u^2-137v^2=\pm4$ for odd $u,v$, impossible modulo $8$. The period of the continued fraction of $\sqrt{137}$ is $1,2,2,1,1,2,2,1,22$ after the initial $11$; the first solution of norm $\pm1$ is $1744+149\sqrt{137}$ of norm $-1$.

At discriminant $876$ the Minkowski bound is less than $15$. The degree-one prime ideals occur over $2,3,5,7$; $11,13$ are inert. Norms of $15+\sqrt{219},13+\sqrt{219},29+2\sqrt{219}$ are $6,-50,-35$. The first gives equality of the two ramified ideal classes over $2,3$. The second gives the square of a prime ideal class above $5$ equal to the one above $2$, since its conjugate at $5$ does not divide the element. The third expresses a prime ideal class above $7$ as a prime ideal class above $5$ or its inverse. The class group therefore has order at most four and is cyclic. It has order four because norm $\pm2$ has no solution. Indeed such $u/v$ would be a convergent of $\sqrt{219}$ by $|u/v-\sqrt{219}|<1/(2v^2)$. The period after the initial $14$ is $1,3,1,28$ and the convergent norms repeat $-23,6,-23,1$; translation by one period multiplies the convergent unit-lattice element by $74+5\sqrt{219}$. This is also the first unit of norm $\pm1$. With $w_-=2$ in both cases and $\chi_{137}(2)=1,\chi_{219}(2)=-1$, (6) gives the stated exponents.

As a low-conductor check, $d=3$ gives $h_+=h_-=1,w_-=6,\chi_3(2)=-1$ and $F_3(O)=(2+\sqrt3)^4$. Equivalently the point $P=\Omega_3/3$ has $x(P)^2/3^2=1+2/\sqrt3$ by the third division polynomial; $(1+i)P$ is on the other primitive orbit, and its $x$-coordinate divided by $x(P)$ equals $-i/(2+\sqrt3)$. The same local signed product is the one underlying the sextic coefficient.

**The two marks of the full old Robert function.** In the native notation write $\varpi=1+i$ and $f_d=e\varpi^3d$ for the chosen primitive conductor generator, $e\in\mu_4$. The positive old divisor in the [common Robert construction](R160-one-fixed-miller-function-for-both-original-wild-derivatives.md) and the [native two-isogeny formula](R57-twenty-fourth-supplement-the-forward-two-isogeny-projector-for-the-original-mixed-angular-reading.md) has residue $-\operatorname{Re}u_2(t)\,\chi_d(\mathrm Nt)$ at $T=\Omega_dt/f_d$, with $u_2(t)$ the unique Gaussian unit congruent to $t\bmod\varpi^3$. Use the decomposition
$$
 T=\Omega_d b/\varpi^3+\Omega_d c/d,\qquad
 t=e(db+\varpi^3c)\pmod{f_d}.
$$
The odd weight is $\chi_d(2)\chi_d(\mathrm Nc)$ because $\mathrm N\varpi^3=8$. At the dyadic place the only nonzero real residues occur at $b=\pm(ed)^{-1}\bmod\varpi^3$. Let $P_2=\Omega_d(ed)^{-1}/\varpi^3$, with inversion of $ed$ taken on the dyadic module. The coefficient is negative at its positive sign. One has $2P_2=C_0$, so the full divisor in this marking is
$$
 \operatorname{div}(g_d)=
              \chi_d(2)([-P_2]-[P_2])*D_d ,
$$
where $*$ adds the two torsion arguments. The old $D_d$ is unchanged by $c\mapsto-c$. The divisor of $F_d(Z+P_2)$ is consequently $2([P_2]-[-P_2])*D_d$. Their quotient is constant in the identity
$$
 g_d(Z)^2=c_g F_d(Z+P_2)^{-\chi_d(2)}.
$$
This comparison only uses the native marking; for a common-model presentation transport the periods and labels as in the twelfth supplement. The group law gives $x(Z+C_0)=-d^2/x(Z)$, hence $F_d(Z+C_0)=F_d(Z)^{-1}$ by the zero mass. At $Z=\pm P_2$ the odd primitive marks avoid every pole and zero. Taking the ratio gives (2) and removes all normalizing constants. Interchanging the two native dyadic marks inverts (2).

**Short auxiliary evaluations.** Impose on the progression of the [sextic projections](https://github.com/Rogerhu12/math-research-public/commit/583d1006d489ad23158b574e3e509cf97c38b02e) the additional compatible fixed conditions $(q/137)=-1$ and $(q/73)=1$. In particular $q=31\bmod120$ makes $(q/3)=1$. Quadratic reciprocity gives $(137/q)=(219/q)=-1$. Both algebraic numbers in (1) have norm $+1$ in their respective real quadratic fields and now reduce to norm-one elements of $\mathbf F_{q^2}$. Apply the rational BV–BT and fixed-unit norm bounds from the short-pair supplement for this enlarged fixed ray. For every allowed $\theta>1/2$ in its range, one retains $\gg X/\log X$ primes in groups of size $\ge X^\delta$ sharing a prime $p>X^\theta$. Both genuine dyadic ratios (2) have projective angular readings which are units at each such $q$: dividing by two is harmless for the original odd $p$, even if the unsquared ratios were defined in a larger old field, since (2) identifies them up to a sign with the real quadratic numbers in (1) or their inverses. The term “angular reading” here applies to the nonzero residue in $\mathbf F_{q^2}^\times/\mathbf F_q^\times$. It is not an evaluation of $D\log g_d$ on the new torsion grids. For the latter the original signed mixed sum and its prescribed differential are still required.

**The same odd nodes in the original differential.** Every complete pair of angular weights can also be retained in the elliptic calculation. Use the invariant derivation $D=d/dz$ dual to $\omega_d=dx/(2y)$, put $X=x^2/d^2$ on $E_d$ and let $C_0=(0,0)$. The quotient $E_d/\mu_4$ has coordinate $X$. For any odd torsion point $T\ne O$ of the support and $A_T=X(T)$,
$$
 \prod_{u\in\mu_4}x(Z+uT)
   =d^4\left(\frac{A_T X(Z)-1}{X(Z)-A_T}\right)^2.           \tag{7}
$$
Indeed the poles on the quotient are at $A_T$ and the zeros at $X(C_0-T)=1/A_T$, all twice. The value at $Z=O$ is $x(T)^4=d^4 A_T^2$, fixing the scalar. The old/new support consists of the sums $T=T_t+P+Q$ in the original markings with coefficient $w(T)=\chi_d(\mathrm Nt)J_s(P)J_\ell(Q)$. Use integer lifts constant on projective classes, hence on $\mu_4$ orbits. The orders of the three components are coprime, and primitive odd points avoid $X=0,1,-1,\infty$ also on good reduction at all study primes outside the conductors. The old character has zero mass. Define $F_{\rm mix}(Z)=\prod_T x(Z+T)^{w(T)}$. The native identity $g_d^2=c_g F_d(\,\cdot+P_2)^{-\chi_d(2)}$, differentiated before translating through all $P,Q$, gives the intrinsic unscaled $D\log g_d$ reading $-\chi_d(2)D\log F_{\rm mix}(P_2)/2$.

The duplication formula $x(2P)=(x(P)^2+d^2)^2/(4y(P)^2)$ gives $X(P_2)=-1$ since $2P_2=C_0$. Using (7) orbit by orbit, with $X'(P_2)=4x(P_2)y(P_2)/d^2$, yields
$$
 F_{\rm mix}(O)=\prod_{T/\mu_4}A_T^{2 w(T)},\qquad
 F_{\rm mix}(P_2)=1,\qquad
 -\frac{\chi_d(2)}2 D\log F_{\rm mix}(P_2)=
      -\chi_d(2)X'(P_2)\sum_{T/\mu_4}w(T)\frac{1-A_T}{1+A_T}. \tag{8}
$$
Here $T/\mu_4$ denotes one representative per orbit. Formula (8) may be used before restoring any fixed scaling of the weight-one reading. With both new levels absent its multiplicative entry is the full old Pell value and its differential entry is the old zero at the origin. Thus the native rational map retains all three odd components in the signed sum, while a nonzero multiplicative reading alone does not fix its differential at the dyadic mark.


## Attribution and the one-prime ray boundary

The genus-character factorization and its conversion to powers of real quadratic units are classical. See D. Zagier, *A Kronecker limit formula for real quadratic fields*, Math. Ann. 213 (1975), 153–184, §9, especially (9.2)–(9.4), [author PDF](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01343950/KroneckerLimit.pdf). The Green calculation above is a proof for the full torsion divisor and native dyadic marking used here, including the factor at 2, the class numbers and the exponents 32 and 192. The underlying genus-to-unit method is not claimed as new. The original common Robert source is R160, the physical two-angle marking is R57.12, and the native dyadic comparison is R57.24; the all-order angular kernel is R102. These registered inputs are retained. The inspected earlier Pell references in the mother topic concern different fields and divisors.

The short ray above must not be substituted for the weak ray in R57.35. At a prime $q$ inert in both $\mathbf Q(i)$ and $k_d=\mathbf Q(\sqrt{-d})$, one instead has $(d/q)=+1$. Indeed $(-1/q)=-1$ and $(-d/q)=-1$. Thus the two values in (1), and by (2) the native dyadic ratio up to its harmless sign, are units in $\mathbf Q_q$ under either embedding of the real quadratic field. If $m=p^a\mid q+1$ with $p$ odd, then $\gcd(m,q(q-1))=1$. Raising to the $m$th power is an automorphism of $\mathbf Z_q^\times$: it is an automorphism of its finite residue-unit group and of the pro-$q$ principal-unit group. Each such constant therefore has its unique $m$th root in $\mathbf Q_q^\times$. Its local Kummer class and its projective $p$-angle at $q$ are zero.

This also identifies the effect of changing a CM torsor trivialization by one of these constants. Choose its root already in $\mathbf Q_q$. The Frobenius-square gluing difference of that root is zero. Replacing the root by another multiplies it by $\mu_m$, on which Frobenius-square acts trivially since $q^2=1\bmod m$. The gluing difference remains zero. Thus the nontrivial characteristic-zero unit cannot itself provide the R57.35 singular detection on this weak ray.

Conversely, the short unit ray here has $(d/q)=-1$ and $(-d/q)=+1$, so $q$ splits in $k_d$. It lacks the local optimal embedding of $k_d$ into the division quaternion algebra used for the one-prime class in R57.35. This ray distinction does not rule out a new point-dependent comparison; it prevents treating the fixed old dyadic constant as that comparison. The same-node differential in (8) is likewise an explicit formula for the original signed reading, not a proof of its nonvanishing.
