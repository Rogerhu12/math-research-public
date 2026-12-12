# R2248. A uniform total-mean-curvature bound for the entire fixed physical motion

Let $g_t=F_t^*e$, $A_t=\int dA_t$, $H_t=\tfrac12\operatorname{tr}S_t$, and $I_t=\int H_t\,dA_t$, using one continuously oriented normal. On the actual R2151 sphere,
$$
 \sup_{0\le t\le1}\frac{|I_t-I_0|}{A_0}<5.25\,10^{-5},
 \qquad
 \sup_{0\le t\le1}\left|\frac{I_t}{A_t}-\frac{I_0}{A_0}\right|<5.26\,10^{-5}.
$$
This controls a global curvature quantity using the certified whole-metric discrepancy and the actual temporal representation. It also reduces a nondegeneracy test for simultaneous area and Newton-stress correction to an enclosure on the initial sphere.

## Variation of the fixed material metric

Fix any material point and a $g_0$-orthonormal frame there. Each component of $dF_t$ in this frame is a rational function of time on every one of the three original slabs. The original R2118 time control has numerator and positive denominator of degree at most 25. The R2151 position correction, including its exact linear shoulder seam repair, has two denominators whose degrees sum to at most 112. The full denominator stays nonzero. Its total degree, and the corresponding numerator degree, are at most 137. Spatial differentiation and the time-independent change of frame preserve this degree. Each entry of $G(t)=(g_t)_{ij}$ consequently has numerator and denominator degree at most 274, including at the disk centers in a regular material frame. [R2118 time controls](../scripts/r2118/hull.py) · [R2151 physical inputs and denominator bounds](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md)

A nonconstant real rational function of type $(274,274)$ with nonzero denominator on an interval has at most 547 distinct interior critical points, since its derivative has numerator of degree at most 547. Each entry of $G-I$ has absolute value at most $d_j$ throughout slab $j$, where $d_j=10^{-9}(7.400849,4.484277,3.943056)_j$ bounds both charts. Thus each scalar entry has total variation at most $1096 d_j$ on the slab. The bound also applies to constants. Integrating in material area after bounding variation separately at each point allows the critical times to change with position. [R2259 native complete-metric certificate](R2259-a-whole-surface-parts-per-billion-metric-bound-on-the-fixed-fine-sphere.md)

## Integrated first variation

With $II_{ij}=n\cdot\partial_{ij}F$ and $S=g^{-1}II$, the first Newton endomorphism is $T=(\operatorname{tr}S)I-S$. On a closed surface the variation of $I=\int H\,dA$ is
$$
 \dot I=\tfrac14\int\langle T,\dot g\rangle_g\,dA .
$$
Indeed a normal speed $f$ gives $\dot g=-2fII$ and $\dot I=-\int Kf\,dA$. These agree since $\operatorname{tr}(TS)=2K$. For tangential speed, integration by parts gives zero because $\operatorname{div}_g T=0$ by Codazzi. These calculations hold on each analytic piece of the actual $C^2$ sphere. The continuous second form and the common jets give cancellation along its material seams. The original three time slabs can be integrated separately.

Write $d=\max d_j$. In the chosen $g_0$-orthonormal frame every contravariant coefficient of this stress is at most $3.0229/(1-d)$ in absolute value. Its principal values in the current orthonormal frame are the two interchanged principal curvatures. The area density ratio is at most $1+d$. Summing the four scalar variation bounds in the first-variation formula gives
$$
 |I_t-I_0|/A_0\le3.0229\,\frac{1+d}{1-d}\,1096(d_1+d_2+d_3)<5.25\,10^{-5}.
$$
Also $|I_0|/A_0\le3.0229$ and $A_t/A_0\in[1-d,1+d]$, which give the stated mean bound. All inputs and the arithmetic in these two bounds are displayed. [R2245 full physical principal-curvature bounds](R2245-full-time-curvature-and-reach-of-the-fixed-fine-sphere.md)

## Two physical scalar responses

At one clock freeze its geometry and put $T_c=T-(I_t/A_t)I$. For a candidate $Y$, the centered work of its discrepancy is $\int\langle T_c,Y^*e-g_0\rangle_{g_t}dA_t$. Exact fixed-metric agreement forces it to vanish. Its derivative in a normal direction $f$ at $F_t$ is $-4\int (K_t-(I_t/A_t)H_t)f\,dA_t$, whereas the area derivative is $-2\int H_tf\,dA_t$. Under a homothety the area response is $2A_t$ and the work response vanishes. Under constant normal speed the work response is $4(I_t^2/A_t-4\pi)$, by Gauss–Bonnet. In particular the candidate pair consisting of parallel offset and homothety can be tested on the whole fixed motion using the single initial lower bound
$$
 \frac{I_t^2}{A_t}-4\pi\ \ge\
 \frac{A_0}{1+d}\bigl(\max\{0,|I_0|/A_0-5.25\,10^{-5}\}\bigr)^2-4\pi .
$$
The signed work here uses the Newton tensor of the current physical clock. The earlier R2228 linearized material pressure test freezes the initial geometry. The displayed estimate certifies temporal transfer. A directed initial integral, or a different normal test function if this particular minor is small, is needed before asserting a quantitative two-parameter correction of this motion.
