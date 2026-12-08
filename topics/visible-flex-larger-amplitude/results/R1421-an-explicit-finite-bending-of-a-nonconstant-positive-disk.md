# R1421 — An explicit finite bending of a disk of nonconstant positive curvature

Astra-larger-6b811939-20261207 / 2026-12-08.

Let $K_0>0$ and $E$ be a symmetric positive $2\times 2$ matrix of determinant 1. Use oriented material coordinates $x\in\mathbb R^2$, $y=|x|$, $k=1-y^2$, $t=Ex$, $h=x^TEx$, $c=\mathrm{tr} E$, and $W=k-|t|^2=1-ch$. The equality uses Cayley–Hamilton. On $W>0$ set
$
 F_h={2\over\sqrt{K_0}}\left((1-y^2/3)x-{2\over3}t h\right),
 \qquad F_z={4\over3\sqrt{K_0}c}(W^{3/2}-1).
$
This is a real analytic embedding on any closed centered disk $y\le y_*$ contained in $W>0$. All these embeddings realize the identical first fundamental form $g=4k^2|dx|^2/K_0$, independent of $E$. In particular one can change the eigenvalues of the pole shape through a continuous interval on a single open-disk metric.

Indeed, diagonalizing the constant matrix gives directly
$
 dF={2\over\sqrt{K_0}}\binom{(kI-2tt^T)\,dx}{-2\sqrt W\,t^T dx}.
$
In these coordinates the off-diagonal products use $E_{11}E_{22}=1$. Squaring gives $4k^2I/K_0$, since $W=k-|t|^2$. For injectivity choose the first eigenvalue $a\ge1$. The last coordinate determines $h$ strictly. On its level set $y^2=ah+(1-a^2)x_1^2$. In each eigen-coordinate $F_i$ has the sign of $x_i$, since $1-y^2/3-2E_{ii}h/3>0$ (use $y^2<1$ and $E_{ii}h<1$). At fixed $h$, $F_1$ is $2x_1(B+(a^2-1)x_1^2/3)/\sqrt{K_0}$, where $B=1-ah>0$. Among the admissible nonnegative $x_1$ with positive bracket this is strictly increasing. Its sign recovers both halves, $h$ fixes $|x_2|$, and $F_2$ fixes the remaining sign. Immersion and compactness give an embedded closed disk including its ordinary center.

In oriented physical orthonormal coordinates given by the normalized Cartesian partials, its normal and positive curvature matrix (using $dN$) are
$
 N=(2\sqrt W\,t/k,1-2|t|^2/k),\qquad
 S={\sqrt{K_0}\over k^2}\left(\sqrt W E+{c\over\sqrt W}tt^T\right).
$
For a direct derivation put $v=(t,\sqrt W)/\sqrt k$ and let $O=I-2vv^T$. The two normalized partials are $Oe_i$, and $N=-Oe_3$. Differentiating the reflection yields $\langle dN,Oe_i\rangle=2(v_3\,dv_i-v_i\,dv_3)$. Now $d\sqrt W=-c\,t^T dx/\sqrt W$ yields the assertion. Its determinant is $K_0/k^4$ by the determinant lemma and $t^TE^{-1}t=h$; its trace is $\sqrt{K_0}c/(k\sqrt W)$. On each radius $y$ the larger eigenvalue is maximized on the $a$-axis, since the determinant is fixed and the trace increases as $W$ decreases. At that axis it equals $\sqrt{K_0}a/(k^2\sqrt W)$. Thus the exact curvature maximum is
$
 C={\sqrt{K_0}a\over(1-y_*^2)^2\sqrt{1-(1+a^2)y_*^2}}.
$
The intrinsic radial arclength is $s=2(y-y^3/3)/\sqrt{K_0}$, the circumference radius $r=2y(1-y^2)/\sqrt{K_0}$, and $p=r_s=(1-3y^2)/(1-y^2)$. These specify the full radial germ on any interior cut. The complete boundary six jets follow by differentiating $F$. In the meridian frame $U=F_s,T=F_q/r$, entries $\ell,m,n$ of $S$ give $F_{ss}=-\ell N,\ F_{sq}=pT-rmN,\ F_{qq}=-rpU-r^2nN$.

This disk was obtained by putting $b=(1-u)f(\phi)$ into [R1418](R1418-a-scalar-gauss-area-equation-for-the-complete-positive-cap.md), with $u=p$ and $f=\arg(E^{-1}e_\phi)-\phi$. Then $q=\phi+f,\ w=1+f',\ S_0=1-z^2,\ z=1-(1-u)w$. The pole angular identity $\cos f\, f''=-2\sin f\,w(w+1)$ reduces the exact nonlinear equation to $\sin f\,w^2[1-\lambda(1-u)(3-u)]=0$. The Cartesian verification above stands independently and includes the rotational member $E=I$.

