# R523. Finite reference waves and the first interaction on the complete locked negative band

Use the two R516 angular labels and the R518 self-adjoint anchor on the physical field with state digest `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`. Write $S=-\pi\alpha/3$, $\alpha=(-1114+3\sqrt3)/1693$, $\omega=\pi/S$, $X=\omega s$, $P=5/36$, $a=1/6$, $b=5/6$. The physical nonzero frequencies are $n=3|j|$, $\mu=n/\omega=|j\alpha|$. The comparison equation in $X$ is $y''+(\mu^2+P\csc^2 X)y=0$. This paper prices the reference factor at **every** frequency and material point, including each end window. The angle- and time-dependent multiplier in the physical first variation still has to be integrated. The estimate below also covers the reference Green kernel at the intermediate frequency zero.

[Physical signed row and normalization](R518-the-complete-negative-band-return-at-angular-order-minus-one.md) · [Gauss connection and midpoint summation](../notes/2026-12-07-e68bc6c3-R515-complete-optical-cosecant-reference.md) · [Physical momentum and the two inward shifts](../notes/2026-12-07-e68bc6c3-R515-covariant-optical-momentum-at-both-turns.md) · [Finite wave evaluator](../notes/2026-12-07-e68bc6c3-amplitude-finite-cosecant-waves.py) · [Rational observer](../notes/2026-12-07-e68bc6c3-amplitude-finite-cosecant-waves.mjs) · [Directed bounds](../notes/2026-12-07-e68bc6c3-amplitude-finite-cosecant-waves-receipt.json)

## The normalized wave and the global Green kernel

Let $L_n=E_n(1,1)^T/\sqrt{2\sqrt3}$ be the southern polar reference line and $R_n(s)=L_n(S-s)$. With $x=\mu/2$, define
$$
 A^2=x\prod_{d=a,b}\frac{\Gamma(x+d/2)}{\Gamma(x+(1+d)/2)},\qquad \varphi=nS/2+\pi/4 .
