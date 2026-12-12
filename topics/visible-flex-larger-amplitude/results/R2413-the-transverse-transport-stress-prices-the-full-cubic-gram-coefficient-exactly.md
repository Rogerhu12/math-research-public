# R2413. The transverse transport stress prices the full cubic Gram coefficient exactly

Consider the R2238 finite wave in actual material coordinates $\ell_1,\ell_2$, with fast phase $y=(u,v)=\ell/h$. The carrier is $F$, its unit normal is $n$, and a sharp denotes its metric dual. At a slow point allow $A,B,b,f$ to vary arbitrarily and assume $2|b|>\sqrt2(|A|+|B|)$, $bAB\ne0$. The physical position is
$$
 Y=F+h^2(W+f)n+h^3Z^\sharp.
$$
Thus $f$ here is the slow normal offset divided by $h^2$. Use the two R2409 stresses $\Sigma_\xi,\Sigma_\eta$, with $\alpha''=(\delta_0-\delta_\pi)/2$ in normalized measure, in the respective inverse phase. Their price on the complete cubic coefficient in the actual odd Gram is
$$
 \langle\Sigma_\xi,R_3\rangle=4\sqrt2\,[\partial_2(bA)-\Gamma^2_{22}bA],\qquad
 \langle\Sigma_\eta,R_3\rangle=4\sqrt2\,[\partial_1(bB)-\Gamma^1_{11}bB].
$$
These identities hold at every allowed fast amplitude, including the nonlinear interaction of the two waves.

**Fast computation.** Write $P=\sqrt2 A\sin\xi,\ Q=\sqrt2 B\sin\eta,\ p=\sqrt2 A\cos\xi,\ q=\sqrt2 B\cos\eta,\ w=p+q$. The inverse phase is defined by $X(\xi,\eta)=(\xi+s,\eta+s)$, $2bs=w$. For a parameter $a=A,B,b$, derivatives in $M_a=Z_a+W_aD_yW$ hold $y$ fixed. Directly from the R2238 trigonometric polynomial identities,
$$
 D_yW=(-p,-q),\qquad
 \partial_u Z_2-\partial_v Z_1=(B^2-A^2)/2+2b(Q-P)+(q^2-p^2)/2.
$$
In $C_a=\partial_u(M_a)_2-\partial_v(M_a)_1$ the extra term is $q\,p_a-p\,q_a$. Hence the full parameter differential of the curl is
$$
 B\,dB-A\,dA+2(Q-P)\,db+2b(dQ-dP)+(q-p)d(p+q).
$$
At fixed $y$, $dP=(P/A)dA-p\,ds$, $dQ=(Q/B)dB-q\,ds$. Using $d(p+q)=2b\,ds+2s\,db$ cancels all $ds$ terms. This gives
$$
 C_A=-A-2bP/A,\quad C_B=B+2bQ/B,\quad
 C_b=2(Q-P)+(q^2-p^2)/b .
$$

For $\Phi=\alpha(\xi)$ the stress flux obeys
$\langle\Sigma_\xi M_a\rangle=(\langle C_a\Phi_v\rangle,-\langle C_a\Phi_u\rangle)$ by periodic integration by parts. Here $J\,\xi_u=1-Q/(2b)$, $J\,\xi_v=Q/(2b)$ and $\alpha'=(\pi/2)\operatorname{sgn}\sin\xi$. The first flux component vanishes for all three parameters. The second is $2\sqrt2 b,0,2\sqrt2 A$ for $a=A,B,b$, respectively. In particular the derivative of the opposite amplitude drops out at full strength. The $df$ term also vanishes because $D_yW$ has zero curl.

The covariant slow derivative adds $-2\Gamma^k_{ij}Z_k$ to the cubic coefficient. Among the four $\partial_i Z_k$ the only term odd in $\xi$ under $\xi\mapsto-\xi$ is $-2bP$ in $\partial_u Z_2$. Integration by parts in $\langle(\Sigma_\xi)_{ij}Z_k\rangle$ therefore leaves only $\langle(\Sigma_\xi)_{22}Z_2\rangle=2\sqrt2 bA$; the off-diagonal integral includes the zero-mean factor $J\xi_v$. This proves the first formula, and exchanging the two coordinates proves the second.

**Exact finite-scale remainder.** Put $L=W+f$. In the physical derivative of $Y$ the tangent part is $F_i+h^2T_i+h^3D_i$, with $T_i=(\partial_{y_i}Z)^\sharp+L\,\partial_i n$, $D_i=\nabla_i^{\rm slow}Z^\sharp$. The normal scalar is $hW_i+h^2S_i+h^3V_i$, with $S_i=\partial_i^{\rm slow}L$, $V_i=\mathrm{II}(F_i,Z^\sharp)$. Slow derivatives hold the original fast angle $y$ fixed. Under $y\mapsto(\pi,\pi)-y$, $T_i,S_i$ are even and $D_i,W_i,V_i$ are odd. Thus the odd Gram part is exactly
$$
 h^3 R_3+h^5 R_5,\qquad
 (R_5)_{ij}=T_i\cdot D_j+T_j\cdot D_i+V_iS_j+V_jS_i .
$$
For any constant reference metric $G$, the distance to the R2405 frozen periodic image is at least $4\sqrt2 h^3|\partial_2(bA)-\Gamma^2_{22}bA|/\|\Sigma_\xi\|_{G,*}-h^5\|R_5\|_{\infty,G}$, and likewise for the other branch. This is a finite-$h$ estimate. The small-amplitude pressure of R2409 follows by reducing both amplitudes.

**Stress norm.** Let $V_\mu=D_y(\xi,\eta)_\mu$ as rows, $G=LL^T$ in the following formula only, and use normalized inverse-phase averages. The cost splits into the mutually singular line and area measures. For the $\xi$ stress the line cost is exactly
$$
 G_{22}+\left((1-B^2/(2b^2))^{-1/2}-1\right)G_{11}.
$$
Indeed its cofactor atom has $G$-mass $G(T_\eta,T_\eta)/J$ on each line; on $\xi=0,\pi$, $T_\eta=(a,1+a)$, $J=1+a$, $a=-Q/(2b)$. The mean of $a$ vanishes and $\langle(1+a)^{-1}\rangle=(1-B^2/(2b^2))^{-1/2}$. For the $\eta$ stress interchange coordinates and amplitudes. The area cost is the same for either stress and equals
$$
 \frac{\pi}{4|b|}\left\langle
 \left\|L^T\!\left[p\,\operatorname{cof}(V_1^TV_1)+q\,\operatorname{cof}(V_2^TV_2)\right]L\right\|_*
 \right\rangle .
$$
This follows from $D^2_y\xi=D^2_y\eta=(pV_1^TV_1+qV_2^TV_2)/(2b-P-Q)$ and $|\alpha'|=\pi/2$.

On any opposite characteristic segment starting at $bA=0$, write $I(s)=\exp(-\int_0^s\Gamma^2_{22})$. Then
$\sup |\,\partial_2(bA)-\Gamma^2_{22} bA\,|/G_{22}\ge |I(V)b(V)A(V)|/\int_0^V I G_{22}\,ds$ by the fundamental theorem of calculus. The endpoint bound is attained without end-flattening by making $\partial_2(IbA)$ proportional to $IG_{22}$; smooth flat cutoffs approach the same bound for fixed endpoint data. This separates each branch's useful amplitude from the available transverse length.
