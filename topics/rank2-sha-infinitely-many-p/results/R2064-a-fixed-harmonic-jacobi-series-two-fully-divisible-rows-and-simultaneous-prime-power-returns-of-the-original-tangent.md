# R2064 — A fixed harmonic Jacobi series, two fully divisible rows, and simultaneous prime-power returns of the original tangent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-fixed-harmonic-jacobi-series-two-fully-divisible-rows-and-simultaneous-prime-power-returns-of-the-original-tangent.md)。以下保留全部证明正文。

# A fixed harmonic Jacobi series, two fully divisible rows, and simultaneous prime-power returns of the original tangent

The notation $C,D,F_r,P_0,\sigma,s=\eta^4,X,Y,Y_0,j,q,q_6$ and the degree-$90$ Hermite coefficients $u_n(C)$ is that of [the complete marked Cartier return](../notes/2026-12-11-the-complete-cartier-return-and-hecke-faber-moments-of-the-original-supersingular-tangent.md). All the constructions below use one fixed fine normal tame cover and a single fixed modular function $t$. The two raw harmonic rows at $r=p$ and $r=2p+1$ are each globally divisible by an inert study prime $p$. After removing that factor, their complete $p$-power Fourier extractions read the original divided digit. An explicit estimate for every $r=d(p+1)-1$ works simultaneously at all its native primes, with unrestricted carries. The forms that furnish the rows have no varying Hasse correction in their definition.

## One selector annihilating two whole fixed rows

Write $f(\sigma)=F_1((\sigma+1/2)/270)$, $\theta=q\,d/dq$, and $g=\theta f-E_2 f/6$. Thus $f$ and $g$ are fixed modular forms of weights two and four and $f$ has order six at the marked point $P_0$. We construct a fixed modular function $t$ with the same normalized double principal term at $P_0$, no other interior pole, bounded cusp poles, and
$$
     \operatorname{Tr}(t f)=0,\qquad
     \operatorname{Tr}(t g)=0                                      \tag{1}
$$
as exact identities in characteristic zero. Here and below the trace goes from the common principal fine cover $\mathcal X$ to $X_\eta$. The selector retains the $\bar\omega$ eigenvalue under $ST$.

Let $\mu$ be the index of the fine group in $\mathrm{PSL}_2(\mathbf Z)$. The fiber over $P_\eta$ on the torsion-free curve $X_\eta$ has $\mu/6$ distinct points. The degree of the weight-two bundle on the fine curve is $\mu/6$. If $f$ vanished everywhere on that fiber, its order six at $P_0$ would already put the sum of orders above this degree. Thus at least one sheet $a$ has nonzero value there. In a common local Hodge frame on the fiber take all the sheet germs $f_i$. The span over the constants has dimension at least two, since one germ has order zero and the original nonzero germ has order six. Write $e$ for the smallest positive vanishing order of a nonzero element of this span. We have $e\le3$. In fact every Wronskian of two deck translates $f_i,f_j$ has order at least $e-1$ at every point of this fiber. The translates permute the full set of germs, and a common change of coordinate or Hodge frame multiplies the Wronskian by a unit. Choose two independent translates: their Wronskian $f_i g_j-f_j g_i$ is a nonzero cusp form of weight six, with degree $\mu/2$. If $e\ge4$ the fiber alone gives at least $3\mu/6=\mu/2$ zeros, in addition to a cusp zero. This proves the bound.

Choose the sheet $a$ above and a sheet $b$ for which $f_b/f_a$ has a nonconstant term at order $e$. Such a sheet exists by subtracting multiples of the unit germ from the translates. Its determinant with $a$ has order $e-1\le2$. Both sheets differ from $P_0$, as a Wronskian involving the original germ of order six and a unit has order five. Prescribe the selector on the $P_0$ sheet to start with $v^{-2}$ in the same Néron parameter as the original tangent. Set its components at the other sheets to zero except $a,b$. The products with $f_0$ and $g_0$ on the $P_0$ sheet have orders at least four and three. Solving the two linear trace equations for the components at $a,b$ by Cramer's rule therefore gives regular germs, since their determinant loses at most two orders. The Kodaira–Spencer factor and the connection in $g$ are regular here; both statements about the Wronskian and the two orders can equivalently be checked in the analytic disk coordinate.

