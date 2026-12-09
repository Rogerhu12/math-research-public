# The actual own-prime type character on torsion cross-ratios

**Status.** Proved under the full-image and original nonquadratic own-prime hypotheses below. This excludes the stated geometric units as a source of a nonzero type value; it does not exclude the original exceptional curve.

Assume $p>37$, that the actual residual image of $E/\mathbf Q$ is the **full** nonsplit Cartan normalizer, and that the own-prime place is in one of the potentially supersingular nonquadratic types $e=3,4,6$ of [R1743](R1743-original-finite-Honda-Cartan-depth-and-exact-j-divisibility.md). Suppose at least one Cartan level is attained. Let $F$ be the actual projective residual field, $L=\mathbf Q(E[p])$, $W$ the anti-Cartan plane, and $\ell_\tau$ the nonzero local line in [the virtual-unit criterion](R2119-a-virtual-unit-test-for-one-further-literal-own-prime-depth.md). For four nonzero $p$-torsion points whose images in $E/\{\pm1\}$ are pairwise distinct write $U$ for any cross-ratio of their $x$-coordinates. Then **every $W$-projection of these cross-ratios, their Galois translates and their multiplicative combinations has zero evaluation under $\ell_\tau$**. Scalar norms give the same assertion in $F$. This is a local calculation independent of global reciprocity or the actual presence of any global unit relation. If the true local depth $\nu$ of R1743 is at least two the projected classes are themselves local $p$-th powers. The vanishing in depth one concerns the specified type functional. The global integrality and the conditions at any auxiliary pole set needed to put a particular element in the virtual-unit test are separate.

Use $v(p)=1$, $N=p^2-1$, $s=1/N$. Over the fixed tame good-reduction extension write the short equation as $y^2=x^3+ax+b$. For $e=3,6$ delete the small coefficient $a$; for $e=4$ delete $b$; denote the resulting good CM equation by $E_0$. Write $D=\nu+\theta$ for the valuation of the deleted coefficient, with $\theta=1/3,2/3$ in the first case and $\theta=1/2$ in the second. Indeed the good $j$ or $j-1728$ has valuation $3v(a)$ or $2v(b)$, while the original minimal discriminant exponents are $2,4,8,10$ or $3,9$, respectively. The retained coefficient is a $\mathbf Q_p$-unit: its scaling exponent is respectively half or one third of the original minimal discriminant exponent. The deleted coefficient is a rational number times an integral power of the fixed tame root of $-p$. These descriptions include arbitrary rational unit parts.

Take $K=\mathbf Q_{p^2}$. The good $E_0$ is defined over $\mathbf Q_p$; its special fibre has trace zero and its squared Frobenius is $[-p]$. Hence its formal group over $\mathcal O_K$ is Lubin--Tate for the uniformizer $-p$: its $[-p]$-series reduces to $Z^{p^2}$. We may use the strictly isomorphic coordinate for which that series is $Z^{p^2}-pZ$. Put $M=K(\pi)$, $\pi^N=p$. All good CM $p$-torsion parameters in the new coordinate are $[z]\pi$ for $z\in\mathbf F_{p^2}$; brackets on nonzero $z$ denote the Teichmüller lift. This follows also by the linear Teichmüller action commuting with $Z^{p^2}-pZ$. The original tame good field lies in $M$: $e$ divides $p+1$, $2e\mid N$, and the necessary $e$-th root of $-1$ lies in $K$. The scaled deleted coefficient of valuation $D$ is thus a $K$-unit times $\pi^{ND}$. We will sometimes use the same statement for this coefficient divided by $p$.

## Matching torsion and the CM term

Write $T$ for an integral good formal parameter. All nonzero CM $p$-points have valuation $s$, and any two distinct such points have parameter difference of valuation $s$. The difference of the two $[p]$-series is in $\mathfrak m^{D} T^2\mathcal O[[T]]$, where superscripts in normalized valuation mean elements of at least that valuation. Through degrees less than $p$ the difference is in $p\mathfrak m^{D}T^2\mathcal O[[T]]$: the formal logarithm and inverse through these degrees are integral over the universal short coefficient ring localized at $p$, and $[p]=\log^{-1}(p\log)$. Consequently $v([p]_E(T_0))\ge D+p s$ at every CM $p$-point $T_0$. On the disk $v>1/(p-1)$ the formal logarithm and exponential are inverse isometries. Since $D+p s>1+1/(p-1)$, subtracting the unique deep $[p]$-preimage of $[p]_E(T_0)$ matches $P_0\in E_0[p]$ to $P\in E[p]$ with

