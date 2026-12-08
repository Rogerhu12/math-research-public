# R1336 — 完整两位 Heegner 留数在固定覆盖上的最高系数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-complete-two-digit-heegner-residue-at-one-fixed-two-torsion-target.md)。以下保留全部证明正文。

# The full marked two-digit Heegner residue at one two-torsion point

Work with the complete original numerator and the two branches of the [three-cusp formula](../notes/2026-12-08-three-fixed-cusp-logarithms-and-the-two-digit-picard-fuchs-differential.md). For a sufficiently large prime write $\epsilon=(-3/p)$ and $f(t)\,dt=dL_B$ on the true old marked chart $y^2=x^3+tx+1$. The invariant $t$ is a parameter at the specified lift $P$ of the maximal CM point; $f\in t^2\mathcal O[[t]]$ is a property of the complete old projector. The bad usual primary group forces
$$
 I_p=\operatorname{Res}_{P}t^{-p} f(t)V_p(t)
 (1-\epsilon p\log(t^{-\epsilon}V_p(t)))\,dt=0\pmod{p^2}. \tag{1}
$$
This note transfers the entire left side, at both kinds of prime, to actual rational trace functions on the fixed target curves. The transfer uses one chosen nonzero two-torsion point on the physical Heegner target and requires at most a fixed multiple of $p$ target coefficients. In particular it keeps the supersingular rational part, the genuine three-cusp multiplier and the product in the logarithmic correction.

Pass once to a fixed good model of the sufficiently fine old curve $X$ on which the finite set of marked Heegner maps used in the projector is defined, including the finite base change parametrized by $t$. One may normalize and take the component through the original branch. The parameter $t$ is a rational function, finite as a map to the projective line, of some fixed degree $D$. Use the actual full fine source and all its physical maps. More precisely write $f(t)\,dt=\sum_i a_i b_i^*\omega_i$ on the marked chart, where every nonconstant $b_i:X\longrightarrow E_i$ is an old level map followed by its actual modular parametrization and fixed twist identification, with algebraic coefficient $a_i$. Fixed changes of fine level simply pull back this equality. Translate the individual $b_i$ by their values at $P$, hence $b_i(P)=O$, without changing their differentials. For the reference map a nonzero base Heegner point must be subtracted before making this normalization. No assertion about cubic vanishing for any summand is needed. All targets can be identified with the common $A:y^2=x^3-72$ over a fixed extension containing the genuine old twists. Equally one may keep each physical short model $E_i:y^2=x^3+B_i$ and its own Néron differential and scalar. Enlarge the fixed coefficient field to contain $P$ and the chosen target two-torsion points. From now on ignore the finite set of excluded primes of the fixed data.

## A CM endomorphism simultaneously valid at the marked special points

There is a fixed $d>0$ such that all the following points of every good geometric special fibre are defined over $\mathbf F_{p^{2d}}$: every point in the fine cover above a supersingular $t$, all points above $t=0,\infty$, and all the target values of these under the individual $b_i$. To see the uniformity, a supersingular elliptic curve has a model over $\mathbf F_{p^2}$ with $p^2$-Frobenius $[-p]$. Any prime-to-$p$ fine level of fixed order becomes rational after bounding its scalar order in the corresponding fixed finite automorphism group. Alternatively, its coarse invariant is in $\mathbf F_{p^2}$, the equation $j=1728\cdot4t^3/(27+4t^3)$ bounds the residue degree of the possible $t$'s, and the finite map of fixed degree $D$ bounds the degrees of all points above them. This second argument also covers the critical values of the map and $t=\infty$. The degrees of all reductions of a fixed coefficient field are bounded. Taking a common multiple of all these bounded degrees gives the claim without making any identification of a Frobenius-conjugate old marking.

On each physical $E_i$ use the endomorphism $\nu_i=\varphi_i-1$. If $p$ is inert, $\varphi_i=[(-p)^d]$ on a rational model with the actual CM Frobenius at $p$; if using a fixed twist identification over the coefficient field, transport this endomorphism, increasing $d$ to include the twisting field. If $p$ splits use $\varphi_i=\pi_i^{2d}$, with the actual CM lift of the geometric $p$-power map of that rational target, in the sense of pullback on coordinate functions. On reduction $\varphi_i$ is $p^{2d}$-power Frobenius. Its differential vanishes on the special fibre, so for $\nu_i^*\omega_i=k_i\omega_i$ one has $k_i\equiv-1\bmod p$. The isogeny $\nu_i$ therefore extends as an étale isogeny, including where the degree has an étale factor of order $p$. For all the points $x$ in the preceding paragraph, $(\nu_i b_i)(x)=O$ on the special fibre. Using the Frobenius of the universal family in place of that of $E_i$ would not prove this with the stated scalar.

