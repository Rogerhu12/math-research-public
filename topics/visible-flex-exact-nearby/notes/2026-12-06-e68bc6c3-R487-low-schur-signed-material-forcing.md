# Signed true polar forces and radial primitives of the material low forcing

Use the same degree-96 final physical scalar, centers and actual positive caps as the complete raw polar certificate. Its prior run is 47668527864, receipt blob **bba98503516c2fab8e8337e71c45f4a1df6d7378**. In the sign convention $f=+w^2W^{-3/2}F$ for the annular scalar source, the two boundary sources use $b=D_b(p_b-p_c)$ with the negative meridional coefficient $D_b$ and the outward *cap* time on each side. Indeed integration by parts for $D\mathcal N$ on the annulus has its outward normal pointing **opposite** to each outward-cap coordinate. In the Newton equation the boundary increment satisfies $\delta p_b=Dp_c\,\delta v-(p_b-p_c)$. Its inhomogeneous term therefore joins the signed volume source as $+D_b(p_b-p_c)$ before the overall minus sign of the Newton right-hand side. Use the signed frozen KW contribution in the same normalization when it is included.

**An improved full polar bound from the original measured receipt.** The final cap mismatch is smaller than the earlier dimension-independent estimate:
$$
 \|p_b-p_c\|_{\mu,S}<3.212\,10^{-9},\quad
 \|p_b-p_c\|_{\mu,N}<2.076\,10^{-10},\quad
 \|(b_S,b_N)\|_{(H^1)^*}<7.278\,10^{-10}.
$$
Here $\mu=\log(1.01)$ and the last pair acts on the whole annular test via its two cut traces. Adding the actual previously reduced annular forcing, including the frozen KW source, gives a bound below $7.137\,10^{-9}$ for the full PDE plus genuine polar forces on the remaining nodes.

To prove these bounds, identify the positive Fourier coefficient vectors in the cosine and sine bases. At the cut write $\phi=v^\circ/(w\rho d_0)$, $R=(1+u|D_\theta|^{-1})^{-1}$, and $T=R(\partial_\theta^2+u^2)\phi$ as in R484. Let $D$ be the mean-free relative support correction and write $a=a_0+A$. The scalar and curvature boundary equations imply
$$
 T-A=R[D+(aD)^\circ+u|D_\theta|^{-1}(B-A+BD)].
$$
Consequently the exact odd output error relative to $|D_\theta|v$ is controlled by
$$
 E=B(1+D)-T=R[(B-A)+BD-D-(aD)^\circ].
$$
For $n=3j$, its raw derivative coefficient is $w\rho|d_0|\,E_j/n$. Equivalently the expression inside the last square brackets is multiplied by $w\rho|d_0|/(n+u)$. These identities keep the shared nonlinear support term between the curvature and scalar boundary equations.

For the actual cap balls $r=.0025,.00030$ and $e_*=\sup|c-1|=0,.000022$, put $B_*=r^2/(1-r)+e_*r$. R478 gives $\|B-A\|\le B_*$ and $|a_0|\le.401 B_*$ directly from its inward $m_j$ and mean kernels. Write $X=.001194127,.000141040$ and $d=.000343201 X$. The absolute sum of the four terms inside the last brackets is at most
$$
 B_* + d\big(1+2X+1.401 B_*\big).
$$
The mean correction satisfies $|a_0+\langle AD\rangle|\le .401B_*+Xd/2$ by cosine orthogonality.

For clarity the first improvement uses the measured older *sum* and removes only charges explicitly present in its executable. Write $z=w\rho|d_0|$ and let $X_\mathrm{old}$ denote the upper endpoint used in its original directed variable named A. The reported upper output for traceT and the definition $X_\mathrm{old}=\operatorname{upper}(T_\mathrm{norm}/.989153)$ imply $X_\mathrm{old}\ge .00118117/.989153$ on the south and $\ge .00013950/.989153$ on the north. These conservative floors are strictly below the lower value obtained by undoing the directed binary64 display padding (relative $<5\,10^{-15}$ plus $10^{-34}$) in the receipt. They bound an original *assigned budget*, independently of whether the true trace reaches that magnitude.