These local solutions globalize without introducing any other interior pole. The kernel $\mathscr K$ of the two bundle trace maps from $\pi_*\mathcal O_{\mathcal X}$ into the weight-two and weight-four bundles on $X_\eta$ is torsion-free and hence locally free. Multiplying our solution by the square of a base uniformizer at $P_\eta$ puts it in its completed stalk. For a sufficiently large fixed $b$, $H^1(X_\eta,\mathscr K(bO))=0$, so a section of $\mathscr K(2P_\eta+bO)$ realizes that principal part modulo $\mathscr K$. Prescribe only the two polar coefficients; all constructions take place over a fixed number field after rationalizing the finite fiber. Finally apply the order-three projector for $\gamma=ST$. It preserves the kernel because $f$ and its Serre derivative $g$ have the prescribed slash transformation and the trace subgroup is normal. It preserves the leading double principal term because $\gamma$ has tangent $\bar\omega$ at $P_0$, and adds only fixed cusp translates. This proves (1). Enlarge a fixed set of primes once to spread out this construction and its normalized leading term.

## All raw weights as one fixed Jacobi Taylor family

For $r\equiv5\bmod6$ put $k=(r+1)/2$, $f_r(\sigma)=F_r((\sigma+1/2)/270)$ and $Z_r=\operatorname{Tr}(t f_r)$. These are the original harmonic theta forms with the conjugation-symmetrized, fully marked old coefficient $H(a)$. Before tracing, their exponential generating series is the corresponding progression of the single convergent series
$$
      \sum_{a\in\mathcal O_K} H(a)e^{\pi i Na/270}q^{Na/270}
                        \exp(a z).
$$
Its $r$th derivative at zero is $f_r$. It is the restriction of the ordinary binary Jacobi theta kernel to the complex isotropic linear functional $a\mapsto a$ on the norm plane. Indeed the bilinear form pairs the $a$ and $\bar a$ directions, so its inverse quadratic form vanishes on this functional; equivalently every polynomial $a^r$ is harmonic. The finite Weil transform on all cusps is the same one in every odd degree. For a homogeneous weight-zero family one can replace $z$ by $z/\eta^2$ and divide by the additional factor $\eta^2$ on a common fixed multiplier cover. Only the actual coefficients at $r\equiv5\bmod6$ are used.

The expansion at $P_0$ has first possible power one, with coefficient a fixed nonzero scale times a fixed nonzero scale to the $r$th power times $u_{r+1}(C)\overline{u_1(D)}$. In particular $Z_r$ has at most a simple pole at $P_\eta$. Each sheet form is holomorphic at the cusps, so $Z_r$ has cusp pole bounded by the same fixed $J$ for all $r$. The stabilizer acts with eigenvalue $\omega$ on $Z_r$, and trivially on $s^k$ since $3\mid k$. Consequently the rational function on the cubic and its odd component are exactly
$$
       W_r=Z_r/s^k=\frac{Y+Y_0}{X}P_r(Y),\qquad
       H_r=s(W_r)_{\rm odd}=(E_6/E_4)B_r(j),\qquad
       B_r(0)=P_r(Y_0)=:b_r,\quad \deg B_r\le D_r,
$$
where $D_r=\lfloor(r-1+2J)/12\rfloor$ after increasing $J$ if necessary. The odd projection here acts on the **function** $W_r$ by $Y\mapsto-Y$. This convention applies for both parities of $k$. The degrees follow from the pole at $O$, since $Y B_r(j)/X$ has pole order $1+6\deg B_r$. The construction and its polynomial triangular recovery at the cusp give $P_r,B_r$ integral outside a single finite set.

In fact some fixed integer $D$ clears all the exterior denominators in the uniform form $D^{r+1}B_r\in\mathcal O[X]$, after increasing $D$. One way to see this is to expand the finitely many fixed selectors on their Tate disks. They are algebraic over the $j$ line. Eisenstein's denominator theorem for algebraic series applies in the local parameter $j^{-1/e}$ at a cusp of ramification index $e$, after finite extension of constants. Its substitution in the Tate parameter has the same exponential denominator bound (the series $1/j$ has integral coefficients and unit leading term, and fixed $e$th roots of a unit series have exponentially bounded denominators). Hence a prefix of length $O(r+1)$ of each selector has denominator bounded by a power $D_1^{r+1}$. The old dual-lattice coordinates have fixed denominators, so their $r$th powers cost at most $D_2^r$, independently of their norm. The remaining old weights and finite Fourier matrices are fixed. The coefficients of $\eta^4/q_6$ and of its inverse are integral, as are those of $X,Y,j$ in $q_6$. Recovering the polynomial coefficients from Laurent monomials of distinct leading orders uses integral unit triangular operations and only a prefix of length $O(r+1)$. This proves the rowwise bound. All Fourier columns of $H_r$ have the same row denominator, since $E_6/E_4$ and $j$ have integral Laurent expansions.

