# Boundary longitudes and heights of two actual receiving disks with nearly flat cores

Choose the positive round-normal extensions of [the southern and northern cuts](R634-the-southern-round-cut-and-the-spatial-height-of-both-circular-receivers.md), with southern pole height $h=.234$ and northern height $h=.300$. The polar metric may be continued after the cut so that the actual whole positive receivers, in their marked material coordinates, have the following strictly bounded discrepancies from their respective incoming spatial rims. Use arclength for a prime, the original root radius $w_0$ as length unit, and allow one axial translation on each disk.

| quantity | south | north |
|---|---:|---:|
| $\inf_C\|pX_c-pX_b-C\|_\infty/w_0$ | .0304 | .0349 |
| $\|(pX_c)'-(pX_b)'\|_\infty$ | .0941 | .1040 |
| $\|\phi_c-\phi_*\|_\infty$ on the marked half-sector | .01210 | .04543 |
| $\|(pX_c)'-F_*'\|_\infty$ there | .00276 | .01302 |
| $\inf_C\|pX_c-F_*-C\|_\infty/w_0$ there | .00145 | .00682 |

The last three rows concern the explicit functions below, determined by the old incoming frame on every angular cell. They locate the actual receiver without choosing a free marking to fit the incoming body. All upper bounds in the table include room for the finite smooth metric constructions.

## Two admissible cutting heights

Use the polar orientation of the two cited cut constructions. Write $A=pU,\ v=pV,\ z=pN$ at the old rim. The southern whole-frame bounds are $A>.9633,\ |v|,|z|<.269,\ .64516<Q<1/.4209052+10^{-10},\ .04466<u_0<.046$. The southern round-cut measurement gives $\max z<.233208,\ \max e<.229322,\ \min b>.760816$ and $\max u_{.30}<.447418$, where $j=\sqrt{Q^2+u_0^2},\ e=(-u_0 A+Qz)/j,\ b=(QA+u_0z)/j$. The first ascending $h=.234$ stop thus has $.04466<u_h<.447418$, since the height is strictly increasing on this branch and at its starting slope is already below .234.

On the north write $u_0=-s,\ .230<s<.391$. The [northern genuine round cut](R634-a-round-normal-cut-and-a-whole-receiver-beyond-the-northern-turn.md) gives $A>.8679,\ -.497<z<.0025,\ .72833<Q<1.1887,\ |P|<.22564$, and the two mirror values of $z$ are below $-.30983,-.42602$. Set $\ell=\pi/3$. The exact frame equations give $v'=sA+Qz,\ z'=-P A-Qv$, with **angular** derivatives in this paragraph. At both mirrors $v=0$. First $|v'|<.395$, hence $\int_0^\ell |v|<.395\ell^2/4$. The upper envelopes of $z$ from the two endpoints give
$$
 2\sup z<-.73585+.22564\ell+1.1887\int_0^\ell |v|.
$$
This gives $\sup z<-.185$, and therefore $-.392<v'<.251$. In fact the first upper bound just obtained is below $-.1853$, so $s\sqrt{1-.1853^2}-.72833(.1853)<.250$. A function vanishing at both ends with $-a<v'<b,\ a=.392,\ b=.250$ has $|v|<\ell ab/(a+b)<.1601$. Its pointwise absolute bound is the larger of the two tents with slopes $a,b$ interchanged. Integrating twice its first half gives $\int |v|<.099$, hence $\sup z<-.1909$. For $z<0$, $e=(sA+Qz)/j$ increases with $s/Q$ when maximizing the stated upper bounds, so
$$
 e<\frac{.391\sqrt{1-.1909^2}-.72833(.1909)}{\sqrt{.391^2+.72833^2}}<.297.
$$
The old $b>.762$ persists. The first $h=.300$ stop has positive slope, and the rotation from the original frame to that stop is
$$
 0<\Delta\le\arcsin(.30/\sqrt{1-.1601^2})+\arctan(.497/.8679)<.830.
$$
Consequently $u_h=-s\cos\Delta+Q\sin\Delta<.725$. In each case $u_h$ is the same explicit first-stop function from the old frame. All these strict inequalities persist after taking the original positive starting cut sufficiently close to its actual root.

## A metric completion which restricts the actual boundary correspondence

Orient arclength positively on the material round-normal cut. Write $T$ for its unit spatial tangent, $f$ for the unit tangent to the Gauss latitude, $Jf=N\times f$, $r=\sqrt{1-h^2}$, and $\phi$ for the Gauss longitude measured from a reflection meridian. For the incoming solution and the whole disk separately, $T=-\cos\gamma f+\sin\gamma Jf,\ \gamma=h\phi-\int\kappa_D\,ds$. In particular $pT=r\sin\gamma$. Both longitudes increase from 0 to $\ell$ on a half-sector. In the limiting fast layer $ds/w_0\to d\theta$ and $\kappa_D\,ds\to u_h\,d\theta$ uniformly in density, by the exact nonparallel cut formula. Thus $K_b(\theta)=\int_0^\theta u_h\,d\theta$ and $K_b(\ell)=h\ell$.