For a specified nonzero $T_i=(x_i,0)\in E_i[2]$ set
$$
 w_i(Q)=\frac{y(Q+T_i)}{3x_i^2}.
$$
Its only pole is the triple pole at $T_i$. It is odd and its differential at $O$ is $\omega_i$, since $dy=3x^2\omega_i$ there after translation. It has integral Taylor coefficients at $O$ in the short odd formal parameter. For every special point $x$ just specified, $w_i\circ\nu_i b_i$ is regular at its tube and has expansion in $(p,z)$ at a smooth unramified lift with parameter $z$. In particular this records the common normalization even for ordinary primes with anomalous rational point count.

## An integral rational kernel and a selector on the physical curve

Let $v_p=R_p+\gamma_p [C_\nu]_{\le p-1}$, with all symbols as in the three-cusp calculation and with the same prescription for truncating the polynomial primitive at infinity. At $0$ this rational function has leading term $t^\epsilon$ and agrees with $V_p$ modulo $p^2$ through degree $p-3$. Its other finite poles are among the lifted nonzero supersingular roots and are simple. Its order of growth at infinity is at most $p-1$. Form the finite Taylor polynomial
$$
 J_p(t)=\left[v_p(t)\sum_{n=1}^{p-1}
     \frac{(-1)^{n-1}}n(t^{-\epsilon}v_p(t)-1)^n\right]_{\le p-3},
 \qquad S_p(t)=t^{-p}\{v_p(t)-\epsilon pJ_p(t)\}.                  \tag{2}
$$
Here all coefficients of $J_p$ are integral. The centered inner series starts in degree at least three, by the same cubic symmetry; the product in braces is regular in the truncated logarithm term. Through the required window the Taylor series in (2) is the complete logarithm. The split multiplication by $v_p$ of leading degree $1$ only requires the logarithm through $p-4$; the inert leading degree $-1$ requires it through $p-2$, for which $t v_p$ is known. It follows from $f\in t^2\mathcal O[[t]]$ that $I_p=\operatorname{Res}_P S_p f\,dt\bmod p^2$. This equality is used on the full sum before any separation into maps. Choose integral characteristic-zero lifts of the finitely many coefficients and poles with the indicated principal parts and cubic jets at $0$, so $S_p$ is rational, regular at infinity, of pole order at most $p+1$ at $t=0$ and at most one at each other lifted supersingular pole. Equivalently work with its canonical reduction modulo $p^2$ over the common unramified extension; all residues below are independent of the lifts.

Fix $h>2D+2$ also large enough for Riemann–Roch to prescribe the first two coefficients of a function with sole pole $hP$. For each summand let $e_i=\operatorname{ord}_P b_i^*z_i$, where $z_i$ is an odd integral parameter at the target origin with differential $\omega_i$. Write $b_i^*z_i=\alpha_i t^{e_i}(1+\delta_i t+O(t^2))$. Its leading coefficient is a unit at all sufficiently large $p$. Choose $r_i\in L(hP)$ with principal start $t^{-h}(1-h\delta_i t/e_i+O(t^2))$. Indeed $L(hP)/L((h-2)P)$ has dimension two when $h-2>2g(X)-2$. The function $r_i$ is fixed across primes. Both $w_i$ and $\nu_i$ are odd in the odd formal parameter, so their composition has leading linear coefficient $k_i$ and no quadratic term. Thus for
$$
 c_i=(k_i\alpha_i)^h,\qquad
 U_i=c_i^{-1}r_i^{e_i}(w_i\circ\nu_i b_i)^h,\qquad
 H_i=2U_i^p-U_i^{2p}
