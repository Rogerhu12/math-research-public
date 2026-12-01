# R461. A marked systolic obstruction on the two a7c8 endpoint surfaces

For the initial and final embedded *metrics induced by the actual position* $X$ below, let $L_0,L_1$ be the infimal lengths of all closed curves winding once in the azimuth and zero times in the meridian. The interval calculation proves
$$
L_1-L_0>0.00000311205837957,\qquad L_0<2.70575786138 .
$$
Consequently, holding the initial induced metric fixed, the terminal relative squared-length error exceeds **2.3003242 ppm** under every material identification isotopic to the identity. Even if one is free to choose an arbitrary single common metric and to register both endpoints separately in that class, **at least one endpoint has error greater than 1.15016067 ppm**. This rules out a one-ppm full path retaining this pair of marked endpoint geometries. A change to the actual position can change the length. A different integer mapping of the torus homotopy classes would require its own comparison.

| Actual object | SHA-256 |
|---|---|
| Physical family | 93b111b587060a1b09e5738d0c5945dd656b836055b71752f0874fbbff770b87 |
| Position controls at the sixth 48/7/4 discovery step | a7c8559ba2c162a07adc38212682e232411730696b1adf5fcdbac849ea985afc |
| Control archive | f469a9c47e73698a8101d7761dd2239bb9472fddd05ed80d8994ad35500525d9 |
| Its induced initial metric | b8ed1384cd1ab41cee922cc809e5072133b6b951e4d39baaad647f0be4aac0d2 |
| Native R434 exterior archive | 257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f |
| Native complete reference archive | 275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5 |
| Directed systole program | cd3b8378af1bb70ebb3d11ace7bcab019440c4f342773b9af131ca3a2864ff45 |
| Complete small terminal log | fb4c4c2b7fed89eaf21b2eae644df679fc8aa36b168a267783b1a5e03259463c |

## Calibration by a closed angular one-form

On a material chart write $V=X_v,U=X_u$, $E=|V|^2$, $F=V\cdot U$, $G=|U|^2$. Complete the square in the line element. Every rectifiable curve has length at least $\int W|du|$ with $W=\sqrt{G-F^2/E}$. If a periodic coefficient $w(u)$ satisfies $0\le w(u)\le W(v,u)$ throughout the surface, integration of $w(u)du$ gives $L\ge\int_0^{2\pi}w(u)du$. This also holds for paths that reverse angular direction or pass through many charts. The integral of this one-form is determined by the winding number. A bounded piecewise continuous $w$ suffices by its absolutely continuous primitive. Reversing a local meridian coordinate changes the sign of $F$, preserving $W$. The six true seams retain the same $u$. At a fixed endpoint a constant shift $u\mapsto u-h$ has the same period and winding.

Use the upper inner wall and take $v_*=76447/100000$. In the terminal cylindrical frame write $p=U_\theta=r(v)+c(v,u)$ with $r$ the unperturbed axisymmetric radius. On the closed window $|v-v_*|\le1/150$, $r''\ge m>0$. For each $u$, Taylor's inequality for $r$ and the mean-value theorem for $c$ give
$$
p(v,u)\ge p(v_*,u)-\sup_{\xi}\big|r'(v_*)+c_v(\xi,u)\big|^2/(2m).
$$
The finite perturbation $c_v$ is the azimuthal component of the physical mixed jet of the Cartesian correction. The cylindrical frame at fixed $u$ is independent of $v$. Both $m$ and the full slope are enclosed before taking the square.