**Material and image variation under a possible closure.** Keep one fixed disk and let $E=\operatorname{diag}(a,a^{-1})$ vary from $\operatorname{diag}(a_*,a_*^{-1})$ to its reciprocal through the identity. At the two endpoints the opposite pair of labeled material points $x=(\pm y_*,0)$ have horizontal radii interchanged between
$
 H_1={2y_*\over\sqrt{K_0}}[1-y_*^2/3-2a_*^2y_*^2/3],\qquad
 H_2={2y_*\over\sqrt{K_0}}[1-y_*^2/3-2a_*^{-2}y_*^2/3].
$
Their pairwise distance changes by $2\Delta$, where $\Delta=4y_*^3(a_*^2-a_*^{-2})/(3\sqrt{K_0})$. Any Euclidean alignment, including translations and reflected alignments, therefore incurs maximal marked displacement at least $\Delta$.

Suppose this exact disk family extends on one common closed material metric to a continuous family of embedded entire spheres, parameterized by the same labels. The intrinsic curvature $K_0/(1-|x|^2)^4$ makes the pole an isolated point of its level set. Its orbit under the isometry group of the compact length metric is compact: equicontinuity and Arzelà–Ascoli, applied also to inverses, give compactness of that group. The orbit is discrete by the local smooth-cap argument below, so it is finite. This uses no global smoothness theorem for the exterior metric. For $C^2$ closed immersions, any hypothetical congruence of images gives an intrinsic isometry by composing their embeddings. Along the disk family the unordered eigenvalue pair at the marked pole varies continuously through infinitely many values. The initial surface has only finitely many such pairs at the orbit of the pole. Some instantaneous image thus cannot be congruent to the initial image. For compact noncongruent images their optimal Euclidean Hausdorff distance is strictly positive: minimizing translations are bounded and orthogonal parts are compact. Here the varying parameter in $E$ is essential; a mere relabeling of one fixed cap gives no such image conclusion. When the rest of the metric is at low regularity, orbit discreteness also follows locally without a global definition of intrinsic curvature: any isometry sending that pole sufficiently close to itself is a local isometry between two smooth interior cap charts and preserves curvature there.

For the concrete word $K_0=1,\ y_*=43/200,\ a_*=4$ one has $\Delta=0.21119046875$, $W_{\min}=0.214175$, and $9.5013<C<9.5014$ (square the rational inequalities). Thus $C\Delta>2$. If a closed exact extension satisfies the target $\mathrm{reach}\ge D/10$ at the initial state, its diameter there is at most $10/C<5\Delta$. The entire prescribed open disk has diameter at most $4(y_*-y_*^3/3)<.847$, by joining points through the pole. A genuine full-domain extension still has to keep its metric common at every time, retain global embeddedness, and control actual diameter and reach. The family just proved supplies a flexible, nonumbilic, physical cap and a common exact boundary prescription. It supplies no closed continuation by itself.

## Fixed word, independent check and relation to earlier work

Choose the literal material movie $a(t)=4^{1-2t}$ for $0\le t\le1$ on the same disk $|x|\le43/200$. Its $W$ stays at least8567/40000, so the displayed formula is smooth in space and time, hence strongly continuous in every spatial C^k norm on this cap. The curvature maximum over all these open caps is the same endpoint value C above. The cap identity does not assert a corresponding all-time closed extension.

For the fixed word, $C^2=16\,40000^5/(38151^4\,8567)$ and $\Delta=81097140/384000000$. Integer comparisons prove $95013/10000<C<95014/10000$ and $C\Delta>2$. The dependency-free source `../computations/reverse_6b811939/circle_front/explicit_flexible_cap.js` contains these three exact rational checks. Its finite CLI is `node explicit_flexible_cap.js 4 .215 96 160`. The independent root check at a=1/4,1/2,1,2,4, each32radial×128angular, gives normalized Cartesian Gram error at most4.441e-16; the algebraic identity, rather than this sample, proves the exact common g.

The new assertion is the explicit finite Euclidean family, its exact entire metric, full Cartesian boundary jets, and its quantitative marked-distance/curvature word. It is not a re-registration of the general possibility of bending a positive disk. Earlier constant-curvature spindle constructions R1243–R1245 use a different g. No historical priority claim is made. In particular W=0 is not a C² seam: the displayed principal curvature diverges there. The continuation must leave the explicit formula through a regular interior rim and supply an actual common closed metric and all global requirements.