$$
the expansion at $P$ is $U_i=1+O(t^2)$. We have $1-U_i^p\in (p,t^{2p})$, whence $H_i=1-(1-U_i^p)^2\equiv1\bmod(p^2,t^{2p})$. Multiplication by $H_i$ preserves the residue of $S_p b_i^*\omega_i$ even for an individual summand with no cubic vanishing. At any of the other special residue disks containing poles of $S_p$, $r_i$ is regular and $U_i\in(p,z)^h$. Hence $H_i$ is divisible by $z^{hp-1}$ modulo $p^2$ there.

Here is a way to make the last pole comparison without assuming that moving poles split into unramified horizontal sections. At the fixed points over $t=0$ one can use the original fixed divisor of $t$, which after a fixed extension has disjoint smooth horizontal sections and local orders $e_x\le D$. Its possible poles in $S_p$ have order at most $e_x(p+1)$. At a moving nonzero root $s$ of the lifted denominator, $t-s$ has special-fibre order $e_x\le D$. In the punctured formal Laurent ring write $t-s=z^{e_x}v(z)+p a(z)$ with $v$ a unit. Modulo $p^2$ its inverse has pole order at most $2e_x$ by the two-term inverse formula. The distinct geometric supersingular roots have disjoint base residue disks. The choice of $h$ kills both bounds, including after multiplication by an integral regular target differential. Consequently the sum of residues in each such disk vanishes modulo $p^2$. For example this equality follows by formal Laurent trace on the boundary circle: the coefficient of $z^{-1}$ equals the sum of interior residues with residue field trace. One can also obtain it by Weierstrass division of each denominator, expanding its inverse on the outer formal annulus. There are no poles at infinity in $S_p$; the same fixed-field argument gives regularity of $H_i$ there. At $P$ the only pole in its residue disk is the original horizontal point and the residue is the one already preserved.

## The one-point trace on the physical elliptic target

Write $\mathrm T_i=(\nu_i)_*(b_i)_*$ for the field trace on functions; in the trace formulas $b_i$ means the centered map above. Global residue reciprocity, transitivity of the field traces and pullback of $\omega_i$ now give the complete two-digit equality
$$
 \begin{split}
 I_p\equiv-\sum_i\frac{a_i}{k_i}\operatorname{Res}_{T_i}
 \bigl\{&2c_i^{-p}w_i^{hp}\mathrm T_i(r_i^{e_i p}S_p)\\
        &-c_i^{-2p}w_i^{2hp}\mathrm T_i(r_i^{2 e_i p}S_p)\bigr\}
                       \omega_i \pmod{p^2}.                            \tag{3}
 \end{split}
$$
All remaining poles of $H_i S_p b_i^*\omega_i$ are over the single physical $T_i$: these are exactly the possible poles of $w_i\circ\nu_i b_i$. Their reductions are disjoint from the poles of $S_p$ and $r_i$ because the latter disks map to the origin. Trace-residue compatibility holds also at ramification. The traces in (3) are themselves regular at $T_i$, since their possible poles come only from $P$ or the poles of $S_p$, whose reductions map to $O$. More intrinsically, over the target formal neighborhood of $T_i$ the rational inputs in the traces are regular on the finite preimage, so their traces are integral there. Extending a finite morphism to good models and taking its trace is harmless outside the finitely many fixed bad primes of the old maps; $\nu_i$ is étale there. Since $w_i$ has a triple pole at $T_i$, only the first $6hp$ coefficients (through degree $6hp-1$) of the local regular trace and differential are used. If the original maps have been transported to the common marked $A$, a single same $T=(\sqrt[3]{72},0)$ may be used throughout. Its field is the old pure cubic field. Using another two-torsion point yields the same entire scalar after recomputing $w_i$ and the trace. These choices do not give independent tests.

