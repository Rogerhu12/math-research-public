# A short high-q two-mode core has a complete outward reference with meridian excess above 1.70

The new complete smooth reference has reach at least \(0.4\), diameter below
\(3.729102\), and meridian excess above \(1.70233005\). Its actual numerical
height is \(2.22270344546\) and excess is \(1.72862993480\).
These are statements about the same explicit reference profile and its outward
closure. The central \(j=2,3\) fields have been propagated to two positive-slope
cuts and are not matched there to flat-end kernels. No finite-amplitude
isometric family, material \(0.30D_0\) bound, or machine-refinement result is
claimed by this computation.

This changes both the radial initial condition and the size of the locked
central interval. In particular it does not reuse the low-q cores whose
left slope four was excluded by the closed flat-port curvature budget.

## The exact new profile

Put
\[
 A=7/5,\quad a=\sqrt{18/5},\quad
 r_X=q r,\qquad q_X=2aq+X^2-A-q^2,\qquad
 w_X=(X^2-A)w/q,
\]
with
\[
 r(0)=51/100,\quad q(0)=7/2,\quad
 w(0)=w_0=\frac{p}{\sqrt{1-p^2}},\quad p=199/200.
\]
Lock the central interval \(|X|\le1/50\). The analytic solutions
\[
 f_2=e^{aX-X^2},\qquad f_3=Xe^{aX-3X^2/2}
\]
still solve the two angular radial equations. This follows directly from
\(r_{XX}=2ar_X+(X^2-A)r\), independently of this new initial condition.
The nonzero slope scale is now determined by \(w_0\); the upper graph is
reflected vertically so that it projects outward above its outer flat collar.

