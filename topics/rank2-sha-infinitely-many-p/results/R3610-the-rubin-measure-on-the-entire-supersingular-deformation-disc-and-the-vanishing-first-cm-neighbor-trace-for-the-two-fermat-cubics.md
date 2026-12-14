# R3610 — The Rubin measure on the entire supersingular deformation disc and the vanishing first CM neighbor trace for the two Fermat cubics

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-rubin-measure-on-the-entire-supersingular-deformation-disc-and-the-vanishing-first-cm-neighbor-trace-for-the-two-fermat-cubics.md)。以下保留全部证明正文。

# The Rubin measure on the entire supersingular deformation disc and the vanishing first CM neighbor trace for the two Fermat cubics

Fix $n=19$ or $37$. Let $\xi=\nu_n$ be the original cubic marking of the rational rank-two Fermat curve and $\eta=\nu_n^{-1}$ its rank-zero companion. For every sufficiently large inert prime $\ell$ of $K=\mathbf Q(\omega)$, put $b=(\ell+1)/3$. Use the common old Euler deletions $N=3\cdot19\cdot37$ and the normalized true central values $D_\alpha(h)$ of the [factorial-weight comparison](../notes/2026-12-14-the-factorial-weight-fermat-ratio-at-inert-primes-and-its-first-coefficient-as-a-trace-over-the-actual-cm-isogeny-neighbors.md), where $\alpha=\xi,\eta$. The first inert weight gives
$$
 v_\ell D_\eta(b)=-1,\qquad v_\ell D_\xi(b)\ge1,\qquad
 v_\ell D_\xi(b)=1\ \Longrightarrow\
               \#\Sha(F_n/\mathbf Q)[\ell^\infty]<\infty.             \tag{1}
$$
More intrinsically, the complete sum of the first primitives there, over the distinct actual $\ell$-isogeny neighbors of $j=0$, is **exactly zero**. The second coefficient of the actual high-weight ratio suffices for usual finiteness when it is nonzero. The assertions follow from an identity of bounded Hodge sections on the full supersingular deformation disc. This identity obtains the unramified positive-weight comparison from all finite angular layers with their physical old marking.

## Integral sections and the local torus

Write $y^3=x=j/1728$, $a(y)=P_0(y^3)$ and $b_1(y)=yP_1(y^3)$ with the hypergeometric series in the linked comparison. Use $s_1=b_1/a$ as formal coordinate at the origin. The weight-one Eisenstein rows give
$$
 f_\alpha(y)=a(y)H_\alpha(y^3)
           =\sum_{h\ge0}D_\alpha(h)s_1(y)^{3h}.                       \tag{2}
$$
Although $a$ need not be bounded, $H_\alpha(y^3)$ is bounded integral on the entire residual disc. The algebraic series integrality away from a fixed finite set is proved in the [complete fixed-level construction](../notes/2026-12-14-the-complete-fermat-central-value-tables-on-one-weight-one-modular-curve-and-their-common-cuspidal-quadratic-relations.md).

Here the Hodge normalization in (2) can be taken without a varying gauge. On the family $g_2=3y,\ g_3=\sqrt{y^3-1}$ take the Weierstrass differential. If $P(\tau)$ is its first lattice period, the constant discriminant gives $P^{12}\propto\Delta(\tau)$ and $y\propto E_4/\Delta^{1/3}$. Ramanujan's derivative of this last expression gives $dy/d\tau\propto E_6/\Delta^{1/3}\propto\sqrt{1-y^3}P^2$. By the Schwarz Wronskian, applied to $(\tau-\omega)/(\tau-\bar\omega)$, it follows that
$$
               a\propto(\tau-\bar\omega)P,\qquad
               b_1\propto(\tau-\omega)P .
