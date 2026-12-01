# R271. The signed short terminal Airy shear and the two actual factors of the free physical waist row

Use the actual selected real member, $n=4|j|\ge388$, $k=n^{-2/3}$, $a=k^2$, $x=n^{-1}$, and $L=1/2000$. Write $A=\operatorname{Ai}$, $B=\operatorname{Bi}$; subscript zero denotes their values at zero and a prime denotes argument derivative. The original positive terminal reference $f_n$ agrees with $A(T/k)$ and its $T$ derivative at $L$, and $(a_n,b_n)$ are its original free root coefficients (A.11--19). The true shear is $\beta_n=b_n/a_n$. The positive physical boundary relation remains a separate equation.

## Signed full-frequency shear

The original $V=V_n(0)$ and $V_1=\partial_TV_n(0)$ are in $243.6149\pm.000046$ and $21786.40\pm.008$, respectively, by the R265 signed actual root evaluation. Since $|V_T|<26431$, $|V_{TT}|<3830956$, on the whole original positive terminal interval $V_n(T)>0$ and $V_n(T)<M=276$. The Volterra series for A.12 has relative error at most $\exp(8MLk)-1<1$ by A.13--14, so $f_n/A$ is positive there. The original kernel on $0\le T\le S$ satisfies the sharper pointwise identity
$$
 \frac{K_n(T,S)A(S/k)}{A(T/k)}
 =A(S/k)^2\int_T^S A(y/k)^{-2}dy\ \le S-T .
$$
It follows from the Wronskian and the decreasing positive $A$. A.12 first implies $f_n/A\le1$, then
$$
 1-p\le f_n(T)/A(T/k)\le1,\quad p=\min(ML^2/2,4MLk).
$$
For the second entry use the original sharper $4k$ kernel bound in A.13. By A.16, $a_n=1-kd_n$, $0\le d_n\le4ML$, using $A B\le4/\pi$ and $f_n\le A$. With $h=L/k$ the same true root normalization gives
$$
 \beta_n/a=\frac{\pi}{a_n}\int_0^h V_n(kt)A(t) f_n(kt)\,dt.                 \tag{1}
$$
No concentration of the integral near the root is assumed for the finite labels.

Put $E(h)=A'(h)^2-hA(h)^2$, $I_s(h)=\int_0^h t^s A(t)^2dt$. Direct differentiation gives
$$
 I_0(h)=A'_0{}^2-E(h),\qquad
 I_1(h)=[A(h)A'(h)-hE(h)-A_0A'_0]/3.
