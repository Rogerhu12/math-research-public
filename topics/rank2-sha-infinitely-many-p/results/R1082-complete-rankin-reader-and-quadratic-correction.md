# Rankin pairings on one integral Hecke line and a complete quadratic congruence for the split theta series

**会话核验：2026-11-30。** 接续 [实际高 toric 方向与相位](R1082-actual-high-toric-directions-and-phases.md) 和 [原低/高 mod p² 比较](R1082-low-high-complete-period-mod-p-squared.md)。本条保留原指定 f 的完整投影，付右分母单位及同物理位的平方估值；全空间二次修正非零仍不足以确定这个投影。

Let $I=\mathbf Q(i)$, $L=\mathbf Q(\sqrt{-2})$, $\chi_I=\chi_{-4}$ and $\chi_L=\chi_{-8}$. Use the primes $p\equiv11\bmod56$ of the marked high-weight comparison, away from a fixed finite set. Set $k=p+3$ and $f=\theta(\psi_1^{p+2})\otimes\chi_{274}$, normalized by $a_1=1$. The characters and the two toric extrema are those of the marked high-weight comparison. The conductor of $f$ equals that of the weight-two form $f_0$ of $E_{274}$. Indeed the two Gaussian inducing characters before infinity normalization have the same finite inertia at $2$ since $p+2\equiv1\bmod4$, the same quadratic twist at $137$, and are unramified elsewhere. Write this common level $M=2^a137^2$. In particular $a\ge3$. Let $G_K$ be the fixed holomorphic Eisenstein series of weight one and character $\chi_K$ with coefficients $r_K(n)=\sum_{d\mid n}\chi_K(d)$ and constant $L(0,\chi_K)/2$. For the two fields the constants are $1/4,1/2$, respectively. Use the two cuspidal theta series
$$
 A_L=\sum_{\mathfrak a=(\alpha)}\alpha^{p-1}q^{N\mathfrak a},\qquad
 A_I=\sum_{\mathfrak a=(\alpha)}\alpha^{p+1}q^{N\mathfrak a}.
$$
The sums are over nonzero integral ideals once each. The powers are trivial on all units. The weights are $p,p+2$, respectively.

**1. The two sections and the unfolding.** Let $H_K(z,s)$ be the Eisenstein series at infinity for $\Gamma_0(M)$ of nebentypus $\chi_K$, with summand $\chi_K(d)(cz+d)^{-1}\operatorname{Im}(\gamma z)^s$ on $\Gamma_\infty\backslash\Gamma_0(M)$. Its holomorphic specialization $H_K=H_K(z,0)$ has constant one. At the primitive conductor $d_K=4,8$ this specialization is $G_K/G_K(0)$. For the Fourier expansion and continuation, apply Young, *Explicit calculations with Eisenstein series*, (3.1), (3.3), Proposition 4.1 and (4.3) at spectral parameter $1/2$ with the second character primitive and nontrivial. The second possible constant term vanishes because its indicator requires the second conductor to be one. The positive coefficients are proportional to $r_K(n)$ and the negative coefficients vanish. The constant normalization or the quadratic class number formula gives the displayed specialization.

With $V_\ell F(z)=F(\ell z)$, raising the level at an existing divisor $\ell$ contributes $V_\ell$ at $s=0$. At a new $\ell$ the operation is $(V_\ell-\chi_K(\ell)/\ell)/(1-\chi_K(\ell)/\ell)$. In the absolutely convergent strip substitute $c=\ell c'$ and separate pairs with $\ell\mid d$ in $\ell^{-s}H_{K,M}(\ell z,s)$; their coefficient is $\chi_K(\ell)\ell^{-1-2s}$ times $H_{K,M}-H_{K,M\ell}$. At an existing divisor the pairs with $\ell\mid d$ are already absent. Continue these identities to $s=0$. Thus the only denominators are fixed, and each positive Fourier index of $H_K$ is divisible by $(2^a/d_K)137$. The first index there has nonzero fixed coefficient. A source for the Fourier expansion is https://arxiv.org/pdf/1710.03624 .

Put $D=q\,d/dq$, $\delta_j=D-j/(4\pi y)$ and $[A,H]_1=j A DH-H DA$ for $A$ of weight $j$. Use the same unnormalized Petersson measure and choose the same placement of complex conjugation in both pairings (all the participating coefficients are real). Integration by parts gives $\langle f,\delta_{k-2}(A_L H_L)\rangle=0$, hence
$$
 \langle f,[A_L,H_L]_1\rangle=-(p+1)\langle f,(\delta_p A_L)H_L\rangle .