$$
Thus $a,b_1$ are the two horizontal CM coordinates of the algebraic Hodge vector itself. The two initial eigenvectors may be scaled by fixing $a(0)=1$, $b_1'(0)=1$. Comparison of the formal Gauss–Manin equations gives the same horizontal coordinates at $\ell$. In particular $H_\alpha$ is, up to a common constant, the weight-one row evaluated in the algebraic differential: $E_\alpha/P$ has precisely this normalization by (2).

Use the torus $\mathcal T=\mathcal O_{K,\ell}^{\times}/\mathbf Z_\ell^\times$ acting on the universal deformation of the height-two formal group with identified special fiber. Its scalar subgroup before this quotient acts trivially on the base because scalar units lift on every deformation. Write $\Delta$ for its subgroup of order $\ell+1$ and $\Gamma$ for the pro-$\ell$ part. The coarse global torus also quotients by the image of $\mu_6$, of order three; the rows in (2) factor through the coarse action when averaged or evaluated on the CM orbit. The fine disc and its integral Hodge line may be used throughout. A level frame of order prime to $\ell$ extends uniquely from its chosen reduction. The universal deformation and its group action in this description follow from the Serre–Tate equivalence. [Goren–Kassaei, §§5.6–5.8](https://arxiv.org/pdf/1711.00269)

On the horizontal eigenspaces the torus acts diagonally; its ratio character is denoted $\rho$, so $s_1(g y)=\rho(g)s_1(y)$. This convention specifies the action independently of the choice of contravariant Dieudonné coordinates; reversing the entire Artin convention replaces $\rho$ and the group parameters by their inverses. The ratio on units is $t/\bar t$ or its inverse. It has exact order $\ell+1$ on $\Delta$, and $v_\ell(\rho(\gamma)-1)=1$ for a generator $\gamma$ of $\Gamma$, since the difference of the two embeddings is a unit map on the anti-invariant Lie line for odd $\ell$.

Crucially $a(gy)/a(y)$ extends to an integral unit in the completed deformation ring. Indeed the action on the universal formal group comes with an isomorphism after changing the special-fiber identification, giving an integral invertible multiplier on its line of invariant differentials. In the horizontal rational frame its action on the first CM component is multiplication by an embedding of the torus representative, also a unit. Comparing this component on the two sides gives the asserted quotient. Its value is independent of the scalar representative, as is clear either from the ratio or from the two compensating unit actions. This argument extends across the zeros of $a$. For a bounded measure $\mu$ on $\Gamma$ set $(\mu*f)(y)=\int_\Gamma f(gy)d\mu(g)$, and write $P_\Delta$ for the normalized average of translations by $\Delta$. It follows that
$$
                   a^{-1}P_\Delta(\mu*f_\alpha)
$$
is a bounded section in the integral formal parameter $y$, after clearing any fixed scalar denominator of $\mu$. Indeed its integrand is the unit multiplier just described times $H_\alpha((gy)^3)$. The integral may be taken coefficientwise, or first on each smaller closed disc. The deformation action is continuous in the adic topology and preserves the integral model; hence these integrals are compatible and their coefficients have a uniform valuation bound.

## All Fourier characters of the even conductor orbits

For $m\ge1$ let $T_m=(\mathcal O_K/\ell^m)^\times/(\mathbf Z/\ell^m)^\times$, temporarily before taking the global-unit quotient. For $t\in T_m$ let $L_t$ be the inverse image of $t(\mathbf Z/\ell^m)$ in $\mathcal O_K$. The quotient of the original CM elliptic curve is analytically $\mathbf C/L_t$ in one common lattice scale, with outgoing map given by $\ell^m$. Labels repeat three times on passage to the coarse $j$-invariants. Let $y_{m,t}$ denote a compatible fine lift, allowing its three orbifold charts. For our evaluations only $y_{m,t}^3$ matters.

Suppose $m$ is even. There is one nonzero factor $A_m$, independent of $\alpha$ and $t$, such that
$$
 f_\alpha(y_{m,t})=
 A_m \left.\frac16\sum_{0\ne\lambda\in L_t}
       \frac{c_\alpha(\lambda)}{\lambda|\lambda|^{2s}}\right|_{s=0}.  \tag{3}
$$
As with algebraic CM values, this equality means transfer of the common-period-normalized right side to the chosen $\ell$-adic embedding. Here and below a fixed complex CM period may be included in $A_m$. We give the marking and linear period checks.

On the fine target use the residual identification in which the reduction of the quotient is relative Frobenius to the power $m$, followed by the fixed identification of the Frobenius twist. This is possible because a cyclic $\ell^m$-quotient factors through $m$ successive $\ell$-quotients, each reducing to relative Frobenius. On our supersingular curve over $\mathbf F_\ell$ the even power is the scalar $(-\ell)^{m/2}$ since $a_\ell=0$. Changing the final identification by a CM unit changes the charts together. In the rational horizontal Dieudonné module this actual lifted isogeny acts by the indicated scalar; the universal extension comparison is functorial for isogenies. Consequently, in the Weierstrass gauge, the pullback of the target Hodge vector to the original Hodge line is $(-\ell)^{m/2}a(y_{m,t})$ times the original differential. This also gives $b_1(y_{m,t})=0$ and $a(y_{m,t})\ne0$. It is the linear version of the period comparison at the CM neighbors. [Hopkins–Gross, Theorem 1 and its horizontal construction](https://arxiv.org/pdf/math/9401220)

The weight-one value in the target differential normalized to pull back to the original one is therefore $(-\ell)^{m/2}a(y_{m,t})H_\alpha(y_{m,t}^3)$ up to the common original scale. In the analytic lattice model the normalized target differential is $dz/\ell^m$, giving the other common factor $\ell^m$ relative to $dz$. For a prime-to-$\ell$ full frame use the lift of its fixed reduction on the target. Transport by the outgoing isogeny acts there by the integer $(-\ell)^{m/2}$. Equivalently use the old labels lifted by the inclusion $L_t\subset\mathcal O_K$, with the two old frames differing by a rational scalar invertible modulo $N$. Such a scalar multiplies the finite tests $c_\alpha$ by the same quadratic sign for all rows. An automorphism of the target changes the geometric differential and the marking together; on the coarse $x$-row their unit factors compensate. These comparisons give precisely one factor $A_m$ for the whole table. They require the attached old marking in (3), not an independent old marking chosen at each root.

For even $m$ the torus action sends the evaluation at $L_t$ to that at $L_{gt}$, with the convention that a CM unit acts on the cyclic subgroup by multiplication. Indeed $g$ lifts as a unit on the original canonical formal group, carrying the quotient by a subgroup onto the quotient by its $g$-translate. Its induced identification on the target special fiber is conjugation of $g$ by Frobenius to the power $m$, unchanged for even $m$. The prime-to-$\ell$ frame is the fixed lift just described. This proves the needed permutation on the coarse points even for local units with no globally invertible algebraic representative. Alternatively approximate a local unit by integral CM endomorphisms of degree prime to $\ell$ with old marking fixed modulo $N$ and use continuity and the finite quotient $T_m$.

For a pure wild character $\chi$ of $T_m$ write $c$ for the least conductor exponent, and $c=0$ for the trivial character. Use the ideal reciprocity labeling in which the Hecke character associated to $\chi$ on a principal ideal prime to $\ell$ has value $\chi([\lambda])$. This convention fixes the identification of $\Gamma$ with the wild anticyclotomic Galois group, using inverse local reciprocity if necessary. The finite test satisfies $c_\alpha(\lambda)/\lambda=\overline{D\alpha((\lambda))}/N(\lambda)$ on old units in the standard lattice scale. From (3),
$$
 \sum_{t\in T_m}\chi(t)f_\alpha(y_{m,t})
   =A_m L_{\ell N}(\overline{D\alpha}\,\chi,1)
       \quad(c=0\ {\rm or}\ c>0\ {\rm even});                         \tag{4}
$$
for odd $c$ the left side vanishes. To verify this at a nontrivial character write $\lambda=\ell^d\beta$ with $\beta$ a local unit. For $d<m$ the containing lines have label $[\beta]\bmod T_{m-d}$ and there are $\ell^d$ of them. Their character sum is zero unless $c\le m-d$. The factor $\ell^d$ cancels $1/\ell^d$ from the weight, and $c_\alpha(\ell^d\beta)=(-1)^dc_\alpha(\beta)$ at this inert prime. Thus the whole multiplier is $\sum_{d=0}^{m-c}(-1)^d$. For $d\ge m$ all labels occur and a nontrivial character sums to zero. At the trivial character the initial sum over $d<m$ is zero for even $m$. The remaining geometric factor is $|T_m|(-1/\ell)^m/(1+1/\ell)=1$. These manipulations hold by continuation of the convergent Hecke series: the extra terms in the finite initial sum are $\ell^{-2ds}$, and the full tail is a convergent geometric factor at $s=0$. In particular (4) keeps the local deletion at $\ell$ and correctly includes imprimitive characters of every smaller conductor.

## Bounded uniqueness on the supersingular disc

The two twists have the same integral local CM module. In the model $Y^2=X^3-432n^2$ the twisting scalar is a cube root of $n$, which belongs to $\mathbf Z_\ell^\times$ since $\ell\equiv2\bmod3$. The same applies to the inverse cubic twist. Thus one can use the same primitive local positive signed generator $v_+$ under these identifications. Transport of Néron differentials in the degree-one Coates–Wiles homomorphism gives at most a fixed scalar, independent of the character. The complex periods of the two cubics relative to the original period $\Omega_0$ likewise differ by fixed algebraic scalars, units for all sufficiently large $\ell$. At the passive old split factors delete the Euler factors of the primitive Rubin functions by their actual Artin group-ring polynomials. With these harmlessly rescaled bounded measures $\mu_\alpha$ the common convention reads
$$
 \mu_\alpha(\chi^{-1})=
 \frac{L_{\ell N}(\overline{D\alpha}\,\chi,1)}
      {\Omega_0\,\delta_{\chi}(v_+)}
               \qquad(c=0\text{ or }c>0\text{ even}).                 \tag{5}
$$
One may equivalently define the rescalings by transporting the local generator and the chosen invariant differentials first and then multiplying by the original complex period ratio. All the numbers compared implicitly have the ordinary CM algebraic normalizations on the right. The local finite-character periods in (5) are nonzero; their individual valuations are unnecessary. Both curves have root number $+1$. At the trivial character the reference central value is a unit up to the fixed algebraic normalizations for large $\ell$. The proof of BKO Corollary 4.11(i) gives a unit **primitive Rubin function** in this case, including its local trivial-character normalization. The additional passive Euler factors are units at augmentation outside a fixed finite set since the two factors at each old place are nonzero and independent of $\ell$. Thus $\mu_\eta$ is a unit measure for all sufficiently large $\ell$. [Burungale–Kobayashi–Ota, Lemma 3.14, equation (1.5), and proof of Corollary 4.11(i)](https://doi.org/10.1017/S147474802300021X)

On a finite torus orbit the Fourier sum with coefficient $\chi(t)$ of $\mu*f$ equals $\mu(\chi^{-1})$ times that of $f$. This follows by the substitution $t\mapsto gt$ inside the finite sum. The average $P_\Delta$ kills the characters nontrivial on the tame subgroup. Equations (4) and (5) therefore show that the bounded function
$$
 G(y)=a(y)^{-1}P_\Delta\big(\mu_\eta*f_\xi-\mu_\xi*f_\eta\big)(y)     \tag{6}
$$
vanishes at **every** point of every even CM conductor orbit. No division by a vanishing Fourier value is used. Indeed for even minimal conductor, including the trivial character, cross multiplication cancels the same finite-character period and the same level factor. For odd minimal conductor both complete Fourier values vanish already in (4). Inversion on the finite group proves the pointwise assertion and $a$ is nonzero on these points.

We justify uniqueness even though the orbits approach the boundary of the disc. The coarse invariant of $L_t$ has exact order of conductor $\ell^m$: the local multiplier ring of a primitive line lattice is $\mathbf Z_\ell+\ell^m\mathcal O_{K,\ell}$, and the lattice is unchanged elsewhere. The distinct invariants are the ring class orbit of degree $d_m=(\ell+1)\ell^{m-1}/3$ and have positive valuation. Thus on each such orbit there are at least $d_m$ distinct fine parameters with $v_\ell(y)\ge1/(3d_m)$, by integrality in the ring class field and $y^3=j/1728$. Different conductors give disjoint invariants. A nonzero bounded power series on the disc can have nonzero roots of total valuation only bounded above. To see this, remove its finite power of $y$ at zero. On a closed subdisc of radius $r<1$ containing any prescribed finite set of roots, the Gauss norm or the Newton polygon bounds $\sum \log_\ell(r/|y_i|)$ by the logarithm of the ratio of the sup norm to the absolute value of the constant term. Let $r$ tend to one. The bound is uniform over all finite subsets. Here each even orbit contributes at least $1/3$, contradiction. Hence $G=0$ on the entire disc.

Put $\mathcal R_\ell=\mu_\xi/\mu_\eta$ in the bounded Iwasawa algebra, with the rescalings in (5). Since the denominator is a unit, (6) gives
$$
                    P_\Delta f_\xi=\mathcal R_\ell*P_\Delta f_\eta .    \tag{7}
$$
In (2), torus translation multiplies the coefficient at $s_1^{3h}$ by $\rho(g)^{3h}$. Average over $\Delta$ and integrate on a small central disc to conclude
$$
       D_\xi(h)=\mathcal R_\ell(\rho^{3h})D_\eta(h)
                         \qquad((\ell+1)\mid3h).                       \tag{8}
$$
This is an exact same-row, common-period identity, including weights where one should avoid division by a high value. A simultaneous change of Artin convention takes the pullback of the measure under inversion and changes the parameter accordingly.

## Consequences for the true primitive and the usual primary group

Write $\mathcal R_\ell(T)$ using $T=\gamma-1$, and set $e_\ell=\operatorname{ord}_0\mathcal R_\ell$. It is finite, either by Rubin's nonzero characteristic ideal or by (8) and [Greenberg's high-weight nonvanishing at the fixed conductors](../notes/2026-12-14-one-rational-sequence-of-central-value-ratios-converges-to-the-powers-of-the-original-fermat-orders-at-every-retained-prime.md). The integral anticyclotomic main conjecture at the inert prime and the control for the trivial positive-sign character give
$$
 2\le\operatorname{corank}_{\mathcal O_{K,\ell}}
                       \operatorname{Sel}_{\ell^\infty}(F_n/K)
       =\operatorname{corank}_{\mathbf Z_\ell}
                       \operatorname{Sel}_{\ell^\infty}(F_n/\mathbf Q)
       \le e_\ell .                                                     \tag{9}
$$
For the equality, multiplication by $\sqrt{-3}$ interchanges the two conjugation eigenspaces on the full usual Selmer group up to $\ell$-units, and restriction and corestriction identify the positive one with the usual rational group. The lower bound uses the original independent rational points. The passive Euler factors and the reference are units at augmentation. [Burungale–Kobayashi–Ota, Theorems 6.1 and 6.2](https://doi.org/10.4007/annals.2021.194.3.8)

Thus (7) actually puts the whole averaged target in $(\gamma-1)^2$ times the bounded convolution module generated by the averaged reference. A larger usual corank gives the corresponding higher power. For $z_\ell=\rho(\gamma)^{\ell+1}-1$, $v_\ell(z_\ell)=1$. The [inert high-to-low congruence (6)](../notes/2026-12-14-the-inert-denominators-of-the-original-fermat-coefficient-test-and-a-common-congruence-between-high-and-low-central-values.md) at $h=b$ gives
$$
       \ell D_\eta(b)\equiv w_\ell D_\eta(0)\pmod\ell,\qquad
                      w_\ell=\ell[x^b]P_0\in\mathbf Z_\ell^\times .
$$
The denominator constant is a unit for large $\ell$. Equations (8) and (9) give $v_\ell D_\xi(b)\ge e_\ell-1$. If it is one, then $e_\ell=2$ and the Kummer exact sequence gives (1), since a cofinitely generated primary group of corank zero is finite.

Take the formal series $\mathcal F_{\alpha,\ell,0}(R)$ of the factorial-weight calculation. The common high binomial multiplier cancels in (8), and along $r=\ell^j$ that calculation gives its arbitrary-order Taylor asymptotic. The denominator has constant $D_\eta(0)\ne0$. Therefore its formal quotient in fact satisfies
$$
 \frac{\mathcal F_{\xi,\ell,0}(R)}{\mathcal F_{\eta,\ell,0}(R)}
       =\mathcal R_\ell\big((1+z_\ell)^R-1\big)                         \tag{10}
$$
as a formal series; the right side is analytic near zero. Indeed for any degree the asymptotic error is $O$ in valuation by $(d+1)j-O_d(1)$ on $r=\ell^j$, and (8) gives the exact analytic values there. A first unequal Taylor coefficient would contradict these bounds. Since $e_\ell\ge2$, the numerator's linear coefficient vanishes. In the notation and normalization of the [complete first-conductor trace](../notes/2026-12-14-the-factorial-weight-fermat-ratio-at-inert-primes-and-its-first-coefficient-as-a-trace-over-the-actual-cm-isogeny-neighbors.md), this proves
$$
              \sum_{j(E'):\ E_0\to E'\ {\rm cyclic\ degree}\ \ell}
                       I_\xi\big(j(E')/(1728\pi)\big)=0,               \tag{11}
$$
where each distinct coarse invariant occurs once and $\pi^b=\ell$. In particular (11) is an equality in characteristic zero, with the old germ continued in its prescribed residue disc. If $d_2=[R^2]\mathcal F_{\xi,\ell,0}$, then
$$
 d_2=D_\eta(0)\big(\log(1+z_\ell)\big)^2[T^2]\mathcal R_\ell,\qquad
 \frac{d_2}{\ell^2}\equiv\frac{D_\xi(b)}{\ell w_\ell}\pmod\ell.        \tag{12}
$$
The second formula follows from $D_\xi(b)=D_\eta(b)\mathcal R_\ell(z_\ell)$, using $\log(1+z_\ell)\equiv z_\ell\bmod\ell^2$. Nonvanishing of $d_2$ itself suffices by (9), including when its first displayed residue vanishes.

Finally, for every fixed positive integer $t$ the rational numbers $A_n(6t j!)/A_n(6j!)$ tend to $t^{e_\ell}$ at each sufficiently large inert $\ell$. In (8) the arguments are $(1+z_\ell)^r-1$, with $br=2j!$, and their ratio for $tr$ and $r$ tends to $t$. The reference high values do not cancel individually in this formulation: (8) is applied to the **same-weight quotient** of target and companion at each weight. The common $\kappa^{3h}$ cancels there. The passive Euler restoring factors at $6tj!$ and $6j!$ tend to the same nonzero local limits, so their quotient tends to one, as shown in the factorial-weight calculation. The split-prime comparison gives the corresponding ordinary powers. Thus the same rational sequence reads the original signed order at both types of sufficiently large good prime.

The earlier [inert CM period and Selmer comparison](R303-jzero-inert-full-selmer-period-comparison-and-central-criterion.md) gives full-weight valuation comparisons for its different curve via Kato classes and earlier explicit theta squares. Here the bounded convolution identity (7) on the genuine Fermat deformation disc gives the value comparison with its physical finite-character normalization, forces the complete CM trace (11), and gives (12) for these two fixed curves. The proof has not established $d_2\ne0$ at infinitely many primes.