There is a useful additional reduction of the first digit. On the special fibre, Cartier on differentials commutes with separable finite trace and sends $g^p\alpha$ to $g\,C(\alpha)$, semilinearly on the actual coefficient field. Apply it before evaluating (3). Its input after pulling $r_i^{e_i}$ and $t^{-1}$ out of Cartier is $C(\bar v_p b_i^*\bar\omega_i)$. The latter has at most simple poles above the moving supersingular points. Its pole order at infinity is bounded by $D+1$, since the previous bound there was $D(p-1)$. At $P$ and all other points of the fixed $t=0$ fibre the additional $t^{-1}$ has pole order at most $D$, and the largest additional $r_i^{2e_i}$ has pole at most $2he_i$. On applying $(\nu_i b_i)_*$ all these pole supports map to the target origin in the special fibre. Their orders stay bounded by a constant independent of $p$: over a formal disk, a differential with poles of order at most $M$ becomes regular after multiplying by the pullback of $z_{\rm target}^{M}$, and dualizing trace preserves regularity. This even includes ramification in the fixed old map. Thus the two resulting trace differentials lie in a fixed $H^0(E_i,\Omega^1(C\,O))$ in characteristic $p$. Their pairings at $T_i$ use $w_i^h,w_i^{2h}$ with the true coefficient Frobenius on scalar factors. Formula (3) retains the full second digit; omitting its rational term, logarithmic term, or trace over the full CM isogeny kernel would alter that digit. No uniform nonvanishing of the specified traces is established.

## Bounded polynomial differentials for the entire second digit

One can keep both digits when reducing the target pole order. Use the actual degree-three function $z=1/w_i$ on $E_i$ and its finite map to a fixed projective line with coordinates $z$ and $s=1/z$. The only point over $z=0$ is $T_i$. For $j=1,2$ use the finite trace on **differentials**
$$
       \delta_{ij}=(z\circ\nu_i b_i)_*
                 (r_i^{j e_i p}S_p\, b_i^*\omega_i).
                                                                    \tag{4}
$$
This convention already includes the factor $k_i^{-1}$ in (3). The finite morphisms and the old functions can all be worked with on integral smooth curves after the fixed exclusions. The isogeny $\nu_i$ has good reduction and unit differential, and the degree-three map has degree prime to $p$. The dualizing trace of a regular section along a finite flat map of smooth curves is regular, compatible with base change; it can also be defined over a local base with a finite free algebra by evaluating the dual module at $1$. On the generic fibre it is the usual field trace on differential forms.

Every characteristic-zero pole in (4) has reduction above $z=\infty$, as at each of its source residue disks $(\nu_i b_i)(x)=O$. At $P$ the pole order in the punctured source disk modulo $p^2$ is at most $j e_i hp+D(p+1)$. At another $t=0$ point the bound is $D(p+1)$, and at each nonzero supersingular pole it is at most $2D$. The fixed differential is regular. Set $m_{ij}=j e_i h+2D+3$. On each of these source disks $s\circ\nu_i b_i$ is regular and belongs to $(p,v)$ in a smooth local parameter $v$. Multiplication by $(s\circ\nu_i b_i)^{p m_{ij}}$ therefore erases the full possible pole order modulo $p^2$, including the one power lost from expanding modulo $p^2$. Smooth unramified lifts used to write local coordinates exist after an unramified extension and the resulting section descends. At every other point above the target $s$-disk the original section is regular. By dualizing trace and the projection formula, $s^{p m_{ij}}\delta_{ij}$ is regular there modulo $p^2$. It follows on the whole projective line over $\mathcal O/p^2$ that
$$
 \delta_{ij}=A_{ij,p}(z)\,dz,\qquad
 A_{ij,p}\in(\mathcal O/p^2)[z],\qquad
 \deg A_{ij,p}\le p m_{ij}-2.                                      \tag{5}
$$
In this step poles in the same residue disk do not add their orders; the local multiplier removes each complete principal part before tracing.

Take the further finite map of projective lines $\vartheta_p:z\mapsto u=z^p$. Its trace on differentials over the integral base gives
$$
 (\vartheta_p)_*(A_{ij,p}(z)\,dz)=B_{ij,p}(u)\,du,\qquad
 B_{ij,p}(u)=\sum_{k\ge0}[z^{(k+1)p-1}] A_{ij,p}\ u^k,\quad
 \deg B_{ij,p}\le m_{ij}-2.                                         \tag{6}
$$
Over characteristic zero $dz=du/(p z^{p-1})$; tracing a monomial around the $p$ roots produces $p$ precisely in the displayed congruence class and zero otherwise. Integrally the map $\mathcal O[u]\to\mathcal O[z]$ is finite free on $1,z,\ldots,z^{p-1}$; the same coefficient formula defines its dualizing trace and commutes with reduction modulo $p^2$. This use of an actual map of projective lines is important at inert primes: it does not require a degree-$p$ endomorphism lift on the CM elliptic curve.