Here is a complete unambiguous definition of the reference. Let
\[
 S(t)=\frac{e^{-1/t}}{e^{-1/t}+e^{-1/(1-t)}}\quad(0<t<1),
 \qquad S=0\ (t\le0),\quad S=1\ (t\ge1),\qquad
 J(t)=\int_0^t S(v)\,dv .
\]
It is smooth, is flat at both endpoints, satisfies \(S(1-t)=1-S(t)\),
\(J(1)=1/2\), and \(0\le S'\le5\). For the last bound, on
\([1/4,3/4]\) use
\(S'=S(1-S)(t^{-2}+(1-t)^{-2})\le40/9<5\).
For \(t\le1/4\), put \(z=1/t\ge4\) and bound it by
\(e^{4/3}(z^2+16/9)e^{-z}\), which decreases on this range and is below 5.
The other side is symmetric.

Write
\[
 K=12/5,\quad \epsilon=1/1000,\quad s=1/50,\quad b=499/500,\quad
 c=s+p/K+\epsilon,\quad d=b-p/K-\epsilon .
\]
On the rise from \(s\) to \(c\), define \(\nu\) by
\[
 \nu(r)=
 \begin{cases}
 K\epsilon J((r-s)/\epsilon),&s\le r\le s+\epsilon,\\
 K(r-s-\epsilon/2),&s+\epsilon\le r\le c-\epsilon,\\
 p-K\epsilon J((c-r)/\epsilon),&c-\epsilon\le r\le c .
 \end{cases}
\]
Take \(\nu=0\) for \(r\le s\), \(\nu=p\) on the intermediate plateau,
and the reflected fall \(\nu(r)=\nu(s+b-r)\) for \(d\le r\le b\).
Set it to zero for \(r\ge b\).

Let \(r_-=r(-1/50)\), \(r_+=r(1/50)\), and \(\beta=1/250\).
On \([r_-,r_+]\) replace the plateau by
\(\nu_c(r)=w(X(r))/\sqrt{1+w(X(r))^2}\).
On \([r_--\beta,r_-]\) use
\[
 p+S((r-r_-+\beta)/\beta)(\nu_c(r)-p);
\]
on \([r_+,r_++\beta]\) use the analogous expression with
\(1-S((r-r_+)/\beta)\).
The core is extended analytically to \(|X|\le3/100\) for these two blends.
All joins are smooth to every order.

Finally set \(R=1\) and
\[
 u(r)=\int_r^1\frac{\nu(v)}{\sqrt{1-\nu(v)^2}}\,dv,\qquad
 F(r,\theta)=(r\cos\theta,r\sin\theta,u(r)).
\]
Thus the inner disk is flat, the outer collar \([499/500,1]\) is flat,
\(u\ge0\), and the actual signed slope is
\(u_r=-\nu/\sqrt{1-\nu^2}\). The definition is exact; the sampled arrays are
not its definition.

## Whole-interval bounds

On the rectangle
\[
 |X|\le.03,\qquad 3.48\le q\le3.52
\]
the 384-bit Arb evaluation encloses \(q_X\) in
\([-0.585628493,-0.151239162]\). Therefore \(|q_X|<.6\), and a first exit
from the stated q interval would require a displacement .02, whereas
\(.6(.03)=.018<.02\). This proves the entire extension stays in that
rectangle; it is not a mesh test.

Integrating \(r_X/r=q\) and
\((\log w)_X=(X^2-A)/q\) gives, throughout that extension,
\[
 .45889008967<r<.56680239089,\qquad
 9.84287056017<w<10.08350419317,
\]
\[
 .99487869990<\nu_c<.99511844818.
\]
The locked radii are enclosed by
\[
 .47533067784<r_-<.47571109454,\qquad
 .54676042452<r_+<.54719800788.
\]
Consequently the two blends really lie within the plateau
\([.43558333333,.58241666667]\), and the analytic extension covers them.

Since
\[
 (\nu_c)_r=\frac{(X^2-A)w}{q^2r(1+w^2)^{3/2}},
\]
the entire core and extension have
\(|(\nu_c)_r|<.002624802\).
The blend estimate
\[
 |\nu_r|\le \sup|(\nu_c)_r|+
 \frac5\beta\sup|\nu_c-p|<.154249914
\]
is also an entire-interval estimate. On the two ramps the defining formula
gives \(0\le|\nu_r|\le K\). Thus the complete graph satisfies
\[
 |\nu_r|\le2.4,\qquad |\nu/r|\le2.4.
\]
The second inequality follows from \(\nu(0)=0\) by integration.
These are exactly the absolute meridian and parallel normal curvatures.

The [whole-graph rolling-circle argument](R940-the-changed-compact-cores-have-continuous-normal-pipes-and-the-old-steep-cores-fail-the-closed-port-budget.md)
applies to the full radial graph through its axis. It gives the two-sided
normal pipe of radius .4; its strict focal product is at most .96.
There is no unproved opposite-angle gap at the small inner flat circle.

For the integral prices, put
\[
 P=d-c=.146833333333333\ldots .
\]
A rise is bounded above by the linear ramp, followed by at most
\(\epsilon\) at slope \(w_0\), and below by that ramp translated by
\(\epsilon\). The latter uses \(0\le J(t)\le t\).
Writing \(w_{\min},w_{\max}\) for the rigorous extension bounds yields
\[
 h\le
 2\left(\frac{1-\sqrt{1-p^2}}K+\epsilon w_0\right)+P w_{\max}
 <2.250623685918,
\]
\[
 L\ge 2\left(\frac{\arcsin p}K+\epsilon\right)
       +P\sqrt{1+w_{\min}^2}+(R-b)>2.682330057125.
\]
Here \(L\) is the full meridian length between the actual flat port radii
\(s\) and \(R\). Hence
\[
 E=L-(R-s)>1.702330057125 .
\]
The inequalities hold over every part of the actual profile, including its
joins and the two core blends.

## Complete closed reference and thickness

Use the [outward-lid closure](R940-an-outward-annular-lid-can-keep-the-complete-rolling-ball-tube-and-its-half-turn-has-an-explicit-material-witness.md)
with \(\rho=.4\), \(\eta=.001\), \(H_0=.01\).
Choose a smooth convex rounded shallow cylinder \(K_0\), with top and bottom
flat disks of radius \(R\), contained in radius \(R+\eta\), whose top height
is \(-\rho\) and bottom height is \(-\rho-H_0\).
In \(\partial(K_0+\rho B)\), replace the top disk by the above graph.

For completeness, the upper normal layer of signed distance t has
\[
 r_t=r+t\nu(r),\qquad z_t=u(r)+t\sqrt{1-\nu(r)^2}.
\]
For \(|t|<\rho\), \(r_t'>0\), its radii cover \([0,R]\), and at fixed
horizontal radius \(\partial_tz_t=1/\sqrt{1-\nu^2}>0\).
Its height is above \(-\rho\). The lower shell layers over \(r\le R\)
are below \(-\rho-H_0\), and all remaining side layers have \(r\ge R\).
The original convex shell layers are disjoint. This proves injectivity of the
whole normal bundle at every \(|t|<.4\), including between upper and lower
pieces. Therefore the closed reference has reach at least .4.

Let h be the height bound just proved. The three exhaustive classes of
diameter pairs satisfy
\[
 D_{\rm top,top}\le\sqrt{4R^2+h^2},\quad
 D_{\rm shell,shell}\le2\rho+\sqrt{4(R+\eta)^2+H_0^2},
\]
\[
 D_{\rm top,shell}\le
 \rho+\sqrt{(2R+\eta)^2+(h+\rho+H_0)^2}.
\]
The directed upper bounds are respectively
\(3.01086482188\), \(2.80202497487\), and \(3.72910189062\).
Thus the same complete reference has
\[
 \operatorname{reach}\ge.4,\qquad D<3.72910189062,\qquad
 \operatorname{reach}/D>.10726443302 .
\]
There is more than .02708981093 of absolute tube reserve above \(D/10\).
This reserve is for the reference; a later deformed world must be priced again.

## Actual returned fields and the remaining nonlinear task

The actual numerical radii are .475485054526 and .546939722627.
Direct adaptive quadrature gives
\(h=2.2227034454587122\), \(L=2.708629934800482\),
\(E=1.728629934800482\).
A separate full-height ODE agrees within \(2.30\cdot10^{-12}\).
These numerical values refine the rigorous inequalities above; the error
estimates on the quadrature are not substituted for the proof.

The two true central fields were propagated through the actual profile by
\[
 f_r=p_j/r,\qquad (p_j)_r=((1-\kappa)p_j+j^2\kappa f)/r,\quad
 \kappa=r\nu_r/(\nu(1-\nu^2)).
\]
At \(|u_r|=10^{-6}\), the left cut is .020187348049462372 and the right
cut is .9978126519505377. The normalized lines \((f,p_j)\) are:

| Cut | j | First component | Second component |
| --- | ---: | ---: | ---: |
| left | 2 | .00176235429103 | −.999998447052 |
| left | 3 | −.00171726921594 | .999998525492 |
| right | 2 | −.000175987553936 | −.999999984514 |
| right | 3 | .0000356998935404 | .999999999363 |

Their unnormalized norms grow as high as \(4.77\cdot10^{10}\) on the
left and \(1.59\cdot10^5\) on the right. In particular no small central
coefficient may be silently promoted to a controlled global deformation.
The true flat-tail transfer must match the actual fields, with their amplitude
price, before a nonlinear computation can claim this input.

The reference's monotone flat germs alone do not supply those compactly
supported kernels. The short transfer and true oscillating flat-tail
constructions can be applied in small-slope collars, but their resulting
metric and returned nonlinear fields must be used in the next computation.
Large E is useful geometric room, not a material displacement lower bound.

## Reproduction

Run **48303880953**, job **148303072838**, trigger
**1ae70b5d910fd56b4d99b185bb7f92bdcd6f66ef**.
Source
[scripts/r940_build_and_enclose_a_new_high_excess_outward_lid_with_a_short_high_q_two_mode_core.py](../scripts/r940_build_and_enclose_a_new_high_excess_outward_lid_with_a_short_high_q_two_mode_core.py),
blob **c6d048d634038f0ee6d3f8881309b76d9f445862**.
Configuration
[computations/20261209-new-high-excess-outward-lid-with-short-high-q-core.json](../computations/20261209-new-high-excess-outward-lid-with-short-high-q-core.json),
blob **4eb64bd284c82be083bb9c8daee0bd1c6f417d21**,
SHA256 **55faac162067cdad5dfc5dbf8414d1ba3c9b2465f2e44ac9f6e66b1656c6c8ad**.
Python 3.12.14, python-flint 0.8.0 at 384 bits, numpy 2.3.5, scipy 1.16.3.

Artifact **16284052765**, 463262 bytes, archive SHA256
**f06c3cea01d0822d9cdc0db0954bd40e0c8c85f9a40ce3311084622d91977525**.
The complete returned r,z,w,nu and curvature arrays and both-side linear fields
are in the native NPZ, 497288 bytes, SHA256
**ae311a18009a3a78704bcd538dac5468cb660cd44cb9de52aec7897f953b9bc9**.
Summary SHA256
**5be4dcc4ab64f1ea7f6214d1bba2ffa66c226a127620a4e919e4981af28f676e**.
Scientific runtime 2.22061433 seconds. Only source, parameters, this proof,
run identity and hashes are committed; reproducible arrays remain native.
