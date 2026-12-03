# R272 — Original raw cone and Cauchy analytic directions

Session: `Astra-held10-980f70e5-20261202`, runs v4, 2026-12-03 UTC.

## Claim and scope

The original raw-curve-to-cone endpoint map, including its arclength
normalization, material angle, cone Jacobian, and spatial two-jet, has an
explicit directional derivative on its positive Frenet branch. The same
calculus gives the initial state and material angle used by the original
`raw100_inward_height.cjs` Cauchy evolution. The implementation differentiates
all of these operations. In particular, neither the mean raw speed nor the
material angle is held fixed.

This is a differentiation result for the specified formulas, and for their
specified finite Fourier/quadrature discretization. It is **not** a new
closed surface, a convergence theorem for the Cauchy evolution, an interval
roundoff certificate, or an improvement of R222's complete-family bound.
All numerical comparisons below use one and the same common raw curve,
`0d6f634586fcc67777d2277371e5fffca0adbe9cb09ea60e72871e180087e8f4`.

## 1. Directions and Frenet differentiation

Write the raw curve as

\[
 X(u)=\left(\sum_{k\ {m odd}}a_k\cos ku,
 \sum_{k\ {m odd}}b_k\sin ku,
 z_0+\sum_{k\ {m even}}c_k\cos ku\right).
\]

