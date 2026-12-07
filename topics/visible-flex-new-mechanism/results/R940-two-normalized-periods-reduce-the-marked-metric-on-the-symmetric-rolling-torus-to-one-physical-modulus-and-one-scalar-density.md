# Two normalized periods on the whole rolling torus

The input is the [complete two-period rolling family](R940-a-complete-visible-thick-torus-preserves-one-material-area-form-and-both-opposite-marks-throughout-its-motion.md). Its two period labels are $x=v/V$ along the spine and $y=\theta/(2\pi)$ around the meridian. Both have period one. The construction below allows an independent physical change of the parallel offset $a$ **before** rolling and a final uniform positive scaling. The estimates for the original Hamiltonian material map do not price the marks of the new harmonic registration.

For a positive marked torus metric $G$, let $\eta_i=dx_i+d\varphi_i$ minimize the Dirichlet energy in the respective period class. Set
$$
E_{ij}=\int \eta_i\wedge *\eta_j.
$$
In the coordinates $(x,y)$ this is the elliptic periodic problem with coefficient $\sqrt{\det G}\,G^{-1}$. The wedge pairing on this basis has matrix $J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$, since exact periodic terms integrate away. The Hodge star preserves harmonic one-forms, is an isometry there, and squares to minus the identity. Its matrix is $J^{-1}E$, so $\det E=1$. The primitive of the two harmonic forms gives a global degree-one torus coordinate $h$. Indeed a nonzero harmonic real one-form is the real part of a holomorphic differential. On a genus-one Riemann surface a nonzero holomorphic differential has no zero. The second independent harmonic form is a constant linear combination of the first and its star; their oriented wedge never vanishes. Since the integral is one, the map is a global orientation-preserving diffeomorphism. In these coordinates the physical metric is
$$
G=\rho(h)\,E^{-1},\qquad
\rho(h(x,y))=\frac{\sqrt{\det G(x,y)}}{\det Dh(x,y)}.
$$
This follows also by writing $\eta_i=dh_i$ and using the constant star matrix. The equality fixes the determinant-one normalization of the flat metric. $\rho$ integrates to the total physical area over one flat unit cell.

