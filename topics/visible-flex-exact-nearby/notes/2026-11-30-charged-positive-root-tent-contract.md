# Charged positive root traces with radius-dependent observation tests

2026-11-30. Session Astra-exact-e4c2051d-20261130. This contract computes new trace constants for the complete original selected positive linear problem and its fixed-height ordinary-source correction. It gives an implementable upper bound before the new numerical receipt. All physical dimensions, the independent free root mean, all incoming high coordinates, outer Robin and scalar rows, and the full solution space are those of [R156](../results/R156-positive-root-mean-charge-and-whole-source-dual.md). Write $x=(u,v_{\ne0},z)$ in the original orthonormal angular normalization, $M_j=4j$, and $a$ for the true root. No trial positive solution is required.

## Observing the actual signed bulk

Let $e(r)^2=x^*((wQ)'+A^*wQ+wQA)x$, $E=\|e\|_{L^2_r}$. On each exact original body row read $(w_-,\sigma,g,V,h)$ from the immutable whole R156 certificate. Its actual lower form is
$$
 w\{h\|x_H\|^2+\|G^{1/2}(x_L+G^{-1}d\,z)\|^2+|z|^2\},
 \qquad G\ge gI,\quad d^*G^{-1}d\le V .
$$
Here $H=j\ge65$, $L=1\le j\le64$. This direct sum results from the paid true infinite Schur correction. Thus
$$
 c_m=w_-^{-1/2},\quad c_L=\sqrt{(1+V)/(w_-g)},\quad
 c_H=(w_-h)^{-1/2},\quad c_n=\max(c_L,c_H),\quad
 c_x=(w_-\sigma)^{-1/2}
$$
are respectively bounds in units of $e(r)$ on the scalar mean, low nonmean pair, high nonmean pair, all nonmean pairs and full raw state. Indeed the row extracting $x_L$ from the last two squares has norm $\le\sqrt{(1+V)/g}$. Orthogonality to the high square gives the indicated maximum. On the actual root collar take $c_m=1/\sqrt{27}$ and $c_L=c_H=c_n=c_x=1/\sqrt{.83}$ by the R156 root calculation.

For a band $P$ of full pairs $j_0\le j\le j_1\le96$ define $W=\langle D_\phi\rangle^\alpha P$ and observe either its odd $u$ or its nonconstant even $v$ component. Let $c_P=c_L$ on a low-only band, $c_P=c_H$ on a high-only band, and $c_P=c_n$ on a mixed band. Put $w_0=\max_P\langle M\rangle^\alpha$ and $w_1=M_{j_1}\langle M_{j_1}\rangle^\alpha$; the latter function is increasing for all the exponents used here ($\alpha>-1$).

In the original equations the scalar angular principal couples $u$ to $v_{\ne0}$ with absolute coefficient $\eta K$ and $v$ to $u$ with coefficient $\eta$, $\eta=-\gamma m_\delta$. It preserves the angular band. The true common scalar drift $d\partial_\phi x$ annihilates the input mean. After writing the remainder as $\partial_\phi(d x_{\ne0})-d_\phi x_{\ne0}$, the derivative in the first term may act on the *observed* frequencies, including on rough input. The raw local row norms are bounded by $A_*+K L_*$ and $E_*+L_*$, where $L_*$ bounds the two original off-diagonal multipliers. Add the original ordered primitive norm $P_*$ to each, calling the result $b_i$. The separate mean rank has norm $b_m$ on the independent mean column alone. The exact mean overwrite only affects the unobserved zero output. It follows for $i=u,v$, $k_u=K,k_v=1$, that
$$
 \|W x_i\|\le w_0 c_P e,\qquad
 \|W (Ax)_i\|\le T_i e,\quad
 T_i=w_1\eta k_i c_P+(w_1\|d\|_\infty+w_0\|d_\phi\|_\infty)c_n
               +w_0(b_i c_x+b_m c_m).
 \tag{1}
$$
The primitive remains in its original order and accounts for every intermediate frequency. The derivative commutation here is distributional scalar product differentiation. In particular (1) uses no high-frequency cutoff on the source or state. On the root collar one can use $\eta<1.254$, $K<.002$ from the original optical upper $K_t<122$ and physical duration $\le9\,10^{-6}$, $\|d\|_\infty\le.022$, $\|d_\phi\|_\infty<.083969$, $b_i<1.592128$ and $b_m<2.929323$. These are from the [complete collar certificate](../results/R133-supplement-actual-full-real-delta96-root-collar-certificate.md) and [actual low port exchange](../results/R150-finite-actual-entire-root-collar-inverse-and-low-Cauchy-port-exchange.md). On the body take the directed native upper endpoints of the corresponding complete actual coefficients. The local trace argument uses only the interval preceding its observation test endpoint. The energy and boundary estimates still use the entire true positive solution through $R=25/8$.

## Localized root observation

Fix $b=r_b+\ell$ with $\ell\in\{2^{-k},(3/2)2^{-k}:4\le k\le13\}$ and $r_b=1192029371497/5000000000000$. For the true $a$ use the continuous tent $\psi(r)=((b-r)/(b-a))_+$ on $[a,R]$. Let $a_\pm$ be the admitted true-root bracket, $\delta=b-a_+$, and in summing use the complete collar $[a_-,r_b]$ followed by all original rows until $b$. In a row $[l,r]$ of positive truncated length $\Delta=\min(r,b)-l$ use $\psi_+=\min(1,(b-l)/\delta)$. Testing the finite-vector equation $x'=Ax+f$ against the tent and an arbitrary unit output vector, and integrating the derivative of $\psi W x_i$, gives
$$
 \|Wx_i(a)\|\le C E+D\|f\|_{L^2},\quad
 C^2=\sum\Delta(w_0c_P/\delta+\psi_+T_i)^2,\qquad
 D^2=\sum\Delta(\psi_+ w_0)^2.
 \tag{2}
$$
The endpoint $b$ contributes zero; $\psi(a)=1$. Cauchy–Schwarz is applied in the physical radial variable. This proof applies to every graph-space solution since its finite observation is absolutely continuous on this collar/body segment and the original finite projected drift has the distributional representation in (1). All artificial patch jumps on the tested segment are homogeneous for the corrections evaluated below.

Use the entire observation $1{:}96$ or its disjoint partition $1,2,3{:}4,5{:}8,9{:}16,17{:}32,33{:}64,65{:}96$. For homogeneous volume minimize $C$ per band and use the square root of the sum of squares across a partition. With homogeneous original root/outer errors and independent height fixed use the R156 estimate $E\le2D_*\|f\|_2$, $D_*=4.70032$, and minimize $2D_* C+D$ per band before combining. The smaller of either *complete* partition and the whole-band test is legitimate. Denote the resulting homogeneous and pure-volume constants by $C_{i,\alpha},G_{i,\alpha}$ respectively. Each complete bound has one common input $E$ or $\|f\|_2$. This construction acts on the finite observation of the full infinite-dimensional physical solution, with no replacement of that physical equation by its finite compression.

## Complete root and physical returns

For a pure volume correction at fixed height and homogeneous original stable and root-even input, $P_{1:96}v(a)=0$. All high outputs have their true stable relation $u_j=M_j^{-1/3}v_j$ for $j\ge97$. With $R_H^2=\sum_{j\ge97} M_j^{-1/3}|v_j|^2$, their joint $H^{-2/3}\oplus H^{-1}$ norm squared is bounded by $2\cdot388^{-5/3}R_H^2$. By R156, $2R_H^2+|z(a)|^2/2\le D_*^2\|f\|^2$. Thus the **complete weak root**, including its independent mean, is bounded by $K_*\|f\|_2$ where
$$
 K_*=(G_{u,-2/3}^2+2D_*^2)^{1/2}.
$$
The true negative signed damping propagation gives $7.83 K_*$ to the WPL odd primitive and $15.85 K_*$ to the joint physical waist (two primitive fields with both means). Independent negative sources and independent port data retain their original affine summands. Selected-height source feedback is a separate scalar return.

For the homogeneous *selected* positive graph take a prescribed low even $c$ and zero prescribed stable high input; the actual selected exterior height response is evaluated on this same solution. The R156 signed flux and its original exterior absorption give
$$
 .999 E^2+2R_H^2+|z(a)|^2/2\le2\langle -P_{1:96}u(a),c\rangle .
$$
For the true compressed DtN $Tc=-P_{1:96}u(a)$, (2) now gives $\|Tc\|\le 2C_{u,0}^2\|c\|/.999$ and $\|\langle D\rangle^{1/3}Tc\|\le 2 C_{u,1/3} C_{u,0}\|c\|/.999$. Since $\|c\|\le C_{v,0}E$, one has $\langle Tc,c\rangle\ge .999\|c\|^2/(2C_{v,0}^2)$ and $\|T^{-1}\|\le2C_{v,0}^2/.999$ in this 96-dimensional target. This uses coercivity of the original signed graph without assuming the compressed DtN is symmetric. It does not solve the physical waist Schur problem.

## Reproducibility

The [new reader](../scripts/fourfold_codazzi_charged_root_tent.py) first admits all twelve original MATRIX log hashes, their complete ordered 17525848-byte Gram stream, the exact original 418664-byte mask, and the R156 chain. It independently restores all thirteen original historical native chunks, checking their complete bytes and SHA256 and the entire 25507783-byte native, SHA256 1f3e5fa630f39a667a96102f103ac8977d00e580f698a83904f361c5a05c6f3c. It checks all 4650 native and Gram row indices and their exact endpoints agree. Every length, power and positive coefficient bound in (1) and (2) is computed by integer/rational arithmetic with outward $2^{-40}$ operations, including the rational powers of $\langle M\rangle$. The final rational values are rounded upward to $10^{-6}$. The read-only workflow emits its complete canonical JSON and digest. Only these new root observation functionals are evaluated; the previous scientific producers are never executed.