The `z,m` direction is \(\dot X=\cos(mu)e_z\). The `p,m` direction is
\(\dot X=\cos(mu)(\cos u,\sin u,0)\). Thus its two x coefficients
at \(m-1,m+1\) receive \(1/2,1/2\), and its two y coefficients receive
\(-1/2,1/2\). This fixes the sign and the meaning of every raw column.
Differentiating these finite trigonometric sums with respect to u supplies
\(\dot X,\dot X',\ldots,\dot X''''\) without numerical differencing.

Set \(p=X'\), \(q=X''\), \(j=X'''\), \(f=X''''\), and

\[
 P=p\cdot p,\quad h=\sqrt P,\quad D=p\times q,\quad H=D\cdot D,
 \quad D_u=p\times j,\quad D_{uu}=q\times j+p\times f.
\]

Then

\[
\begin{aligned}
P_u&=2p\cdot q,&P_{uu}&=2(q\cdot q+p\cdot j),\\
H_u&=2D\cdot D_u,&H_{uu}&=2(D_u\cdot D_u+D\cdot D_{uu}),\\
T&=D\cdot j,&T_u&=D\cdot f.
\end{aligned}
\]

Every dotted quantity follows by the bilinear product rules, for example
\(\dot D=\dot p\times q+p\times\dot q\),
\(\dot P=2p\cdot\dot p\), \(\dot h=\dot P/(2h)\).
For n equispaced raw nodes the normalization is

\[
 \mu={1\over n}\sum_i h_i,\qquad
 \dot\mu={1\over n}\sum_i{p_i\cdot\dot p_i\over h_i}.
\]

The continuous formula replaces this mean by the normalized integral; its
derivative has the same expression with an integral. No claim equates the
finite mean with that continuous integral exactly.

## 2. Arclength primitive and angle

Let \(\mathcal I\) be the exact linear operator implemented by the existing
FFT, zero mode removal, division by \(ik\), inverse FFT and subtraction of
the value at raw node zero. Its twiddles and node count are fixed. The old
cone code forms \(a=\mathcal I h/\mu\). Therefore

\[
 \dot a={\mathcal I\dot h\over\mu}
          -{\dot\mu\over\mu}a.                 \tag{1}
\]

The implementation evaluates both FFTs and differentiates the division
by \(k\mu\) before the inverse FFT. It also differentiates the final
subtraction at node zero. The Nyquist convention is the original cone
convention. For the Cauchy initializer, its own original `lattice`
operator is used, including its zeroed Nyquist coefficient.

## 3. Original cone formulas

Fix \(R>0\), \(r\ge R\), \(W\), \(E=1+W^2\), \(S=\sqrt E\), and set

\[
\begin{aligned}
 A&=3P_uH-PH_u,&A_u&=3P_{uu}H+2P_uH_u-PH_{uu},\\
 Q&=E\mu^2H-P^3,&Q_u&=E\mu^2H_u-3P^2P_u,\\
 G&={T\over\sqrt Q}-{A\over2Q},\\
 G_u&={T_u\over\sqrt Q}-{TQ_u\over2Q\sqrt Q}
       +{AQ_u\over2Q^2}-{A_u\over2Q},\\
 F&=-{S\mu P h\over H},&b&=FG,\\
 b_t&={\mu\over h}F\left(G_u+
       G\left({3P_u\over2P}-{H_u\over H}\right)\right).
\end{aligned}
\]

Here `bt` has precisely the meaning in the original cone implementation;
the subscript distinguishes this stored derivative from a raw parameter
derivative. The endpoint formulas are

\[
\begin{aligned}
 t&={r^2-R^2\over R+\sqrt{r^2+b^2(r^2-R^2)}},&
 c&={R+t\over r},&s&={b\,t\over r},\\
 J&=1+{S b_t\over1+b^2}
 \left(1-{R/r\over\sqrt{1+(1-(R/r)^2)b^2}}\right),\\
 \phi&=u+a+S\operatorname{atan2}(b\,t,R+t),&
 w&={Jh\over\mu},&C&=-{\sqrt Q\over SPh},\\
 M_*&={C(bc-s)\over J},&
 N_*&={Cr(c+bs)\over J}.
\end{aligned}                                                    \tag{2}
\]

All dotted quantities in (2) are computed by the rules

\[
\begin{aligned}
 (xy)^{\displaystyle\cdot}&=\dot x y+x\dot y,&
 (x/y)^{\displaystyle\cdot}&=(\dot x-(x/y)\dot y)/y,\\
 (\sqrt x)^{\displaystyle\cdot}&=\dot x/(2\sqrt x),&
 (x^\alpha)^{\displaystyle\cdot}&=\alpha x^{\alpha-1}\dot x,\\
 (\log x)^{\displaystyle\cdot}&=\dot x/x,&
 (\sin x)^{\displaystyle\cdot}&=\cos x\,\dot x,\\
 (\cos x)^{\displaystyle\cdot}&=-\sin x\,\dot x,&
 (\operatorname{atan2}(y,x))^{\displaystyle\cdot}
   &={x\dot y-y\dot x\over x^2+y^2}.
\end{aligned}                                                    \tag{3}
\]

In particular \(\dot\phi\), \(\dot J\), and \(\dot w\) are retained.
At the projected port,

\[
\begin{aligned}
 N_0&={1\over n}\sum_i N_{*,i}w_i,\\
 M_k&={2\over n}\sum_i M_{*,i}w_i\sin(2k\phi_i),\\
 N_k&={2\over n}\sum_i N_{*,i}w_i\cos(2k\phi_i).
\end{aligned}
\]

For example the complete derivative of the sine row is

\[
 \dot M_k={2\over n}\sum_i
 \left[(\dot M_{*,i}w_i+M_{*,i}\dot w_i)\sin(2k\phi_i)
 +2kM_{*,i}w_i\cos(2k\phi_i)\dot\phi_i\right].       \tag{4}
\]

The cosine row has the corresponding minus-sine phase term; the mean row
has no phase term. Equations (1)–(4) show explicitly why differentiating
only the Frenet values at a frozen material angle would give the wrong
raw boundary derivative.

## 4. The spatial two-jet is differentiated as well

Let \(T_p=p/h\), \(B_p=D/\sqrt H\), \(N_F=B_p\times T_p\),

\[
 \alpha=-{Ph\over\mu\sqrt H},\quad
 \beta=-\sqrt{E-\alpha^2},\quad
 n={\beta N_F-\alpha B_p\over S},\quad
 A_0={\alpha N_F+\beta B_p\over S},\quad O=(0,0,z_0).
\]

The original developed spatial data are

\[
\begin{aligned}
Y&=O+{R\over\mu}(X-O)+St(A_0+bT_p),\\
A_l&=-(cA_0+sT_p),&X_u&=r(-sA_0+cT_p),\\
u_0&=c+bs,&v_0&=bc-s,\\
X_{ll}&={nCv_0^2\over rJu_0},&
X_{lu}&=nM_*-{X_u\over rS},&
X_{uu}&=nN_*+{rA_l\over S}.
\end{aligned}
\]

The same rules (3) and bilinear cross product rule differentiate every
component. They include the \(-R\dot\mu(X-O)/\mu^2\) normalization term
in \(\dot Y\). There is no coordinate subtraction of two macroscopic
spatial cones in this derivative.

## 5. Original Cauchy initial data

Using its own original raw jet evaluation and `Math.hypot` speed, the
initializer differentiates

\[
\begin{aligned}
c_0&=\mu/h,&
f_0&=\tfrac12\log\!\left({256Q\over EP^3}\right),\\
v_0&={E\mu P^{3/2}\over H}
       \left({T\over\sqrt Q}-{A\over2Q}\right),\\
\kappa&={\sqrt H\over P^{3/2}},&
\alpha_0&=-1/(\mu\kappa),&
\beta_0&=-\sqrt{E-\alpha_0^2},\\
s_0&=(\alpha_0N_F+\beta_0B_p)/S,&
t_0&=T_p,&n_0&=s_0\times t_0.
\end{aligned}
\]

The six scalar Cauchy components are
\((f_0,v_0,z_0+(R/\mu)(X_z-z_0),(s_0)_z,(t_0)_z,(n_0)_z)\).
The same fixed Fourier projector is applied to both the initial f/v
values and their derivatives. The material angle is
\(\theta=u+\mathcal I_C(h/\mu-1)\), with the original Cauchy operator
\(\mathcal I_C\); its derivative is
\(\mathcal I_C(\dot h/\mu-h\dot\mu/\mu^2)\).
The exported `frame`/`dframe` include all three components of s, t, n,
so the full spatial evolution can use the same initial variation.

## 6. Proof of differentiation and original interior elimination

Assume \(P,H,Q>0\), \(J>0\) at all evaluation nodes and the prescribed
positive cone branches. For \(r\ge R>0\), the cone radicand and
\(u_0=(R+(1+b^2)t)/r\) are positive; also
\(E-\alpha^2=Q/(\mu^2H)>0\). Consequently every denominator and
square-root branch in the formulas is regular in a neighborhood of the
base curve. The finite trigonometric evaluation, FFT and projection are
linear. Every other operation is differentiable there with (3).
Induction through the finite expression tree proves that the second
component of each dual pair is its complete first variation. This
proves the asserted derivative; independent numerical differencing is
used only to check the implementation.

The optional fourth `rightDerivative` argument of
`free_raw_joint_schur.endpointResponse` now accepts these original
\(\dot M,\dot N\) values. Its default remains the existing finite
difference path. On the analytic path the original interior matrix,
mixed mean row, original residual, equator gap convolution/quadrature,
and complete nodal elimination are unchanged. Only the boundary
right-hand sides are replaced. The same full band solve supplies
\(\dot y\), and the reported endpoint derivative is
\(H_y\dot y-H_{\rm cone,raw}\). Thus no reduced shoulder equation or
surrogate endpoint has been substituted. The provider is optional so
previous receipts keep their original arithmetic path.

## 7. Independent finite checks on the fixed 0d6f curve

`verify_analytic_raw_cone.cjs` checks the four original input hashes and
the canonical final raw words before any calculation. It then compares
against the **unmodified** original cone. To check Cauchy data it
instruments only the exact original entry boundary, returning the
already-computed initial arrays before radial evolution; no original
initial expression is replaced.

For K=32, n=1024 and the original terminal radius
`0.6156127417091892`, the maximum binary64 differences were **zero** for
projected M/N and for the complete spatial two-jet. The raw mean speed
was word-identical. The original Cauchy six-component initial state,
material angle, and mean speed were likewise word-identical.

The following errors are the infinity norm of the derivative difference
multiplied by the stated physical column unit. The old nominal steps
are exactly those in `free_raw_joint_schur.cjs`. Richardson uses the
independently recomputed original values and
\((4D_{h/2}-D_h)/3\); it does not call the analytic derivative to form
the extrapolation.

| Column | Unit | Old nominal h | Old central error | Error at 2h / error at h | Best checked Richardson error |
|---|---:|---:|---:|---:|---:|
| z24 | 1e−9 | 2.925892982538271e−11 | 4.244261546563877e−11 | 3.9981685408712515 | 1.0664836580343007e−13 |
| p24 | 1e−11 | 2.4035608308605344e−11 | 6.106500732830386e−10 | 3.999803691318185 | 1.1528121288685854e−14 |
| p68 | 1e−14 | 4.88570605191612e−13 | 7.381765376180411e−12 | 3.999951640722953 | 2.110987901687622e−16 |

The checked steps were 2h, h, h/2, h/4, h/8. Thus the previously
observed discrepancy has the signature of the original central
difference truncation error, not an omitted mean/angle variation.
The relative infinity errors of the best Richardson comparisons were
`4.596877128888624e−10`, `3.258246377528381e−10`,
`1.7333487093398112e−10`. At still smaller steps, roundoff becomes
visible; no interval upper bound is inferred from these numbers.

Reproduce from the topic's `scripts/resume_980f70e5` directory:

```sh
node verify_analytic_raw_cone.cjs parameters/keep-shared-shoulder/joint-988d-high-mode-guards.json /tmp/r272-verification.json
```

Only the source, formulas and these necessary small measurements belong
in git. The complete generated verification JSON belongs in the run
artifact, as do later full 58-column fields and responses. This result
supplies a more accurate original raw tangent for the still-open joint
shoulder/cap correction; it does not mark that correction complete.

## 8. The complete 58-column original elimination has now run

The already-paid 988d K32/440 field was used only as a warm start for a
new solve of the **0d6f** original rows. Two Newton updates restored that
same R265 point: original residual `2.0036056147532122e−16`, 65-row
endpoint norm `1.3433543281977912e−5`, right mean
`−3.232455436652515e−8`, material gap `0.29976992528619506`.
This is recovery of an existing grid, not a new refinement layer.
The complete restored field SHA-256 is
`d496d715c2e3259de5fad6612daa01d2f9cb2da41cce8752c2e5f439405e36f3`.

The new `measure_analytic_shoulder_response.cjs` then applies the
analytic provider to all 58 raw columns, in the fixed order z2 through
z48 in even steps, z64/66/68/70/72, followed by the same 29 planar
columns. The full original nodal system is eliminated once for these
right-hand sides. It also returns the true cone M/N columns through
physical mode 192, and integrates the five spatial rows from R269
with the same original field and its original Hermite representation.

The five base rows, in order (x half-chord, y half-chord, relative
vertical axis position, x tangent angle, y tangent angle), are

\[
(-7.821808756247606\,10^{-10},\ -1.2706234953085982\,10^{-9},\
 5.674509018227525\,10^{-8},\ 1.223426023155838\,10^{-6},\
 6.448566103323117\,10^{-7}).
\]

For the independently integrated 3/6 subdivisions, the maximum
difference in each of the five **physically scaled derivative rows**
was, respectively,

\[
(1.6902041437094588\,10^{-15},\ 4.475630026931493\,10^{-14},\
 5.42003546785751\,10^{-13},\ 5.4134661705597387\,10^{-14},\
 7.024751331845269\,10^{-12}).
\]

The units are 1e−9/1e−11 for low z/p columns and 1e−13/1e−14
for modes at least 64. These are finite comparisons, not certified
integration errors. The complete original response JSON has SHA-256
`240ab71614778ad48837902c4ee47fe04335edceb175c7ccc5cd189b77762ede`.
It remains outside git with the generated field and edge arrays.

The executable accepts the original source directory, shared control,
restored field, base radial count, and output pathname. It validates
all four original source-input hashes, the complete raw canonical
words, support words, free-equator binding, convergence, and absence
of auxiliary raw offsets before consuming that field. This gives the
joint cap/shoulder solve an actual original 65-by-58 matrix and actual
five-by-58 spatial matrix; no new nonlinear candidate is asserted here.

### Filling the omitted raw modes without changing that field

The same driver now accepts an optional final comma-separated mode list.
Calling it with `50,52,54,56,58,60,62` supplies the 14 missing z/p columns
between the old 48 and 64 modes. No nonlinear shoulder solve is repeated:
the same K32/440 field and original linearized rows are used. The base
endpoint and five spatial values remain word-identical to section 8.
The additional complete response SHA-256 is
`63fcc9717a0aa102a2519dd439b962f1842030a221e3a1b4e5d41811b64f95f2`.

Together with the original 58 columns, this supplies all 72 z/p raw
directions at even modes 2 through 72. This enlarges the material input
space for the next joint solve; it does not change the retained shoulder
order or count as a physical refinement layer. The derivatives are per
unit raw coefficient, so their application may choose smaller physical
units than the driver's original display convention. In particular, the
new joint calculation uses 1e−11 for z50–z62 and 1e−13 for p50–p62.