$$
To unfold the latter pairing, first use $H_L(z,s)$ in its domain of absolute convergence, then continue. With $D_K(z)=\sum_{n\ge1}a_n(f)a_n(A_K)n^{-z}$, the $n-p/(4\pi y)$ term in the strip integral at $s=0$ gives
$$
 \langle f,[A_L,H_L]_1\rangle
  =-\frac{\Gamma(p+2)}{(4\pi)^{p+2}}D_L(p+1),\qquad
 \langle f,A_IH_I\rangle
  = \frac{\Gamma(p+2)}{(4\pi)^{p+2}}D_I(p+2).
$$
Indeed the two integrals for $n-p/(4\pi y)$ combine to $(k-2-p)\Gamma(k-2)n^{-(k-2)}/(4\pi)^{k-1}$, with $k-2-p=1$. The standard series unfolds with the same cusp width in both cases. For $n$ divisible by $2$ or $137$ the $f$ coefficients vanish: its theta ideals are prime to its inducing conductor above these primes. All true Rankin Euler factors there are $1$ as well. At $137$ both quadratic fields are split and the twist is ramified at each place. At $2$ in $IL=\mathbf Q(\zeta_8)$ use the actual inertia unit $\zeta_8$, whose norm to $I$ is $-i$. The odd power of the Gaussian finite character is nontrivial on that unit, the rational norm twist is $1$ on it and the $L$ character is unramified. For the two Gaussian constituents on the $I$ side, use $i$; the Gaussian powers are odd. At good primes the ordinary Rankin identity contributes the denominator $L^{(M)}(1,\chi_K)$ in both central specializations. Both characters take $+1$ at $137$ and $0$ at $2$. Consequently the two actual primitive values of the marked high-weight comparison satisfy
$$
 \frac{\langle f,[A_L,H_L]_1\rangle}{\langle f,A_I H_I\rangle}
 =-\frac1{\sqrt2}\,
   \frac{L(f\times A_L,p+1)}{L(f\times A_I,p+2)}.                 \tag{1}
$$
Here $L(1,\chi_I)=\pi/4$ and $L(1,\chi_L)=\pi/(2\sqrt2)$. This uses the full classical Hecke normalizations and the genuine different weights on the two sides.

**2. Weight two determines the reduction of the denominator.** In the full $q$-expansion ring, $A_I\equiv DG_I\bmod p$. For $p\nmid N\alpha$ this follows from $\alpha^{p+1}\equiv N\alpha$ at the inert prime. The same equality holds at $p$-multiple norms by divisibility of both sides. Multiplication by the Hasse invariant $\mathcal A$ raises weight by $p-1$ and has expansion one. Thus the weight $p+3$ form satisfies
$$
 A_I H_I\equiv \tfrac12 D(G_IH_I)-\tfrac12\mathcal A [G_I,H_I]_1\pmod p.
$$
The second term cannot support the residual system $\bar E_{274}[p](1)$. For sufficiently large $p$ the finite list of systems at the fixed tame level in weight $4$ may equivalently be handled by the Fontaine--Laffaille inertia alternatives: ordinary niveau one, or the pair of niveau-two exponents $3,3p$. The desired inertia pair is $p+2,2p+1$. This also excludes Eisenstein systems. For the first term use $T_\ell D=\ell DT_\ell$ on expansions away from the level and $p$. The component of $G_I H_I$ along $f_0$ is a fixed nonzero rational multiple of $f_0$. Rationality follows from multiplicity one at the newform's own level and rational Hecke projection. Unfolding as in (1) now in weights $2,1,1$ gives $L(E_{274},1)^2/L^{(M)}(1,\chi_I)$ times a nonzero archimedean constant. Here the second factor is the same $L$-function because $E_{274}$ has CM by $I$. The exact fixed nonvanishing was proved by the original Tunnell count. All other fixed weight-two systems and any congruence denominators exclude just finitely many $p$.

To use this statement for the full $f$ projector one needs the original one-dimensional high residual block. At level $M$, remove the fixed quadratic twist. At $137$ any new congruent representation would after untwisting have unramified semisimplification. Any extra finite inertia of $p$-power order at this fixed prime is excluded for sufficiently large $p$ by the conductor bound and the tame-character orders of degree at most two. A ramified Steinberg lift would have residual Frobenius eigenvalue ratio $137^{\pm1}$, forcing $a_{137}(E_1)^2\equiv138^2\bmod p$, which occurs only at finitely many $p$. At $2$ the bounded finite inertia type recovers the original type because its finite orders are prime to large $p$; the original supercuspidal inertia precludes a special representation. The possible unramified sign in extending the type at $2$ is also distinguished modulo sufficiently large $p$ on the local Galois representation, or by the full normalizer operator on the definite side. The desired complete type, twisted and centrally rescaled as in the marked higher-weight comparison, has exactly one characteristic-zero eigenline in the residual localization. For an alternative avoiding these local comparisons, apply the fixed tame-type idempotents of that comparison before localizing and retain the induced integral tame test throughout. On the minimal-level comparison the full high projector preserves the $p$-integral lattice, and normalized $f\equiv D f_0\bmod p$ by the Gaussian ideal formula. Thus if $\ell_f(F)=\langle f,F\rangle/\langle f,f\rangle$, with the real coefficient convention of (1), then
$$
                  \ell_f(A_I H_I)\in\mathbf Z_p^\times
