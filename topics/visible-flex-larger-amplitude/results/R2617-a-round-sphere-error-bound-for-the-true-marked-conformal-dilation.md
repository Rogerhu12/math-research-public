# R2617. A round-sphere error bound for the true marked conformal dilation, including an a posteriori maximum estimate

For the actual R2151 registration of R2196, its change of material labels has root-mean-square chordal displacement below $6.12\,10^{-9}$ and root-mean-square error of the Cartesian derivative below $9.68\,10^{-9}$ in the fixed, normalized conformal sphere coordinates of the initial material. Its round Jacobian differs from one in mean absolute value by less than $1.372\,10^{-8}$. These bounds need only the R2292 metric estimate and the three physical mirrors. More generally a candidate with residual trace-free strain gives the same comparison with the **true** marked conformal representative. The last part supplies a pointwise estimate for its physical dilation using scalar curvature and area-density data from that candidate. It distinguishes a measured trace from the exact conformal factor when the trace-free residual is nonzero.

**Round comparison.** Let $\sigma$ be the unit round metric in the three-mark normalized conformal coordinates of $g_0=\rho^2\sigma$. In these coordinates, the mirrors are the three ordinary coordinate reflections by R2196. Let $k$ be the actual pullback metric of an equivariant trial position. Write $h=\operatorname{tr}_{g_0}(k)/2$, let $\tau$ be the nonnegative absolute value of either eigenvalue of its relative trace-free part and define
$$
 \nu=\sup\frac{\sqrt{h+\tau}-\sqrt{h-\tau}}{\sqrt{h+\tau}+\sqrt{h-\tau}},\qquad
 d=\frac{2\nu}{\sqrt{1-\nu^2}} .
$$
Let $f$ be the marked correction, so $f^*k=\lambda g_0$. All norms and expectations in the following round estimates use probability measure $d\mu=dA_\sigma/(4\pi)$. Regard $f$ and the inclusion $n$ as maps into $\mathbb R^3$ and use the Frobenius derivative norm. Then
$$
 \|f-n\|_2<1.41d,\qquad \|df-dn\|_2<2.23d,\qquad
 \int|J_\sigma f-1|\,d\mu\le3.16d+2.49d^2
$$
for $d>0$, with all three zero for $d=0$.

Indeed $f$ is quasiconformal with singular value ratio at most $(1+\nu)/(1-\nu)$ in the round metrics because it is conformal into $k$. Its integrated Jacobian is one. Thus $D=\int|df|^2d\mu-2\le d^2$. Since $f$ commutes with all three reflections, it is odd, and its degree-one spherical harmonic component is $Mn$ for a diagonal matrix $M$. Every $m_i=M_{ii}$ is positive: the preimage of each mirror is that mirror and the marked axis point in each hemisphere is fixed. Also $m_i\le\sqrt3$ by Cauchy–Schwarz. All modes of $v=f-Mn$ have odd degree at least 3 and eigenvalue at least 12. Orthogonal expansion of $D=\int(|df|^2-2|f|^2)d\mu$ therefore gives $\|v\|_2^2\le D/10$ and $\|dv\|_2^2\le1.2D$. For $k_i=m_i^2-1$,
$$
 \frac{2\sum k_i^2+(\sum k_i)^2}{15}
 =\int(|Mn|^2-1)^2d\mu\le (1+\sqrt3)^2D/10 .
$$
Here $\int n_i^4d\mu=1/5$, $\int n_i^2n_j^2d\mu=1/15$ for $i\ne j$. Since $|m_i-1|\le|k_i|$, use $\int|(M-I)n|^2=\sum(m_i-1)^2/3$ and twice this value for its derivative. Orthogonality yields the two asserted norm bounds. For a round oriented orthonormal frame, the cross product of its image under $df$ is $J_\sigma(f)f$. Comparing with the original cross product gives $|J_\sigma f-1|\le\sqrt2|df-dn|+|df-dn|^2/2$. Integration proves the last estimate. The spherical rather than chordal mean displacement is at most $2.22d$ since spherical distance is at most $\pi/2$ times chordal distance. For the original R2151 use the R2196 ratio with $|g_t-g_0|_{g_0}<4.337335\,10^{-9}$ in spectral norm from R2292. This gives $\nu<2.169\,10^{-9}$, hence $d<4.34\,10^{-9}$. Its uniform physical area rescaling has no effect on $\nu$ or $f$.

