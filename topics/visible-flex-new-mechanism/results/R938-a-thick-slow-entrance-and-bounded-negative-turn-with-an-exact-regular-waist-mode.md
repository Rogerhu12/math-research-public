# A new thick physical reference with a slow entrance, a negative meridional turn and an exact regular twofold mode

There is a closed rotational \(C^2\) reference with a true planar waist of half-width \(1/200\), a genuine round disk at each pole, diameter \(D<2.38\), and reach at least \(1/4\). It has a nonrigid twofold infinitesimal isometric bending on the entire material sphere. On its entire initial positive bend, **every** positive angular window from the two-Codazzi waist test is compatible with every member of the specified R938 marked oval path, already at curvature bound \(B=4.2\). If that planar terminal belt can eventually be reached isometrically, its existing marked chord suffices for \(0.3D\). This result constructs the new initial metric and its full first bending. It supplies no common-metric path to that belt.

In particular this material differs from the [three inverse inputs that fail at one fifth of their first shoulder](R938-the-three-strict-inverse-inputs-exclude-the-original-planar-terminal-oval.md). The cap length, turn, far sphere radius and source metric below are chosen afresh. An exact first-mode Robin sign crossing, rather than a numerical Cauchy continuation, determines the position of the true sphere.

## An explicitly bounded physical entrance

Start the upper cap at \(p=1,z=1/200,\beta=\pi/2\); the meridian evolves in true arclength by
\[
 p_t=-\cos\beta,\qquad z_t=\sigma=\sin\beta .
\]
The reference curvatures are \(l_0=\sin\beta/p,\ n_0=-\beta_t\). Set
\[
 T=4/5,\quad \cos\beta_0=24/25,\quad \sin\beta_0=7/25,\quad
 \Delta=\pi/2-\beta_0 .
\]
Let \(S(x)=10x^3-15x^4+6x^5\) on \([0,1]\), extended by 0 and 1. Prescribe on \([0,T]\)
\[
 G(t)=4\min\{(3t/2)^2,1\}\,[1-S(100(t-.79))],\quad
 I=\int_0^T G(t)\,dt,\quad
 n_0(t)=(\Delta/I)G(t).
\]
This continuous piecewise smooth curvature matches zero at both ends and ends at exactly \(\beta_0\). The target is spatial \(C^2\); the interior corner in the derivative of \(G\) at \(2/3\) creates no curvature discontinuity. Integration gives \(4(.79-4/9)\le I\le4(.80-4/9)\). The alternating cosine series gives \(1.28<\arccos(7/25)<1.30\) by testing its two endpoints, hence \(.9<\Delta/I<1\). In particular
\[
 0\le n_0\le\min(4,9t^2),\qquad
 2.7t^3<\alpha(t):=\pi/2-\beta(t)\le3t^3\quad (0<t\le2/3).
\]
The upper bound on \(\alpha\) continues throughout the entrance.

For every nonnegative angular test \(\varphi\) with integrable nonzero mass \(J\) and \(P=\int(\varphi'')_+\), use the [actual angular primitive of the entire marked oval path](R938-a-thick-longer-reference-passing-every-positive-waist-window.md). Its estimate is \(\int\varphi\kappa\ge\max(0,J-.938P)\). The necessary right hand side of the two-Codazzi window is \(\int\varphi\kappa+B\Xi P\), where \(\Xi=\int_0^t p(v)\int_v^t p(z)^{-2}dz\,dv\ge t^2/2\) since \(p\) is nonincreasing and \(p\le1\). Thus that side is at least \(J\min(1,B\Xi/.938)\). On this new material
\[
  pK=\sigma n_0\le\min(4,9t^2),\qquad 9 <4.2^2/(2\cdot.938).
\]
This proves all the stated positive tests at \(B=4.2\). The following straight cone has zero intrinsic curvature.

Here are radius bounds throughout the entrance; these also fix the size available for the remainder of the cap. One has \(z\le.005+t\), and \(p\ge1-3T^4/4=.6928\), from \(\sin\alpha\le\alpha\le3t^3\). For \(t\le.64\), \(p^2+z^2\le1+.645^2<1.19^2\). Up to \(t=.64\), \(\sin\alpha\ge.89\alpha\) by the cubic Taylor lower bound, and the radial loss by then exceeds \(.89(2.7)(.64)^4/4>.10\). Therefore for \(.64\le t\le.72\) use \(p\le.90,z\le.725\). Up to \(2/3\) the bound \(\sin\alpha\ge.86\alpha\) holds, giving loss greater than \(.86(2.7)(2/3)^4/4\), and thereafter \(\sin\alpha\ge\sin(.8)>.7\). At .72 we get \(p<.848\), so use \(p<.848,z\le.805\) through \(T\), where the actual endpoint \(p_b\) satisfies \(.69<p_b<.792\). All these boxes have Euclidean norm strictly below 1.19.

