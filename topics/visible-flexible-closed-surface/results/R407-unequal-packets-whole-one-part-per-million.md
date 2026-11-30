# R407. A thick closed sphere with whole fixed-metric error below one part per million

There is a $C^2$-continuous family of closed $C^2$ embedded spheres and a single positive definite metric $g$ for which
$$
 \sup_{t,p}\|g^{-1/2}(I_t-g)g^{-1/2}\|_2 < 9.942016\,10^{-7}.
$$
The entire family has reach at least $.1107$, initial diameter $D<1.105771122$, $\delta_{\rm hold}/D>.05017263$, and a fixed open strip whose closure has diameter greater than $.20076469D$. The endpoints have different enclosed volumes, giving $\delta_{\rm E}>0$ including reflections. Three closed meshes of the registered family are available from the source below. This is a uniform finite-error statement. Its construction has an intrinsic nonzero defect. Establishing the fixed-problem refinement behavior of completion criterion 5 is a separate question.

## Complete material input

Use the static shell construction of R397 with the new horizontal polygon having vertices $(\pm .425,\pm .04),(0,.699)$. Its upper boundary is the rotationally smoothed support of this hull with $.012$ circular padding. Both normal quarter arcs have the original $.18$ length and the $1/40$ acceleration ramps. On this static sphere replace the top rectangle $|x|\le .420$, $|y|\le4w$ by the material inlay described below. Here $w=.0097$ and $\theta=.0406$.

On the four positive $y$ packets the complex turning coefficients in order are $(1,-i,ri,-r)$ with the rational $r=.673$. A packet coefficient $c$ supplies $\Re(c e^{it})$ on $0\le t\le\pi$. Negative $y$ supplies the odd reflected turning angle. The following dimensionless spec defines the new pulse on $0\le u\le1$. Let $\ell=.476$, $e=.015$, set $v=\min\{u,1-u,\ell\}/\ell$, and use the polynomially eased integral with slope $1/(\ell(1-e))$ and easing on $0\le v\le e$ and $1-e\le v\le1$. Explicitly, on the first easing segment $p=e z^3(1-z/2)/(1-e)$ with $z=v/e$, on the middle segment $p=(v-e/2)/(1-e)$, and on the last segment use $1-e z^3(1-z/2)/(1-e)$ with $z=(1-v)/e$. The plateau has $p=1$. Thus $\int p=1-\ell=.524$. Write $q=4p(1-p)$.

The longitudinal amplitude $a$ equals one on $|x|\le.111$ and zero on $|x|\ge.420$. On the intervening interval use the R397 $C^3$ taper rescaled by $L=.309$, plus a clamped degree-seven B-spline in $s=(|x|-.111)/L$. Its knots are uniform in $s$ on eight spans. Its first and last four controls vanish, and the remaining seven are the literal binary64 values $(.027022,.047825,.118370,.177575,.258455,.157497,.140732)$. The fixed field is defined by the source SHA-256 69d46e4e2fed01107898f8d8c40547b06c911d81c83733b61d30fd2e83f97b41.

