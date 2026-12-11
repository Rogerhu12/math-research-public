# R1964. A single global geodesic chart for the actual mean-curvature-balanced shoulders

**Status.** Proved for the full marked shoulders of the analytic endpoint metric in R1808, including the exact balancing root.

Let $g=P^*e=M^*e$ be the common metric of the two analytically boosted R1808 endpoints, with off-diagonal boost $.004$ and its balanced diagonal coefficient $d_*$. On each closed shoulder $0\leq x\leq16/5$, the geodesics perpendicular to the marked waist give one global Fermi chart. If $s$ is their unit length, $\theta$ their starting angle, and $J=|F_\theta|$ at fixed $s$, then

$$
g=ds^2+J^2d\theta^2,\qquad
\log J>-.231760,\qquad |dq/dx|<.054139 .
$$

The bounds hold for *every* diagonal boost $d\in[.00000176,.00000668]$. The Gauss and two Codazzi equations from R1956 can therefore be posed on this single marked chart with its actual material termination $s=L(\theta)$, $q=Q(\theta)$. The analytic common metric here belongs to the original endpoint pair. R1940 used a different, finite closed completion.

### Geodesic and Jacobi bounds

Put $U=P_x$, $V=P_q$, $C=V\times U$, $v=|V|$, and write $p=dq/dx$. The geodesic equation in the monotone $x$ coordinate is
$$
p'=-\Gamma^q_{xx}+(\Gamma^x_{xx}-2\Gamma^q_{xq})p
 +(2\Gamma^x_{xq}-\Gamma^q_{qq})p^2+\Gamma^x_{qq}p^3.
$$
Initially $p=-U\cdot V/v^2$. Its speed is $\nu=|U+pV|\geq |C|/v$. The launch Jacobi field has length $v$ and its logarithmic derivative $z=J_s/J$ starts at $-(C\times V)\cdot P_{qq}/(|C|v^3)$. Thus $z_x=-\nu(K+z^2)$, $(\log J)_x=\nu z$. The material initial velocity is the inward unit orthogonal to the waist. Gauss's lemma gives orthogonality throughout each regular geodesic chart.

The directed input evaluates the analytic Fourier representation of the six endpoint position jets on whole closed boxes. The coefficients are the R1600 validated meridian ODE quantities. With $a=rh$, $v_2=hw/L_0$, $e=.332$, $b=.004$, $\sigma^2=1+b^2$, $c^2=1+b^2+d^2$, set $A=(c+d)r\cos q+(c-d)e a\cos^3q$. The certified positive endpoint is
$$
P=\left((A-2be v_2\cos2q)/\sigma,\ r\sin q-ea\sin^3q,[bA+(1-b^2)e v_2\cos2q]/\sigma+\sigma z_0\right)
$$
where $z_0$ is the meridian height. Its analytic boost partner has exactly the same stored coordinate metric by the R1808 tensor identity. The reflected lower half uses the induced material symmetry.

The four equal closed $d$ intervals cover the whole bracket. Every meridian step has width $1/640$, and every one of the 2,048 steps encloses 1,024 closed angular cells. They supply the Christoffel polynomial, an upper Gaussian curvature bound, a two-sided speed enclosure and the initial Jacobi data to the R1940 comparison procedure. Each of the 256 closed launch packets follows an outward lower and upper polynomial barrier for $p$ and a lower Riccati barrier for $z$. Each step checks its own barrier inequalities on the entire bounded side and lowers the enclosure for $\log J$. The two software lanes carry the same packet here. Each word completed all 2,048 steps with every packet valid. Across all four words the lowest log enclosure was $-.231759162$, the highest slope enclosure $.054138191$, and the lowest speed enclosure $.249385165$ (rounded outward).

In particular no normal geodesic focuses, stalls in $x$, or escapes the periodic chart before the terminal latitude. At fixed $x$, the transverse component of $V\,\partial_\theta q$ has magnitude $J>0$. Thus $\theta\mapsto q(x,\theta)$ has positive derivative everywhere. Its continuously varying circle degree is one from the waist, so it is a global diffeomorphism at each latitude. This proves global injectivity and coverage, including both boundary circles. The result supplies the coordinates and coefficients for the complete shoulder Gauss residual. A common closed isometric movie still requires an extrinsic solution on that domain.

### Reproduction

The executable and all parent Git inputs are restored by [.github/workflows/larger-6b811939-osc-frozen-metric.yml at the scientific revision](https://github.com/Rogerhu12/math-research-public/blob/538bf2071018196d487e261d19c8c50cd05f6b21/.github/workflows/larger-6b811939-osc-frozen-metric.yml). Run 48835007349, sections 0 to 3, uses 150-bit Arb for the meridian and trigonometric coefficient enclosures followed by outward-enlarged binary endpoint operations. The four out-of-tree ZIP SHA256 values in section order are `5783e7d6599a279c44d03847c5b95c7af7e7a4507a09a2bd4b110f326591f859`, `bac3f2e5c77caaa540a62b757f2774b38c04f5bada84ad19e9d062e25a040dda`, `b189ce4f924fa4f311279726ca11383080a2cd3efea679988b977b195721a4d8`, and `5c5bc2a37f7a684192f8cf87b6a3ce128680a0cd2acd1403ac932cfb0809a79d`.
