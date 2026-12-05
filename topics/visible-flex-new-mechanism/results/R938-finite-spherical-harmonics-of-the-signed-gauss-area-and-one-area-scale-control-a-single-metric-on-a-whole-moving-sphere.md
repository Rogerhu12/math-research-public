# Finite spherical harmonics of signed Gauss area control one fixed metric on a moving sphere

Suppose each complete oriented physical sphere has been put into a conformal material chart on the same round unit sphere $(S^2,\sigma)$, with $I_t=e^{2h_t}\sigma$. The material gauges may be produced by [whole-sphere conformal transport or uniformization](R940B11-whole-sphere-material-registration-by-conformal-transport-and-area-centering.md). Their relative gauge, its continuity in time, the actual physical embeddings and the placement of any specified marks remain part of a candidate.

Write $d\mu=dA_\sigma/(4\pi)$, $A_t=\int dA_{I_t}$ and
$$
F_t=K_t e^{2h_t},\qquad -\Delta_\sigma h_t=F_t-1,\qquad \int F_t\,d\mu=1.
$$
These use the signed Gaussian curvature of the physical sphere, including negative regions. For an oriented Gauss map $N_t$, $4\pi F_t d\mu=N_t^*dA_{S^2}$. Thus each moment against a known material spherical harmonic can be integrated directly from the normal and its first derivatives. Exact agreement of the entire signed measure and the one total area in these gauges is necessary and sufficient for exact agreement of the complete metrics. Subtract the displayed equations on the closed sphere. Their difference is harmonic, hence constant, and the area fixes the constant.

## Finite common moments and the remaining tail

Choose an orthonormal real spherical harmonic basis $Y_{\ell m}$ for the probability measure $d\mu$. Choose a single integer $L\ge0$, one fixed array $C_{\ell m}$ for $1\le\ell\le L$, and one $A_*>0$, independently of time. Define
$$
u_*=\sum_{\ell=1}^{L}\sum_m\frac{C_{\ell m}}{\ell(\ell+1)}Y_{\ell m},
\qquad
g_*=\frac{A_*e^{2u_*}}{\int_{S^2}e^{2u_*}\,dA_\sigma}\,\sigma .
$$
For a true frame let $f_{\ell m}=\int F_tY_{\ell m}\,d\mu$, let $P_{\le L}$ be the full harmonic projection including constants, and define
$$
B_t=\operatorname{osc}_{S^2}\sum_{\ell=1}^{L}\sum_m
\frac{f_{\ell m}-C_{\ell m}}{\ell(\ell+1)}Y_{\ell m},\qquad
Q_t=\frac{\|(1-P_{\le L})F_t\|_{L^2(\mu)}}{L+1}.
$$
The log relative Gram eigenvalues of the exact physical pullback against this one $g_*$ obey
$$
\max_{p,\ |v|=1}\left|\log\frac{I_t(v,v)}{g_*(v,v)}\right|
\le |\log(A_t/A_*)|+2B_t+4Q_t.                                      \tag{1}
$$
In particular a uniform right side at most $\log(1+\varepsilon)$ implies the required $(1\pm\varepsilon)$ two-sided relative Gram bound at every material point and time. The choices defining $g_*$ may be frozen before any refinement that is to maintain the same metric.

To prove the estimate, the normalized addition theorem gives $\sum_mY_{\ell m}(p)^2=2\ell+1$ independent of $p$. It also follows from rotation invariance of the projection kernel followed by its trace. The inverse Laplace tail at any point is bounded by Cauchy–Schwarz and
$$
\sum_{\ell>L}\frac{2\ell+1}{\ell^2(\ell+1)^2}
=\sum_{\ell>L}\left(\frac1{\ell^2}-\frac1{(\ell+1)^2}\right)
=\frac1{(L+1)^2}.
$$
This estimate stays uniform on the whole sphere, including the poles. Hence $\operatorname{osc}(h_t-u_*)\le B_t+2Q_t$. After subtracting the area normalization constants, twice the difference has weighted exponential average $A_t/A_*$ under the probability measure $dA_{g_*}/A_*$. Its oscillation is unchanged. Its minimum and maximum bracket $\log(A_t/A_*)$, giving (1). The $L^2$ tail can be evaluated from the full physical integral $\int F_t^2d\mu$ minus the squares of the known coefficients, with directed errors where certification is required.

There is also a simple direct $L^\infty$ option when an entire signed density is bounded. For the mean-zero inverse Laplace kernel take $G(p,q)=-(4\pi)^{-1}\log(1-p\cdot q)$ up to a constant, integrated against ordinary round area. Its median in $q$ is its value at $p\cdot q=0$, and its $L^1$ deviation from that median is $\log 2$. The maximum $L^1$ difference of two rows is $2\log2$ by the triangle inequality; antipodal poles attain it. Thus the oscillation of the solution of $-\Delta w=f$ is at most $2\log(2)\|f\|_\infty$. All three constructions concern the full sphere.

## Checking a computed material chart

For a specified nonconformal pullback define $h_t=\tfrac14\log\det_\sigma I_t$ and $B=e^{-2h_t}I_t$; $B$ has the round area element. If $h_t$ has two square-integrable derivatives, the same bound (1) holds with $F_t$ replaced there by $1-\Delta_\sigma h_t$ and with the additional term $\sup_p\|\log(\sigma^{-1/2} B\,\sigma^{-1/2})\|_{\rm op}$ on the right. This follows by evaluating the scalar and unit-determinant factors separately. Equivalently, for smooth inputs the effective forcing is
$$
1+K_{I_t}e^{2h_t}-K_B+
\operatorname{div}_\sigma\!\big[(B^{-1}-\sigma^{-1})dh_t\big].
$$
Indeed $K_{I_t}e^{2h_t}=K_B-\Delta_B h_t$ and $dA_B=dA_\sigma$. In an actual chart the measured signed Gauss moments alone cannot pay this correction. One may instead measure $h_t$, its moments and derivative error directly. The smoothness assumption in this sufficient estimate does not impose third physical derivatives on unrelated direct $C^2$ constructions.

For any two frames in the same proposed material registration, agreement with some arbitrary positive reference to relative error $\varepsilon$ implies $|h_i-h_j|\le \operatorname{arctanh}\varepsilon$ pointwise, by the determinants of the two Loewner bounds. In particular
$$
\tanh\!\left(\big|\|P_\ell h_i\|_2-\|P_\ell h_j\|_2\big|\right)\le\varepsilon
$$
also when a different rigid transformation of the round material sphere is allowed at each frame. Round orthogonal transformations preserve each harmonic degree. This last test by itself does not exclude general registrations with different nonconformal distortions or free Möbius boosts. The physical unmarked Hausdorff distance is independently minimized over Euclidean rigid motions.
