# R1524. One exact quarter-turn family on a finite-width ruled annulus

**Status: proved, including the stated directed numerical bounds for this one explicit input.** The material surface here is an annulus with two boundary circles. The result gives an exact common metric, a smooth full-time closed directrix, a large material quotient, and a whole-parameter curvature bound. It does not supply a closed surface or a global normal tube. Those remain construction problems.

Put $L=\pi/2$, $w=2/25$, and let $(s,q)\in[-w,w]\times\mathbb R/(2\pi\mathbb Z)$ and $h\in[0,1]$. Define
$$
 \begin{aligned}
 \tau(q)&=\frac85\cos2q+\frac{11}{20}\sin2q-\frac9{20}\cos6q,\\
 P(v)&=2\sum_{j=1}^3(1-j/4)\cos(jv),\\
 \kappa_h(q)&=1+c(h)
 +(1-h)\frac{97}{100}P(4q-5\pi/4)
 +h\frac{31}{50}P(4q-\pi/4).
 \end{aligned}
 \tag{1}
$$
The scalar $c(h)$ is the single simple root branch specified and certified below. Starting from the identity frame and zero position, solve
$$
 \Gamma'=T,\quad T'=\kappa_h N_F,\quad
 N_F'=-\kappa_h T+\tau B,\quad B'=-\tau N_F.
 \tag{2}
$$
After the explicit translation $O_h$ below, set
$$
 F_h(s,q)=\Gamma_h(q)-O_h+sB_h(q).
 \tag{3}
$$
For this exact family, write $D_{\rm band,0}$ for the diameter of its initial material image. The established bounds are
$$
 \begin{gathered}
 D_{\rm band,0}<1.487400,\qquad
 \sup_{h,s,q}\max(|k_1|,|k_2|)<5.138,\\
 \inf_{A\in E(3)}\sup_{s,q}|F_1(s,q)-AF_0(s,q)|>\frac{14}{25}=.56.
 \end{gathered}
 \tag{4}
$$
In particular the last quotient divided by $D_{\rm band,0}$ is greater than $.3764$. A completed closed surface would have its own larger or equal initial diameter. The annulus diameter bound is not a bound for such a completion.

## 1. The exact spatial symmetry closes both position and frame

Let $Q_h$ be the unit quaternion of the frame developed over $[0,L]$, and let $R(Q_h)\in SO(3)$ be its matrix. We impose
$$
 (Q_h)_z=\frac1{\sqrt2},\qquad
 J_h=R(Q_h)\operatorname{diag}(1,1,-1).
 \tag{5}
$$
Direct quaternion algebra gives $\det J_h=-1$ and
$\operatorname{tr}J_h=1-4(Q_h)_z^2=-1$.
An orthogonal three-matrix of determinant $-1$ having eigenvalue $+1$ has trace $+1$: the remaining orthogonal plane has eigenvalues $+1,-1$. Thus (5) excludes $+1$. The spectrum is consequently $\{-1,i,-i\}$, and
$$
 J_h^4=I,\qquad I+J_h+J_h^2+J_h^3=0.
 \tag{6}
$$

The curvature in (1) repeats after $L$, whereas $\tau(q+L)=-\tau(q)$. If $C=\operatorname{diag}(1,1,-1)$ and $R_h(q)$ is the frame matrix, uniqueness for (2) gives
$$
 R_h(q+L)=J_hR_h(q)C,\qquad
 \Gamma_h(q+L)=\Gamma_h(L)+J_h\Gamma_h(q).
 \tag{7}
$$
The total translation after four quarters vanishes by (6), and the frame also returns. The unique fixed center of the quarter motion is
$$
 O_h=\frac14(3I+2J_h+J_h^2)\Gamma_h(L),
 \tag{8}
$$
because multiplication by $I-J_h$ yields $\Gamma_h(L)$. The full material relation is
$$
 J_hF_h(s,q)=F_h(-s,q+L).
 \tag{9}
$$
It holds as an equality of smooth maps, including all spatial jets. Copying a prospective northern cap by this relation matches the southern boundary jets. Full order-four symmetry of the completed object would additionally require the northern cap's half-turn compatibility.

## 2. A single smooth root on the entire time interval

The original literal program quarter_screw_validated.py is self-contained. An ordinary floating solve at $h_i=i/64$ only provides integer guesses $m_i$; the actual centers are the exact dyadic numbers $c_i=m_i/2^{30}$. On each time subinterval let $c_*(h)$ interpolate its two centers linearly, and put $\rho=1/40$. No inequality is accepted on the authority of the floating solve.

