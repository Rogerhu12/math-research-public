# A constant input rotation on the whole free exterior and its finite-optical-depth Airy error

**Proved.** On the original physical interval $0\le r\le r_a=r_- -1/5000$ the full genuine reference frame equals $F_n(T)Z_n(-L)$, where $L=1/2000$. There is an alternative exterior trial whose ordinary wave source uses the unshifted free first correction with a constant input matrix. The difference from the original trial has an explicit finite-$T$ formula at both physical ends. Its leading two-row discrepancy gains one further input inverse power uniformly, with the constants below. The source, changes in the waist comparison, and the actual cut trace have to be used together. No full numerical exterior physical bound follows here.

## A finite-argument Airy row, including its level-set derivative

Let $s=\sqrt{-T}>0$, $z=n^{2/3}s^2$ and $v=(\mathrm{Ai}(-z),\mathrm{Bi}(-z))$, regarded as a row. Use $v_T=-n^{2/3}v_z$ and the rotation $J_0=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$; $J_0$ is minus the WES rotation and is not the physical circle inverse. For $m=|v|^2$, $P(z)=\pi\sqrt z\,m(z)$ put
\[
 d=v_T/(ns)-vJ_0= A v+BvJ_0,\qquad
 A=-m'/(2m\sqrt z),\qquad B=P^{-1}-1 .                         \tag{1}
\]
Indeed $\det(v,v_z)=-1/\pi$, $v\cdot v_z=m'/2$ and $\det(v,vJ_0)=m$. For every $z>0$,
\[
 0\le A,B\le\frac1{4z^{3/2}},\qquad
 0\le -A'\le\frac1{2z^{5/2}},\qquad
 0\le -B'\le\frac2{3z^{5/2}} .                                  \tag{2}
\]
Thus $|d|\le |v|/(\sqrt8\,ns^3)$. For any positive interval of $u=-T$, $nA(n^{2/3}u)$ and $nB(n^{2/3}u)$ are at most $1/(4u^{3/2})$ with derivative magnitudes at most $1/(2u^{5/2})$ and $2/(3u^{5/2})$. The same row satisfies the exact transport identity
\[
 d_T=-ns\,dJ_0+\frac{v_T/(ns)}{2s^2}.                            \tag{3}
\]

**Proof.** The original [Airy Laplace identity AHD.3](../results/R149-supplement-full-Airy-matrix-correlation-and-integrated-Darboux-source.md) gives $P(z)=\mathbb E\exp[-Y^3/(12z^3)]$ for $Y$ with gamma shape $1/2$ and unit rate. In particular $0<P\le1$, $P'\ge0$, $P\ge1-5/(32z^3)$ and $P'\le15/(32z^4)$, using $\mathbb E Y^3=15/8$. Also $m'\le0$. These inequalities give $0\le A\le1/(4z^{3/2})$. For $z\ge1$, $B\le5/(27z^3)$ and $-B'=P'/P^2\le (15/32)(32/27)^2 z^{-4}< (2/3)z^{-5/2}$. For $0<z\le1$, $m(z)\ge m(1)$ implies $P(z)\ge(27/32)\sqrt z$. The maximum of $(32/27)z-z^{3/2}$ is $4(32/27)^3/27<1/4$. Consequently $z^{3/2} B\le1/4$ also here. Since $P'/P=1/(2z)+m'/m\le1/(2z)$, $-B'\le(16/27)z^{-3/2}\le(2/3)z^{-5/2}$.

Let $\mu_z$ be the probability with density proportional to $t^{-1/2}e^{-zt-t^3/12}$. Then $-m'/m=\mathbb E_{\mu_z} t$ and its derivative is $-\operatorname{Var}_{\mu_z}(t)$. Its first and second moments are at most $1/(2z)$ and $3/(4z^2)$: tilting a gamma variable of shape $1/2$ and rate $z$ by the decreasing $e^{-t^3/12}$ decreases any increasing moment, by integrating the product of the two oppositely signed differences over two independent copies. Differentiating $A$ gives $-A'\le(1/8+3/8)z^{-5/2}$. The two real rows $v,vJ_0$ are orthogonal and of the same norm. Finally (3) is the free Airy equation $v_{TT}=n^2Tv$ and $(s^{-1})_T=(2s^3)^{-1}$.