Let $k_{\rm KS}(0)dv$ denote the Kodaira–Spencer image in the specified local frame. The residue of $(Z_r/s^{k-1})d\log q$ at the unique marked point is $k_{\rm KS}(0)s(P_0)^{1-k}f_r'(0)$. On the cubic the same differential is $-2P_r(Y)dY/(Y-Y_0)$, whose residue is $-6b_r$ because $Y-Y_0$ has order three. Hence
$$
 b_r=-\frac{k_{\rm KS}(0)}6\,s(P_0)^{1-k} f_r'(0)
                 =c_0 c_1^r u_{r+1}(C) .                             \tag{2}
$$
Here $c_0,c_1$ are fixed nonzero algebraic constants, with an additional square root of $s(P_0)$ permitted in a fixed field. Explicitly the remaining derivative from the harmonic identity is $\alpha(\kappa/\kappa')^r\overline{u_1(D)}u_{r+1}(C)/(b_0a_0^r)$, with the unchanged calibrations of the fixed weight-two theta note. The local derivative of the period frame contributes nothing because $f_r(0)=0$. All factors besides $u_{r+1}(C)$ are units outside fixed primes. Thus (2) is a characteristic-zero identity for the complete family. In particular the exponential generating series of these residues is $c_0 C'(c_1 z)$, since $C'$ is supported exactly in the indicated progression (allowing zero coefficients). This keeps its order-two entire theta normalization.

## Two entire rows divisible by the study prime

Write $A=E_{p-1}(\sigma)$, $\partial=270\theta$ and $\mathcal D_2 f=A\partial f-2(\partial A)f/(p-1)$. The two parent forms
$$
        (f_p-Af)/p,\qquad
        (f_{2p+1}-A\mathcal D_2 f)/p
$$
are integral on the fixed tame cover. For the first form use $a^p=\bar a$ modulo the inert prime and the symmetry of $H$. For the second one $a^{2p+1}\equiv (Na)\bar a$ gives $f_{2p+1}\equiv\partial f$, and $A\equiv1,\partial A\equiv0$ on its Tate expansion. The weights in the second difference are both $2(p+1)$. The integral expansion principle applies to the connected fine tame curve, or one uses directly the common finite Weil matrix at all cusps. Now
$$
   \mathcal D_2 f=270 A g+
        270\left(A E_2/6-\frac{2}{p-1}\theta A\right)f .
$$
The factor in parentheses is a genuine level-one Serre derivative times a scalar. Since $A$ too is level one, (1) makes the traces of both corrections vanish exactly. It follows that
$$
  Z_p/p,\ Z_{2p+1}/p\text{ are integral meromorphic forms},\qquad
         B_p/p,\ B_{2p+1}/p\in\mathcal O_p[j].                       \tag{3}
$$
The integrality of the latter two polynomials follows by the same distinct cusp pole orders. These are the raw traces, with no Hasse factor in their definitions.

For $r=p$ or $2p+1$, $\deg B_r<p$ for large $p$. Since $\theta j=-j E_6/E_4$, coefficientwise Cartier applied to $H_r/p$ gives, for all $a\ge1$,
$$
        U_{p^a}^{(q)}(H_r/p)\equiv (b_r/p)\,E_6/E_4\pmod p.         \tag{4}
$$
Indeed the terms with a positive power $j^i$ are derivatives of integral polynomials because $i<p$. The logarithmic term $-\theta\log j$ is Cartier-fixed modulo $p$. The same argument after any cyclic Hecke differential trace replaces the right side by $-(b_r/p)\theta\log\Phi_L(j,0)$. Formula (2) makes $b_p/p$ the original first divided digit up to a unit. The exact all-weight formula below relates the second row to the same digit, paying the real higher-weight curvature factor. These are two raw rows, with one common period.

## Arbitrary carries and one extraction at any finite set of native primes

Fix any weight $r\equiv5\bmod6$ and any sufficiently large native inert prime $p$, so put $r+1=d(p+1)$. From [the all-weight normalization of the original Gram](../notes/2026-12-11-the-complete-native-gram-at-every-weight-and-the-digital-unit-locus-of-the-original-projection.md), write $b=p[z^{p+1}]\,90\log(\sigma(z)/z)$, a $p$-unit (here $\sigma(z)$ is the Weierstrass sigma function), and let $N_p(d)$ be the actual first-slot Newton series. Then
$$
 u_{d(p+1)}(C)=\frac{(d(p+1))!}{p^{d-1}(d-1)!}b^{d-1}N_p(d).
$$
If $c_p(d)$ denotes the number of base-$p$ carries in $d+pd$, the factorial quotient and (2) give the exact valuation
$$
 v_p(b_r)=\mu_p(d)+v_p(N_p(d)),\qquad
 \mu_p(d)=1+v_p(d!)+v_p(d)+c_p(d).                                  \tag{5}
$$
Indeed $\binom{d+pd}{d}$ supplies the carry number and $v_p((pd)!)=d+v_p(d!)$. No assumption on its digits is needed. For $d=2$, $(2p+2)!/(p(p+1)!)\equiv-4\bmod p$ by removing $2p$ and multiplying the remaining complete unit block. Since $N_p(2)\equiv N_p(1)$, this gives $u_{2p+2}(C)/p\equiv-4b\,u_{p+1}(C)/p\bmod p$ and verifies the relation between the two divided digits in (4).

There is a useful precise lower bound under the original bad hypothesis $N_p(0)=0$. If $v_i=[z^i]e^{-b z^{p+1}/p}C(z)$, the cited native estimate gives $v_p(v_i)\ge-\lfloor i/(5(p-1))\rfloor$. Factoring the first falling factorial gives the restricted series
$$
        N_p(X)=\sum_{j\ge1}(X-1)_{j-1}(p/b)^{j-1}v_{j(p+1)} .
$$
For $j\ge2$ the coefficient scalar has valuation at least $j-1-\lfloor j(p+1)/(5(p-1))\rfloor\ge1$ for $p\ge17$, and these bounds tend to infinity with $j$. Subtracting the value at $0$ in each falling factorial yields a multiple of $X$ in $\mathbf Z[X]$. Thus $N_p(X)-N_p(0)\in pX\mathcal O_p\langle X\rangle$. An infinite usual primary group gives $v_p(b_r)\ge h_p(r)$ at every one of its native weights, where
$$
         h_p(r)=\mu_p(d)+1+v_p(d).                                   \tag{6}
$$

For the actual raw level-one Fourier series set $e_p(r)=\lfloor\log_p\max(1,D_r)\rfloor$. If $B_r(X)=\sum b_{r,i}X^i$, then exactly
$$
 H_r=b_r(E_6/E_4)-\theta V_r(j),\qquad
           V_r(X)=\sum_{i=1}^{\deg B_r} b_{r,i} X^i/i,\qquad
                       p^{e_p(r)} V_r\in\mathcal O_p[X].
$$
Here $e_p(r)$ is only a bound on the denominators of that primitive. For all $a>e_p(r)$,
$$
 U_{p^a}^{(q)} H_r
       \equiv b_r\, U_{p^a}^{(q)}(E_6/E_4)
                                 \pmod {p^{a-e_p(r)}} .              \tag{7}
$$
This follows by $U_{p^a}\theta=p^a\theta U_{p^a}$. It remains valid with the same precision after any cyclic Hecke trace: the trace of $V_r(j)$ is a Newton power-sum polynomial with the same denominator bound. If desired the reference column has a limiting integral form in the space of bounded Fourier series. Factor $qj(q)$ uniquely as $\prod_{i\ge1}(1-q^i)^{m_i}$ with $m_i\in\mathbf Z$ by recursive coefficient comparison. Coefficients of $-\theta\log j$ at $p^{a+1}n$ and $p^a n$ differ by a multiple of $p^{a+1}$ for every $n\ge1$, by their divisor-sum formula; their constant coefficients are both one. This proves convergence in the coefficient supremum norm as $a\to\infty$. It introduces no loss in (7) since $b_r$ is integral and the error of the limit is at least $a+1$.

In particular let $\mathcal P$ be any finite set of sufficiently large native inert primes of the **same** row $r$, all with infinite usual primary group. Set $L=\prod_{p\in\mathcal P}p^{h_p(r)+e_p(r)}$. Then every coefficient of the single extracted raw row $U_L^{(q)}H_r$ is divisible by the common product $\prod_{p\in\mathcal P}p^{h_p(r)}$ at the specified places. The operators at distinct primes commute, preserve integral coefficient series, and the earlier row denominator bound applies to all these coefficients simultaneously. This statement includes every carry in (5). The indices in this last extraction can be large, and the construction does not give a uniform archimedean estimate small enough to contradict (6) at all but finitely many primes.