$$
                      v(T(P)-T(P_0))\ \ge D-1+p s.                  \tag{1}

$$
The match is unique at distance $>s$. Formal addition agrees modulo $\mathfrak m^D$ in the two equations, so the match respects addition and is equivariant under the good-field Galois action. For the original tame descent one uses the same short-equation scaling on both curves; every descent map multiplies $T=-x/y$ by the same unit and preserves the matching disk. The original $p$-torsion over the local field is thus available over $M$. The identification carries the actual residual Cartan to the good CM Cartan: the actual inertia has projective order greater than two by R1743's local image formula, descends into that Cartan on the CM model, and specifies the nonsplit Cartan uniquely. Twisting the good model back contributes only its CM automorphisms, which preserve the same Cartan.

On each good model $x=T^{-2}(1+\cdots)$ with integral coefficients. At $P_0\ne\pm Q_0$ the leading residues of $T(P_0)^2,T(Q_0)^2$ differ, so $v(x(P_0)-x(Q_0))=-2s$. Varying the equation and matching points by (1) gives, for every ordered label tuple,

$$
                 v(U_E/U_0-1)\ \ge D-1+(p-1)s.                    \tag{2}

$$
Every geometric CM automorphism of order $e$ acts on the Kummer line by one projective transformation. Thus the function of marked labels $U_0$ is invariant under simultaneous multiplication by $\mu_e$. This subgroup belongs to the **global full** Cartan, and its character on both Teichmüller weight lines $z^{\pm(p-1)}$ of $W$ is nontrivial. Consequently the CM marked values have identically zero $W$-projection, even if the local descent inertia has index three. Equivalently one averages over all global Cartan markings and sums over $\mu_e$ first; one does not assume the global averaging elements fix the chosen local place.

When $\nu\ge2$, the lower bound in (2) is strictly greater than $p/(p-1)$, so the ratio for each tuple is a $p$-th power in $M$ by logarithm and exponential. Projection kills the CM term. Restriction of Kummer classes to $M$ from the completions in $F$ and $L$ is injective since all the extensions involved have prime-to-$p$ degree. This proves the local-power assertion.

## Ramification of the line in depth one

Take $\nu=1$. The local first anti-Cartan class on $E[p^2]$ is then nonzero by R1743. It spans precisely the character line $\ell_\tau$, by [the type-tangent theorem](R2119-the-own-prime-type-tangent-recovers-the-actual-first-exit.md). We evaluate that actual line up to its harmless nonzero scalar. Use matching as in (1). Regard the coordinate of $P_0$ also as a point for $E$, and set $Y_P=P-_E P_0$. Its valuation is at least $\theta+p s$.

Here is a description of the restricted first cocycle over $M$. Choose a basis of CM $p$-points $P_0$ and lifts $R_0\in E_0[p^2]$ with $pR_0=P_0$. In the $E$-law the difference of $pR_0$ from the same coordinate $P_0$ has valuation at least $D$. The logarithm argument corrects $R_0$ inside $M(R_0)$ by a parameter of valuation at least $D-1>s$, yielding $R'_0$ with $[p]_E R'_0=P_0$. If $g\in G_M$, the increment $gR'_0-_E R'_0$ is the $E[p]$-point matching $gR_0-_{E_0}R_0$: both increments agree at distance $>s$, using the integral addition laws. Thus these increments contribute the good CM Cartan matrix to the action on the chosen basis. Actual lifts of $P$ are $R'_0+_E Q$ where $[p]_E Q=Y_P$. The remaining increments are the Kummer translations of $Y_P$, one for each basis element, followed by projection to $W$. For this Kummer calculation we may even use $[p]_{E_0}Q_0=Y_P$ (same coordinate for its right side): at $Q_0$ the two series differ by valuation at least $D$; correcting by the logarithm over $M(Q_0)$ again matches the increments on $p$-torsion. All these comparisons are of actual lifts in the indicated fields.

