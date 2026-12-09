# The harmonic disk coordinate localizes every registration to a fixed conformal target

Let $\Omega$ be a bounded planar Lipschitz domain, $G$ the physical metric and $f$ a boundary-registered disk diffeomorphism onto $\Omega$. Prescribe the boundary values of the physical Dirichlet harmonic map $U$ to agree with $f$ on the boundary. Suppose for some positive $\lambda$ and $0\le\varepsilon<1$ that
$$(1-\varepsilon)\lambda I\le f_*G\le(1+\varepsilon)\lambda I.$$
Assume continuous boundary traces, finite Dirichlet energy and locally Lipschitz interior harmonic coordinates, as for the regular physical disks and $C^2$ registrations used here. Put $K=\sqrt{(1+\varepsilon)/(1-\varepsilon)}$. Then
$$\sup_p |U(p)-f(p)|\le(K-1)\sqrt{|\Omega|/\pi}.$$
For the unit disk and $\varepsilon=10^{-6}$ the right side is below $1.000001\times10^{-6}$. The constant depends only on area and distortion. The target is conformal in the stated coordinates, and the prescribed boundary values can include a common rotation of the coordinate frame.

## Proof

In the $f$ coordinates put $A=\sqrt{\det(f_*G)}(f_*G)^{-1}$. Its eigenvalues belong to $[K^{-1},K]$. For $K=1$ ordinary Dirichlet uniqueness proves the claim. Otherwise fix a unit direction $v$, put $w=v\cdot(U\circ f^{-1}-{\rm id})$ and let $\mu(t)=|\{w>t\}|$. The zero-trace equation is
$$\int_\Omega [A\nabla w+(A-I)v]\cdot\nabla\phi=0,\qquad \phi\in H^1_0(\Omega).$$
Use zero extension of $w$ for the level-set argument. At almost every $t>0$, test with $\min(h,(w-t)_+)/h$ and pass to $h\downarrow0$ by coarea. With $E_t=\{w>t\}$ and $n=\nabla w/|\nabla w|$ pointing inward, this gives
$$\int_{\partial^*E_t}(n^TAn)|\nabla w|\,d\ell \le c\int_{\partial^*E_t}\sqrt{n^TAn}\,d\ell,\qquad c=(K-1)/\sqrt K.$$
Indeed $(A-I)A^{-1}(A-I)=A+A^{-1}-2I\le c^2I$. Coarea ignores the critical set at almost every level. Area carried by the critical set contributes with the favorable sign to $-d\mu$. Cauchy–Schwarz on the reduced level boundary and the planar isoperimetric inequality give
$$-\mu'(t)\ge\int_{\partial^*E_t}|\nabla w|^{-1}d\ell
 \ge c^{-1}\int_{\partial^*E_t}\sqrt{n^TAn}\,d\ell
 \ge \frac{\operatorname{Per}(E_t)}{K-1}
 \ge \frac{2\sqrt{\pi\mu(t)}}{K-1}.$$
Integrate on intervals with positive $\mu$ after dividing by $2\sqrt{\mu}$. The singular decrease of $\sqrt{\mu}$ only strengthens the bound. Thus $\sup w\le(K-1)\sqrt{\mu(0)/\pi}$. Take a countable dense set of directions and use continuity.

## Local consequence on a flat material disk

Suppose $p$ has a physical intrinsic ball of radius $s$ isometric to an ordinary Euclidean disk. In the unit target disk assume the target metric ball of radius $s/\sqrt{1-\varepsilon}$ about every point of the Euclidean ball $\overline B(U(p),K-1)$ lies in the interior and has Gaussian curvature at least $b>0$. Require $s/\sqrt{1-\varepsilon}<\pi/\sqrt b$. A registration then requires
$$\frac{\pi s^2}{1+\varepsilon}\le\frac{2\pi}{b}\left(1-\cos\frac{\sqrt b\,s}{\sqrt{1-\varepsilon}}\right).$$
The registered material ball has target area at least its physical area divided by $1+\varepsilon$ and is contained in the stated target metric ball by the length inequality. Radial Jacobi comparison up to cut bounds the target area from above. A plane patch containing a Euclidean disk suffices when the distance from its center to the patch boundary is at least $s$. Applying this test requires an enclosure of the true $U(p)$ and of the entire target neighborhoods.

The [isolated polar disk](R940-an-isolated-flat-polar-disk-fixes-the-entire-inner-trace-of-the-harmonic-clock-on-the-outward-cap.md) supplies the corresponding exact trace condition. The [whole-disk shear formula](R940-the-two-first-harmonic-flux-functions-give-the-exact-worst-conformal-shear-everywhere-in-a-complete-physical-disk.md) controls the canonical registration through its boundary derivatives.
