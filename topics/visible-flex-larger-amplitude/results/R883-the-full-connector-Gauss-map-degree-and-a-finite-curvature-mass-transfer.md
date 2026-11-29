# R883. The full Gauss-map degree of each real connector and a spherical normal patch with a finite change of signed curvature mass

On each actual R873 lip, the oriented normal map has multiplicity one between two real spherical boundary curves and zero in each of the two polar caps, counted with sign. This prescribes an elliptic point of the outer lip and a hyperbolic point of the inner lip for every regular normal in an entire equatorial band. It also prescribes a finite redistribution of curvature over the complete moving family: a fixed pair of world normal patches of total spherical area greater than .057 has signed mass zero at the initial phase and this whole positive mass at the final phase. For an exact same-metric family the redistribution must use the *same signed material measure* at both phases.

## 1. Normals of the positive-packet physical boundary

Use the true R873 director \(u_\alpha\), constant spherical speed \(\lambda>0\), spherical frame \(t=u_\psi/\lambda,\ N=u\times t\), and \(.010<\kappa<4.59\):
\[
 t_\psi=-\lambda u+\lambda\kappa N,\qquad N_\psi=-\lambda\kappa t .
\]
Write \(f=\tan\beta,\ p=\cos\beta,\ v_{\rm sph}=|u_\tau|=\sqrt{p^2+\beta_\tau^2}\), and let \(P_\psi=h(\psi)u+dN\) be the genuine period-closed skew field. The whole material connector has upper-to-lower coordinate \(l\), material angle \(\psi\), ruling radius \(a=2\) and sign \(e=1\) on the outer lip, \(a=1,e=-1\) on the inner one. Set \(S_a=\sqrt{(a\lambda)^2+d^2}\). Its actual upper endpoint is \(P+a u+b e_z\), with tangent \(e u\), and its lower endpoint is the vertical translate by \(-.50e_z\) with tangent \(-e u\). Both have the actual angular and mixed jets of those cores. For any positively represented transverse speed \(s\), put \(T=F_l/s,\ E=(F_\psi-(T\cdot F_\psi)T)/W,\ W=|F_\psi-(T\cdot F_\psi)T|>0\). Use the orientation
\[
 n=e T\times E,\qquad B={a\lambda N-dt\over S_a}.
\]
Then the two actual boundary loops of this *same* normal map are \(B(\psi)\) and \(-B(\psi)\). The \(h(\psi)u\) term cancels from the transverse angular direction; this does not change the physical primitive or its two-jets.

The spherical curve \(N\) is a simple increasing longitude graph strictly in the northern hemisphere. Indeed \(N_z=p^2/v_{\rm sph}>.385\) by R873, and
\[
     (N\times N_\psi)_z=\lambda\kappa u_z>.0009 .
\]
Here \(f\ge .14,\ \lambda>.728\). Its horizontal radial component is \(-pz/v_{\rm sph}<-.07\), so its longitude has degree one as \(\tau\) runs around the physical director. The same properties hold for \(B\) on each actual radius. To make the perturbation explicit, R873 gives \(0<d<10^{-10}\), \(a\lambda>.728\), \(|B-N|<3\,10^{-10}\), and \(|B_\psi-N_\psi|<3\,10^{-9}\) using the two displayed frame equations. Thus \((B\times B_\psi)_z>0\), \(B_z>.38\), and its longitude still has degree one. Its negative has \(z<-.38\) and again has increasing longitude and degree one. Denote the genuine north cap of \(B\) by \(D_+\), the genuine south cap of \(-B\) by \(D_-\), and the annular region between them by \(\mathcal B\). These caps are antipodal. The entire band \(|w_z|<.38\) lies in \(\mathcal B\).

We will use \(\lambda<1\). This assertion concerns the original *spherical director*. For the separate polar curve \(N\), parametric tangent is \(-t\), its left unit spherical normal is \(N\times(-t)=u\), and \(d(-t)/ds_N=-N+u/\kappa\). Its geodesic curvature is \(1/\kappa\), with \(ds_N=\kappa\lambda\,d\psi\). The increasing longitude orientation puts the north cap on its left. Spherical Gauss–Bonnet on this disk gives its positive area \(2\pi-2\pi\lambda\), hence \(\lambda<1\). No formula for the area of the perturbed \(B\)-caps is being inferred from the area of the \(N\)-cap.