$$
for every sufficiently large study prime. This assertion uses the fixed nonzero entire weight-two projection, not an isolated Fourier coefficient. The analogous reduction on the $L$ side has $A_L\equiv\mathcal A G_L-G_L^p$ including its constant because $p$ splits in $L$. Its first weight-two projection instead has primitive factors $L(E_{274},1)L(E_{137},1)$, the second of which is zero.

**3. The entire quadratic correction as a modular form.** Set $\chi=\chi_L$, let $E_1,E_2$ be the two normalized weight-$p$ Eisenstein series for $(1,\chi),(\chi,1)$, and $B=A_L-(E_1+E_2)/2$. For $p$-adic units $u$ write $Q(u)=(u^{p-1}-1)/p$. At the chosen split completion all prime-to-$p$ generators from $L$ below belong to $\mathbf Z_p^\times$. The following identity is exact for every $p\nmid n$, including even $n$:
$$
 \frac{B_n}{p^2}
 =\tfrac12\left\{\sum_{d\mid n}\chi(d)\,Q(d)Q(n/d)
       -\sum_{N(\alpha)=n}^{\mathrm{ideals}} Q(\alpha)Q(\bar\alpha)\right\}.       \tag{2}
$$
Indeed the averaged Eisenstein coefficient is $\frac12\sum_{d\mid n}\chi(d)(d^{p-1}+(n/d)^{p-1})$. On the ideal side pair conjugates with multiplicity one for every ideal; the identity $u^{p-1}+v^{p-1}=1+(uv)^{p-1}-p^2 Q(u)Q(v)$ proves (2). Its main terms cancel by the ideal count $r_L(n)$. For $p\nmid n$, $j\ge1$, choose the generator of the split $p$-ideal that is a unit in the selected completion and let $e=Q(\gamma)\bmod p$. The local theta coefficient at $p^j$ is $\equiv1+jpe\bmod p^2$, the other local root being divisible by $p^{p-1}$. Both Eisenstein coefficients at $p^j$ are $1\bmod p^2$. Multiplicativity yields
$$
                        B_{p^j n}/p\equiv j e\, r_L(n)\pmod p.         \tag{3}
$$
The constant is $B_0=-L(1-p,\chi)/4\in p\mathbf Z_p$. An elementary proof uses $S(X)=\sum_{a=1}^{8}\chi(a)X^a/(1-X^8)$, regular at $1$ over $\mathbf Z_p$. The generating series for generalized Bernoulli numbers gives $((X\partial_X)^{p-1}S)(1)=L(1-p,\chi)$. In characteristic $p$, $(X\partial_X)^{p-1}S=S(X)-\chi(p)S(X^p)$ by coefficients at zero. Evaluation at one and $\chi(p)=1$ give the result.

It follows that $[B,H_L]_1/p^2$ is an integral modular form of weight $p+3$ at level $M$, by the prime-to-$p$ $q$-expansion principle. Let $U=\overline{B/p}$ and $V=\overline{DB/p^2}$, with bars denoting reduction of the integral power series. The full reduction of this divided bracket is
$$
                        U D H_L - H_L V.                                  \tag{4}
$$
In particular (3), including every higher $p$-multiple and the constant, occurs before applying any Hecke projection.

In fact (4) is nonzero for every sufficiently large study prime. Suppose it is zero. Then $V=U D\log H_L$, and $U\in\mathbf F_p[[q^p]]$. The coefficient Cartier operator $\mathscr C(\sum b_nq^n)=\sum b_{pn}q^n$ on logarithmic differentials fixes $D\log H_L$; this follows from the factorization of a formal unit into $(1-q^m)^{c_m}$ over $\mathbf F_p$ or the logarithmic Cartier identity. By (3),
$$
              e\,D G_L=\mathscr C(V)=U^{1/p}D\log H_L .
$$
The right side has zero $q^1$ coefficient by the actual support of the infinity section; the left has coefficient $e$. Therefore $e=0$, and $U=0$ since $D\log H_L$ is nonzero (its first positive coefficient has fixed nonzero index and value). This would give $V=0$. Choose a split rational prime $\ell=(\alpha)(\bar\alpha)$ away from $Mp$ with both local coordinates of $\alpha$ congruent to $1+p\bmod p^2$ up to the common sign. Such prime ideals exist by the ray class theorem in the class-number-one field $L$; prime ideals of residue degree greater than one have density zero. Formula (2) gives $B_\ell/p^2=-Q(\alpha)Q(\bar\alpha)\not\equiv0\bmod p$, a contradiction.

