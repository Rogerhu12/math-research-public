# Signed variational moments on the matched optical cylinder

Use the [R596 Cauchy-matched field](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md) and its two actual characteristic labels. Write \(S=\pi|\alpha_{1693}|/3\), \(x\in\mathbb R/(2\pi/3)\), and average over one full spatial period with total mass one. The following table gives outward bounds for three coefficients of the complete physical weak form. The moments use \(t=s/S\).

| coefficient | zeroth moment | first moment | second moment |
|---|---|---|---|
| radial mass \(q\) | (.2227482056,1.1096765160) | (.0476809811,.2764366374) | (.0264480635,.1760495780) |
| angular stiffness \(a q\) | (.1245996529,.3609664903) | (.0337657110,.1401176119) | (.0164386711,.0824477893) |
| signed potential \(v\) | (−.5213339633,−.5212845099) | (−.2082426143,−.1420489915) | (−.1271534719,−.0707503360) |

Both same-direction characteristic trial blocks are definite on their **whole** angular spaces. In ordinary angular \(L^2\) their spectra, and those of every common orthogonal trial/test compression, lie in \((.0090644194,4.5208532283)\). Their diagonal Fourier entries are all in \((.5212845099,.5213339633)\). These are central weak tests on true null profiles; mixed directions, the original two cap rows and full propagation correctors enter separately in the finite matching system.

## Physical weak reference

Put \(z=\sqrt{-k}\), \(Q=w(-C)/\sqrt W\), \(r_\pm=(x\pm s)_\theta/Q\) and \(f^2=z/(wW)\). The [optical potential identity](../results/R574-exact-angular-mean-propagation-on-the-four-mode-meridian.md) holds for the actual scalar \(Y=fy\). Substitution and the product rule give
\[
 (f^2 y_s)_s-(f^2 y_x)_x+f^2 G y=0,\qquad
 G={w^3W\over z^2Qr_+r_-}\left({2K\over W^{3/2}}+{3F\over W^{5/2}}\right).
\]
Everything below retains the residual \(F\). Choose \(b=\sin(\pi s/S)^{1/6}\), \(\eta=\int_0^s b^{-2}\,ds\), \(a=b^4\) and \(r=f^2/b^2\). The full weak form in the positive radial sign convention is
\[
 \int\!\left(r y_\eta\bar h_\eta-a r y_x\bar h_x-a rG y\bar h\right)\,dx\,d\eta .
\]
In particular \(\partial_\eta y=\Pi/r,\ \partial_\eta\Pi=a[\partial_x(r y_x)-rG y]\). Both endpoint heights and momenta are independent. With the material momentum \(p=(-C/W^{3/2})(\partial_\tau+c_0\partial_\theta)y\) in the same forward orientation at both ends, the endpoint optical momentum is \(\Pi_e=p_e/(x_\theta)_e\). Indeed the two root labels agree there up to a fixed translation, so \(r_+=r_-=r_e\), and \((\partial_\tau+c_0\partial_\theta)s=z(r_++r_-)/2\), while \((\partial_\tau+c_0\partial_\theta)x=O(z)\). Taking the regular root limit proves the identity on smooth polar data and extending by the physical trace norms preserves the flux pairing.

At fixed \(\eta\) take \(q=\langle r\rangle,\ v=a\langle rG\rangle\). The complete diagonal angular-channel form is exactly the form of \((q u_\eta)_\eta+[(3j)^2a q+v]u=0\), also for \(j=0\). All nonconstant angular multipliers have zero diagonal. Thus for every \(j\), writing \(C_i=\int t^i a q\,d\eta,\ D_i=\int t^i v\,d\eta,\ N_i=9j^2 C_i+D_i\), the genuine diagonal Galerkin matrix on \(\{1,t\}\) is
\[
 \begin{pmatrix}-N_0&-N_1\\-N_1&C_0/S^2-N_2\end{pmatrix}.
\]
The finite interval \(0<\eta<3S/2\) and \(.0138012711<r<11.4673101777\) include the two critical ends. Coefficients of the horizontal scalar reference are defined by real slices; angular analyticity across oblique material seams is unnecessary.

## Material integral and complete same-leg block

The Jacobian from \((\tau,\theta)\) to \((s,x)\) is \(z Qr_+r_-\). Put \(A=-C/W^{3/2}\), \(H=z/\sin(\pi s/S)^{1/3}\). The three densities for the displayed moments in material coordinates, before multiplication by \(t^i\), are respectively
\[
 A H^2 r_+r_-,\qquad A z^2 r_+r_-,\qquad
 V_*={2k\over W^{3/2}}+{3w^2F\over W^{5/2}} .
\]
The first two are positive. In the [complete signed material bank](2026-12-08-e68bc6c3-R596-complete-compact-condensation.md) use minus the first stored multiplier and plus the fourth. The trace error in each saved intersection bounds both physical discrepancies, including the true residual potential. At each point the optical distances to the two ends lie between \(\min r_\pm\int z\,d\tau\) and \(\max r_\pm\int z\,d\tau\) along a characteristic, with \(1/r_\pm\in(.820988,1.358273)\). The two inequalities enclose \(t\) on every material slice. If \(t^i\in[\ell,u]\), integrate the signed cubic potential with center weight \((\ell+u)/2\); charge \((u-\ell)\int |V_*|/2\). Here \(|V_*|=-V_*+2(V_*)_+\) pointwise and \((V_*)_+\le 3w^2|F|/W^{5/2}\). The endpoint layers use their own true bounds for \(z^2/|\tau-\tau_e|\), south \((20.35,20.54)\) and north \((2.1964,2.27355)\). This proves the table on 3,954 intersections and the two end layers, with different surface and material clocks kept throughout.

For a null field \(y=u(x+\sigma s)\) and a test \(h=v_1(x+\sigma s)\), the full derivative terms cancel pointwise. After translation to the incoming ordinate the complete block is multiplication by \(-B_\sigma\), including every Toeplitz sideband. Along the actual characteristic of that ordinate \(ds/d\tau=z r_{\rm opp}\), giving
\[
 B_\sigma=\int { -2z^2+3w^2F/W\over w(-C)W r_{\rm same}}\,d\tau,\qquad
 \langle B_\sigma\rangle=D_0 .
\]
On all 2,949 middle time cells bound the numerator above by \(N=-2\inf z^2+3(1.726)^2(.00061)/.627\). Divide its positive and negative parts by the lower and upper positive denominator bounds, respectively. The aligned end layers are charged on their full possible lengths. Even the upper bound can be positive on a total material length below .0102857370; the integral of its positive part is below .0002149472. The complete multiplication bounds follow by integration and compression. A constant profile occurs in both signs and is counted only once in a combined basis.

[Directed coarea consumer](r508_physical_material_integral/matched_optical_weak_moments.py), [signed characteristic consumer](r508_physical_material_integral/matched_null_weak_multiplier.py). The two short outputs have SHA256 `be2d4745d235edd07750970c37422b68460f30c2b55cf52a0a3bd7d8ac6c22ef` and `b3bc91091b48cf0fa03fc4085bd61a9d66f0df0322fc69eea3e763e63bdc2551`. [Moment run 48016439806](https://github.com/Rogerhu12/math-research-public/actions/runs/48016439806), [characteristic run 48017200254](https://github.com/Rogerhu12/math-research-public/actions/runs/48017200254).
