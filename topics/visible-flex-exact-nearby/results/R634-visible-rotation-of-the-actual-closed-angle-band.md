# Visible Hausdorff displacement on the entire exact closed-angle annulus

Let $A$ be the compact material annulus bounded by the two actual turning circles of the locked R607 metric. Use the **single-valued true immersion** $X$ and center of [spatial closure](R634-closing-the-spatial-period-on-the-physical-two-turn-annulus.md). There is a rigid phase rotation $R$ of angle $\pi/3$ about its own threefold axis such that
$$
 d_H(RX(A),X(A))>.2107588>.05\operatorname{diam} X(A).
$$
The same lower bound holds if the entire image is completed on both sides by any surface whose radial projection from this center is one-to-one, with the original annulus unchanged. The diameter comparison for such a completion holds if its diameter is at most $4.212$. This is an actual displacement of the static annulus under rotation. A family with stationary material grips on a closed surface requires more.

Use the [radial projection theorem](R634-all-proximal-normals-of-the-physical-two-turn-annulus.md) on $A$. Let $r=|X|$, $n=X/r$, and use $r_A$ for the radius of the R607 approximate scalar and $\bar r$ for the R489 reference. By the [true latitude theorem](R634-fixing-the-actual-latitude-on-the-two-closed-angle-meridians.md), $Rn(p)=n(p_0)$ exactly at the same wide point and in the **same** narrow interval as in [R489](R489-a-full-image-displacement-and-reach-tube-on-the-actual-threefold-scalar-reference.md). The reference frame can be unrolled with $|\theta|\le\pi$. The [spatial bounds](R634-the-spatial-frames-and-curvatures-of-one-closed-angle-annulus.md) give
$$
 |r-r_A|<.000030854,\qquad
 |(\partial_T,\partial_\theta)(v-v_A)|/w<.00050907.
$$
The first follows by taking norms in the ambient position comparison. Thus $|r-\bar r|<.000039$, $r>1.0839$, $r<2.104$ by the latitude proof and the R489 radius bounds. In particular the annular diameter is below $4.208$. Since $|\partial r_A|/w\le1$, the Euclidean norm of the two-component derivative discrepancy obeys
$$
 |\partial(r-\bar r)|/w<
 (.00050907+.000030854)/1.0839+\sqrt2(.000060)<.0006 .
$$

On the R489 rectangle $\mathcal R=[.18,.85]\times[-.32,.32]$ use the same four successive $b$ values $.43,.60,.70,.76$ with internal breaks $.29,.44,.52$, and $c=.64$. The rectangle lies strictly between the two turns. On it set
$$
 D_a=\operatorname{diag}(w^2-a^2 b^2r^2,\ w^2-a^2 c^2r^2).
$$
The original interval calculation over all the radius and metric tolerances of R489 gives $D_1>0$ and $|D_1^{-1/2}\partial\bar r|^2<.884$ for the present $w,r$. In this use of the original rank-one test one takes **zero** derivative perturbation. All radius and metric perturbations remain independently enclosed. For $a=.9998$ one has $D_a\ge D_1$ and $D_a\ge(1-a^2)w^2 I$. Hence
$$
 |D_a^{-1/2}\partial r|<\sqrt{.884}+.0006/\sqrt{1-a^2}<.971 .
$$
This proves $n^*g_{\mathbb S^2}\ge a^2(b^2dT^2+c^2d\theta^2)$ for the actual immersion, since its metric gives $n^*g_{\mathbb S^2}=(w^2 I-\partial r\otimes\partial r)/r^2$.

Take a shortest **spherical** arc starting at $n(p_0)$. As long as it stays inside $n(\mathcal R)$ it lifts to the rectangle. Reaching its boundary costs at least $a e$ with $e=.2048$ by the R489 first-exit calculation. Every point of the annulus outside the rectangle has direction outside its interior by injectivity. Thus the distance from $R X(p)$ to such a point is at least $r(p)\sin(a e)\ge a\,r(p)\sin e>a(.23177)$. The same argument applies to every additional point of any injective radial completion. For a point $q$ in the rectangle the angular lower bound is $a d_0$, where $d_0$ is precisely the R489 minimum of $e$ and the flat distance in $(\int b,c\theta)$ to the full narrow interval. Concavity gives $\sin(a d_0/2)\ge a\sin(d_0/2)$. The radial term in the squared distance is nonnegative, so the complete distance is at least $a$ times the lower expression used on the 58404 accepted R489 boxes. The original radius intervals still apply at both points. Consequently the distance to the **entire** image exceeds $.9998(.21080102)>.2107588$. A single point of the rotated image proves the Hausdorff lower bound.
