# A smooth start of the large opposite disk clocks requires initial mixed curvature on the free annulus

The [long two-disk sphere](R940-a-true-initial-closed-metric-passes-all-hard-pair-distance-tests-with-over-eighty-percent-of-the-Airy-sphere.md) has hard rims that approach opposite axial quarter turns and a free initial annulus close to a rotational reference with conformal length \(I<2.12\). A genuinely rotational initial annulus cannot begin the two linear angular clocks in an exact isometric movie differentiable in time in the material \(C^1\) norm. A near-rotational initial annulus must pay a speed growing at least inversely with the size of its initial preparation. There is also a finite-displacement inequality for continuous movies at one ppm.

## A finite identity in material coordinates

Let the reference annulus \(X(s,\theta)\) be a surface of revolution with meridian arclength \(s\), radius \(\rho>0\), metric \(g_* = ds^2+\rho^2d\theta^2\), and \(I=\int ds/\rho\). Write a true material movie as \(Y_t\), put \(V_0=Y_0-X,\ U_t=Y_t-Y_0\), and measure differential norms from \(g_*\) into Euclidean space. Set \(\eta=\|dV_0\|_\infty,\ \delta=\|dU_t\|_\infty\). At a rim let \(b(U)=U\cdot X_\theta/\rho^2\), with bar denoting the ordinary angular mean. Then, under the common squared metric error \(e\),
\[
 |\bar b(U)_{\rm upper}-\bar b(U)_{\rm lower}|
 \le I\left[\frac{2e(1+\eta)^2}{1-e}+2\eta\delta+\frac{\delta^2}{2}\right].
                                                                        \tag{1}
\]
No derivatives of either metric error occur. Indeed \(X_{s\theta}=(\rho'/\rho)X_\theta\), giving the exact identity
\[
 \rho^2\partial_s b(U)+\partial_\theta(U\cdot X_s)
       =X_s\cdot U_\theta+X_\theta\cdot U_s .
\]
Integrate the angular mean divided by \(\rho^2\), and express the right side using the actual Gram difference \(G_t-G_0\). The two cross terms with \(dV_0\) cost at most \(2\eta\delta\) in the orthonormal frame. The remaining mixed entry of \((dU)^TdU\) is at most \(\delta^2/2\) in absolute value since its two eigenvalues lie between zero and \(\delta^2\). Finally \(G_t\) is between \((1-e)/(1+e)\) and its reciprocal times \(G_0\), while \(G_0\le(1+\eta)^2g_*\). This proves (1).

For two exactly circular horizontal rims undergoing opposite axial rotations by \(\omega(t)=\pi t/2\), the left side is \(2\sin\omega(t)\). One can also take the true nonrotational hard disks of the cited candidate: on an initial time interval hold their **internal** motions still and rotate their true initial geometries by these opposite angles, then smoothly release the two internal clocks to reach the same late hard data. This keeps the full macroscopic comparison, the thickness and all hard-pair margins. If each true initial rim is within \(\xi\rho\) of its reference at each marked point, that left side is at least
\[
              2(1-\sqrt2\,\xi)\sin\omega(t)
\]
on the initial pure-rotation interval. The operator norm of a rotation minus the identity is \(2\sin(\omega/2)\), and \(1/\cos(\omega/2)\le\sqrt2\). This estimate vanishes with time at the correct rate. Without holding the internal clocks still, the uniform small hard preparations still give \(2\sin\omega(t)-o(1)\) on the whole movie.

Thus in the exactly rotational, exactly isometric case \(\delta(t)\ge 2\sqrt{\sin(\pi t/2)/I}\). In particular a temporal modulus \(o(\sqrt t)\) in the material first derivative is impossible. When \(\eta>0,\ e=0\), any finite upper limit of \(\delta(t)/t\) at zero is at least \(\pi(1-\sqrt2\,\xi)/(2I\eta)\), and the same lower bound holds for the lower limit. At the terminal time, using the original small hard preparations as they tend to zero, the right side of (1) forces \(\delta>1.37\) for all sufficiently small preparations, even at one ppm. These are fixed-world, fixed-label comparisons to the prescribed initial shell. They permit slowing the imposed angular clocks, in which case \(\sin\omega(t)\) replaces the stated linear-time start.

## The invariant normal-speed cost

On an exact fixed-metric annulus take its fixed true conformal coordinates \(x\in[0,I],\theta\), with \(g=m(dx^2+d\theta^2)\). Decompose a time derivative as \(\dot Y=dY(w)+fN\), and use \(b_{ij}=N\cdot Y_{ij}\). The mixed equation in \(\dot g={\cal L}_w g-2f b=0\) gives
\[
 \bar w^\theta(I)-\bar w^\theta(0)
        =2\int_0^I\overline{ f\, b_{x\theta}/m}\,dx .                  \tag{2}
\]
This equality directly charges physical **normal** speed; it holds in the world frame used to evaluate both rim velocities. On a reference surface of revolution the mixed normal curvature \(b_{x\theta}/m\) vanishes everywhere. More generally, if its absolute value is at most \(B\), a rim mean-speed difference \(v\) requires \(\|f\|_\infty\ge |v|/(2IB)\) when \(B>0\). If both true rims rotate tangentially as circles with opposed speeds, their two mean contributions have opposite signs even for nonuniform orientation-preserving boundary clocks: in a fixed rim angle \(\phi(\theta)\) each contribution is the physical angular speed times the average of \(1/\phi'\), which is at least one. In a motion with changing rims their actual tangential projections are used in (2).

The fixed mixed-Hessian patch in [the controllable macroscopic annulus](R940-a-single-physical-macroscopic-two-disk-sphere-can-control-all-finite-harmonic-rim-data-on-its-free-annulus.md) supplies a nonzero mixed-curvature response before the small hard-disk preparations are chosen. That physical preparation removes the zero coefficient in (2); the exact metric on the full return still has to be achieved.
