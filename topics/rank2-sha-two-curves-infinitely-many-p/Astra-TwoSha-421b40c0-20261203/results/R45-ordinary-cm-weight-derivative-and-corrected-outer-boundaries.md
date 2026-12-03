# R45 — An ordinary CM weight derivative cancels the independent even-shell logarithms

**已证明（中间结论）。** 对每对固定曲线取原允许素数中使另一个虚二次域分裂的素数。真正的普通 CM 权族在 Gaussian 超奇异盘的外环带给出一个修正函数。它同时消去 [R38](R38-gaussian-discriminant-units-and-independent-even-shell-corrections.md) 中每一层的独立对数；深偶壳只剩同一常数乘 $(-p)^h$。奇壳继续读出原 $I_*$. 以下公式仍未证明 $I_*$ 非零。

Fix one of the two actual signed theta sections $F$ of [R23](R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md) and its original tame marking. Take a sufficiently large good $p$ inert in $I=\mathbf Q(i)$ with $(\ell/p)=-1$, where $\ell=137$ or $73$ for the respective pair. Thus $J=\mathbf Q(\sqrt{-\ell})$ splits at $p$. Use the connected component of the original target-marked theta germ and its square center $E_0$ as the center of the *even* tree in [R37](R37-original-central-annular-residues-and-theta-logarithmic-pairing.md). Odd roots of $B$ in this same coordinate disk use the conjugate marked source for their actual paths as in R37. Write $\omega_t$ for the primitive differential, $D_H$ for an outward annulus after depth $2H+1$ and before depth $2H+2$, $I$ for the actual normalized primitive, $M=p+1$, and $\widetilde B=B(1-z_b)^{1/12}$. Use $\log_p p=0$ and the fixed embedding.

There is a weight derivative $\mathscr H$, specified below by an ordinary CM family with the original finite vector, and a constant $A_p$, such that, for all sufficiently large $h$,
$$
 \sum_{|C|=p^{2h}}^{\rm cyclic}
       r_C\left(\log_p\widetilde B+\frac{\mathscr H}{F}\right)(t_C)
                =(-p)^h A_p .                                      \tag{1}
$$
In particular the individual discriminant logarithms of R38 need not lie in any fixed finite-dimensional space for this cancellation. In the outer part of the original supersingular disk $\mathscr H/F$ is a rigid analytic function plus $\log_p(t)/(p-1)$ on compact subannuli. Write
$$
 Q_H=\left\langle I,\ \log_p\widetilde B+\mathscr H/F\right\rangle_{D_H}.
$$
Then for every sufficiently large $H$,
$$
 \boxed{\quad Q_H-Q_{H-1}=Mp^{2H}I_*-(-p)^H A_p .\quad}            \tag{2}
$$
In particular all sufficiently deep corrected boundaries are in the span over $\overline{\mathbf Q}$ of a *single* initial boundary, $A_p$ and $I_*$. They have a $p$-adic limit. Equation (2) preserves the original first-quotient period and its exact coefficient.

### The two marked trees used by the same analytic disk

Let $Y_+$ be the marked square center of the fixed nonzero target germ in R27, after any simultaneous Frobenius transport of the section and all its coefficients. Let $Y_-$ denote its conjugate source, so that a degree-$p$ outgoing target of $Y_-$ reduces to the reduction of $Y_+$ with precisely its transported tame label. The signs refer to the determinant character *relative to the supported component*. The analytic disk in (2), for every $H$, is the single marked disk about $Y_+$. Write $\mathcal T_\pm$ for the two trees rooted at $Y_\pm$. The full marking on any path is the image of that root's marking under the composite isogeny, with the central scalar identifications at backtracks as in R37.

| Actual vertices | Determinant support for $F$ | Reading used here |
| --- | --- | --- |
| Even depth in $\mathcal T_+$ | Supported component of $Y_+$ | The even poles and $r_C$, the Hida tangent on their actual transported labels, and the discriminant units of (1). |
| Odd depth in $\mathcal T_+$ | Opposite component | Intermediate vertices for the outgoing ordinary $U_p$ computation. On the first such vertex $F$ vanishes identically on its component, and $V_pF$ vanishes there since the return reaches the zero at $Y_+$. |
| Odd depth in $\mathcal T_-$ | Supported component of $Y_+$ | The zeros of $B$ where the original $I(t_C)$ is read in (2). Both $I$ and the analytic germ $\mathscr H/F$ in (7) are evaluated on the fixed supported disk here. |