Set $G(h,c)=(Q(h,c))_z-1/\sqrt2$. The derivative with respect to $h$ of the nonconstant curvature terms is bounded by $3.53$. This is the sum of the changes in the three actual harmonic amplitudes: $3.18$ from the odd harmonics and $.35$ from the even one. The observed dyadic interpolation slope has rigorous bound $S<1.323$; the code uses the weaker $S<3/2$. Along either affine wall $c=c_*(h)\pm\rho$, put $M=3.53+S$.

The frame equation is a unitary quaternion evolution with generator linear in both $h$ and $c$. Differentiating its ordered variation-of-constants formula gives
$$
 |G_{hh}|_{\rm wall}\le (LM/2)^2,\qquad
 |G_{c,h}|_{\rm wall}\le L^2M/4,\qquad
 |G_{cc}|\le L^2/4.
 \tag{10}
$$
Here the derivatives along the wall include $c_*'$.
Therefore a wall value differs from the linear interpolation of its two endpoint values by at most
$$
 \Delta=\frac{(LM/2)^2}{8\cdot64^2}.
 \tag{11}
$$
At a grid time, its centered secant over the two walls differs from $G_c$ anywhere between them by at most $\rho L^2/4$. Moving to the nearest grid time along the corresponding affine line costs at most $L^2M/(8\cdot64)$. These two terms are subtracted from each computed secant.

The original directed calculation verifies negative lower-wall and positive upper-wall values after (11), and a strictly positive derivative throughout each moving tube. Its smallest certified margins are respectively greater than $.0017416$, $.0014059$, and $.04187$. In particular $G_c>1/25$. The intermediate value theorem and strict monotonicity give exactly one root in each tube section. The adjoining sections coincide at the time knots, so their roots agree. The implicit function theorem applied to the original analytic ODE gives one smooth $c(h)$ on the whole interval. The piecewise linear centers serve only to locate this exact smooth branch.

## 3. Uniform ODE enclosures used by the certificate

Every definite test uses Arb at 112 bits and mathematical $\pi$. The original source, dependencies and run identities are retained below. Its quaternion step freezes the actual generator at the midpoint and exponentiates that constant generator exactly in the real-arithmetic model.

Over the entire certified parameter tube, the generator $A=(0,\tau,0,\kappa)/2$ satisfies
$$
 \|A\|<4.1,\qquad \|A'\|<14,\qquad \|A''\|<91.
 \tag{12}
$$
For the curvature harmonics the order-zero, first and second derivative sums are at most $2.91,19.4,155.2$. The torsion sums are $2.60,7.00,24.8$, and $|1+c|<2.1$. These give (12) directly.