Attach the exact cone of angle \(\beta_0\) to radius \(p_c=.35\). Its end height \(z_c\) is at most \(.805+(.792-.35)7/24<.935\). The squared norm on that straight segment is a convex function of arclength, so the same 1.19 bound holds throughout it.

## A bounded negative lens and an actual regular sphere

First describe the piecewise comparison turn with \(\beta_t=4\), so \(n_0=-4\). Let \(\sin\beta_*=4/5,\ \cos\beta_*=3/5\). Cut the negative turn at any \(\beta_0\le b\le\beta_*\). The comparison position is
\[
 p(b)=.35-(\sin b-.28)/4,\qquad
 z(b)=z_c+(.96-\cos b)/4.
\]
The tangent round sphere has radius \(R=p/\sin b\) and upper pole height \(z+p\tan(b/2)\). The latter equals \(z_c-.01+.42\tan(b/2)\le z_c+.20\). The maximum squared Euclidean norm on a rotational sphere cap is attained at its starting latitude or its pole, since it is affine in the cosine of polar angle. Throughout the turn \(p\ge.22\), \(z<1.025\) and \(l_0\le(.8)/(.22)<3.64\). The discontinuous curvature joins in this comparison are replaced below.

Use the physical canonical \(x\) variable, \(dx=\sigma\,dt/p^2\), with \(Q=p^3n_0/\sigma^3\). The first twofold waist column \(a\) satisfies
\[
 a''=4Qa,\qquad a(0)=1,\quad a'(0)=0,\qquad m=a'/(2a).
\]
This \(m\) is the logarithmic derivative of the homogeneous column only. Its scalar equation is \(m'=2(Q-m^2)\). A round sphere of physical radius \(R\) imposes exactly \(a'+2Ra=0\) at its actual attachment. On the positive entrance \(a\ge1,a'\ge0\). On the following cone \(Q=0\), hence at its end
\[
 0\le m_{\rm in}< {1\over2\Delta x}<1.23,\qquad
 \Delta x={7\over24}(1/.35-1/p_b)>
 {7\over24}(1/.35-1/.69).
\]
The strict first inequality is understood as \(m_{\rm in}<1/(2\Delta x)\), including if its inlet value were zero.

On the negative turn, as long as \(a>0\), \(dm/db\le-2p(b)/\sin^2 b\). Indeed \(Q=-4(p/\sin b)^3\) and \(dx/db=\sin b/(4p^2)\). The decrease from \(\beta_0\) to \(\beta_*\) is at least
\[
 2\{.42(24/7-3/4)-\tfrac14\log(7/2)\}>1.60 .
\]
Here \(\tan(\beta_0/2)=1/7,\tan(\beta_*/2)=1/2\), and \(\log(7/2)<1.30\) follows from the first five exponential terms. The far radius is \(.22/.8=.275\). Thus \(m+R\) changes sign before the far radius or before the first zero of \(a\), where \(m\) tends to \(-\infty\). This margin allows genuine continuous-curvature transitions with a fixed explicit width.

Take \(\epsilon=10^{-6}\) in physical arclength. Just past the cone run an entrance of length \(\epsilon\) with \(\beta_t=4S(t/\epsilon)\), resetting \(t\) at the local join. Its terminal angle is \(\beta_0+2\epsilon\) because the mean of \(S\) is \(1/2\). Run the constant turn for duration \((b-\beta_0)/4\). Next run an exit of length \(\epsilon\) solving
\[
 \beta_t=4[1-S(t/\epsilon)]-S(t/\epsilon)\sin\beta/p
\]
with \(p_t=-\cos\beta,\ z_t=\sin\beta\) throughout. Attach the sphere with radius \(R=p/\sin\beta\) at the exit end. This is \(C^2\): at the actual seam \(n_0=\sin\beta/p=1/R\), \(p_t=-\cos\beta,\ z_t=\sin\beta\), exactly the two sphere jets. The cone, two transition strips, constant turn and preceding entrance also have matching two-jets. The material in these strips is independent of the time of a future bending.

For precision, at comparison parameter \(v\in[\beta_0,b]\) the true constant-turn angle is \(v+2\epsilon\); its \(p,z\) differ from the comparison formulas by at most \(2\epsilon\). This follows at once by integrating the two shifted sine and cosine endpoint differences divided by 4, with inlet drift at most \(\epsilon\). Including the exit, the corresponding \(p,z\) drift is at most \(3\epsilon\) and angle drift at most \(6\epsilon\). These estimates on the exit follow by continuation: \(p>.219,\ \sin\beta>.279,\ \sin\beta/p<4\) on the slightly enlarged box \(p\ge.22-3\epsilon,\ \sin\beta\le.8+6\epsilon\), so \(|\beta_t|\le4\) there. In particular \(R<1.26\) in these strips. The variation of the computed pole height from its comparison value is less than \(7\epsilon\) by differentiating \(z+p\tan(\beta/2)\) on this box. The entire true turn and spherical cap have radius in the Euclidean norm strictly below 1.19. Their circumferential curvature is at most \((.8+6\epsilon)/(.22-3\epsilon)<4\); the meridional curvature lies between \(-4\) and the current circumferential curvature through the exit. The sphere, cone and original positive entrance likewise have both absolute curvatures at most 4.

The true sign crossing can be checked without requiring the logarithmic variable to pass through infinity. The change in the preceding lower-bound integral for the fixed constant turn is at most \(180\epsilon\): per unit angle the change in \(p/\sin^2 v\) is bounded by \(2\epsilon/.28^2+.35(4\epsilon)/.28^3<90\epsilon\); the full angular range is less than one. The initial \(\epsilon\)-strip has \(Q\le0\). In either transition strip \(|Q|<8.1,\ dx/dt<21\); while \(|m|\le2\), this changes \(m\) by less than \(.00053\) over \(\epsilon\). A continuation argument justifies this bound whenever the inlet \(|m|<1.4\). Also \(|d(p/\sin\beta)/dt|<22\) on the strips, directly from the two meridian equations and \(|\beta_t|\le4\).

At duration zero the main-turn inlet has \(m+R>1.2\), including its entrance perturbation. If the first column stays positive through the maximal main turn then its far value before the exit satisfies
\(m+R<1.23-(1.60-180\epsilon)+.276<-.09\).
If a first zero occurs sooner, \(m+R\) tends to \(-\infty\) from the positive side of the column. In either case there is a first shorter duration where \(m+R=-.04\), still with \(a>0\). For every duration up to that one, \(m\) is decreasing on the constant turn, lies between \(-1.30\) and \(1.23\) at the exit inlet, and the full \(\epsilon\)-exit keeps \(a>0\). The exit changes \(m+R\) by less than \(.00056\). Consequently the actual endpoint \(m+R\) still has opposite signs at the two ends of this closed duration interval. Continuous dependence on the duration gives an exact zero with \(a>0\) at the true sphere seam. If a single choice is desired take the least zero in this interval. All preceding geometry bounds hold for it.

At that fixed duration the continuing solution is precisely the decaying physical spherical \(k=2\) column, proportional to \(\tan^2(\theta/2)\); its Hopf field is regular at the Cartesian pole. The unit waist curvature harmonic is nonrigid, and its periodic linear Gauss–Codazzi fields integrate from the actual planar bending of the waist to a spatial infinitesimal bending of both reflected caps, as in the [waist-to-pole construction](R938-quadratic-closure-and-the-cubic-resonance-at-a-regular-waist-mode.md). At degree one the planar waist datum can be realized by the actual arclength curvature \(1+s\cos(2u)\) at small \(s\). Opposite half-period tangents give closure with fixed labels. This is a statement about one infinitesimal bending on the entire closed sphere.

## The physical initial tube and the remaining finite equations

Reflect the upper cap below the central cylinder. Each component of the meridian has positive height derivative \(\sigma\) away from the poles, and the true round poles close smoothly. Its maximal centered radius is less than \(1.19\). Central symmetry gives \(D=2\max\sqrt{p^2+z^2}<2.38\). The maximum absolute principal curvature is at most 4. For \(|d|<1/4\) the signed parallel has positive radius \(p+d\sigma\) away from the poles, height derivative \(\sigma(1+d n_0)>0\), and at fixed offset height its radius derivative in \(d\) is \(1/\sigma>0\). The admissible offsets at one height form an interval from the two affine offset pole heights. This proves global normal injectivity also between opposite caps, giving reach at least \(1/4\) by the [full signed-normal argument](R938-a-dyadic-certificate-for-the-full-normal-tube-of-signed-inverse-materials.md). In particular \(4.2<10/D\). The already-proved true marked terminal waist witness gives conditional \(\delta_{\rm mat}/D>.718175/2.38>.30\); the terminal waist contains a point of centered radius exceeding \(1.428\), so the two opposite points also give the conditional unmarked excess using \(D/2<1.19\). [Belt witnesses](R938-a-thick-closed-source-and-the-true-boundary-of-an-exact-moving-polar-disk.md)

No sign choice in this construction solves a cubic or fifth resonant trace. One may now use the new material itself in the [whole-cap Green equations](R938-a-whole-cap-Green-equation-for-finite-bends-of-the-strictly-thick-inverse-material-2326.md), with its own \(p,\sigma,Q,C,R\) and true disk. The old inverse row, its measured obstructions and its old initial tube do not enter that computation. Finite cap compatibility, all-time reach and actual macroscopic displacement remain unresolved.
