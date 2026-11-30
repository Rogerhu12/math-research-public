# R1156. The first transverse Gauss–Codazzi condition at the actual R1154 zeros, and a compatible finite jet repair

Keep the single smooth initial metric of R1151 on a neighborhood of its material circle $l_*=3.11/2$. The corrected finite-frequency circle data in R1154 satisfy Gauss at every address. On every true small-normal-curvature interval of that construction, including the intervals after its six closing corrections, its mixed coefficient is $\sqrt{-K}$ and its transverse normal coefficient is zero. These are valid second-order circle data. They do not have the first transverse compatibility required of a $C^3$ exact continuation on this particular fixed metric.

The defect is computed here on the whole actual affine ellipse, rather than on a circular replacement. In a fixed orientation its normalized size lies strictly between $1.10$ and $1.17$. This is a restriction on the stated circle data and regularity, not an obstruction to every $C^2$ competitor or to an individual $10^{-6}$ approximate field. A small explicit change of the boundary second form removes this first obstruction at finitely many simple zeros. That construction gives a genuine compatible finite jet, with an actual local position polynomial described below; it does not by itself solve the full positive-width equations or the closed shoulder.

The data and notation are those of [R1151](R1151-a-two-channel-sphere-with-a-vertical-dwell-and-a-full-signed-normal-tube-above-one-tenth-of-its-initial-diameter.md) and [R1154](R1154-closed-spatial-incidence-reversal-with-a-subunit-full-shape-operator-and-a-signed-unit-normal-product.md). The fixed-width limiting obstruction of [R1157](R1157-a-bounded-curvature-full-width-limit-has-a-sharp-asymptotic-transverse-constraint-at-the-actual-R1154-station.md) is a separate statement: it concerns a limit of the full fields, whereas the calculation here applies to the boundary jets at a finite frequency.

## 1. An identity that survives exactly at a characteristic label

Let $s$ be true arclength on the material circle and $y$ its signed geodesic normal coordinate for the fixed metric. Thus
$$
 g=dy^2+H(s,y)^2ds^2,\qquad H(s,0)=1.
$$
Set $T=H^{-1}\partial_s$, $W=\partial_y$, and
$$
 k=\langle\nabla_TT,W\rangle=-H_y/H.
$$
The connection is
$$
 \nabla_WT=\nabla_WW=0,\qquad
 \nabla_TT=kW,\qquad \nabla_TW=-kT.
$$
Write the orthonormal second form as
$$
 a=\mathrm{II}(T,T),\qquad b=\mathrm{II}(T,W),\qquad
 c=\mathrm{II}(W,W).
$$
For a $C^3$ isometric immersion these functions are $C^1$. Gauss and the two Codazzi equations are
$$
 ac-b^2=K,\qquad
 a_y=H^{-1}b_s+k(a-c),\qquad
 b_y=H^{-1}c_s+2kb.                                      \tag{1}
$$
For example the first Codazzi equation follows by equating
$(\nabla_W\mathrm{II})(T,T)$ with $(\nabla_T\mathrm{II})(W,T)$; the terms from the displayed connection are $k(a-c)$. Thus neither the transverse coordinate scale nor the signs in (1) are suppressed.

Differentiate Gauss in $y$ and evaluate on the circle at a point where $a=0$. The unknown $c_y$ drops out. Since $H=1$ and $b^2=-K$ at this address, the result is
$$
 \boxed{\quad c b_s-2b c_s-kc^2+4kK=K_y.\quad}             \tag{2}
$$
This requires only first derivatives of the second form and the given smooth metric. It applies to a simple crossing, a tangential zero, or a whole zero interval, provided the asserted $C^3$ exact continuation exists. Reversing $W$ reverses both sides in the corresponding signed convention. Reversing the spatial normal changes all of $a,b,c$ together and leaves the necessary condition unchanged.

In particular, if $b=\sqrt{-K}$ and $c=0$ on an open angular interval containing a zero of $a$, then $c_s=0$ there, and (2) requires
$$
                            K_y=4kK.                      \tag{3}