For any such $Y$, the Kummer extension of $M$ has group a subgroup of $E_0[p]$. If $v(Y)<p^2s$ then $v(Q_0)=v(Y)/p^2$, by the Weierstrass product for the $[p]$-series with its $p^2$ simple roots of valuations $s$ except zero. At equality $v(Q_0)\ge s$; above it one can choose the unique root of valuation $>s$, defined over $M$. In any nontrivial translation $v(gQ_0-Q_0)=s$, by the integral formal group law. If $M'/M$ is this Galois extension, write $e'\le p^2$ for its ramification index. In its inertia subgroup $i(g)-1\le v_{M'}(gQ_0-Q_0)-v_{M'}(Q_0)$, using the discrete normalized valuation on $M'$. Indeed the displacement of any nonzero field element divided by itself has valuation at least $i(g)-1$, by writing it as a uniformizer power times a unit. Hence all positive upper breaks, which are bounded by the largest lower break, divided by $N=e(M/\mathbf Q_p)$ are at most

$$
                        B_\theta=1-\theta-(p-1)s .                  \tag{3}

$$
Indeed $p^2s-(\theta+p s)=1-\theta-(p-1)s$. At equality $v(Q_0)=s$ there is no positive break. The same bound holds for the compositum of the torsors in the upper numbering. Local reciprocity therefore kills every multiplicative unit of depth $v(u-1)>B_\theta$ in the restricted anti-Cartan class. When $\theta\ge1/2$, (2) is strictly deeper than (3), proving the asserted zero. For $\theta=1/3$ a shallower piece has to be evaluated.

## The last shallow weight

Now $e=3$ or $6$, $E_0:y^2=x^3+b$, $p=5\bmod6$, and $d=N/3$. Write $a/p=c\pi^d$ with $c\in\mathcal O_K^\times$, and put $j_0=d+p-1$, where $j_0$ is a unit-filtration exponent. In a good odd parameter $w=x^{-1/2}$ with compatible sign, the formal logarithm has derivative

$$
             (1+a w^4+b w^6)^{-1/2}.

$$
Thus $w=H(Z)$ on the CM model for an invertible integral series $H\in Z\mathcal O_K[[Z]]$, with unit linear coefficient; a common invariant differential scaling by a $K$-unit in a change of coordinate has no effect below. At $P_0$ one has $Z=[z]\pi$, and $\log_0(P_0)=0$. To the precision $v\le1$, the CM logarithm of the Kummer input is

$$
       l_0(Y_P)=-\log_E(P_0)
           \equiv (a/p)\sum_{\substack{m\ge p\\p\mid m}} A_{m,z}\pi^m.       \tag{4}

$$
Congruences “to $v\le c_0$” mean error of valuation strictly greater than $c_0$. The coefficients in (4) are integral in $K$. To check (4), the difference between $l_0(Y_P)$ and $\log_E(Y_P)$, with corresponding invariant differential or an overall $K$-unit, has valuation $>1$ since $v(Y_P)\ge\theta+ps$ and the two differential series agree modulo $a$. Also $\log_E(Y_P)=-\log_E(P_0)$ in the $E$-law. The linear-in-$a$ part of $\log_E(P_0)-\log_0(P_0)$ is

$$
   -\frac{a}{2}\int_0^{H([z]\pi)} w^4(1+b w^6)^{-3/2}\,dw.

$$
Its possible denominators are $n=5+6k$. Terms with $p\nmid n$ have valuation $>1$. For $p\mid n,\ p^2\nmid n$, substitution of $H(Z)^n$ modulo $p$ gives powers of degree divisible by $p$; the discarded $p$-multiple has valuation $>1$ after the factor $a/p$. When $p^2\mid n$, the smallest possible $n$ is at least $5p^2$ for $v_p(n)=2$, and $n\ge p^{v_p(n)}$ suffices for higher exponents. Terms of degree at least two in $a$ are also of valuation $>1$: before the denominator they have valuation at least $2(1+\theta)+n/N$, and one subtracts $v_p(n)$. These estimates hold uniformly over all labels. In particular the right side before substituting $Z=[z]\pi$ is a single series with integral coefficients, beginning in degree $p$, times $a/p$, up to the stated precision. The same calculation works with any finite truncation at that precision.

For any marked cross-ratio tuple the first variation of its multiplicative logarithm, relative to its CM value, is