Set $D=F^2/E$ on this window. The code checks $p>0$, $p^2>D$. By two square-root identities,
$$
W= p+\frac{U_\rho^2+U_z^2}{\sqrt G+p}-\frac{D}{\sqrt G+W}
\ \ge\ p+\frac{U_\rho^2+U_z^2}{\sqrt G+p}-\frac{D}{p+\sqrt{p^2-D}} .
$$
The positive term is essential for the strongest conclusion. For each closed azimuth cell, take an upward $C$ for the radial loss plus the supremum over all 32 closed window subdivisions of the last cost minus the positive term. The result proves $W\ge p(v_*,u)-C$ throughout the convex window. Outside it the program separately compares a lower enclosure of $p-D/(p+\sqrt{p^2-D})$ against an upper enclosure of $p(v_*,u)-C$. Thus $w(u)=\max(0,p(v_*,u)-C)$ is a global calibration. Allowing the maximum with zero can only improve the integral. Radial coordinate reversals at the outer waist and collar decompositions are included.

At the initial endpoint use the actual material latitude $v_*$ as a trial curve. Its integrand is at most $p_0+(U_{0,\rho}^2+U_{0,z}^2)/(2p_0)$. In comparing the two integrals the common native $r(v_*)$ cancels identically. The angular mean of $p_1(v_*,u)-p_0(v_*,u)$ uses precisely the endpoint control difference, twice the sum of the odd Legendre controls, evaluated in the common corotating azimuth. The correction has maximum Cartesian Fourier order seven. Taking its cylindrical component adds at most one angular frequency. Equally spaced point averaging therefore integrates its zero mode exactly in real arithmetic, with each literal operation enclosed outwards. Separation into two half-circles for evaluation preserves the uniform full-circle mean. There are no marks on this chosen wall. The other two flat cores include the true four mark disks and their width-dependent angular/radial support.

The two endpoint inequalities follow from directed additions on the actual same input. The lower angular-mean gain after multiplying by the complete angular period is $3.5437723392434796\,10^{-6}$. The upper combined penalty is $4.3171395966936377\,10^{-7}$, giving the stated lower length difference. An independent upward integration of $\sqrt{G_0}$ around that single trial latitude gives the initial upper bound. The terminal calibration checked all eight material pieces on both half-circles, with 512 closed angle cells per half, 3515 paid radial pieces outside the convex windows, and both complete convex windows. Each of the sixteen physical piece/half-circle pairs has exact local radial mass one. There were zero unresolved cells. No assumption about the latitude, regularity or uniqueness of an actual shortest loop enters the comparison.

## Passing from lengths to Gram error

Write $\ell=1+(L_1-L_0)_{\rm lo}/(L_0)_{\rm hi}$. If all terminal squared lengths were at most $1+\epsilon$ times their initial values, the same comparison would hold for the squares of these infima. Hence $\epsilon\ge\ell^2-1$. For a free common metric $g$ and two endpoint errors bounded above by $\epsilon$, the corresponding squared-length ratio is bounded above by $(1+\epsilon)/(1-\epsilon)$, so $\epsilon\ge(\ell^2-1)/(\ell^2+1)$. For example the directed single-end lower $2.3003242\,10^{-6}$ implies a common-metric lower strictly exceeding $1.15016067\,10^{-6}$. The argument is unchanged when the two endpoint maps are independently isotopic to the identity, since the marked infimum is intrinsic in the prescribed homotopy class.

## Reproduction

Use the original R434 physical factory, the archived 48/7/4 field and the two R434 input archives with their literal hashes above. In the 42-member restart archive of this calculation the input paths are `four-grid-wider-06/field-1.npz` and `native/{direct128,waist-design}.npz`. The restart ZIP SHA-256 is `c1fc0b8c1d984988919fc0a99b76c9d08f6e23d2b1f37ff8115bea54ce1dcae3`.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/3f95_r262_angular_systole_certificate.py \
  --factory scripts/3f95_root_c493_complete_family.py \
  --field four-grid-wider-06/field-1.npz \
  --reference native/waist-design.npz --exterior native/direct128.npz \
  --arc 4096 --latitude 76447/100000 --halfwidth 1/150 --angle-half 512 --depth 12
```

The auxiliary `3f95_r262_angular_systole_screen.py` selects candidate latitudes numerically. The certificate above independently uses closed radial boxes, algebraic curvature of the inner meridian, interval Fourier evaluations and the actual complete endpoint controls.