$$
Imposing the pointwise Gauss equation alone does not supply (3).

## 2. The true frozen ellipse and its intrinsic derivatives

The initial outgoing R1151 meridian, before its fixed horizontal affine map, is
$$
 (r(l)\cos\varphi,r(l)\sin\varphi,z(l)),\qquad
 r_l=\cos\alpha,\quad z_l=\sin\alpha .
$$
Let $\tau=.003$ and $L_h=\operatorname{diag}(1+\tau,1-\tau)$; this is the actual once-fixed affine map, not a changed initial metric. At the material circle in question the original smoothed front is already on its constant left part, and the weak quintic slope gives exactly
$$
 \alpha=-.272,\qquad
 \chi:=\alpha_l={3.75\,10^{-7}\over3.11},\qquad
 \chi_l=0,\qquad 2.536<r<2.541.                             \tag{4}
$$
The value of $\chi_l$ follows from $P''(1/2)=0$ for the original quintic clock. In what follows $C=\cos\alpha>0$ and $S=\sin\alpha<0$ are constants on this material circle, not second-form entries.

Define
$$
 \begin{split}
 J&=\det L_h=1-\tau^2,\\
 B^2&=|L_he_\varphi|^2=1+\tau^2-2\tau\cos2\varphi,\\
 d&=(L_he_r)\cdot(L_he_\varphi)=-2\tau\sin2\varphi,\\
 h&=J/B,\qquad m^2=C^2h^2+S^2,\qquad
 Q=B^2m^2=C^2J^2+S^2B^2.
 \end{split}                                               \tag{5}
$$
The unit angular tangent is $T=L_he_\varphi/B$, and the tangential component of the meridian is $p=Cd/B$. The positively directed intrinsic transverse unit vector is therefore
$$
              W={1\over m}\left(\partial_l-
                              {Cd\over rB^2}\partial_\varphi\right).
                                                               \tag{6}
$$
The plane ellipse has curvature $J/(rB^3)$. Its outer horizontal normal has scalar product $h$ with $L_he_r$. Consequently its geodesic curvature in the direction (6) is
$$
                         k=-{C J^2\over rB^4m}.             \tag{7}
$$
The determinant of the first form in $(l,\varphi)$ is $r^2Q$. Computing its two diagonal second-form entries, or directly applying the fixed affine map to the original normal, gives the actual intrinsic Gauss curvature
$$
                         K={\chi S J^2\over rQ^2}<0.        \tag{8}
$$
The affine denominator in (8) is essential.

All derivatives used next are derivatives of this same fixed metric. Since $(B^2)_\varphi=-2d$, (4)–(8) give
$$
 \begin{split}
 \partial_l\log|K|&={C\chi\over S}-{C\over r}
              -{4SC\chi(B^2-J^2)\over Q},\\
 \partial_\varphi\log|K|&={4S^2d\over Q}.
 \end{split}                                               \tag{9}
$$
By (6), $K_y=WK$ on the circle. Combining (7) and (9) now yields the exact identity
$$
 {K_y-4kK\over K}
 ={C\over mr}\left[
 {4J^2\over B^4}-1-{4S^2d^2\over B^2Q}
 +{r\chi\over S}
 -{4rS\chi(B^2-J^2)\over Q}
 \right].                                                  \tag{10}
$$
Every angular address is included in this expression.

Here are elementary uniform bounds with room in them:
$$
 \begin{gathered}
 .994009\le B^2\le1.006009,\quad
 J^2=.999982000081,\quad d^2\le.000036,\\
 .997\le m\le1.003,\quad
 .994009\le Q\le1.006009,\\
 .268<|S|<.269,\quad .963<C<.964,\quad
 1.20\,10^{-7}<\chi<1.21\,10^{-7}.
 \end{gathered}