$$
Thus their limiting values are $A'_0{}^2$ and $-A_0A'_0/3$. With $q_0=-A'_0/A_0$, A.6 gives $-A'/A\ge q_0$, hence
$0\le I_2(h)\le\min(hI_1(h),A_0^2/(4q_0^3))$.
Let $J_1=V_1 I_1+\mathcal R$ with
$|\mathcal R|\le3830956\, k I_2/2$. Taylor's theorem gives the actual positive integral $J=\int_0^h V_n(kt) A(t)^2 dt=V I_0+k J_1$.
For one actual $\delta\in[-p,0]$, (1) is $\beta_n/a=\pi J(1+\delta)/a_n$. In particular the same quantity has the cancellation-preserving second enclosure
$$
 b_6=\frac{\beta_n/a-\pi V A'_0{}^2}{k}
 =\pi\left[-V E(h)/k+J_1+J\frac{\delta/k+d_n}{a_n}\right].                 \tag{2}
$$
For $h\ge1$, $hE(h)$ decreases: $E(h)=\int_h^\infty A^2\le A(h)^2/(2\sqrt h)$ by the increasing logarithmic slope and $-A'(h)/A(h)\ge\sqrt h$. It tends to zero. This pays the exact terminal energy at every finite label and on the last infinite band. Positivity of the $I_s$ gives their whole interval enclosures from their endpoints, including infinity.

## Exact two free input entries on both original signs

Use exactly $c,m,u_0,v_0,z_0,e$ and the two-dimensional $H_n$ of R265. If $F_0$ denotes the fixed dimensionless zero Airy matrix, let $(t_A,t_B)^t=F_0^{-1}H_n F_0(1,\beta_n)^t$. This includes the original terminal shear once. In the following expressions $Y=A_0+\beta_nB_0$, $Y'=A'_0+\beta_n B'_0$; R265 gives
$$
 e=\frac{-ckV(m+V)Y+(cV_1/3-xVv_0)Y'}{c+x^2[z_0-m(u_0+xv_0)]}.
$$
Set $D_A=(t_A-1)/a$, $D_B=t_B/a$. Inverting the actual fixed $F_0$ gives three compatible formulas:
$$
\begin{split}
 D_A&=\pi[B'_0 VY'-e(B'_0mx^2+B_0k)],\\
 D_B&=\beta_n/a+\pi[-A'_0 VY'+e(A'_0 m x^2+A_0 k)],\\
 t_B/x^2&=b_6+\pi[-A'_0 V B'_0 k(\beta_n/a)+e(A'_0m a+A_0)] .              \tag{3}
\end{split}
$$
The $V A'_0{}^2$ cancels before the last division by $k$. The real selected potential in (1) follows directly from C.1, C.4--7 and C.11 of the common radial Langer reference. The coefficients $u_\ell$ are imaginary for real odd $u$ and $v_\ell$ are real for real even $v$. Thus the two bilinear square sums, $\alpha=(b/i)\sum\ell u_\ell v_{-\ell}/(1-\ell^2j^{-2})$, $a,E,B,q$ and the positive-branch $\kappa$ are real. Every term of C.11 is real, and the unique analytic inverse of the real canonical coordinate commutes with conjugation on its certified disk.

The input scalar $t_A$ preserves the actual *even* root space. To see this stronger fact, $X$ is odd and $T$ even in WUA.10--13. The two entries of $w_0$ are real even and $i\epsilon$ times real odd. Those of $H^{-1}H_Dw_0$ are real odd and $i\epsilon$ times real even, while $\vartheta$ is odd. Thus $F_b$ is real even and $F_a$ is $i\epsilon$ times real odd. Both $v_{1,\sigma}$ in WUA.16 are imaginary and $v_{1,-\sigma}(T,-X)=-v_{1,\sigma}(T,X)$. Its $a_1$ is imaginary odd, its $b_1$ real even. The material derivative with odd drift preserves parity. The symmetric finite Fourier truncations and their products preserve these same types, so $m,u_0,z_0$ are real and the represented $v_0$ is zero. The true matrix $H_n$ and hence $t_A,t_B$ are real and even in the frequency label. Arb retains its full complex enclosures in the calculation. The nonvanishing $t_A$ therefore gives an invertible multiplier on the original reflected natural coordinates; the individual branch factors below need only act inside their wave synthesis.

The directed calculation reads the R265 root statistics in the declared outward hulls, uses 256-bit Arb, covers each original $j=97,\ldots,2048$ individually and all larger indices by closed bands ending in $j\ge2^{22}+1$. There are 2449 bands. All upper bounds below are for the entire indicated tail, with physical frequency $n=4|j|$.

| Minimum $j$ | $|\beta_n|$ | $|t_A-1|$ | $|t_B/t_A|$ | $n^2|t_B/t_A|$ |
|---:|---:|---:|---:|---:|
|97|.000919389|.008119002|.032955845|20073.512|
|190|.000578583|.006593347|.010647325|20073.512|
|1024|.000175657|.001138686|.000733252|20073.512|
|16384|.000016491|.000032768|.000003504|15182.993|
|1048576|.000000075916|.000000131075|$2.6911\,10^{-12}$|47.341|

On all inputs $n^{4/3}|t_A-1|<88.799005$, $n^{4/3}|t_B/t_A|<93.262720$, $|t_A^{-1}|<1.008186$, and for $\epsilon,\sigma=\pm1$,
$|(t_A-i\epsilon\sigma t_B)^{-1}|<1.007920$. At $j=99$, $\operatorname{Re}(t_B/t_A)\in(-.031804,-.031791)$; at $j=190$ it belongs to $(-.010648,-.010642)$. The receipt retains both complex coordinates of $\beta_n,t_A,t_B,t_B/t_A$ at ten original labels. The separate auxiliary growing column of $H_n$ retains the original two-column R265 qualification.

## Physical primitive readout and its ordered exact remainder

The following acts before the selected output angle and the common input normalization. Use $\epsilon=\operatorname{sgn}j$. For each $\sigma$, use the free traveling reference
$Y_\sigma=(A+i\epsilon\sigma B)/2$ (with argument $n^{2/3}T$) and its original companion $n^{-1}\partial_T Y_\sigma$. Write $\mathcal U_\sigma(W)$ for their ordered pairing with $W=w_0+n^{-1}w_1$ and the factor $e^{i\epsilon n X}$. For each original input column define
$$
 J_\sigma e_j=\eta_w^{-1}I^2\partial_r\{n^{7/6}\mathcal U_\sigma(W)\}|_{r=0}.
$$
The one-sided derivative is taken on the complete trial. In particular it differentiates $X,T,w_0,w_1$ in this order of evaluation; the signed first amplitudes and their one-sided derivatives are available from R269. WZR.5--8 proves this **odd raw state's primitive** identity on the zero-mean-trial convention of R265. Indeed $B_w=d_w=0$, $J_w=\eta_w^{-1}I$, and $IP=I$. It leaves the two original scalar projections inside $I^2$ intact. The independent raw mean of that trial is zero and its actual evolving discrepancy still includes the original mean source. If a nonzero state mean is used instead, $-I(u_w/m_w)z(0)$ belongs to the same waist read.

Let $U_\sigma$ be the $\sigma$ component of $n_g(0)W_{\rm SW}(0)$ on the original Ai input with the complete $C_\sigma$ and $\Lambda_\sigma$ as in SW.27. Put $\kappa_1=\sqrt{q_w/2}/n_g(0)$ and $Z_J=P_{J_s}\mathbf Z(0)I^2P_{J_s}$, the original matrix with its two high compressions. The old compressed physical row on the same input is $\kappa_1 P(1,1)(1+Z_J)U$. Let $D_\sigma$ be the diagonal on the original input which multiplies by $t_A-i\epsilon\sigma t_B$. Then the complete difference of these two **trial** waist rows is exactly
$$
 \sum_\sigma (J_\sigma-\kappa_1 P U_\sigma)D_\sigma
 +\kappa_1 P\sum_\sigma U_\sigma(D_\sigma-1)
 -\kappa_1 P(1,1)Z_J U .                                                     \tag{4}
$$
Indeed $\sum_\sigma D_\sigma Y_\sigma=t_A A+t_B B$ pointwise on each original column; the identity also holds for its complete radial derivative. The leading and first traveling coefficients of $Y_\sigma$ have only phase $\Phi_\sigma$ by the real A/B quadrature formulas FA.6 and WES6. Applying the actual $I^2$ to the differentiated trial as in WZR.11--13 gives two smooth coefficients and an $O(n^{-2})$ absolute column remainder for $J_\sigma$. R269's complete same-anchor tuple comparison gives $o(n^{-1})$ for the sum of their differences on the raw $Ih_1$ observation, with the same nonstationary mean and $O(n^{-2})$ second normalizer. Applying its two-phase Cesàro separation to this first row proves that the leading and first coefficients of $J_\sigma$ match $\kappa_1 P U_\sigma$ separately. Hence the first summand in (4) contains genuine second-order column remainders before the bounded input factors $D_\sigma$. The second summand retains the signed, possibly larger low-axis changes in (3). It is not bounded by an independent diagonal susceptibility in the selected angle. No sector multiplier moves across an input primitive, root gauge, genuine density or Fourier projection.

Formula (4) treats the actual root-matched free R265 trial compared to the retained SW physical waist trial. It does not by itself estimate the original full WPL error, the norm of the received first summand, the ordinary/seam/positive graph terms, or the two finite crossings. The R258 finite root component and R265 two-row root difference keep their own prior scopes.

The source is **astra-fa7bea82-physical-free-waist-input.py**, SHA256 **0bc4c557f329d373a23252d599540259ddd434065d709991c41fb82e3c10eb63**. The complete 4954-byte canonical result is SHA256 **6e9fb6ddad23c4f8bb86bacdad8fa15269dd4ce3b40cf3fc541886a2c6fea45a**. Python 3.12.14, python-flint 0.9.0, 256-bit Arb. The 1251-byte R265 intermediate root receipt is SHA256 **9cc40a45fc36744b700b4bd0f61532e4f19dd69be367b59d89af67c9a8c3e0e7**. Its original reader took the same 112 signed inputs as the R265 owner and printed the separated represented constants $u_0,v_0,m,z_0$, $V_n(0),\partial_TV_n(0),c$ with Arb's enclosing display. The program uses the explicitly widened decimal hulls of those seven inputs and accepts the original root receipt as an optional SHA-verified argument.