Let $v=\theta p\operatorname{sgn}(y)\Re(c e^{it})$ and $\lambda=1+bq$, where $b$ is the full transverse closure ratio $\int(1-\cos(av))/\int q\cos(av)$. Integrate $\gamma_y=\lambda(\cos(av),\sin(av))$ from $\gamma(-4w)=(-4w,0)$. The physical position is $P=(x-a'\mathcal U,\gamma)$, $\mathcal U_y=\gamma_a\cdot\gamma_y$, with $\mathcal U(-4w)=0$. Reflection and the closure equation give the true plane position and matching two-jets on both transverse edges. On the longitudinal ends the four zero end controls preserve the plane two-jets. The denominator is bounded away from zero, so the entire material family is continuous in the $C^2$ topology. One proper rigid registration fixes the full rectangle $|x|\le.1109999$, $|y-.00485|\le.0002$ pointwise. This rectangle lies within the actual planar plateau, and its own diameter is at least $.2219998$.

Freeze $g$ on the inlay as the mean of the 48 **exact** native first forms at $t=j\pi/48$ for $j=0,\ldots,47$. The unchanged exterior carries its original first form. This complete metric, angular range, pulse, amplitudes, and shell are held fixed in any subsequent position refinement.

## Whole-family geometry

The exact longitudinal Bernstein bounds give $0\le a\le1$, $|a'|<5.387$, $|a''|<168.392$ and $|a'''|<13760.45$. The four packet coefficients satisfy $\tfrac14\sum\Re(ce^{it})^2=(1+r^2)/4$ identically. Their mean absolute value is below $.71$. The R401 differentiated closure and partial-primitive estimates with the new constants give horizontal determinant $>.99893439$, height slope bounds $.00106678,.04063368$, and absolute second-form component bounds $.03340010,.21878461,8.92712775$ in the orthonormal material frame. Both signs satisfy the $2\times2$ Sylvester inequalities at $K=9.025$. The entire moving rectangle lies within the new top polygon. The static quarter bounds remain $K<8.950406421$ and support $>.1139403454$ since the polygon still contains the $.04$ disk before padding. Support on the moving patch about $(0,0,-h)$ exceeds $.11108817$, where $.11394034610<h<.11402823674$ is the shell half-height. The R397 radial covering and ordering argument applied to every normal offset $|d|<.1107$ gives the claimed two-sided reach.

The actual top polygon contains all four corners $(\pm.425,\pm.04)$ and the tip $(0,.699)$. Its diameter is $\max(\sqrt{.85^2+.08^2},\sqrt{.425^2+.739^2})<.853756406$. The first version omitted the rectangle diagonal. The following joint meridian estimate supplies the full diameter bound for this same physical body.

The padded rotation-average polygon $\Omega$ has width at most $d=.853756406+.024$. For $s\in[0,1]$ let $q(s)=.18\int_0^s\cos\gamma(v)\,dv$ be the horizontal advance of the quarter meridian. Symmetry $\gamma(1-s)=\pi/2-\gamma(s)$ gives the magnitude of its height about the shell center as $q(1-s)$. A static point projects to a point of $\Omega$ plus an outward vector of length at most $q(s)$. For an active top point use zero outward shift and centered height at most $h+.01$; the proved horizontal projection and height estimates guarantee these conditions. For any pair the horizontal separation is at most $d+q_1+q_2$, and the vertical separation is at most the sum of their absolute centered heights $z_1+z_2$. Applying the triangle inequality to the two vectors $(d/2+q_i,z_i)$ gives
$$
 D\le 2\max\left\{\sqrt{(d/2)^2+(h+.01)^2},\ \sup_s\sqrt{(d/2+q(s))^2+q(1-s)^2}\right\}.
$$
On each of 4,096 equal meridian cells, monotonicity of $q$ bounds both components by their respective upper endpoint sums. The scalar consumer uses the exact trapezoidal turning primitive, directed integer cosine Taylor sums and integer square roots. The largest bound occurs on cell 4054 (counting from zero). It gives $D\le1.105771121681388553777456$. This supersedes the diameter computation in the historical geometry receipt. The true static bottom also contains $(0,.70960,-2h)$: convolution with rotations of angle at most $.002$ reduces the support of the polygon by at most $.699\cdot .002$, and padding adds $.012$ in every direction. The original held bound continues to follow from the inset point at $.699$. [Directed whole-shell diameter source](../scripts/3f95_strong_unequal_packet_correlated_shell_diameter.cjs)

Applying the endpoint grip rotation $2\theta$ to the bottom-plane point at $y=.699$ gives a support difference greater than $.05547945$. The estimate includes the actual grip translation. At $t=0$ only half the first packet and the last packet contribute to the height integral from the grip center to the exterior. The principle that a point lying below the opposite bottom supporting plane bounds the Hausdorff distance yields the held displacement.

For the isometry quotient, the horizontal projections at the endpoints are identical and the heights have opposite sign. The graph can change sign. With $c_j=(1,0,0,-r)$ at $t=0$ and $m_1=\int p$, Fubini gives the leading positive-half signed height integral
$$
 -a\theta w^2m_1\sum_j(j+\tfrac12)c_j
 = a\theta w^2 m_1(3.5r-.5).
$$
The relative sine and closure error on each packet is bounded by $b+(1+b)\theta^2/6$. If $\delta$ bounds $|\det dP_{xy}-1|$, replacing the material integral by the projected area integral costs at most $16(1+b)\delta$ in the same units. The surviving coefficient exceeds $1.83308$. Integrating in $x$, using the entire $.222$ plateau where $a=1$, and adding both signs of $y$ and both endpoints gives an enclosed-volume difference greater than $3.25833559\,10^{-6}$. Compactness then gives positive endpoint Hausdorff distance modulo all Euclidean isometries.

## Continuous Gram and reproducibility

Let $A(y)$ be the signed primitive of $\theta p c_j$ and $D_2(y)$ the twice-integrated $\theta^2p^2c_j^2$, both with the actual exterior endpoint convention. At second order the only phase-varying entry of the defect is the longitudinal one. Its complex second-harmonic coefficient is
$$
 (aa''+(a')^2)D_2-\tfrac12aa''A^2 .
$$
The common reference removes its mean exactly. Here all $c_j^2$ are real. The two longitudinal factors have degree at most 12 and the transverse factors have degree at most 10 on each true polynomial interval. Extract their Bernstein controls with rational arithmetic on 36 longitudinal and 84 transverse intervals. Tensor convexity bounds the modulus over every material point and phase by $9.700204484\,10^{-7}$. The nonzero constant second-order part of the transverse metric is retained in the frozen reference.

The fourth-order terms use the seven transverse polynomial products in R401, recomputed with the new pulse, widths, taper, unequal packet amplitudes and exact four-packet averages at each of 16 phase nodes. Their means agree with the frozen 48-node means, since the terms have trigonometric degree at most four. Bounding the higher even orders on the complex amplitude circle of radius 24, then subtracting the actual reference mean, gives combined fourth-and-higher entry bounds $2.046948\,10^{-8}$, $3.231215\,10^{-9}$ and $1.351429\,10^{-8}$. Dividing the two signed Gershgorin bounds by the frozen eigenvalue floor $>.9995168129$ gives the directed upper numerator 994201520293908573051922342657372017677 over $10^{45}$. The exterior has zero defect.

Run the following in the public scripts directory. The output directory must be new.

~~~sh
python 3f95_strong_unequal_packet_seed.py --fixture
python 3f95_strong_unequal_packet_geometry.py
node 3f95_strong_unequal_packet_fourth.cjs
python 3f95_strong_unequal_packet_native_gram.py --sub 3
python 3f95_strong_unequal_packet_meshes.py "$STLOUT"
~~~

The geometry, fourth-order, whole-Gram and mesh receipt SHA-256 values are 23408c36e04ea7942bc58bf0012ebe0cfae82333aed232f43ff2d4c663608a2b, 9afdb3fef1ac56e672a9f48cd7cf402e0b6ad42bf78fe15335061d6812adc449, 12fecdca2bb0823db3f6efce481a78df8a7e91f442d270a98440684f5607f1df and f5b79362dd4e47e9d043f9216c5c6844672295cfacc09943c4ad1597802e9550. On an independent $102\times158\times106$ observation grid the peak was $9.652502\,10^{-7}$ and maximum curvature below $8.927068$.

The initial, middle and terminal STL files each have 39,644 vertices, 79,284 oriented triangles, Euler characteristic two, 201 common grip vertices and 3,964,284 bytes. Their SHA-256 values are 949f9bce10aa3487aea360646dd82a830d74dcad6e036386eeb1dc5ebde35fbe, b22124121a35b98b0c31e3c3fbc19543bf5e8413e08ce82b37bd5d4aea903b65 and fa67a34eba82b1ba4bd1da52bef022e3d4f6009460f7c3297b4489b0c76b97af.