## 2. Integer multiplicity on the whole sphere

Orient the material rectangle by \(dl\wedge d\psi\) and the sphere by its outward normal. The signed Jacobian measure of this normal map is
\[
                  n^*d\Omega=e K\,sW\,dl\,d\psi=eK\,dA .          \tag{1}
\]
This follows directly from \(n\cdot(n_l\times n_\psi)\) or the Weingarten equations. The boundary orientation at \(l=0\) is \(-\partial_\psi\) and at \(l=L\) it is \(+\partial_\psi\). Thus the two oriented image boundary curves are the *decreasing* longitude curve on \(B\) and the *increasing* longitude curve on \(-B\).

The oriented degree of the normal map is an integer on each component of the sphere outside these two curves. For clarity, it is the sum of the orientation signs at preimages of a regular value; it is constant on a connected component by homotopy invariance of degree away from the boundary image. Equivalently the pushforward of the material two-current has that integer multiplicity there and has as boundary the two oriented loops just described. Along the north loop the smaller north cap has on its boundary the increasing longitude orientation, and along the south loop the smaller south cap has on its boundary the decreasing longitude orientation. Consequently the multiplicity has the form \(b\) on \(\mathcal B\) and \(b-1\) on each of \(D_+,D_-\).

All the degree and integration assertions apply to a \(C^2\) immersion: its normal map is \(C^1\). Almost every target value is regular in equal dimensions. The oriented area formula identifies its signed pullback integral with the area integral of the signed multiplicity. Alternatively one may first test smooth area forms and pass to bounded measurable test functions. Critical preimages have zero signed Jacobian contribution. This argument does not require an embedded lip or count a selected graph sheet twice.

The actual boundary tangent connection in R876 gives \(\int eK\,dA=4\pi a\lambda^2/S_a\), independently of the interior. It lies strictly between \(0\) and \(4\pi\) since \(0<\lambda<1\) and \(a\lambda/S_a<1\). The degree formula therefore gives
\[
              0<4\pi b-|D_+|-|D_-|<4\pi .
\]
Since the two caps each lie strictly inside their own hemisphere, \(0<|D_+|+|D_-|<4\pi\). The unique integer is \(b=1\). In particular, for any bounded Borel function \(\chi\) on the world sphere,
\[
              \int_{\rm lip}\chi(n)\,eK\,dA
                       =\int_{\mathcal B}\chi(w)\,d\Omega(w).      \tag{2}
\]
The boundaries have spherical area zero. One consequence is the exact area identity \(|D_+|=|D_-|=2\pi(1-a\lambda^2/S_a)\) for these **actual** caps, now derived from their degree and their actual boundary connection.

For every regular \(w\in\mathcal B\), at least one preimage has strictly positive signed Jacobian. It has \(K>0\) on the outer connector and \(K<0\) on the inner one. Every value in the open belt is attained, since a nonzero degree at a value implies a preimage even if the value is critical. Strict curvature at a prescribed critical value is not asserted. For every measurable \(U\subset\mathcal B\),
\[
       \int_{\{n\in U,\ eK>0\}} |K|\,dA
             = |U|+\int_{\{n\in U,\ eK<0\}}|K|\,dA .             \tag{3}
\]
If the whole closed surface has reach at least \(r>0\), both principal curvatures have absolute value at most \(1/r\). Thus the physical area of the sign-specified region in (3) is at least \(r^2 |U|\). In particular taking the whole equatorial band gives \(4\pi(.38)r^2\) separately on each lip. For a measurable subset of either polar cap the two signs have equal total curvature mass, by the same formula with zero on the right of (2).

## 3. A fixed pair of normal patches which enters the belt during the motion