**A mean estimate for the actual dilation.** Write $a=dA_k/dA_\sigma=\rho^2\sqrt{h^2-\tau^2}$ and $G=\rho^2\lambda$. Exact change of variables gives $G=(a\circ f)J_\sigma f$. With $a_*=\sup a$ this implies
$$
 \int |G-a|\,d\mu\le E_0:=a_*(3.16d+2.49d^2)+2.22d\,\operatorname{Lip}_\sigma(a).
$$
Consequently the mean physical error $\int|\lambda-h|\,dA_0/(4\pi)$ is at most $E_0+\int \rho^2\tau^2/h\,d\mu$, where $dA_0=dA_{g_0}$. The finite constants involve the single fixed round conformal chart of the initial sphere. They do not require the unknown correction $f$.

**A pointwise estimate from verifiable scalar data.** Let $K$ denote the Gaussian curvature of $k$ in these same coordinates, $K_*=\|K\|_\infty>0$. Assume $15K_*E_0\le1/2$. Put
$$
 M_0=\max((3K_*)^{-1},2.5a_*),\qquad
 R=2(1-Ka)-\Delta_\sigma\log a .
$$
The Laplacian convention has negative eigenvalues. Assume $K$ is Lipschitz and $\Delta_\sigma\log a$ bounded. Bounded one-sided derivatives with matching first derivatives suffice for this weak Laplacian. These conditions hold for the piecewise smooth, spatially $C^{2,1}$ physical and material representations whenever their coefficient bounds in the fixed chart are verified. Define
$$
 H=2+2K_*M_0+\|\Delta_\sigma\log a\|_\infty,\qquad
 E=\min\{H,\ \|R\|_1+2K_*E_0+4.44\,a_*\,\operatorname{Lip}_\sigma(K)d\},
 \qquad Q=2E(1+\log(H/E)).
$$
Set $Q=0$ when $E=0$. Then
$$
 e^{-Q}\sqrt{h^2-\tau^2}\ \le\ \lambda\ \le\
 e^Q\sqrt{h^2-\tau^2}\quad\hbox{at every material label}.
$$

To see the bound $G\le M_0$ without assuming prior control of the exact dilation, put $M=\max G$. The curvature law on the round sphere is $\Delta_\sigma\log G=2(1-(K\circ f)G)\ge-2K_*M$. Around a maximum point, the circle mean of $\log G$ at distance $r$ is therefore at least $\log M+4K_*M\log\cos(r/2)$ by integrating $(\sin r\,u')'\ge-2K_*M\sin r$. On the whole ball of probability area $s=\sin^2(r/2)$, Jensen consequently gives $M\le(a_*+E_0/s)(1-s)^{-2K_*M}$. If $K_*M\le1/3$ the bound is already proved. Otherwise take $s=1/(12K_*M)<1/4$. The power is at most $e^{2/9}<1.25$ and hence $M\le1.25a_*+15K_*ME_0\le1.25a_*+M/2$.

For $w=\log(G/a)$ the exact equation
$$
 \Delta_\sigma w=R+2\{Ka-(K\circ f)G\}
$$
has sup-norm at most $H$. Its mean absolute right side is at most $E$ by the preceding mean estimates and the spherical displacement bound. For fixed $x$, $s=(1-x\cdot y)/2$ is uniform on $[0,1]$ under $d\mu(y)$ and $\Delta_x\log s=\delta_y^\mu-1$ (the logarithm has singularity $2\log r$). Therefore the Green representation and monotone rearrangement give
$$
 |w(x)-\textstyle\int w\,d\mu|
 \le H\int_0^{E/H}(-\log s)\,ds=E(1+\log(H/E)).
$$
The same argument follows by approximation for bounded weak right sides. Since $G$ and $a$ have equal integrals, $\min w\le0\le\max w$. This proves the pointwise bound. The curvature discrepancy $R$, the round chart bounds and the actual trace-free error must be evaluated before applying it numerically to a candidate. Numerical values of $h$ alone do not give these inputs.

[R2196 marked conformal reduction](R2196-the-marked-conformal-reduction-on-the-complete-fixed-sphere-preserves-both-displacements-and-the-physical-tube.md) · [R2259 full-time metric source](https://github.com/Rogerhu12/math-research-public/actions/runs/48908561029).