$$
Then at the midpoint the exact pair $(\sqrt nL_n,L'_n/\sqrt n)$ is $(A\sin\varphi,A^{-1}\cos\varphi)$; the prime on $L_n$ denotes physical time. For verification, use the individual R515 midpoint formulas and put $g=\Gamma(\mu+b)/(\mu^{b-a}\Gamma(\mu+a))$. The two cosine amplitudes after removing the common $1/\sqrt3$ are $x^d\Gamma(x+(1-d)/2)/\Gamma(x+(1+d)/2)$ times $g^{-1/2},g^{1/2}$ for $d=a,b$, respectively. Duplication gives their ratio exactly one; their product is $A^2$. Each scaled sine derivative has the reciprocal of the other amplitude. The sum of the two phases divided by $\sqrt3$ is $\sin\varphi$, and its scaled derivative is $\cos\varphi$. In particular $W(L_n,R_n)=-\cos(nS)$ with the signed R518 convention.

The digamma integral gives
$$
 (\log A^2)'(x)=\int_0^\infty e^{-xt}\{1-\cosh(t/6)/\cosh(t/4)\}\,dt .
$$
For $0\le u\le v$, $\sinh(u)/\cosh(v)\le u$; integration from $t/6$ to $t/4$ bounds the bracket by $5t^2/288$. Integration from $x$ to infinity, using $A(\infty)=1$, yields $\exp[-P/(4\mu^2)]\le A\le1$.

The Sonin expression $y^2+y_X^2/q$, $q=\mu^2+P\csc^2 X$, is maximal at the midpoint. Since $\mu>.654$, $P/\mu^2<1$ and $\log(1+P/\mu^2)\ge P/(2\mu^2)$, the scaled wave $Y=\sqrt n L_n$ has this expression at most one. In particular $|Y|,|\sqrt nR_n|\le1$ on the entire band. A second application gives a stronger Green bound. Start two exact solutions at the midpoint with physical data $(1,0)$ and $(0,\lambda_n)$, $\lambda_n=\sqrt{n^2+P\omega^2}$. Every real unit linear combination has Sonin norm at most one. The two-component row of values thus has Euclidean norm at most one, and its row of physical derivatives has norm at most $\sqrt{n^2+P\omega^2\csc^2 X}$. The retarded kernel is the cross determinant of the two rows at its two times divided by $\lambda_n$. Therefore
$$
 |G_n(s,t)|\le1/\lambda_n,\qquad
 |\partial_sG_n(s,t)|\le\sqrt{n^2+P\omega^2\csc^2 X}/\lambda_n .
$$
This holds also at $n=0$ without selecting any positive-frequency phase there. In repeated propagation each intermediate order, however small and of either sign, can use its own $\lambda_n^{-1}$. For example with all intermediate physical frequencies $|n|\ge N$, the complete normalized matching-series terms of order at least two have sum bounded by $(2/3)L^2 e^{L/\lambda_N}/(2\lambda_N)$, where $L=\int\|U(s)\|_\infty ds$. This follows by time-ordering the outer two unit sine rows and the intervening Green operators. Taking $N=0$ includes every intermediate order. The physical size of this majorant is a separate matter.

## Two finite expressions over the whole frequency axis

In the core use $j\ge32$, $|c|\le\mu/20$, $c=\cot X$. Let
$$
 p_0=1,\quad
 p_{\ell+1}(c)=(1+c^2)p'_\ell(c)-p'_\ell(0)+P\int_0^c p_\ell(z)\,dz .
$$
All coefficients are nonnegative, the parity is $\ell$, and $p_\ell(0)=0$ for $\ell>0$. With $M=16$, put
$$
 F_M=e^{i\mu(X-\pi/2)}\sum_{\ell=0}^M p_\ell(c)/(2i\mu)^\ell,\quad
 B_M=1+\sum_{2r+1\le M}(-1)^r p'_{2r+1}(0)/(2^{2r+1}\mu^{2r+2}).
$$
The finite real wave is $A\sin\varphi\,\Re F_M+A^{-1}\cos\varphi\,\Im F_M/B_M$. This gives the exact two midpoint data. Substitution into the reference equation cancels all terms except $e^{i\mu(X-\pi/2)}(1+c^2)p'_{M+1}(c)/(2i\mu)^M$. The just-proved Green bound and $|dX|=|dc|/(1+c^2)$ give, pointwise,
$$
 |\delta Y|\le \max(A,A^{-1}/|B_M|)
 \frac{p_{M+1}(|c|)}{(2\mu)^M\sqrt{\mu^2+P}} .
$$
For the covariant momentum $Z=(Y_X-a\cot X\,Y)/\mu$ the multiplier on this bound is at most $\sqrt{1+P(1+c^2)/\mu^2}+a|c|/\mu<1.01$. These are absolute errors. The rational observer sums the nonnegative polynomial coefficients using $\mu\ge20.928$ and $|c|\le\mu/20$ term by term. It uses $e^t\le(1-t)^{-1}$ to bound $A^{-1}$ and bounds $|B_M-1|$ by the sum of all its absolute terms. The resulting core errors for $Y,Z$ are $1.781\,10^{-13}$ and $1.799\,10^{-13}$.

Every remaining case uses $d_X=\min(X,\pi-X)$ and $z=\sin^2(d_X/2)$. For $1\le j<32$, $\mu d_X<33$. For the other frequencies using this expression, $|\cot X|>\mu/20$ implies $\mu d_X<20$. Take each of the two Frobenius columns
$$
 f_d=(\sin d_X)^d\sum_{k=0}^{131}T_k,\quad T_0=1,\quad
 T_{k+1}=T_k z\,\frac{(k+d)^2-\mu^2}{(k+d+1/2)(k+1)},\qquad d=a,b .
$$
On the southern half the coefficients are exactly
$\sqrt{\sqrt3\mu/(4r_*)}(1,r_*)$ with $r_*=3\,2^{-2/3}\Gamma(2/3)\Gamma(\mu+b)/[\Gamma(1/3)\Gamma(\mu+a)]$. On the northern half first apply the complete R515 real connection matrix to $(1,1)^T$, using the same common normalization and the extra factor $r_*$ on its second component. To obtain the right wave interchange the inward sides. These finite expressions have real gamma and elementary coefficients; enclosing numerical evaluations of those coefficients is a separate arithmetic operation.

For both series the absolute term ratio is bounded by $\max(1/2,273/[(k+2/3)(k+1)])$, since $z\le1/2$ and $z\mu^2\le33^2/4$. After factoring $(\mu\sin d_X)^d$, each actual column coefficient including the northern connection has absolute value below $4$. Indeed $1/4<3\,2^{-2/3}\Gamma(2/3)/\Gamma(1/3)<4$ by the defining gamma integrals (bound $e^{-t}$ between $e^{-1}$ and one on $[0,1]$ and the upper tail by $e^{-1}$). R515 gives $1\le g\le\exp(5/[324\mu^2])$, while $\|M_{\rm connection}(1,1)^T\|_2\le\sqrt6$. If $T$ is the product of the 132 ratio bounds from $k=0$, the omitted sum is at most $2T$. Thus the total value error is at most $2\cdot4\cdot33\cdot2T<5.068\,10^{-19}$.

For the momentum one gains a power even at the singular endpoints. Write $v=\mu\sin d_X$. The first term ratio is at most $3v^2/4$, so the same tail and its weighted sum $\sum k|T_k|$ gain $\min(1,v^2)$; the latter is at most $(2\cdot132+2)T\min(1,v^2)$. Differentiating the prefactor minus $a\cot d_X$ costs at most $1/v$ in scaled units, and $|z'|/(\mu z)\le 2/v$. Since $v^{d-1}\min(1,v^2)\le1$, the total scaled momentum error is below $4.100\,10^{-18}$ everywhere. Reversing the inward derivative changes its sign at the north. Thus the approximation controls the finite absolute error even though $Z$ itself has an $s_e^{-1/6}$ leading term.

## The signed interaction and the two shifts

For every pair of positive modes the genuine first variation in the raw matching equation is
$$
 -\int_0^S R_m(s) U_{m-n}(s)L_n(s)\,ds .
$$
On the even space keep the reflected term with $U_{m+n}$ as well. With both outside weights $D_j^{1/2}$ and the signed row multiplier $2e^{-imS}$, the replacement by the finite waves above costs at most $(2/3)\delta(2+\delta)L<2.374\,10^{-13}L$, with $\delta$ the common value bound. This is an operator-norm estimate for the entire first interaction. On the full even Fourier space the error is a sum of products of bounded diagonal wave matrices and the single multiplication operator by $U$, whose norm is $\|U\|_\infty$. Compression or the isometric even-to-cosine representation preserves the bound; a sum of separate worst-case errors over entries is unnecessary.

There is also an exact formula using only one derivative on the physical logarithmic density. Put $P_0=a\log\sin X$, $p=P_{\rm phys}-P_0$, $G_0=-\omega^2/36$, and $H=R_mL_n$. For $k=m-n$ (or the reflected sideband), integration by parts gives
$$
 -\int U_k H=[p_{s,k}H]_0^S-\int p_{s,k}(H'-2P_0'H)
 +k^2\int p_kH+\int[p_s^2-p_x^2-G+G_0]_kH .
$$
All unlabelled integrals are in $s$. This uses the exact identity $U=-p_{ss}+p_{xx}-2P_0'p_s-p_s^2+p_x^2+G-G_0$. In particular the signed end term is
$$
 -\tfrac23\sum_{e=S,N}(p_{01,e})_k
   \left(\lim_{s_e\to0}R_m/s_e^a\right)
   \left(\lim_{s_e\to0}L_n/s_e^a\right).
$$
Both inward shifts enter with the same sign since $p_s$ reverses at the north. The leading derivative of $s_e^{2a}$ cancels in $H'-2P'_0H$, leaving a bounded bracket for each fixed pair; all bulk integrals converge. This formula retains $-p_s^2$ in $U$. If instead one iterates the canonical first-order Hamiltonian directly, its physical perturbation is $p_s Y\pi-p_xYY_x+(p_x^2+G-G_0)Y^2/2$. Its order counting differs; these two first terms cannot be substituted for each other with the higher orders kept fixed.

## Leading cancellation and an opposite-direction block estimate

An inexpensive second-order bound complements the finite wave. Write $\beta_n=P\omega\cot X/(2n)$. On any interior interval the southern value is $\sin(ns+\pi/4)-\beta_n\cos(ns+\pi/4)+e_n$, and the northern value is $\sin(n(S-s)+\pi/4)+\beta_n\cos(n(S-s)+\pi/4)+\widehat e_n$. Both errors are bounded by $P[1+(1+P/2)\cot^2 X]/(2\mu^2)$. Indeed $p_1=Pc,\ p_2=P(1+P/2)c^2$. The first-order trial above without midpoint corrections differs in midpoint Sonin norm by at most $P/(2\mu^2)$, using $A^{-1}\le1+P/(2\mu^2)$; integrate its remaining $p_2$ forcing with the exact Green bound.

For positive physical frequencies $m,n\ge N$, the co-propagating complex coefficient is $(1+i\beta_m)(1-i\beta_n)$ or its conjugate. Its linear error has norm bounded by $P\omega|\cot X|\|U_x\|_\infty/(2N^2)$. Indeed its matrix is a scalar times $[D_x^{-1},T_U]=-D_x^{-1}[D_x,T_U]D_x^{-1}$ on that positive compression, and $[D_x,T_U]=-iT_{U_x}$. The quadratic term costs at most $(P\omega|\cot X|/2N)^2\|U\|_\infty$. In particular a radially spiked angular mean incurs no first-order co-propagating distortion.

For the opposite term let $E(s)=e^{iD_xs}$ on the same half-space and set $B=(I+i\beta(D_x))T_U(I+i\beta(D_x))$, or its conjugate. The two signs use the matching endpoint phases as in the cosine of $(n+m)s-mS$. On any compact interval $[l,r]$ the full block obeys
$$
 \left\|\int_l^r E(s)B(s)E(s)\,ds\right\|
 \le \inf_{C\in BV}\left\{\int_l^r\|B-C\|\,ds+
 \frac{\|C(l)\|+\|C(r)\|+\mathrm{Var}(C)}{2N}\right\}.
$$
The inverse of $D_x Z+ZD_x=C$ is $\int_0^\infty e^{-tD_x}Ce^{-tD_x}\,dt$, of norm at most $\|C\|/(2N)$. Differentiate $EZE$ in the weak sense and integrate against the variation measure to obtain the estimate. For finite comparison fields one can retain the explicit signed Fourier integrals rather than their total variation. The remaining work includes the physical multiplier and opposite-direction integrals, interactions beyond first order with actual high-to-low returns, and the finite complementary Schur block. The reference estimates do not establish a full matching zero or a numerical high cutoff by themselves.

## Physical end data and the complete central propagation

The optical comparison lines also have explicit physical displacement and material momentum at either true turn. For time-dependent approximate left and right solutions, Green's identity prices the unobserved complete propagation by a product of their two residual norms, after one signed physical integral. The two constants on the locked band are $794903$ for a scalar residual and $1239753$ for two independent Hamilton residuals. The note also records a finite two-grid observation including material orders through 184. [End data, full dual estimate and design](../notes/2026-12-07-e68bc6c3-amplitude-material-dual-wronskian.md)