The positive powers extracted in (2) are input powers. On a moving physical circle one can use the original GAF/GIB level-set rule. For example write $nA(n^{2/3}u(\phi))$ as its fixed value at $u_{\min}$ plus the integral over $h$ of $1_{u(\phi)\ge h}$ times $\partial_h[nA(n^{2/3}h)]$. The indicator is a common multiplication on the output, the derivative is a scalar diagonal on the input, and the full two-ray free profile operator stays between them. Equation (2) gives a common integrable majorant for these derivatives. A pointwise bound for an arbitrary input-dependent angular multiplier is not being used as a full operator norm. This level-set estimate is an $L^2$ estimate without physical derivatives; it does not assert that the indicators act boundedly on negative Sobolev spaces. Weak physical receivers must instead be applied after differentiating the smooth complete rows by their exact differential equations.

## A different trial on a fixed true physical interval

Write $V_n=\binom{v}{v_T/n}$ for the free normalized two-state matrix and $\lambda_j$ for the true [GXM potential moment](../results/R149-supplement-actual-signed-exterior-potential-translation-on-all-inputs.md), with its full frequency/parameter dependence. In the following both $w_0,w_1$ are amplitude columns and every amplitude transpose is bilinear. Their physical carrier $e^{i\epsilon nX}$, the common weight $n^{7/6}$ and all physical reconstruction operations are the original ones. On the whole given interval replace the height row
\[
 \big[w_0+n^{-1}(w_1+\lambda_j\mathcal K w_0/s)\big]^t V_n Z
 \quad\text{by}\quad
 (w_0+n^{-1}w_1)^t V_n(I+\lambda_j J_0/n) Z,\qquad Z=Z_n(-L).
                                                                    \tag{4}
\]
The rightmost factor $Z$ contains both original free columns and the genuine root shear. There is no change of the original input or the physical waist principal. The exterior physical source for the new trial is the full free-profile trial source applied to $(I+\lambda_jJ_0/n)Z$ on the input. In particular its G.9 ordinary amplitude is the unshifted physical free first wave $f$ of GXW.1. This follows directly because $V_{j,\rm ext}=0$ on this entire interval and the new matrix is constant in $r,\phi$ for each natural input. A representation using the genuine profile $FZ$ uses $Z^{-1}(I+\lambda_jJ_0/n)Z$ as its right factor. One may bound that factor by $1+(6/5)^2(4.666)/388<1.018$; its original order is essential. Nonlocal terms and the independent physical mean are still those of the actual reconstructed trial of (4).

The exact original height minus the new height in (4), before the common carrier, is
\[
 \frac{\lambda_j}{n}\{w_{0,1}d-s w_{0,2}dJ_0\} Z
       -\frac{\lambda_j}{n^2}w_1^t V_nJ_0Z .                    \tag{5}
\]
In fact $(\mathcal K/s)^tV_n - V_n J_0$ has first row $d$ and second row $-s d J_0$, since $T=-s^2$ and $J_0^2=-I$. In (5) both height terms are of second input order at fixed strict optical depth, prior to the common prefactor; the first uses (1)–(2). The ordinary material derivative of the same expression includes derivatives of the carrier, amplitudes and the displayed $s$ and $d$, with (3). It is not the derivative of a norm upper bound. If $f$ denotes the resulting signed difference after the true projection, its nonmean two-state difference is exactly $(J(D_0-B_{\rm op})f,f)$ in the original zero-trial-mean convention. Any separately chosen mean completion adds its actual $(-z k_2,z)$ to this difference. Use the cut jump at $r_a$ and the new actual waist comparison at $r=0$ with exactly these physical rows in WUA.52–53. The selected positive/root trial at $r>r_a$ is untouched. The two radial ends have distinct physical roles.

WES.19 has $N_{n,\infty}=I-\lambda_jJ_0/n$ with the sign used here. Hence
\[
 (I+\lambda_jJ_0/n)Z-I
 = (I+\lambda_jJ_0/n)(Z-N_{n,\infty})
                     +(\lambda_j/n)^2I .                         \tag{6}
\]
In particular the old free WPL principal may be compared using the actual WES.22 scattering difference and an explicit order-two term. The complete original $D_n^{\rm root}$ stays in the WES.22 difference, with its original order and parameter. This observation does not supply the remaining numerical source and endpoint norms.
