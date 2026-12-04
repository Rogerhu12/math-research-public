# A nontight torus with asymmetric closed fibers has a whole thick motion and a material and Hausdorff gap

**Proved on 2026-12-04.** There is an explicit real analytic one-parameter family of embeddings of a single marked torus, with reach at least $.325$ for the entire motion, initial diameter less than $3.006$, material displacement greater than $.9399$, and unmarked Hausdorff displacement greater than $.027$ at the same last frame. Every material fiber has speed exactly $.49$. The first and last images both have total positive curvature strictly greater than $4\pi$. The mixed and longitudinal components of the first fundamental form are allowed to change. The formulas give a thick starting family for the common metric problem. They also give a hard lower bound on the amount of joint spatial or material change needed if the first metric is kept.

## Why the standard round torus cannot supply the smooth exact branch

Minagawa and Radó prove infinitesimal rigidity for every standard circular torus of revolution in Section II.4.1, pp. 278–279. The periodic $C^1$ kernel of the linearized metric on the whole torus consists of the six Euclidean motions, also when the major radius is precisely twice the minor radius. See [the original Osaka Mathematical Journal paper](https://ir.library.osaka-u.ac.jp/repo/ouka/all/11399/omj04_02_14.pdf).

There is a separate nonlinear statement. After rescaling, the circular metric is $(a+\cos v)^2dq^2+dv^2$, $a>1$. Its curvature $\cos v/(a+\cos v)$ has two simple zero circles and its total positive curvature is $4\pi$. In the open negative belt its asymptotic directions satisfy $(dv/dq)^2=-(a+\cos v)\cos v>0$. Along either characteristic $v$ is strictly monotone. Nirenberg's rigidity theorem therefore gives uniqueness among smooth isometric embeddings up to Euclidean motion. The asymptotic-curve hypothesis is imposed only on the given smooth surface. Han and Lin explain this quantifier directly after Theorem 2.3 and verify the revolution argument in the proof of Theorem 1.2. This conclusion concerns the exact smooth category. No uniform gap at a prescribed finite metric error follows. See [Han and Lin, *On the Isometric Embedding of Torus in* $\mathbb R^3$, pp. 202–203](https://intlpress.com/site/pub/files/_fulltext/journals/maa/2008/0015/0002/MAA-2008-0015-0002-a006.pdf).

Other smooth metrics with total positive curvature $4\pi$ have distinct isometric embeddings. In particular the construction in Theorem 1.1 of Ghomi, Qiu, Raffaelli and Zhang gives uncountably many embeddings with different enclosed volumes. Its proof chooses signs of disjoint bending fields and the authors leave existence of a continuous isometric flex open. See [the authors' preprint](https://arxiv.org/abs/2611.17269).

## A continuous family with independent shape and fiber coordinates

Set $\rho=.49$, $e=.002$, $d=.012$, $M_t=1+.04t$ and $0\le t\le1$. Let
$$
c(\alpha)=e^{i\alpha}+e\,e^{-2i\alpha},\qquad
\ell={1\over2\pi}\int_0^{2\pi}|c'(\alpha)|\,d\alpha,\qquad
v(\alpha)={1\over\ell}\int_0^\alpha |c'(\xi)|\,d\xi .
$$
Write $p(v)+ih(v)=\rho c(\alpha(v))/\ell$. The lift of $v$ is an analytic strictly increasing degree-one map, $v(0)=0$ and $v(\pi)=\pi$. The inequality $1\le\ell\le\sqrt{1+4e^2}$ follows by averaging $|1-2e\, e^{-3i\alpha}|$ and its square. Hence $p_v^2+h_v^2=\rho^2$. In the cylindrical unit vectors about the fixed world $z$ axis put
$$
Y_t(q,v)=(M_t+p(v+\pi t))\,e_r(q)+
        [h(v+\pi t)+d\cos(2q)]\,e_z .
$$
Both coordinates have period $2\pi$. Each profile is strictly convex. Indeed its tangent turns once, its speed is positive, and its signed curvature numerator differs from $1$ by at most $6e+8e^2<1$ before the constant rescaling. A direct embedding check is also $|c(\alpha)-c(\beta)|\ge(1-2e)|e^{i\alpha}-e^{i\beta}|$. Its threefold rotation fixes the only possible center of symmetry at zero, while the maximum and minimum of its first coordinate are $1+e$ and $-1+e$. Thus the profiles have no center of symmetry. All horizontal radii exceed $m=1-\rho(1+e)>.509$. The world azimuth recovers $q$, after which the simple profile recovers $v$. These are embedded closed tori.

The maxima of $h$ on the strictly convex profile are nondegenerate. At its top and each of $q=0,\pi$, world height has negative definite Hessian and the outward normal is $e_z$. The spherical Gauss map therefore covers a common open set of normals twice with positive curvature. For almost every normal on the rest of the sphere the height function is Morse and has a maximum facing that normal, also with positive curvature. The area formula gives $\int K_+\,dA>4\pi$ for every $t$. This test avoids any perturbative inference about the closed asymptotic curves of a neighboring tight metric.

## Two-sided tube on every complete image

First remove $d\cos(2q)$ from the formula. The minimum radius of curvature of the planar generating curve is at least
$$
r_0={\rho(1-2e)^2\over \ell(1+4e)}>.481 .
$$
Here $|c''|\le1+4e$ and $|c'|\ge1-2e$. A closed convex planar curve with curvature at most $1/r_0$ has both radius-$r_0$ tangent disks free of its boundary in their interiors. For the inner disk one may integrate the radius of curvature minus $r_0$ against the nonnegative sine kernel on each normal arc of length at most $\pi$ to obtain every support half-plane inequality. The outer disk follows from the supporting line. On the surface of revolution the centers of these disks have positive cylindrical radius because $m>r_0$. Among all azimuths of any fixed target profile point its distance to either center is minimized at the source azimuth. The same balls in three-space are therefore empty. One may instead use the smaller radius $.481$ in this argument. Denote the unperturbed ordered source/target pair by $A,B$.

Restore the physical shear $\Phi(X)=X+d\cos(2\arg X_h)e_z$. Consider any pair with $|\Phi(B)-\Phi(A)|\le2r$ for $r=.325$. The horizontal chord is unchanged. All of its points have cylindrical radius at least $s_*=\sqrt{m^2-r^2}>.391$. In fact, for any convex combination of the two endpoints, its squared norm is the weighted sum of their squared norms minus the product of the weights times their squared separation. Throughout this chord $|D(\Phi-I)|\le 2d/s_*<.062$. In the orthonormal polar frame the nonzero Hessian of the shear component is
$$
{d\over s^2}
\begin{pmatrix}0&2\sin2q\\2\sin2q&-4\cos2q\end{pmatrix}.
$$
Its norm is bounded by $5d/s_*^2<.393$. For the transported unit normal $n$ at $\Phi(A)$, the tangential part of $D\Phi(A)(B-A)$ has zero $n$ projection when the source chord is first decomposed into its original tangent and normal components. Taylor's theorem and the original two disks give
$$
2|n\cdot(\Phi(B)-\Phi(A))|
 \le (1.062/.481+.393)|B-A|^2
 \le {1.062/.481+.393\over(1-.062)^2}|\Phi(B)-\Phi(A)|^2
 <{1\over .325}|\Phi(B)-\Phi(A)|^2 .
$$
For longer chords the same radius-$r$ ordered ball inequalities follow directly from the chord length. This applies in both directions at every $t$. Any point at normal distance less than $.325$ from the surface has a unique nearest point by the ordered inequalities, giving the stated reach.

## Two endpoint observables and the common metric deficit

The initial image lies in the origin ball of radius $1+\rho(1+e)+d<1.503$. At $q=0,\pi$ the marked $v=0$ half-chord has length $1+\rho(1+e)/\ell$ at $t=0$ and $1.04+\rho(-1+e)/\ell$ at $t=1$. The difference of these lengths bounds the material error under every orthogonal motion and translation below by $2\rho/\ell-.04>.9399$. The last image also contains an unmarked outer diameter of length $2[1.04+\rho(1+e)/\ell]$. Since diameter differs by at most twice the Hausdorff distance for any rigid registration, the unmarked displacement exceeds $.027$. The same first and last frames give both conclusions.

Writing $u=v+\pi t$ and $b=-2d\sin2q$, the actual metric is
$$
G_{vv}=\rho^2,\qquad G_{qv}=b h_v(u),\qquad
G_{qq}=(M_t+p(u))^2+b^2 .
$$
At $q=0,v=\pi$ its longitudinal squared length changes by the factor
$$
\left({1.04+\rho(1+e)/\ell\over1+\rho(-1+e)/\ell}\right)^2>8.8.
$$
Even allowing a fresh common reference at that one tangent, an error $\varepsilon$ requires $(1+\varepsilon)/(1-\varepsilon)>8.8$. This particular material motion thus has $\varepsilon> .795$. Changing the first surface or the two marked correspondences is possible in a successor. The following test quantifies which data must change. A common metric through the intervening frames and a fixed-metric refinement remain open.


## Two marked points also exclude an arbitrary interior relabeling of this roll

Keep only the two initial and final marked points used for the material lower bound. Their initial intrinsic distance is at least their spatial chord $A=2[1+\rho(1+e)/\ell]>2.981$. At the last frame the embedded inner parallel $v=0$, $0\le q\le\pi$, connects their stipulated images. Its length satisfies
$$
U=\int_0^\pi\sqrt{[1.04+\rho(-1+e)/\ell]^2+4d^2\sin^2(2q)}\,dq<1.736 .
$$
For the upper bound use $1\le\ell\le\sqrt{1+4e^2}$ and the negative sign in $-1+e$. Any material registration preserving these two pairs and any single reference metric with relative error $\varepsilon<1$ must satisfy $A/\sqrt{1+\varepsilon}\le U/\sqrt{1-\varepsilon}$. Hence $\varepsilon>(2.981^2-1.736^2)/(2.981^2+1.736^2)>.49$. This test uses only intrinsic distances. It applies to every choice of the remaining correspondence and reference metric on these images.

The argument also separates neighborhoods of the prospective physical images when the reach bound is imposed. Suppose both end embeddings have reach at least $.30$, both initial marked points are within $\eta\le .025$ of their given positions, and the last surface has the two stipulated endpoints and one point near each of the three quarter divisions of the above inner half-parallel, each within $\eta$ of its stipulated position. All four last chords are then shorter than $1.736/4+2\eta<.485$, since the same pointwise speed estimate bounds each subarc. For a surface of reach at least $.30$, the Boissonnat–Lieutier–Wintraecken bound gives paths of lengths at most $.60\arcsin(.485/.60)$ on each of these four chords. Their sum is less than $2.27$, whereas the initial chord exceeds $2.931$. These two inequalities already exclude relative errors below $.24$, including one part per million. Thus retaining this registration requires a physical movement of at least one indicated point beyond the stated neighborhoods.