For one step of length $d$, write the Duhamel integral for the exact propagator minus the constant midpoint propagator. Freeze its two unitary surrounding factors at the midpoint. The linear term $A'_{\rm mid}(u-u_{\rm mid})$ integrates to zero. The remaining integrand norm is bounded by
$$
 \bigl(\|A''\|/2+2\|A\|\|A'\|\bigr)(u-u_{\rm mid})^2 .
$$
Its integral is less than $14d^3$. Unitary stability over $N$ steps therefore gives the endpoint quaternion error
$$
 \epsilon_Q\le 14L^3/N^2.
 \tag{13}
$$
The position uses the midpoint tangent. The midpoint quaternion has in addition a half-step error at most $14d^2/8$. For two unit quaternions the difference of their first frame vectors is at most twice their quaternion difference. Also
$|T''|\le|\kappa'|+\kappa^2+|\kappa\tau|<64$.
The accumulated position error to any grid endpoint is bounded by
$$
 \epsilon_X\le220/N^2.
 \tag{14}
$$
A root uncertainty $|\delta c|$ adds $L|\delta c|/2$ to (13) and $L^2|\delta c|/2$ to (14). The positive derivative from Section 2 gives the actual root uncertainty directly as $|\delta c|\le25|G(h,c_{\rm guess})|$.

All rounding from the quaternion and position calculations is enclosed by Arb. Floating conversion is used only for proposed dyadic centers and reporting certain scalar bounds. The centers are subsequently enclosed against the actual interval values; their floating accuracy is not assumed.

## 4. Common metric and all-time curvature

Let $f=(1+s^2\tau^2)^{1/2}$. Then
$$
 F_s=B,\qquad F_q=T-s\tau N_F,\qquad
 F_h^*e=ds^2+(1+s^2\tau(q)^2)dq^2.
 \tag{15}
$$
Thus (3) is a smooth immersion for every parameter, with one exact metric for the full time interval. Smooth time dependence holds in every spatial smooth norm on this compact material annulus.

In the orthonormal tangent frame $B,(T-s\tau N_F)/f$, choose
$\nu=(N_F+s\tau T)/f$. Direct differentiation gives the second-form matrix
$$
 \mathrm{II}_{\rm orth}=
 \begin{pmatrix}0&m\\m&n\end{pmatrix},\qquad
 m=-\frac{\tau}{f^2},\quad
 n=\frac{\kappa_h}{f}-\frac{s\tau'}{f^3}.
 \tag{16}
$$
Its operator norm is $|n|/2+\sqrt{n^2/4+m^2}$.

The second original certificate covers each of the 64 time subintervals and 384 closed angular intervals in one quarter. The exact $\kappa_h$ is affine in $h$ apart from $c(h)$, which is enclosed by its linear centers plus or minus $\rho$. Thus the two affine time endpoints plus that allowance enclose every time. If $\kappa_+$ and $\kappa_-$ are the corresponding interval bounds, the code uses
$$
 \begin{aligned}
 |m|&\le|\tau|,\\
 |n|&\le \kappa_++w|\tau'|,\\
 n&\ge\frac{\kappa_-}{\sqrt{1+w^2|\tau|^2}}-w|\tau'|.
 \end{aligned}
 \tag{17}
$$
The other quarters have the same bounds by (9). The returned maximum curvature bound is $5.137741252030806$, with lower bounds $n>.0726660$ and $\kappa>.4500349$. These reported numbers are binary64 conversions of directed endpoints in bounded intervals. Even adding $2^{-40}$ to an upper report, or subtracting it from a lower report, leaves the strict bounds $C<5.138$, $n>.07266$, and $\kappa>.45003$. The certificate's raw interval comparisons also independently assert $C<5.4$ on every box.

A curvature bound alone is a focal-distance condition. It does not control separated normal feet or prove global reach.

## 5. Initial diameter of the actual whole band

At any two angles, the difference of two points of (3) is affine in their two ruling parameters. Convexity of its norm implies that its maximum on the square $[-w,w]^2$ occurs at a pair of ruling endpoints. It therefore suffices to bound distances between the two entire boundary curves.

The independent original diameter computation uses $N=16384$ quaternion steps on the initial quarter and 128 angular nodes there. Both endpoint signs and all four quarter motions give 1024 actual material representatives. The small change from its proposed dyadic $c$ to the certified true root is included using Sections 2 and 3. The interval quarter matrix and center (8) propagate each representative to all quarters.

Each resulting interval point is replaced by a dyadic center with scale $2^{22}$ only after its componentwise displacement is enclosed. The maximum squared distance of the dyadic integer centers is
$$
 M_2=38228635080614,
$$
and their maximum component error is less than $.000213296503$. The stored integers have absolute value less than $2^{25}$, so the integer pair-distance computation cannot overflow its signed 64-bit arithmetic.

Every edge point is within an angular arclength
$(L/256)\sqrt{1+(.08\cdot2.6)^2}$ of a representative. The two-point cost, together with the two endpoint box errors, gives
$$
 D_{\rm band,0}\le
 \frac{\sqrt{M_2}}{2^{22}}
 +2\sqrt3\,e_{\rm component}
 +\frac L{128}\sqrt{1+(.08\cdot2.6)^2}
 <1.487400.
 \tag{18}
$$
The final directed upper endpoint is less than
$1.487398991639447$. This covers the entire initial annulus, rather than only the sampled point cloud.

## 6. Four actual material labels and every Euclidean registration

Take $s=0$ and
$$
 q_k=\frac{39\pi}{128}+kL,\qquad k=0,1,2,3.
$$
Their centroid is zero in the centered positions (3). The orthogonal projection onto the improper axis of $J_h$ is
$$
 \Pi_h=\frac14(I-J_h+J_h^2-J_h^3).
 \tag{19}
$$
At the first label put
$$
 r_h=|(I-\Pi_h)(\Gamma_h(q_0)-O_h)|,\qquad
 z_h=|\Pi_h(\Gamma_h(q_0)-O_h)|.
$$
The four horizontal points form a quarter-turn orbit of radius $r_h$; the axial coordinate alternates sign with magnitude $z_h$. For the equally weighted initial and final four-label sets, the cross-covariance singular values are
$r_0r_1/2,r_0r_1/2,z_0z_1$.
The minimum registered RMS error over all orthogonal matrices and translations is therefore
$$
 \sqrt{(r_0-r_1)^2+(z_0-z_1)^2}.
 \tag{20}
$$
An alignment of the horizontal radial axes and a choice of axial sign makes each of the four point errors equal to (20). Thus it is also the exact maximum-error quotient of this marked subset. The full material supremum is at least this subset value. Reflections and translations are included.

The original $8192$-step endpoint enclosure evaluates (19)-(20), including the true root errors, and directly asserts (20)$>14/25$. Its printed coarse enclosure is $[.59\mathbin{\pm}.00964]$. The exact program test and the outward endpoint errors, rather than a guessed decimal value of a plotted mark, establish (4).

## 7. Conditional genuine image change after a closed completion

This is the existing R1453 isolated-curvature criterion applied to the new exact functions (1), with a complete finite rational check. It does not construct a completion.

At $s=0$,
$$
 K=-\frac{\tau(q)^2}{(1+s^2\tau(q)^2)^2},\qquad 2H=\kappa_h(q).
 \tag{21}
$$
Put $u=\tan q$, $C=(1-u^2)/(1+u^2)$ and $S=2u/(1+u^2)$. Then
$$
 \begin{aligned}
 \tau&=\tfrac85C+\tfrac{11}{20}S-\tfrac9{20}(4C^3-3C),\\
 \tau'&=\tfrac{11}{10}C-\tfrac{16}{5}S+\tfrac{27}{10}(3S-4S^3),\\
 \tau''&=\tfrac{81}{5}(4C^3-3C)-\tfrac{32}{5}C-\tfrac{11}{5}S.
 \end{aligned}
 \tag{22}
$$
The original integer interval program uses directed division at scale $10^{12}$. On each of the $u$ intervals
$[.4417,.4418]$ and $[-.2965,-.2964]$, it proves $\tau>0$, $\tau''<0$, and that $\tau'$ changes from positive to negative. Each contains one strict local maximum of $\tau$. The corresponding fixed material points $(0,q_i)$ are isolated strict minima of $K$; its radial Hessian entry is $4\tau^4>0$ and its angular entry is $-2\tau\tau''>0$.

Writing $a=\cos(4q-\pi/4)$, the coefficient of $h$ in $\kappa_h(q)$ after subtracting the common $c(h)$ is
$$
 \frac{35}{100}-\frac{70}{100}a^2+\frac{318}{100}a^3.
 \tag{23}
$$
The two rigorously enclosed coefficient ranges are
$[.890185828523,.893487596008]$ and
$[.111806278257,.112870415087]$.
Consequently $2H(0,q_1)-2H(0,q_2)$ is an injective affine function of $h$, although $c(h)$ itself need not be affine.

On a fixed compact initial $C^2$ surface, the isolated points of either specified curvature level form a countable set: a countable base assigns a distinct isolating neighborhood to each. An ambient congruence preserves these local isolated minima and their absolute mean curvatures. The possible signed differences of the two initial values therefore form a countable set. The injective affine dependence in (23) shows that at most countably many times in any actual closed completion can have image congruent to its initial image.

For two compact surfaces, zero Hausdorff quotient under $E(3)$ implies a congruence, because the orthogonal matrices are compact and translations in a minimizing sequence are bounded. All remaining times thus have positive image quotient. The strict material bound at $h=1$ persists on a one-sided interval, so one can choose the same nearby time for material displacement and image change. Both the full cap existence and the full tube bound remain independent obligations.

## 8. Original sources, runs and precise remaining scope

The two original directed calculations were completed once:

| Calculation | Original run / job | Actual pull UTC and head |
|---|---|---|
| Full-time root and endpoint material marks | 48418946479 / 148714624311 | 2026-12-09T22:19:34.412550369Z, 0b9645544d82ae6f936b701650a59710c0c5f857 |
| Full-time curvature and initial diameter | 48422317205 / 148726600265 | 2026-12-09T22:38:19.318632163Z, a6a05d53d3ee33773a0e0811eb579a9560d05ffd |

All three README comparisons matched the guarded baseline. The literal source packages are 3cfc8486532e14e269a2ab4260d34d2a52c8ef6a (9551 bytes) and fc7b3d0f7876ae421e7a877f8fd93d9c47646a58 (5966 bytes), retained under scripts/r1524. Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and python-flint 0.8.0 were used. The second Python module imports only the first project module. The independent image criterion is the retained literal integer JavaScript source.

The complete original manuscript and both scalar stdout records are preserved unchanged in the Actions artifact for publication run 48426698243, SHA-256 2d92c47e9bfff34c740a6c89c50ad2d5e20de44e1d9b08029362181220e97d5b. Its publication performs no scientific rerun. The original integer image-criterion package and all returned intervals are likewise Actions-only, SHA-256 6a4b013ae2eb5c336668254c1e9d0ee3cee394bc85abdb6137902578ff1dd6ed; the unchanged source and proof are retained in Git.

Later tilted cuts and signed sleeves are different physical inputs. Their numerical Gram and curvature diagnostics, and any initial-diameter comparison established for them, must be stated separately. The current task still requires one connected closed embedding with one common metric, its entire normal tube, finite material and image changes using the actual whole initial diameter, and refinement of that same complete input.