The published outward bound on $w^2$ times rawNormalizedMismatch includes the whole observed mean-free defect, the worst signed-mean mismatch over its old box, and the explicit old term $z E_\mathrm{old}/3$ with $E_\mathrm{old}\ge .042347 X_\mathrm{old}$. The mean box allowed both signs of an additive $a_0+\langle AD\rangle$ with radius at least $.013 X_\mathrm{old}$. For any true $w,\rho,u,d_0$ retained in the original boxes, letting only this additive correction vary shows that the actual signed mean lies at least
$$
 (z_{\min}/u_{\max})[.013X_\mathrm{old}-.401B_*-Xd/2]
$$
inside each side of the original mean-derivative enclosure. Distance to the trial derivative is therefore smaller than the old worst-distance charge by at least that amount. Subtract this rigorous interiority and $z_{\min}(.042347)X_\mathrm{old}/3$ from the earlier full upper budget. Add the new nonconstant charge using $z_{\max}/(3+u_{\min})$. The directed fixed-point arithmetic gives the two displayed full Wiener bounds. Multiplying by the earlier whole trial $|D_b|$ bounds $.226388,.143492$ and applying the paired cut trace proves the weak bound. This proof does not need another construction of the final field.

**Direct signed low polar source.** The higher-precision observer also computes material moments $b_j=\langle D_b(p_b-p_c)\cos(3j\theta)\rangle$ whenever the actual two endpoint rows are present in an independently required final-field calculation. Its inputs are only those endpoint rows, true polar metric scales and the two established center/scale intervals. It transforms the finite Möbius series to material coefficients through degree 560 with 1074 fractional bits, encloses the roundoff of every coefficient before subtraction, and pays the entire analytic tail at radius $7/5$. The material $T_j=n(n-u)v_j/(w\rho|d_0|)$ and the sum of its tail after the first coefficient are then directed. Let $E_A$ bound $\|A-T\|$ and $X$ bound $\|A\|$; initially $E_A=.010847X$. In R478's single-harmonic reference use
$$
 |A_1-T_1|\le E_A/1.01,\qquad
 T_A=\sum_{j\ge2}1.01^j|A_j|\le T_{T,\ge2}+E_A .
$$
Its sharper forcing comparison also holds in the weighted algebra because $1.01^{|j-k|}\le1.01^{j+k}$. With $X_1=1.01|A_1|$, $h=A_1^2/3.9994$, $s=X+h$, the mixed curvature discrepancy obeys
$$
 b_*=\!1.11\!\left[\frac{2X_1T_A+T_A^2+2Xh+h^2+A_1^2s+e_*s^2}{1-s}+e_*s\right],\qquad
 \|B-A\|\le b_* .
$$
The true mean $a_0$ lies in $[.9997A_1^2/4.0012,A_1^2/3.9994]+[-.401b_*,.401b_*]$. The proof is R478's explicit inward factorization about the full homogeneous stable profile and the leading squared first mode. All discarded modes still contribute to $T_A$.

Write $h_{00}=(\rho-w/|d_0|)/u$. From R484's true support equation $D=-I[\rho B h+\rho^2(1+a)\phi']$, its first-order signed boundary approximation is
$$
 D^\mathrm{lin}_j=\frac{\rho h_{00}+\rho^2/(n-u)}nT_j .