Since the zero divisor of $z$ is supported solely at $T_i$, trace-residue compatibility and (3) give the fixed indices
$$
 I_p\equiv-\sum_i a_i\left(
 2c_i^{-p}[u^{h-1}]B_{i1,p}
          -c_i^{-2p}[u^{2h-1}]B_{i2,p}\right)\pmod {p^2}.           \tag{7}
$$
The absence of a separate local degree factor at the cubically ramified $T_i$ follows from using differential trace, not pullback. Formula (7) lives on a fixed projective line, in two polynomial spaces whose bounds depend only on the initial marked maps and the chosen single-pole test functions. It is an identity for the complete second digit. The two polynomials still depend on the full kernel (2) and the arithmetic trace over $\ker\nu_i$. Their bounded degrees and the known cusp scalar by themselves do not give the required nonzero row at infinitely many primes.

## Removing the varying Lang isogeny from the complete row

There is a second realization in which the entire finite cover before $\vartheta_p$ is fixed. First set $D_0=D_*/t^{j_0}$ with $D_0(0)=1$ in the three-cusp calculation; here $j_0=0,1$ in the split and inert cases. Use the true truncation polynomial in characteristic zero. Its unit-derivative roots over the nonzero supersingular parameters lift uniquely to actual roots of this polynomial in the unramified coefficient field. In (2) lift the simple poles of $v_p$ to these roots. The supersingular origin when present is kept separate. Put
$$
   S_p^\circ=S_p\,D_0(t)\,[D_0(t)^{-1}]_{\le p+1}.                     \tag{8}
$$
This modification preserves the entire individual residue of $S_p b_i^*\omega_i$ at $P$, since the multiplier is $1+O(t^{p+2})$. It cancels all nonzero supersingular poles at their actual positions, without evaluating the rational part at any one of them. Its only poles on the $t$-line are now at $0,\infty$. The old bound at $0$ is unchanged. Since $\deg D_0\le d_{7p}\le 7p/4$, the order at infinity is at most $3p$ for large $p$. The three cusp coefficients and the whole truncated logarithmic correction in (2) are retained. In particular (8) is not an assertion that the omitted high coefficients of either original summand vanish separately.

Work over the fixed old field with all targets transported to $A$. Write $T=(\sqrt[3]{72},0)$ and choose a fixed translation $Q_i$ such that the shifted map $\widetilde b_i=b_i+Q_i$ never takes the value $T$ at any of the points over $0,\infty$, and $dw_T(Q_i)\ne0$. These conditions exclude only finitely many values. The rational point $(6,12)$ on $A$ has infinite order, as $x(2(6,12))=33/4$; thus some integer multiple makes such a choice. The functions
$$
       s_i(P')=\lambda_i\{w_T(P')-w_T(Q_i)\},\qquad z_i=1/s_i