$$
The trigonometric inequalities follow, for example, from the alternating Taylor bounds at $.272$. The first term $4J^2/B^4$ in the brackets of (10) is greater than $3.95$. The nonpositive $d^2$ term has magnitude less than $.000011$; $|r\chi/S|<.00000115$; and the last term has magnitude less than $3\,10^{-9}$. Thus the brackets are greater than $2.94$, while $C/(mr)>.963/(2.541\cdot1.003)$, proving the lower bound below. For the upper bound drop the two nonpositive terms, use $4J^2/B^4<4/(.994009)^2$, and use $C/(mr)<.964/(2.536\cdot.997)$. We obtain, uniformly on the whole actual circle,
$$
 \boxed{\quad 1.10<
       {K_y-4kK\over K}<1.17,\qquad
             .000111<\sqrt{-K}<.000115.\quad}               \tag{11}
$$
The last two inequalities follow directly from (8) and the same displayed intervals. These are interval estimates, not a finite angular sample.

In particular $K_y-4kK$ is strictly negative at every address. It cannot vanish at whichever addresses are selected by a finite-frequency curve or by a closing correction.

## 3. Consequence for the specified finite R1154 circle data

In R1154 the cutoff $\Phi$ is identically zero near zero argument. Its mixed entry is consequently $\sqrt{-K}$, and its entry obtained by smooth Gauss division is $c=0$, throughout every sufficiently small true $|a|$ interval. The macro closing correction changes the argument and hence moves those intervals. The same cutoff construction is reapplied to the corrected argument, so the zero-interval identity remains true at the actual corrected zeros.

If a phase has such a zero, an exact $C^3$ extension of those unchanged Cauchy second-form data to any two-sided positive-width band would imply (3). Equation (11) contradicts it. This is already a local contradiction on the fixed genuine metric, independent of the width, the six holonomy equations, and the closing shoulders.

It does not contradict the finite positive-width approximate field in R1154, which has a stated nonzero metric error. It does not exclude a different choice of transverse second-form data. It also does not assert a $C^3$ regularity upgrade for an arbitrary exact $C^2$ immersion: the pointwise differentiation used in (2) was justified by its explicit hypothesis. In particular (11) is not a lower bound on the uniform relative Gram error of all $C^2$ fields. No bound on third derivatives of an approximate competitor has been introduced.

## 4. A small, actual first-jet repair at a finite set of simple zeros

This section specifies what changing the data can repair. Fix one finite-frequency phase for which the zeros $s_i$ of $a(s)$ are finite and simple. Work inside disjoint intervals where the old data have $b=w:=\sqrt{-K}$ and $c=0$. The metric, $a(s)$ and the material labels remain fixed. Put
$$
 D_i={4k(s_i)K(s_i)-K_y(s_i)\over2w(s_i)}.
                                                               \tag{12}
$$
By (11),
$$
              .55w(s_i)<D_i<.585w(s_i)
                  <.0000673.                              \tag{13}
$$
Thus the missing derivative is small, although it is not zero.

Choose a smooth cutoff $\eta$ equal to one near zero and supported in $(-1,1)$. In a sufficiently small disjoint interval of half-width $\ell_i$ replace the transverse entry by
$$
 c_{\rm new}(s)=D_i(s-s_i)\eta((s-s_i)/\ell_i),\qquad
 b_{\rm new}(s)=+\sqrt{a(s)c_{\rm new}(s)-K(s)}.              \tag{14}
$$
Outside these intervals use the old data. For $A_1=\sup|a_s|$ and $D=\max_i|D_i|$, the product in the square root satisfies
$$
 |a(s)c_{\rm new}(s)|\le A_1D\ell_i^2.
$$
Take $A_1D\ell_i^2<w_{\min}^2/2$. Formula (14) then defines smooth real data; near the outer interval boundaries it is exactly the old $b=w,c=0$. Gauss holds identically. At $s_i$ one has
$$
 c_{\rm new}=0,\quad (c_{\rm new})_s=D_i,\quad b_{\rm new}=w,
$$
so (12) makes (2) hold. The change in the matrix values tends uniformly to zero as the intervals shrink:
$$
 |c_{\rm new}|\le D\ell_i,\qquad
 |b_{\rm new}-w|\le A_1D\ell_i^2/w_{\min}.                  \tag{15}