Complete the thin positive layer on the disk side up to a constant slope $m$ with $\max u_h<m<1$. Develop only the incoming side up to its measured stopping curve. The metric on the disk side can be chosen independently of any further incoming development. Use the short smooth transition and exact spherical-pole shooting of the northern construction. On the inner parallel the radius tends to $w_0$, the slope tends to $m$, and every cut point is at uniformly vanishing distance from the equal-angle point on that parallel. Let the layer and transition thickness tend to zero and $m\to1$, taking a diagonal sequence if necessary. The spherical cores have curvature tending to zero and their intrinsic geodesic disks tend to the flat disk of radius $w_0$. Each finite positive disk, including its nonparallel boundary, has its genuine entire-cap receiver by the cited continuation. For every two boundary parameters the limiting upper bound on their **spatial** chord is therefore $2w_0\sin(|\theta-\theta'|/2)$ on the half-sector. Indeed the inward sphere segment of either core between the equal-angle points is admissible since the spherical cap has angular radius less than $\pi/2$; the two short radial connections have lengths tending uniformly to zero.

Take any such sequence. By Helly compactness the increasing $\phi$ converge along a subsequence at the continuity points of an increasing function, allowing endpoint atoms when taking its derivative measure. The tangent expression and the arclength convergence give uniform convergence of the integrated positions, after fixing a translation, to $w_0\int T(\theta)d\theta$. The limiting tangent still has unit length. At almost every $\theta$ the monotone longitude is differentiable and $T$ is differentiable. At such a point the squared chord divided by $w_0^2$ has expansion
$$
 t^2-|T'(\theta)|^2t^4/12+o(t^4)
$$
over $[\theta,\theta+t]$. This follows by integrating $T(x)\cdot T(y)=1-|T(x)-T(y)|^2/2$ twice, using differentiability at the starting point only. Comparison with the flat disk chord gives $|T'|^2\ge1$. The latitude frame has connection $h\,d\phi$ and normal component $r\,d\phi$ in $df$. Consequently the two perpendicular components of $T'$ have magnitudes $u_h$ and $r\phi'\cos\gamma$. It follows that
$$
 d\phi\ \ge q(\theta)d\theta,\qquad q=\sqrt{1-u_h^2}/r .
$$
This measure inequality includes the nonnegative singular part. It implies at every point, including both sides of a possible jump,
$$
 \Phi(\theta)\le\phi(\theta)\le\Phi(\theta)+\eta,\qquad
 \Phi(\theta)=\int_0^\theta q,\qquad \eta=\ell-\Phi(\ell).
$$
Every sequence has this property in the limit. Monotonicity and continuity of the two displayed envelopes then give the same inequalities with a uniform $o(1)$ for the actual finite disks. In particular a possible rapid change of longitude near a mirror remains covered. Define $\phi_*=\Phi+\eta/2,\ F_*'=r\sin(h\phi_*-K_b)$ in limiting arclength $w_0\,d\theta$. For finite cuts the arclength density has uniform error $o(1)$. The longitude error is at most $\eta/2+o(1)$, the height derivative error at most $rh\eta/2+o(1)$, and the best constant height error at most $w_0\ell rh\eta/4+o(1)$.

## Comparison with the same incoming rim

Use $l\le u_h\le H$, with $l,H=.04466,.447418$ or $0,.725$. Set $q_-=\sqrt{1-H^2}/r,\ q_+=\sqrt{1-l^2}/r$. Concavity on the interval and the exact mean $h$ give
$$
 \eta\le E=\ell\left(1-\frac{(H-h)q_++(h-l)q_-}{H-l}\right).
$$
This is less than .02418 on the south and .09083 on the north. The limiting incoming tangent is $V$. Its projected heading, subtracting its heading at the first mirror, satisfies $\psi'=(QA+u_0z)/(1-v^2)$. The heading grows from 0 to $\ell$: the endpoint tangents are in the two mirror normals with their original oriented angle $\ell$, and the bounds below exclude any extra turn. Since the incoming latitude normal is perpendicular to $V$ and the outward pole tangent component is positive, its marked longitude satisfies $|\phi_b-\psi|\le D=\arcsin(h\sup|v|/(r\sqrt{1-\sup|v|^2}))$. Hence $d_-(\theta)=\max(0,m_0\theta-D,\ell-M_0(\ell-\theta)-D)\le\phi_b$, with $m_0,M_0,D=.608,2.575,.06728$ or $.676,1.423,.05104$. The two rates follow directly from the preceding bounds on the numerator and denominator. Reflection of this estimate about the second endpoint gives $\ell-\phi_b(\theta)\ge d_-(\ell-\theta)$ by integrating the same two derivative bounds from that endpoint.

The whole disk satisfies $\phi_c\le d_+(\theta)+o(1)$, where $d_+=\min(q_+\theta+E,\ell-q_-(\ell-\theta))$, and $\ell-\phi_c\le d_+(\ell-\theta)+o(1)$. Thus at any corresponding parameter $|(pX_c)'-(pX_b)'|\le rh\,\max_{\theta}(d_+-d_-)+o(1)$. For the height itself, integrate the positive or the negative derivative difference over any subinterval, extending its nonnegative majorant to the whole sector. Reflection and threefold periodicity give
$$
 \frac{\inf_C\|pX_c-pX_b-C\|_\infty}{w_0}
 \le \frac{rh}{2}\int_0^\ell(d_+-d_-)\,d\theta+o(1).
$$
The piecewise linear integrals give the table. For example for the southern and northern data their differences are below .2663 and .2432 respectively. The strict numerical slack allows a single sufficiently short finite, smooth positive extension on each side. The displayed measurements control the marked scalar height and its first derivative. Exact matching still requires a constant difference, and matching radial curvature requires the full tangential derivative of the marked normals.

There is also a full spatial first-frame comparison with the explicit receiver proxy. At fixed $K_b$, differentiate the latitude formulas in $\phi$:
$$
 \partial_\phi T=r\cos\gamma\, N,\qquad
 \partial_\phi L\nu_{\rm out}=-r\sin\gamma\, N,\qquad
 \partial_\phi N=r f .
$$
Here $L\nu_{\rm out}=\sin\gamma f+\cos\gamma Jf$. Evaluating these three vectors at $\phi_*$ therefore approximates all three actual vectors within $r\eta/2+o(1)$, below .01177 and .04335 respectively. Reflect the first-sector proxy tangent and rotate its two-sector extension by $2\pi/3$. Its integral around the circle has zero horizontal part by rotation, and zero vertical part by reflection. Normalize its horizontal primitive by the threefold axis. For any boundary point, the difference of the two horizontal primitives multiplied by the rotation minus the identity is the integral of the horizontal tangent difference over the adjacent two sectors. The inverse on the horizontal plane has norm $1/\sqrt3$. Thus the full horizontal position error divided by $w_0$ is below .0143 and .0525. A possible proxy tangent jump at a mirror does not affect this integral. On an individual sector the normal derivative tested against a scalar function $g$ of bounded variation has error at most
$$
 (r\eta/2+o(1))\bigl(|g(0)|+|g(\ell)|+\operatorname{Var} g\bigr)
$$
by integration by parts. This last bound retains the distinction between weak normal derivatives and a pointwise curvature at the cut.

## The flatter core does not give an exact marked join

At the last mirror the old mixed entry is zero and the old terminal-cell real clearance in [the relative tensor measurement](R634-three-turns-of-the-true-relative-tensor-at-both-ends.md) gives $Q<\sqrt{1-u_0^2}-b$, with $b=.22091,.15871$ on the two ends. Consequently $j_b=\sqrt{u_0^2+Q^2}<.780,.857$ at that mirror. This is the spherical speed of the true incoming tangent $V$, which the limiting rapid layer preserves. At the cut it obeys $j_b^2=u_h^2+(r\phi_b'\cos\gamma_b)^2$. At the mirror $\gamma_b=0$, hence $\phi_b'(\ell)<q(\ell)$. Both sides of this last comparison are smooth up to the mirror. There are $c,d>0$ with $q-\phi_b'\ge c$ on its final interval of length $d$. For every limiting receiver,
$\phi_c(\ell-x)-\phi_b(\ell-x)\le-cx$ for $0<x<d$, by the measure bound and the common terminal mark. Integrating the scalar slope comparison gives a strictly positive lower limit $w_0 rh\cos(h\ell)c d^2/4$ on the best-translation uniform height error. Thus the approximation bounds on this particular sequence of completions cannot be interpreted as an exact seam.

For an inner sphere at fixed positive slope $m<1$ the same upper chord is replaced by its core geodesic distance divided by radius,
$$
 \frac{2}{\sqrt{1-m^2}}\arcsin\!\big(\sqrt{1-m^2}\sin(|t|/2)\big)
 =|t|-m^2|t|^3/24+O(|t|^5).
$$
Any exact sequence of such thin joins must consequently have $j_b(\theta)\ge m$ everywhere. In particular the two terminal bounds above restrict the choice of core slope independently of any PDE solver on the cap. They concern the indicated thin completions and preserve the possibility of different positive metric extensions.

On the northern last balanced-angle half-cell this lower height error can also be made explicit. Its physical width exceeds .00015, since on $y\in[\pi-\pi/16384,\pi]$ the measured Jacobian $3(1+.43^2+2(.43)\cos y)/(1-.43^2)$ is below 1.20. The last-cell clearance and $|P|<.22564,\ Q>.72833$ give $q_0-Q>.15871-.22564^2/.72833>.0888$ and $j_b^2<.845$ on that cell. On its terminal segment of length $d=.00015$ the mirror and $|v'|<.395$ give $\cos\gamma_b=\sqrt{1-v^2/r^2}>.99999999$. Accordingly
$$
 q-\phi_b'=\big(\sqrt{1-u_h^2}-\sqrt{j_b^2-u_h^2}/\cos\gamma_b\big)/r>.0774 .
$$
For the two square roots before division by the cosine, rationalize their difference and bound its denominator by 2. The preceding integral lower bound for the northern best-translation height discrepancy is therefore greater than $1.1\,10^{-10}w_0$ on all sufficiently far members of this same sequence. The lower bound uses an actual physical angular cell and the original true shape radii.