$$
                  \log(U_E/U_0)=(a/p)\,G(\pi)
                          \quad\text{to }v\le B_\theta,\qquad
                  G(Z)\in Z^{p-1}\mathcal O_K[[Z]].                 \tag{5}

$$
Simultaneously rotating the labels by $r\in\mathbf F_{p^2}^\times$ substitutes $[r]Z$ for $Z$ in this **same** series. Here are the precision details. In the disk at $P_0$, addition of $Y_P$ changes $w(P_0)$ to first order by $Y_P$ times the inverse CM invariant-differential coefficient at $w(P_0)$; replacing the $E$ coefficient by that CM coefficient introduces an error divisible by $aY_P$. The integral group law contributes higher terms of valuation at least $2v(Y_P)$, and $Y_P$ equals its logarithm to this precision (the denominators of the formal log are bounded termwise by the degree). At $x=w^{-2}$ and its pairwise differences, this linear relative variation loses at most $s$: $w(P_0)=[z]\pi$ times a unit series and $x(P_0)-x(Q_0)$ is $\pi^{-2}$ times a unit series for distinct Kummer labels. All nonlinear relative terms have valuation at least $2(\theta+(p-1)s)>B_\theta$. The error of (4) remains deeper than $B_\theta$ after this loss. This proves (5), including the lower degree $p-1$ and the assertion about simultaneous rotation. It uses only ratios in which every denominator has distinct Kummer labels.

The full Cartan projector onto the two $W$-weights retains only exponents $m=\pm(p-1)\bmod N$ from $G$. This is ordinary Teichmüller orthogonality applied to all the evaluations $G([r]\pi)$. Its coefficients (the sums of conjugate Teichmüller characters divided by $N$) belong to $\mathbf Z_p$, and on the deep units one may apply them to the convergent multiplicative logarithm. The CM term already vanishes under this projector. In our range only $m=p-1$ remains, since $\theta+(N-(p-1))/N>B_\theta$. Therefore modulo units annihilated in (3) the projected unit is

$$
                            1+C\pi^{j_0},\qquad C\in\mathcal O_K .             \tag{6}

$$
Replacing the exponential by its linear term is legitimate because $2j_0/N>B_\theta$. The same holds for any sum of translated projections. The $W$-projector on this full Cartan is also the isotypic projector on the full normalizer, since the two nontrivial weights are conjugate and distinct.