$$
An existing strict bound on the full matrix operator norm is therefore retained with any chosen smaller strict margin. This statement concerns the matrix values, not bounded derivatives independent of $\ell_i$.

There is also an explicit full first transverse jet. On the material circle set
$$
 A_1^*=b_s+k(a-c),\qquad B_1^*=c_s+2kb,\qquad
 C_1^*={K_y-cA_1^*+2bB_1^*\over a}.                       \tag{16}
$$
At every zero the numerator vanishes by (2). Because each zero of $a$ is simple, smooth division extends $C_1^*$ smoothly through it. Thus prescribing
$$
                 a_y=A_1^*,\quad b_y=B_1^*,\quad c_y=C_1^*
$$
satisfies both Codazzi equations and the first normal derivative of Gauss all around the periodic material circle. A multiple zero would require the corresponding higher vanishing order in this division; (14) is not asserted to pay that extra requirement or to give one uniform construction through a birth phase.

The scalar forms just constructed are periodic. Periodicity of scalar forms is not by itself closure of the spatial Cauchy curve. Changing $b$ changes its Darboux transport, so a closed spatial realization would also have to pay its true SE(3) return. No such return is silently inherited from the old circle.

## 5. An explicit local position jet, and what remains

For clarity, the compatibility in (16) can be realized as an actual finite spatial jet on any material angular interval, not just a list of formal scalar equations. Integrate the Darboux system
$$
 \begin{split}
 C_s&=T,\qquad T_s=kW+aN,\\
 W_s&=-kT+bN,\qquad N_s=-aT-bW,
 \end{split}
$$
from one actual orthonormal frame and one position. The resulting local curve has the given metric, angular normal curvature and mixed entry. Define
$$
 Z=C_1^*N-bcT-c^2W,\qquad
 R=(-2bC_1^*-2kbc-cc_s)T-3cC_1^*W
$$
and the genuine local position polynomial
$$
 {\cal F}(s,y)=C(s)+yW(s)+{y^2\over2}c(s)N(s)
                       +{y^3\over6}Z(s)+{y^4\over24}R(s).
                                                               \tag{17}
$$
Its transverse and angular tangents are independent for small enough $|y|$. At $y=0$, its first form is $ds^2+dy^2$. The first two normal derivatives of its full Gram matrix equal those of the fixed Fermi metric. For the third derivatives, direct differentiation gives
$$
 \begin{split}
 \partial_y^3|{\cal F}_s|^2\big|_0
   &=6kac+4bc_s-2aC_1^*-2cb_s+2kc^2\\
   &=8kK-2K_y
    =\partial_y^3H^2\big|_0,\\
 \partial_y^3\langle{\cal F}_s,{\cal F}_y\rangle\big|_0&=0,\\
 \partial_y^3|{\cal F}_y|^2\big|_0&=0.
 \end{split}                                               \tag{18}
$$
For the second equality in the first line use (16) and $ac-b^2=K$. The last two equalities follow from the two tangential components chosen in $R$; its normal component was set to zero because these equalities do not determine it. These formulas check every metric entry. On a fixed compact angular interval the actual complete relative Gram error of (17) is therefore $O(y^4)$, with a finite constant depending on the chosen repaired data. This constant is not uniform as frequency rises, repair intervals shrink, or zeros merge.

Equations (14)–(18) exhibit the first correction that the previously zero transverse entry needs. Exact positive width requires solving the nonlinear Gauss–Codazzi equations beyond this finite jet, and a whole periodic band additionally requires the actual spatial return. The whole closed R1151 sphere requires still more: continuation over its physical shoulder and return to its fixed grip with the same metric and full signed thickness. None of those conditions is supplied by taking $y$ smaller in (17). The computation instead identifies a concrete missing condition, shows that it is not intrinsic to all data for this metric, and provides explicit compatible replacement jets for a genuine continuation attempt.