For the actual spine, put $v'=V/2+\mathrm{SIDE}-v\bmod V$. The original top/bottom straight portions, their identical smooth bumps, and the matching turns satisfy $c(v')=J_y c(v)$, $A(v')=J_y A(v)$ with $J_y=\operatorname{diag}(1,-1,1)$ and $A$ the exterior spine normal. $Z$ is fixed. The shear $(X,Y,Z)\mapsto(X+\sin\beta\,Z,Y,\cos\beta\,Z)$ commutes with $J_y$, as do exterior unit-normal formation and the rolling offset. Thus the reflection acts on period classes by $\operatorname{diag}(-1,1)$, at every phase and offset $a$. Invariance of $E$ gives $E_{12}=0$ exactly. An equal marked conformal modulus consequently amounts to one scalar equation $E_{11}(a,t)=E_{11}(0,0)$. Uniform scaling changes area without changing $E$. If a continuous branch of physical roots is supplied, scaling by $b(t)=\sqrt{A_0/A(a,t)}$ restores exact common total area.

Earlier independent inputs include the [rectangular-modulus return on two marked exits](../../visible-flex-larger-amplitude/results/R1139-a-joint-return-of-the-two-marked-exits-at-one-rectangular-conformal-modulus-with-a-pointwise-grip-on-the-same-closed-images.md). The quantitative near-isometry counterpart is [the canonical period translation bound](R940-every-nearly-isometric-marking-of-two-closed-tori-is-uniformly-close-to-one-canonical-period-translation.md). Here the moving input, physical control, all-node evaluation, and continuous tube budget belong to the equal-area rolling family.

For equal marked moduli an orientation-preserving conformal registration isotopic to the identity is exactly a flat translation in the harmonic coordinates. One way to see this is to lift it to the complex plane. Its derivative is doubly periodic and holomorphic, so is constant, and the fixed period action sets that constant to one. In particular an exact registered isometry in this class exists precisely if the two densities agree after such a translation. A physical root of the modulus equation still leaves this *function* to be matched. A varying continuous translation can also change the marked displacement and must be priced on the same actual family. If two input metrics are both within relative $\epsilon<1$ of a common registered form, their period energies satisfy $(1+\epsilon)^{-1}(1-\epsilon)E_0\preceq E_1\preceq(1+\epsilon)(1-\epsilon)^{-1}E_0$ by comparing the two-dimensional conductivities in an orthonormal frame and minimizing in each period class.

There is a two-sided variational check without any choice of material interpolation. For any pair of exact-period trial functions, let $M$ be their full physical Dirichlet Gram matrix. Then
$$
\frac{M}{\det M}=J^\mathsf{T}M^{-1}J\ \preceq\ E\ \preceq\ M.
$$
The upper bound follows by minimization for every linear combination. Invert it and conjugate by $J$, then use $\det E=1$ for the lower one. A mathematical application to numerical trials requires an enclosure of their *continuous* energy, including quadrature error. The determinant gap computed from ordinary quadrature is a diagnostic.

The physical offset is inexpensive to vary at the true immersion. With shear $L_\beta$ and rolled unit normal $N$,
$$
Y(a)=Y(0)+aL_\beta A(v),\quad
Y_v(a)=Y_v(0)+a j L_\beta T,\quad Y_\theta(a)=Y_\theta(0).
$$
The false-normal or discrete-mesh derivative does not enter. More explicitly, set $e=-\sin\theta A+\cos\theta Z$, $n=\cos\theta A+\sin\theta Z$, $N=L_\beta^{-T}n/|L_\beta^{-T}n|$, $\mathcal D(\zeta)=(I-NN^\mathsf T)L_\beta^{-T}\zeta/|L_\beta^{-T}n|$, and let $x_c$ be the unshifted planar core offset. Then
$$
Y_v=(\sigma+j(x_c+a))L_\beta T+R\mathcal D(j\cos\theta T),\qquad
Y_\theta=(\rho_{\rm mer}-R)L_\beta e+R\mathcal D(e).
$$
Here $\rho_{\rm mer}$ is the planar profile's radius of curvature, distinct from the conformal density.

For subsequent physical changes, let $G=\rho Q$ in harmonic coordinates, where $\det Q=1$ and $Q$ is constant. Under a normal speed $f$ and a tangential coordinate adjustment $U$, with $\mathrm{II}=-N\cdot F_{ij}$, the metric derivative is $2f\,\mathrm{II}+\mathcal L_U(\rho Q)$. Write $P_Q U=(DU)^\mathsf T Q+QDU-(\operatorname{div}U)Q$. The trace-free coordinate equation and the density derivative are
$$
P_Q U=-2(f\,\mathrm{II}/\rho)^{\rm tf}+\dot Q,\qquad
\dot Q=\left\langle 2(f\,\mathrm{II}/\rho)^{\rm tf}\right\rangle,\qquad
\partial_t\log\rho=U\cdot\nabla\log\rho+\operatorname{div}U+f\,\operatorname{tr}_G\mathrm{II}.
$$
The brackets denote flat-coordinate average. $P_Q$ is invertible on each nonzero Fourier mode from vectors to trace-free symmetric forms. Its kernel consists of constant translations. This supplies the whole derivative for a physical shape solve, with the modulus load visible as a constant tensor. It gives neither a solution to the nonlinear density equation nor a certified tube for a newly changed body.

The old continuous normal-chart estimates can be reapplied to a *specified and bounded* corrected branch without quoting the old result for a changed surface. With $r_c=2.1201$, $R=.994$, $x_{\max}=1.10340111-.994$ and $|\beta|\le .075$, the exterior core radius used there has lower bound
$$
r_{\rm ext}\ge(r_c-|a|-x_{\max})\cos^2(.075).
$$
The subsequent normal roll and uniform scale give a sufficient working bound $b\min(R,r_{\rm ext}-R)$ when $r_{\rm ext}>R$, with the same interior normal argument for the core as in the cited construction. The initial shape is exactly the original one when $a(0)=0,b(0)=1$. Certifying the corrected family needs bounds for the actual $a(t),b(t)$ over all phases. A sample root on three or nine phases supplies no such enclosure.