Consequently the complete second-order correction to the specific left Rankin test survives in the modular form space. Equation (1) still requires the coefficient of the complete left bracket along the prescribed $f$, including the bracket of the averaged Eisenstein series. Nonzero reduction of (4) alone does not control this coefficient. The target period comparison squares the marked toric coordinate, so valuation one of that coordinate requires retention through valuation two on the Rankin side.

**4. The valuation needed on the Rankin side.** In the marked comparison, remove the common $\chi_{-p}$ determinant twist from the high representation and simultaneously remove its norm pullback from each toric character. At every prime outside $2,137$, including $p$, one is left with the unramified spherical local toric integral normalized to one. The split torus at $p$ uses the genuine unramified character determined by the algebraic infinity type; the unramified identity applies with its Euler factor intact. At $137$ on both sides the translated true Kirillov function is supported on valuation $-1$ and constant on units. Its normalized diagonal matrix coefficient therefore has support on valuation zero, where it equals one. Both local primitive factors are trivial and the two local normalization factors agree. At $2$ the two angles on the ramified uniformizers are both $-1$, compensating the single unramified quadratic determinant twist relative to the weight-two $2$-type; the two remaining finite lines and their relative norms are fixed. At infinity, use the unitary polynomial metric of the common $\mathrm{SU}(2)$ frame. The norms squared of $X^pY$ and $(X+iY)^{p+1}$ are $1/(p+1)$ and $2^{p+1}$, respectively. Each pure vector already lies on its indicated toric character, so its raw normalized toric matrix coefficient integrates to the common angular volume. If separate completed archimedean factors are used, their ratio is $\Gamma(p+1)\Gamma(2)/(\Gamma(p+2)\Gamma(1))=1/(p+1)$ and the same ratio is removed in the normalized archimedean integral. The rational Weyl comparison to the two prescribed high test vectors contributes $2(p+1)$ and $1/i$. All these factors are units at odd $p$. The class masses and discriminants of $I,L$ are fixed. The high marked functionals may be taken over the rational unitary polynomial frame with coefficients extended at most to $\mathbf Q(\zeta_8)$ for the extrema; complex conjugation gives the corresponding opposite extrema with the explicit Weyl phases, hence the same valuation.

Here is an explicit same-place conjugation check; at $p=3\bmod8$ one must not identify complex conjugation on $\mathbf Q(\zeta_8)$ with the physical Frobenius. In the right-$L$ basis $(1,i_{\mathbf H})$ of the rational Hamilton algebra, right multiplication by $i_{\mathbf H}$ gives the semilinear rational descent
$
 J(\lambda X+\mu Y)=-c(\mu)X+c(\lambda)Y,
$
where $c(u)=-u$ and its extension to $F$ is actual complex conjugation, $c(i)=-i$. It commutes with every left rational quaternion, has $J^2=-1$, and fixes the determinant line. Thus on degree $m=p+1$ with the indicated determinant twist it gives $J_m^2=1$. Directly,
$
 J_m(X^pY)=-XY^p,\qquad
 J_m((X+iY)^m)=(X-iY)^m,\qquad J_m E_D=E_D,\quad J_m E_i=E_i.
$
The high Hecke line has rational traces and multiplicity one, so choose one common $J$-real normalization. Both finite functionals come from this line and the same real rational finite translations and projectors: the $2$-signs are $\pm1$, the full $137$-Legendre weights are real, and its quadratic Gauss normalization, if retained, is real since $\chi_{137}(-1)=1$. The preceding genuine Weyl relations then give
$
 c\Phi_L(X^pY)=\Phi_L(-XY^p)=\Phi_L(X^pY),\qquad
 c\Phi_I((X+iY)^m)=\Phi_I((X-iY)^m)=-\Phi_I((X+iY)^m).
$
Any common undetermined Jacquet--Langlands scalar cancels between these two equations in the ratio. For the ratio $R$ of the pure extrema, $cR=-R$; for the prescribed endpoint ratio, which includes $2mi$, conjugation fixes it. Hence the conjugate ratio has exactly the same valuation at this SAME physical place. No assumption about Frobenius equaling $c$ is made.

The two Waldspurger identities on the *same* high representation accordingly imply
$$
 v_p\!\left(\frac{\ell_f([A_L,H_L]_1)}{\ell_f(A_IH_I)}\right)
             =2v_p(P_L^H/P_I^H).
$$
Here the common adjoint factor and global Petersson scalar cancel. A zero numerator is interpreted as infinite valuation. The original congruence $P_L^\tau/P_I^\tau\equiv -2P_L^H/P_I^H\bmod p^2$ now identifies the wanted first-order detection with valuation exactly two of the true left Rankin projection. Neither the unprojected nonvanishing in (4) nor a coefficient from the averaged Eisenstein term supplies this valuation.