$$
on the target have their same sole pole for $s_i$, or zero for $z_i$, at $T$. Choose the fixed scalar $\lambda_i$ so that
$s_i\circ\widetilde b_i=t^{e_i}(1+\delta'_i t+O(t^2))$ at $P$. The simple zero of $s_i$ at $Q_i$ gives the stated order $e_i$. The pullback of the target differential is unchanged by the translation; any fixed prior twist scaling remains in $a_i$. In particular none of these functions, maps, or choices of tangent depends on $p$.

Increase $h$ once, and choose $r_i$ with unique pole $hP$, principal start
$t^{-h}(1-h\delta'_i t/e_i+O(t^2))$, and zeros of order at least $4D+3$ at every other point over $0$ and every point over $\infty$. Riemann–Roch on the fixed marked curve with this additional fixed effective divisor and the two prescribed coefficients gives such functions when $h$ is sufficiently large. Put $U_i=r_i^{e_i}(s_i\circ\widetilde b_i)^h$ so again $U_i=1+O(t^2)$ at $P$. Elsewhere over $0,\infty$ the second factor is regular by the choice of $Q_i$. Now $2U_i^p-U_i^{2p}$ kills the entire principal parts of $S_p^\circ$ at those points even in characteristic zero, since $p e_i(4D+3)>3pD$. At $P$ it preserves the individual residue to two digits as before.

For $j=1,2$ define the actual differential traces
$$
  (z_i\circ\widetilde b_i)_*(r_i^{j e_i p}S_p^\circ\,b_i^*\omega_i)
                   =A^\circ_{ij,p}(z_i)\,dz_i,\qquad
  (\vartheta_p)_*(A^\circ_{ij,p}\,dz_i)=B^\circ_{ij,p}(u)\,du.          \tag{9}
$$
The map in the first trace is fixed of finite degree. On the source, every pole except $P$ is already gone before this trace, since the zeros of $r_i$ alone suffice at the other points over $0,\infty$. At $P$ the target is $z_i=\infty$. Thus $A^\circ_{ij,p}$ is a polynomial in characteristic zero as well as modulo $p^2$. All the maps and functions, and the finite differential trace, are integral away from the fixed exclusions. More explicitly the same source pole bounds and the good horizontal divisors show integrality on the affine target before taking the trace. No pole in the $p$-dependent regularized calculation has been moved to an unlisted rational point.

There is a sharper degree bound. The local order of the source pole at $P$ in (9) is at most $j e_i hp+p+2-e_i$, using $\operatorname{ord}_P b_i^*\omega_i=e_i-1$ and the inert upper bound $p+1$ for $S_p^\circ$. In the split case improve this by two. For a fixed tamely ramified local map of order $e_i$ the trace of a differential of pole order $M$ has pole order at most $\lceil M/e_i\rceil$. This follows by putting $s_i=v^{e_i}$ after an unramified extension and unit change of source parameter, and tracing each Laurent monomial $v^n\,dv$ to zero unless $e_i\mid n+1$. Accordingly
$$
  \deg A^\circ_{ij,p}\le jhp+\lceil(p+2)/e_i\rceil-3,\qquad
  \deg B^\circ_{ij,p}\le
      \begin{cases} jh,& e_i=1,\\ jh-1,&e_i\ge2,\end{cases}            \tag{10}
$$
with the smaller second bound always valid in the split case. In the inert case the only term at $u^{jh}$ for $e_i=1$ comes from the very top Laurent monomial at $P$. The normalizations $s_i\circ\widetilde b_i=t+O(t^2)$, $r_i=t^{-h}(1+O(t))$, and $S_p^\circ=t^{-p-1}(1+O(t))$ show that its coefficient is $-b_i^*\omega_i/dt(P)$: the minus sign comes from $dz_i=-s_i^{-2}ds_i$. Thus the complete numerator $f(P)=0$ kills this term after summing the actual old coefficients $a_i$; the maps with $e_i\ge2$ already have zero initial differential. If the original projected map is given as a single algebraic map with higher ramification, the same conclusion follows directly from (10).

Set $B^\circ_{j,p}=\sum_i a_iB^\circ_{ij,p}$. Equations (1), (8), (9) and the two-term filter give a single bounded polynomial with a specified top coefficient:
$$
 \deg(2u^hB^\circ_{1,p}-B^\circ_{2,p})\le2h-1,\qquad
 I_p\equiv-[u^{2h-1}](../notes/2u^hB^\circ_{1,p}-B^\circ_{2,p})\pmod{p^2}.     \tag{11}
$$
Only the last fixed-line map $\vartheta_p$ has degree varying with $p$. The old maps, target curve, translations, rational functions $r_i,s_i$, and the first traces in (9) all use fixed algebraic data. This improves (7) by removing the $p$-dependent isogeny kernel from its inputs. The input $S_p^\circ$ and the indicated $p$-th powers still vary with the prime. Establishing that the top coefficient in (11) survives modulo $p^2$ infinitely often is a further arithmetic question.

For the numerator itself the [algebraic Hecke-boundary construction](R1308-the-algebraic-hecke-boundary-of-the-complete-first-shell-integral.md) supplies the single-map version explicitly: the old coefficients are CM endomorphisms after a fixed clearing, addition combines their fixed correspondences into a nonconstant algebraic map to $A$, and centering subtracts its actual value at $P$. The complete projected differential vanishes to order at least two, so its ramification index $e$ at $P$ is at least three in characteristic zero and at every sufficiently large prime of the fixed data. Hence the smaller bound $jh-1$ in (10) holds separately for the two polynomials of this single physical map; the original fixed scalar is then restored in (11).