We now use the finite-level Lubin--Tate formula, including its unit derivative. In Jorge Flórez, *Explicit reciprocity laws for higher local fields*, J. Number Theory 213 (2020), 400--444, [Theorem 5.5.1, §§2.1–2.2 and Definition 5.4.1](https://arxiv.org/pdf/1705.10433), specialize to a one-dimensional local field, $K=\mathbf Q_{p^2}$, uniformizer $-p$, $f(Z)=Z^{p^2}-pZ$, $n=1,\ M=K(\pi)$. For the unit $u=1+C\pi^{j_0}$ the Kummer value on $Y_P$ is given in $E_0[p]$ by the trace modulo $p$ to $K$ of

$$
             \frac{l_0(Y_P)}{-p\,l_f'(\pi)}
                  \frac{j_0 C \pi^{j_0-1}}{1+C\pi^{j_0}}.                   \tag{7}

$$
Here $l_0(Y_P)$ is the logarithm in the transferred LT coordinate, up to the fixed $K$-unit already allowed. In dimension one the derivative in the theorem is differentiation with respect to the uniformizer $\pi$; the representative of our unit has integral coefficients and is already a polynomial of degree $<N$. The lift of the logarithmic derivative agrees with the original derivative on units (loc. cit., §5.4, equation (60)). Its ambiguity pairs trivially in the theorem. The required input depth is at most two in the discrete valuation $v_M$; (4) gives $v_M(Y_P)\ge d+p$. Also $l_f'(\pi)$ is a $K$-unit: integrality follows from the invariant differential, and invariance under $\pi\mapsto[r]\pi$ from $l_f([r]Z)=[r]l_f(Z)$.

In (7), terms from the nonconstant part of $1/(1+C\pi^{j_0})$ vanish modulo $p$. Their valuations before division by $p$ are at least $(d+p+2j_0-1)/N>1$; the trace of an element of strictly positive valuation is in $p\mathcal O_K$. The error of (4) is harmless for the same reason. For the remaining summands the exponent before division by $p$ is

$$
                      d+m+j_0-1=2d+m+p-2 .

$$
The trace of $\pi^k$ is zero unless $N\mid k$. Only $k=N$ could contribute modulo $p$, since $k>0$, and then one would need $m=d-p+2$. But $p\mid m$ in (4) while $3(d-p+2)=p^2-3p+5$ is nonzero modulo $p$. This proves vanishing in (7) for every actual basis column, and hence for the complete anti-Cartan projection of the type character. Passing from $M$ to the local completion of $F$ multiplies a local Artin evaluation on elements of that completion by the prime-to-$p$ extension degree. All normed and projected assertions therefore descend.


## Consequence for neighboring discriminants

For a line $H\subset E[p]$ let $v_H$ be the ratio of the discriminant of $E/H$ to that of $E$, using the differential on $E/H$ whose pullback is the differential on $E$. It is independent of the choice of that differential. The $W$-part of the classes of these projective neighbors is generated by the $W$-parts of scalar norms of cross-ratios. We record the argument also in residue characteristic $p$; it does not divide a Kummer class by $p$.

Write $[X]$ for the line generated by a nonzero point in the permutation basis on $\mathbf P(E[p])$, and put $b(P,Q)=[P+Q]+[P-Q]$. For $U=(x_P-x_Q)(x_R-x_S)/((x_P-x_R)(x_Q-x_S))$, the exponents of the $v_H$ in the twelfth power of the central norm of $U$ are

$$
                         b(P,Q)+b(R,S)-b(P,R)-b(Q,S) .                \tag{8}

$$
This identity is taken modulo roots of unity, which have zero $W$-component. For completeness the complex sigma identity
$\wp(P)-\wp(Q)=-\sigma(P+Q)\sigma(P-Q)/(\sigma(P)^2\sigma(Q)^2)$
gives the corresponding expression in Siegel functions: the exponential correction defining the Klein form cancels by its quadratic law, and the common weight factor cancels in the cross-ratio. Replacing representative pairs by congruent labels contributes roots of unity. For the standard line generated by $1/p$, the product of $g_{(0,a/p)}$ over $a=1,\ldots,p-1$, raised to the twelfth power, is

$$
           p^{12}\Delta(p\tau)/\Delta(\tau)

$$
up to a root of unity, by the product formula and $\prod_{a=1}^{p-1}(1-\zeta_p^a)=p$. This is exactly the discriminant ratio for the enlarged lattice, since $p(\Lambda+\mathbf Z/p)=p\tau\mathbf Z+\mathbf Z$ for $\Lambda=\tau\mathbf Z+\mathbf Z$. Modular change of marking gives the same identity up to roots of unity on every line. Applying it to the sigma factors gives (8), as the singleton terms cancel. Both sides are algebraic after evaluating their ratio on $E$; the root of unity belongs to $L$. The $p$-primary roots in this prime-to-$p$ Galois field have order at most $p$ and character $\det$, distinct from $W$. These observations prove (8) on actual Kummer classes.

Over $\mathbf F_{p^2}$ the $W$-weights have multiplicity one in the permutation module: the Cartan acts regularly on the $p+1$ lines through its quotient by scalars. To show (8) generates its $W$-part, evaluate a basis line at $\chi(z)=\bar z/z$, using $E[p]=\mathbf F_{p^2}$. Choose $P=1,Q=z,R=t,S=tz$, where $t\in\mathbf F_p^\times\setminus\{\pm1\}$, $z\notin\mathbf F_p$, $z^2\ne-1$. All four Kummer labels are distinct. The value is $2g-2-2\chi(z)$, where $g=2(1-z\bar z)/(1-z^2)$. The difference $g-1-\chi(z)$ has numerator $(z-\bar z)(1+z^2)$ and denominator $z(1-z^2)$, hence is nonzero. Both conjugate weights appear by rationality. The normalizer span of this one vector contains the whole $W$-summand already in the permutation module, so its image still generates after evaluation on the particular curve, allowing that image itself to vanish.

Consequently these neighbor classes give no nonzero value for the specified own-prime character either. This local statement covers arbitrary true poles. When the quantities are to be used as global virtual units, their original valuation and local-power requirements at shallow poles still apply separately; no additional global admissibility is inferred here.

The calculation determines this particular system of units. It supplies neither a nonzero virtual-unit value for the type line nor an absolute exceptional-prime bound.