For the unperturbed spherical normal \(N\), pass to the slope plane of the northern hemisphere by
\[
        g=-N_{\rm horizontal}/N_z,\qquad
        w(g)={(-g,1)\over \sqrt{1+|g|^2}} .
\]
A direct derivative of \(u\) gives
\[
                   g(\tau)=f(\tau)e_r(\tau)+f'(\tau)e_\phi(\tau),
 \qquad g'=(f+f'')e_\phi .
\]
Here \(f+f''>.027\) by R873. This is the positively oriented boundary of the strictly convex planar body with support function \(f\). For example the derivative of \(g(\tau)\cdot e_r(\sigma)\) has the sign of \(\sin(\sigma-\tau)\), so its unique maximum is at \(\tau=\sigma\) and equals \(f(\sigma)\). The body contains \(0\) since \(f\ge.14\), and corresponds exactly to the spherical north cap. The actual \(B\)-boundary in this slope chart is uniformly within \(10^{-8}\) of the \(N\)-boundary. Indeed the slope projection has bounded Lipschitz constant \(<11\) on the relevant vectors with \(z>.38\), and the actual norm perturbation was bounded in Section 1. The normal curves remain simple northern graphs during the interpolation replacing \(d\) by \(\epsilon d,\ 0\le\epsilon\le1\). Therefore points having slope distance \(>10^{-8}\) from the original boundary keep their inside/outside status. This uses the actual skew normal while allowing the simple convex support calculation to be done for \(N\).

Let \(c_0=1.98,\ g_*=.26 e_r(c_0)\), and take the closed disk \(D=\{g:|g-g_*|\le .105\}\). At the initial phase its center has uniform support margin greater than .110. To verify it, let \(t=\cos(\tau-c_0)\). For \(t\ge0\), convolution with the normalized even kernel gives \(f_0(\tau)\ge.04+.90\cos(.25)t\); one can use \(m(x)\ge.90\cos x\) before integrating. The baseline gives a second bound \(f_0\ge.14\). Therefore
\[
 f_0(\tau)-g_*\cdot e_r(\tau)
 \ge\max\{.14-.26t,\ .04+(.90\cos(.25)-.26)t\}>.110 .
\]
The minimum of the right side on \([0,1]\) is at their intersection \(t=.10/[.90\cos(.25)]\). For \(t<0\) the lower bound is at least .14. Thus the whole disk is inside the initial north cap with a slope-plane clearance greater than .005. At the final phase \(f_1(c_0)=.14\), since the moving packet center is 2.57 away and the fixed markers are absent. Every \(g\in D\) has \(g\cdot e_r(c_0)\ge.155\), so the entire disk is outside the final north cap with clearance at least .015. Both conclusions survive the actual \(d\)-perturbation on *both* ruling radii.

Let \(U=w(D)\cup[-w(D)]\). Initially \(U\) lies inside the two actual caps, and finally it lies inside the actual belt. The area element of the slope chart is \((1+|g|^2)^{-3/2}dg_1dg_2\), and \(|g|\le.365\). Consequently
\[
        |U|\ \ge\ {2\pi(.105)^2\over(1+.365^2)^{3/2}}>.057 .    \tag{4}
\]
Applying (2) at the two endpoint phases on the same material lip gives the true change
\[
   \int_{\{n_1\in U\}} eK_1\,dA_1-
   \int_{\{n_0\in U\}} eK_0\,dA_0
                         = |U| > .057 .                           \tag{5}
\]
The contribution at phase zero is zero as a *signed* mass. Individual positive and negative pieces there need not vanish.

For an exact isometric motion \(K_\alpha dA_\alpha=K_0dA_0\) in the material coordinates. In that case (5) becomes a rigid transport requirement on a single material measure:
\[
       \int_{\rm lip} \bigl({\bf1}_U(n_1)-{\bf1}_U(n_0)\bigr)
                                 e K_0\,dA_0=|U|>.057 .           \tag{6}
\]
The same statement holds with any bounded normal test function using (2). A smooth test supported in the interior of \(U\) yields a continuous observable with an explicitly chosen positive target integral. For a merely approximate first form no equality of its curvature measure with the initial one follows from a \(C^0\) Gram error alone. In that setting the actual per-phase equality (5) remains a boundary identity, while the defect in (6) must be evaluated separately. These whole-connector constraints do not solve the mixed-type two-rim field or establish the required closed-surface reach.