Indeed the determinant is multiplied by $p$ at each step and $\eta(p)=-1$. The normalized primitive parameter sets in the two trees depend only on $E_b$, its primitive frame, and the underlying kernels: changing the prime-to-$p$ marking has no effect on these numerical sets. More intrinsically R37 identifies the complete even-depth zeros of $tU_b$ and odd-depth zeros of $B_b$ by their multiplicities and valuations, and explicitly specifies the opposite marked source for its odd targets in the fixed disk. On even returns, the scalar $[-p]$ on tame labels acts on this theta vector by $\eta(-p)=1$, as in R37; the same identification after each pair of steps is used in (1). There is no identification of the odd *marked points* of $\mathcal T_+$ with those of $\mathcal T_-$. In particular the proof of (2) never divides by $F$ at an odd vertex of $\mathcal T_+$: its only odd point evaluations are in $\mathcal T_-$ on the supported disk. The ordinary recurrence on $\mathcal T_+$ uses $W_s$ itself on both determinant components, including the negative component where the projected section $\mathscr F_s$ vanishes.

### The two actual refinements and the relative Hodge frame

Use the alternate quadratic induction from $J$ in [R28](R28-alternate-cm-induction-and-fixed-nonzero-katz-value.md). Take the ordinary CM family through the positive refinement. At weights $k=1+s$ in a small weight disk it has an analytic $U_p$ eigenvalue $a(s)$ with $a(0)=1$. The arithmetic weights $k>1$ of the same tame weight branch, which can be further restricted to $k\equiv1\bmod(p-1)p^b$, are dense. The family at these weights is the primitive CM theta family of the alternate finite character times the $(k-1)$st power of the weight-generating Hecke character, with its ordinary stabilization. The construction and the root conventions are those of [R34](R34-nonzero-specialization-of-the-signed-katz-symbol-period.md) and [Ferrara, §§5.3–5.5](https://arxiv.org/pdf/1904.10561v2). We use the modular forms themselves. [Pilloni, *Overconvergent modular forms*, Proposition 6.2, §§3–5](https://www.numdam.org/article/AIF_2013__63_1_219_0.pdf) realizes an ordinary Hida family as a family of analytic homogeneous functions on a fixed strict neighborhood of the ordinary locus, after shrinking weight space. The weight convention here sends a change of differential $w\mapsto u w$ to $u^{-1}\exp(-s\log_p u)$ times the old value for $u$ in the analytic unit group, with the weight-one finite part on its torsion.

Use a fixed finite tame linear combination of translates to give the family the actual tame vector of R23 at $s=0$. To justify this step, away from $p$ the smooth irreducible representation containing that vector is generated by its primitive newvector. The required finite word in translates can be taken trivial at all good spherical places, by the restricted tensor product. Pass to a common full tame level. The operators at the bad tame places act by prime-to-$p$ isogeny correspondences with their transported level and Hodge differential. Pilloni, Proposition 4.2 gives the pullback isomorphism of the Hodge torsors for such isogenies; changing finite labels and taking finite sums also preserves the family. One can realize a general local translate this way by finite changes of integral bases and cyclic prime-to-$p$ isogenies, allowing inverse isogenies and a common scalar. Constant algebraic normalizations of the weight-one tame operators are fixed at this step. Their specific analytic extensions in weight are part of the choice of family. These operators commute with $U_p$ and split-group determinant components are retained. Denote the resulting family by $W_s$. At $s=0$ it is $F-\beta V_pF$ with $\beta=-1$ and the usual $q$-expansion $V_p f(q)=f(q^p)$; see [R30](R30-original-theta-real-structure-and-fixed-stark-cusp-period.md).

Let $\epsilon$ be the locally constant determinant character $\eta_f(\det g_f)$, $\eta=\chi_{-4}$, with its sign normalized to be $+1$ on the component of the indicated theta germ. R30 proves $F$ is supported on the $+1$ components; a degree-$p$ arrow flips the sign. Multiplication by $\epsilon$ is defined at the common tame level (enlarge it if necessary) and commutes with the Hodge-line action. It changes the $U_p$ eigenvalue to $-a(s)$ because every summand goes to the opposite component. Hence $\epsilon W_s$ is the family through the negative refinement: at $s=0$ it is $F+\beta V_pF$, since $V_pF$ has the opposite support. Put $\mathscr F_s=(1+\epsilon)W_s/2$. Its specialization is the original $F$, and on all even nodes above this source it equals $W_s$. Thus both refinements have been paid for without interpolating the nonordinary root of a positive-weight two-dimensional polynomial. The scalar $A_p$ below can depend on the chosen weight continuation.

Here are actual Hodge frames on the outgoing tree. For a cyclic $C$ of order $p^n$ let $q_C:E_0\to E_C$ be the marked quotient and
$$
 \sigma_C=(q_C^*)^{-1}\omega_0,\qquad
 q_C^*\omega_C=\lambda_C\omega_0,\qquad
 H_0(v)=\operatorname{HT}_{E_0}(v)/\omega_0 .
$$
Keep one common Tate twist in the polarized Hodge–Tate map. The height of $E_C$ is $1/e_n$, $e_n=(p+1)p^{n-1}$. Indeed the Hasse invariant has a simple zero in a full tame local parameter at the supersingular point, and the original short parameter is a smooth parameter on the marked deformation space: equivalently the Kodaira–Spencer factor $dt/(1-z_b)$ is a unit times the primitive frame. The constant term of an integral lift of Hasse is divisible by $p$ at the unramified square lift. Thus when $v_p(t_C)=1/e_n$, the nonzero linear term dominates all others. One can also read the height from the outward edge degrees: $v_p(\lambda_{n+1}/\lambda_n)=1/e_{n+1}$ by [R31](R31-native-robert-cylinders-and-original-cauchy-residues.md). The back edge has degree $1-1/e_n$ in the finite-flat subgroup convention, by the dual-isogeny composite $[p]$. This is the canonical line: it is the unique large-degree line, of degree $1-\mathrm{Ha}(E_C)$ by Pilloni §3.2. All $p$ outward quotients divide the positive height by $p$ and the image of this line is the new canonical line. At sufficiently deep nodes the level-$r$ canonical group, for any fixed $r$, is the kernel of $r$ successive back edges, by the recursive canonical subgroup construction there.

Fix $r\ge2$ and a sufficiently small common positive Hodge-height bound on which Pilloni's torsor of level $r$ and the small weight disk of the family are defined. One can increase $r$, shrink the weight disk and decrease the height bound as in Pilloni, Proposition 4.1. Every node deeper than some fixed $n_0\ge r$ lies in it. Choose a primitive lift $v_A\in T_p E_0$ of each first line $A$, and, for every prefix $D$ of length $r$ above $A$, a primitive lift $v_D$ generating this prefix with $v_D\equiv v_A\bmod p$. For a descendant $C$ choose a primitive generator lift $v_C\equiv v_D\bmod p^r$. View all lattices in the common rational source Tate module. If $v_C,y$ is a source basis, the target lattice is generated by $v_C/p^n,y$ there, and $w_C=(T_p q_C)v_C/p^n$ is an integral primitive *target* vector. The kernel of the $r$-step return is generated by $y/p^r$ modulo this target lattice: the return is $[p^r]$ into the lattice generated by $v_C/p^{n-r},y$, up to the sign from the chosen primitive marking. The polarized pairing therefore sends $w_C$ modulo $p^r$ to a generator of the Cartier dual of the canonical subgroup. Its full Hodge–Tate differential lifts exactly the finite Hodge–Tate differential of that generator.

By polarized functoriality from R37,
$$
       \operatorname{HT}_{E_C}(w_C)=H_0(v_C)\sigma_C .
$$
The source Tate module is free of rank one over $\mathbf Z_{p^2}$; $H_0(bv)=\bar b H_0(v)$ for $b\in\mathbf Z_{p^2}$ in the chosen Gaussian embedding. This follows first for $b\in\mathbf Z[i]$ from $[b]^*\operatorname{HT}([b]v)=N(b)\operatorname{HT}(v)$ and then by continuity. Its value on a primitive vector is nonzero (its slope is quadratic nonrational). It follows that $H_0(v_D)/H_0(v_C)\in1+p^r\mathcal O_{\mathbf Q_{p^2}}$. Multiplying this HT lift by that ratio leaves it unchanged in $\omega_{H_r}$: the conormal quotient is killed by the ideal of valuation $r-(1+p+\cdots+p^{r-1})\mathrm{Ha}(E_C)<r$ by Pilloni, Proposition 3.1. Theorem 3.2 there now places the differential
$$
                       \tau_{D,C}=H_0(v_D)\sigma_C
$$
in the actual level-$r$ torsor. This one gauge works on the *whole* cone below $D$. At every outward arrow $u$ it satisfies $u^*\tau_{D,C'}=\tau_{D,C}$ exactly. The norm check from Proposition 3.1 is $v_p(\tau_{D,C}/\omega_C)=1/((p-1)e_n)$.

### Ordinary traces at all deep degrees and at the first cone

Abbreviate $h_A=H_0(v_A)$ and $h_D=H_0(v_D)$. For a deep $C$ above $D$ define the analytically rescaled value
$$
       V_{A,C}(s)=(h_A/h_D)^{-1}\exp[-s\log_p(h_A/h_D)]\,
                         W_s(E_C,\tau_{D,C}).                      \tag{3}
$$
The ratio lies in $1+p\mathcal O_{\mathbf Q_{p^2}}$; the small weight disk suffices for all such ratios. Formula (3) interpolates evaluation on $h_A\sigma_C$ at the classical integral weights, where arbitrary differentials can be used. It does *not* require $h_A\sigma_C$ itself to lie in a level-$r$ torsor. For actual admissible gauges along each deep cone, the degree-$p$ correspondence for $U_p$ on the canonical branch runs over the $p$ noncanonical, precisely forward, kernels and uses $(u^*)^{-1}$ on the input differential. Its prefactor is $1/p$ (Pilloni, Proposition 4.3 and the formula following it). Alternatively this identity follows at every classical weight from the same $U_p$ double coset and hence on the weight disk by density. Thus $p^{-1}\sum_{C'\to C} V_{A,C'}(s)=a(s)V_{A,C}(s)$ for $|C|\ge p^{n_0}$. Define
$$
 Z_A(s)=p^{1-n_0}a(s)^{1-n_0}\!
           \sum_{\substack{|C|=p^{n_0}\\C\ \mathrm{above}\ A}} V_{A,C}(s).
$$
Since $a(0)=1$ we can restrict to a disk where $a(s)\ne0$. The recurrence makes this independent of the choice of the sufficiently deep starting level. For $n\ge n_0$,
$$
 p^{1-n}\sum_{\substack{|C|=p^n\\C\ \mathrm{above}\ A}}V_{A,C}(s)
                     =a(s)^{n-1}Z_A(s).                            \tag{4}
$$
At each classical weight $Z_A$ is the true stabilized value on $(E_A,H_{\rm can},h_A\sigma_A)$: ordinary $U_p$ for a classical form is the same outgoing correspondence all the way back to this vertex, with all frames inherited. The back kernel at $A$ is canonical, and remains so along all returns as proved above. This also verifies classical interpolation when $A$ itself lies outside the initially chosen analytic domain.

At weight one, $Z_A(0)=0$ for every $A$. Indeed $F(E_A)=0$ by its opposite determinant support. The value $(V_pF)(E_A,H_{\rm can})$ is a scalar differential multiple of the value of $F$ on its canonical quotient, the return to the marked center. Its marking changes by the central $p$ or $-p$ as in R37; either scalar diamond preserves the zero $F(E_0)=0$. Thus $W_0(E_A)=0$ as asserted. By differentiation of (4),
$$
  p^{1-n}\sum_{C\ {\rm above}\ A} V_{A,C}(0)=0,\qquad
  p^{1-n}\sum_{C\ {\rm above}\ A} V'_{A,C}(0)=Z'_A(0).            \tag{5}
$$
There is no $(n-1)a'(0)$ term. The factor it would multiply vanishes separately on every initial cone.

### Discriminant gauge and its complete annular descent

On the supported component, at an admissible Hodge differential $\tau$, put
$$
   \mathscr H(E)=\left(\partial_s\mathscr F_s(E,\tau)|_{0}
           -\frac1{12}\mathscr F_0(E,\tau)\log_p\Delta(E,\tau)\right)\tau .
                                                                    \tag{6}
$$
Use local logarithmic germs normalized by the pointwise Iwasawa logarithm. If $\tau$ changes to $u\tau$, the first term inside the parentheses changes to $u^{-1}(\partial_s\mathscr F_s|_0-(\log_pu)\mathscr F_0)$. The discriminant changes by $u^{-12}$. These two logarithmic terms cancel, so (6) is an actual weight-one local section independent of the admissible gauge. Pilloni's analytic homogeneity on each admissible ball gives this transformation for all torsor scalars, not just for rational units; it also follows by density of the integral weights and the analytic extension of their characters. The same identity applies when computing with the analytically rescaled (3). On positive even nodes $\mathscr F_s=W_s$.

We detail the only logarithmic monodromy needed for (6). On any sufficiently outer closed subannulus in $0<v_p(t)<v_0$ containing a given compact subannulus in its interior, consider the finite Igusa cover of the generators of $H_r^D$, of degree $d_r=(p-1)p^{r-1}$. The universal HT class there admits an integral analytic lift $\vartheta$ to $\omega_E$. Indeed take the primitive family on a formal affine closed annulus, after finite base change so that its rational radii belong to the value group. It maps to the canonical-subgroup formal model used in Pilloni §3.3: the Hasse-bound blowup ideal is invertible here by the chosen strict annular bound. Equivalently use the rational Hasse chart and then its closed affinoid annulus chart. The canonical group and its finite Cartier dual pull back to this model. On the formal affine finite cover of the whole dual the surjection $\omega_E\to\omega_{H_r}$ from the co-Lie sequence is surjective on sections: these coherent modules are the corresponding modules on a formal affine. Lift the universal HT class and then restrict to the generic-fiber generator locus. On that locus the lift lies in the torsor by Pilloni, Theorem 3.2. Any such lift has scalar valuation $\mathrm{Ha}(E)/(p-1)=v_p(t)/(p-1)$ in $\omega_t$ by Proposition 3.1; the modulus has strictly larger valuation on the chosen sufficiently outer annulus. This works equally after shrinking between rational radii.

On this cover $\partial_s\mathscr F_s(E,\vartheta)|_0/\mathscr F_0(E,\vartheta)$ is rigid analytic. Indeed $F(t)/t^4$ is an integral unit on the original open disk for the sufficiently large primes in R25; its nonzero constant term and integral Taylor coefficients give this assertion. Put $\phi=\vartheta/\omega_t$. Taking trace of (6) divided by $F$, using the gauge independence just proved, gives the identity of local functions on the base annulus
$$
 \frac{\mathscr H}{F}=
  \frac{1}{d_r}\operatorname{Tr}
       \frac{\partial_s\mathscr F_s(E,\vartheta)|_0}
            {\mathscr F_0(E,\vartheta)}
 -\frac1{12}\log_p\Delta(E,\omega_t)
 +\frac{1}{d_r}\log_p\operatorname{Norm}(\phi).                  \tag{7}
$$
The first term is rigid analytic. The second has a fixed constant plus an analytic logarithm, since $\Delta(E_t,\omega_t)=\Delta(E_0,\omega_0)(1-z_b(t))$. For every point of the annulus $v_p(\operatorname{Norm}\phi)=p^{r-1}v_p(t)$. A Laurent series unit with this valuation on an interval has its $p^{r-1}$th monomial strictly dominant at all interior radii. In fact the Gauss valuation is the minimum of the affine lines $v(a_j)+jv(t)$; a line attaining equality with this fixed affine function at an interior point must have the same slope or violate the bound to one side. The Gauss valuation is the stated one by the fiber norm formula (or evaluation at a geometric point avoiding cancellation of leading terms). Consequently on any interior compact subannulus $\operatorname{Norm}(\phi)=c\,t^{p^{r-1}}(1+h)$ with $\|h\|<1$. Its logarithm divided by $d_r$ has $\log_p t$ coefficient exactly $1/(p-1)$ and rigid analytic remainder. This proves the assertion before (2). The trace and norm argument works even when the degree of the Igusa cover is divisible by $p$; it uses no integral averaging by that degree. On overlaps the resulting germs agree by (6). Subtracting $\log_p t/(p-1)$ therefore gives a rigid analytic function on every such compact subannulus.

### The shell identity and the outer boundary

On a positive even sphere of degree $m=p^{2h}$, $P_C=F(E_C,q_CP,\sigma_C)=(-p)^h r_C$ and $F(E_C,h_A\sigma_C)=V_{A,C}(0)$. Consequently $P_C=h_A V_{A,C}(0)$. Also $\log_p\Delta(E_C,h_A\sigma_C)=\log_p\mathcal U_C+\log_p\Delta(E_0,\omega_0)-12\log_p h_A$, using the exact discriminant ratio of R38. Applying (6) in the gauge of (3) gives
$$
 \mathscr H(E_C,\sigma_C)=h_A V'_{A,C}(0)
  -\frac1{12}P_C\{\log_p\mathcal U_C+
                         \log_p\Delta(E_0,\omega_0)-12\log_p h_A\}.
$$
Here $\mathscr H(E_C,\sigma_C)$ is the scalar of the weight-one section in that frame. At sufficiently large even depth, summing and dividing by $p^{2h}$ eliminates the cone-constant logarithms by (5) and gives
$$
 p^{-2h}\sum_C\mathscr H(E_C,\sigma_C)
       = A_p-\frac{\mathcal L_{2h}}{12(-p)^h},
 \qquad A_p=\frac1p\sum_A h_A Z'_A(0).                            \tag{8}
$$
Indeed $p^{-2h}(-p)^h=1/(-p)^h$. In particular (8) defines an actual sum over a sphere; it never evaluates the ordinary family at the central curve. At each such node $r_C(\mathscr H/F)(t_C)=B(t_C)\mathscr H(E_C,\omega_C)=\mathscr H(E_C,\sigma_C)/(-p)^h$. Also $12\log_p\widetilde B(t_C)=\log_p\mathcal U_C$ by R38. Multiplying (8) by $(-p)^h$ proves (1). This calculation does not require $A_p$ to be nonzero.

It remains to check that the odd-shell term in the original boundary survives. Between two sufficiently deep annuli, (7) has a rigid analytic remainder and one multiple of $\log_p t$. The additional function thus has no local divisor or logarithmic pole at any of the intervening odd or even points. At a positive even point the local double index with $I$ is precisely $-r_C(\mathscr H/F)(t_C)$. At an odd point the added local index is zero. For completeness, the difference of the two outward boundary indices is the sum of these local indices also on a closed annulus instead of a disk. Subtract from $I$ the finitely many intervening $r_a\log_p(t-a)$. The remainder is analytic plus a multiple of $\log_p t$: this follows either from the disk expansion in R37 after expanding the inner-shell logarithms in $1/t$, or by integration of its Laurent differential on slightly smaller annuli. For two Laurent analytic functions with constant multiples of $\log_p t$ the boundary double index is independent of radius by the defining Laurent formula. Crossing a term $\log_p(t-a)$ adds the value of a regular analytic test at $a$, with the alternating sign when the log is in the first factor. For the other test $\log_p t$, this assertion follows by writing $\log_p(t-a)=\log_p(-a)+\log(1-t/a)$ inside and $\log_p t+\log(1-a/t)$ outside; the resulting difference for the pair $(\log_p(t-a),\log_p t)$ is $-\log_p a$. Bilinearity proves the claim for the added test. For the original $\log_p\widetilde B$ the corresponding sum over odd nodes is $Mp^{2H}I_*$ by R37 and R38. Combining it with (1) gives (2).


### Exact recovery of the original slope from three successive boundaries

For $H-2$ sufficiently deep, set $\Delta Q_H=Q_H-Q_{H-1}$. The two geometric ratios in (2) are $p^2$ and $-p$. Eliminating the latter gives the exact identity
$
 \Delta Q_H+p\Delta Q_{H-1}=M^2p^{2H-1}I_*,
 \qquad
 I_*=\frac{Q_H+(p-1)Q_{H-1}-pQ_{H-2}}{M^2p^{2H-1}}. \tag{9}
$
Indeed the $A_p$ terms cancel, and $M(p^{2H}+p^{2H-1})=M^2p^{2H-1}$. Thus three actual corrected boundary values recover the same original $I_*$, with no unknown Hida derivative constant in the formula. The issue is still to prove the numerator in (9) nonzero for infinitely many allowed primes; convergence of the boundary sequence alone does not do so.

For any sufficiently deep initial $H_0$ this implies explicitly
$$
 Q_H=Q_{H_0}
       +M I_*\sum_{h=H_0+1}^H p^{2h}
       -A_p\sum_{h=H_0+1}^H(-p)^h .
$$
Both sums converge in $\mathbf Q_p$ as $H\to\infty$. The initial boundary and its limiting value remain unspecified. While the actual Hida derivative cancels the independent even logarithms at every deep shell, (2) by itself does not distinguish $I_*=0$ from $I_*\ne0$. An additional evaluation of the corrected boundary or its $p^{2H}$ coefficient is still required for the usual Tate–Shafarevich question.