$$
Specifically $\|h-h_{00}\|\le(\rho/u)(|a_0|+Xd)+u\rho\|\phi\|+(\rho/3)\|B\|(1+d)$. The error in $D^\mathrm{lin}$ is at most
$$
 [\rho(\|B-T\||h_{00}|+\|B\|\|h-h_{00}\|)+\rho^2\|a\|\|\phi'\|]/3 .
$$
Use $\|\phi'\|\le\|T\|/(3-u)$, $\|\phi\|\le\|\phi'\|/3$, update $d$ by the linear term plus this error, and update $E_A$ by the exact equation for $T-A$. Every iteration intersects independently valid upper bounds. Substituting into the exact formula for $E$ gives the signed raw reference
$$
 p_{c,j}^{\rm lin}=
 \left(n-\frac{\rho h_{00}(n-u)+\rho^2}{n+u}\right)v_j .
$$
The remaining input to $z/(n+u)$ has Wiener norm at most $b_*+\|B\|d+\|D-D^\mathrm{lin}\|+\|a\|d$. For the mean use $p_{c,0}=(w/u)[w-\rho|d_0|(1+a_0+\langle AD\rangle)]$. Finally subtract the physical endpoint derivative with its correct outward sign. To convert each signed raw mismatch to $b_j$, take the central term $-a_*(p_b-p_c)_j$ and add the full multiplier cost from $D_b+a_*$. Its norm is at most $a_*[\epsilon+\|m\|(1+\epsilon)]$ where $\epsilon=d_t+(1+r)/(1-d)^2-1$, $d_t=0,.00005$, and $\|m\|$ is the earlier actual flux ratio. Nonconstant cosine moments then carry their $1/2$ normalization. The source returns the full signed intervals. The analytic estimates alone do not specify the output of a later run.

**Signed material radial primitive.** Let $f_j(\tau)=\langle f(\tau,\theta)\cos(3j\theta)\rangle$. The observer takes one time polynomial and rigorous uniform remainder per coefficient at each leaf, in the symmetric variable $x\in[-1,1]$. It integrates the polynomial once from the left endpoint. If the value error is at most $\varepsilon$, its primitive error at $t$ is at most $(t-l)\varepsilon$. With $p$ the local polynomial primitive and $h=r-l$, the errors in $\int p$, $\int t p$, $\int p^2$ are at most $h^2\varepsilon/2$, $r h^2\varepsilon/2$, and $h^2\varepsilon\sup|p|+h^3\varepsilon^2/3$, respectively. All local polynomial moments use $\frac12\int_{-1}^1x^k dx=0$ for odd $k$ and $1/(k+1)$ for even $k$. Adjacent segment summaries merge exactly, recentering the right primitive by the entire signed integral of the left segment. The result is independent of forward or backward input traversal.

For $I_j=\int f_j$, $P_j(t)=\int_0^t f_j-I_jt/T$, put
$$
 M_j=(I_j+b_{S,j}+b_{N,j})/T,\qquad
 \widetilde P_j=P_j+b_{S,j}(1-t/T)-b_{N,j}t/T .
$$
Integration by parts including both endpoint data identifies the low functional exactly as $\sum_j[M_j\int z_j-\int\widetilde P_j z'_j]$. Its squared material energy-dual norm is at most
$$
 \sum_{j=0}^m c_j^{-1}\left[\frac{T M_j^2}{1+9j^2}+\int|\widetilde P_j|^2\right],
 \qquad c_0=1,\quad c_j=\tfrac12\ (j>0).
$$
The observer retains the two signed cross moments required to use the same computed primitives for the body alone or for the body with actual polar sources. Actual signal and enclosures are reported separately in any run using this interface.

[Original physical port receipt and normalization](2026-12-06-e68bc6c3-R487-low-schur-complete-raw-polar-ports.md) · [Sharper full residual audit](2026-12-06-e68bc6c3-R487-low-schur-sharper-polar-forcing.mjs) · [Short receipt](2026-12-06-e68bc6c3-R487-low-schur-sharper-polar-forcing-receipt.json) · [Signed endpoint observer](2026-12-06-e68bc6c3-R487-low-schur-signed-final-polar-sources.mjs) · [Signed primitive observer](2026-12-06-e68bc6c3-R487-low-schur-signed-material-forcing.mjs) · [True caps](../results/R478-two-genuine-threefold-polar-caps-with-full-quantitative-boundary-graphs.md) · [True Dirichlet conversion](../results/R484-a-full-scalar-dirichlet-chart-on-both-threefold-positive-polar-caps.md)
