# R1081：原辅助素处的完整Fay三角、边界与全部混合角

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**完整恒等式已证明；主目标未完成。** 所有原标、全部三条相关边、144个unit-unit角及各不本原层都保留。边界固定非零不等于原完整二阶矩非零；本条明确第二条边的实际混合对数权。

Let the original fixed functions, $F_E=8F_B$, $F_B=5\delta$, $\delta^2=-7$, the original weights, $C_a(q)$ and $A_*=-192 A_8$ have the normalizations of (S1)–(S8) in [the complete original norm-cycle calculation](R1081-complete-norm-cycle-sczech-parabolic.md). Extend the odd-conductor residue functions by zero on imprimitive labels. The real-analytic function in Sczech's formula is $E(z)=(\wp(z)-E_1(z)^2)/2$ off the lattice $\Lambda$. Set $\mathcal A=\operatorname{area}(\mathbf C/\Lambda)/\pi$. For finite weighted labels it obeys
$$
\sum_{R\in B[\alpha]}E(z+R)
  =\frac{\alpha}{\bar\alpha}E(\alpha z)+\text{a constant}.
\tag{F1}
$$
Indeed $\partial_{\bar z} E=E_1/\mathcal A$. The sum on the left differentiates to $\alpha E_1(\alpha z)/\mathcal A$. Near a lattice point the bounded angular term of $E$ is $\mathcal A^{-1}\bar z/z$, so the derivative identity extends distributionally without a point mass. The difference is constant on the torus. We use (F1) only after averaging against a zero-mass character. With the character $\langle z,\lambda\rangle=\exp((z\bar\lambda-\bar z\lambda)/\mathcal A)$ the nontrivial Fourier coefficient of $E$ at $\lambda\in\Lambda$ is $1/\lambda^2$. This follows by applying $\partial_{\bar z}$ twice and using $\partial_{\bar z}E_1=\pi\delta_\Lambda-1/\mathcal A$. Equivalent equalities may first be heat-regularized on the torus.

Fix any $u\in\mathbf F_{q^2}-\{0,1\}$ and any $P\in B[q]$. For each actual pair of original primitive labels $T,S$ of $E,B$ put $X=uP-T$, $Y=(1-u)P-S$, $Z=-P+T+S$. All three arguments are nonlattice points: $T+S$ has primitive tame order-eight part. As $X+Y+Z=0$, the Weierstrass addition formula gives
$$
E_1(X)E_1(Y)+E_1(Y)E_1(Z)+E_1(Z)E_1(X)
=E(X)+E(Y)+E(Z). \tag{F2}
$$
Multiply by $\epsilon_E(T)\epsilon_B(S)$ and sum over all three variables. The first two terms on the right vanish. The remaining boundary is
$$
 \sum_{P,T,S}\epsilon_E(T)\epsilon_B(S)E(-P+T+S)
  =\frac{A_*}{8}. \tag{F3}
$$
For the proof use (F1) with the rational integer $q=-1\bmod F_E$ and evenness of $E$ to eliminate the $q$-trace. Use the exact original translated divisor, writing $T=D+S'$ with $D$ running over the sixteen primitive eight-labels with weight $\vartheta(D)$, and $S'$ an odd-conductor original mark. On each of $k=\mathbf F_{25},\mathbf F_7$ the local quadratic character $\chi$ of $S$ and $S'$ has additive self-convolution $\chi(-1)(|k|\mathbf1_{0}-1)$. The scale implicit in the separate additive coordinates cancels since both weights are the same quadratic character. The product of the two values at $-1$ is $-1$. Therefore the remaining sum is
$$
 -(25-1)(7-(-1))\sum_{D}\vartheta(D)E(D).
$$
Here the two subtractions are given by (F1) and $\vartheta(5)=\vartheta(\delta)=1$; the two CM tangent factors are respectively $1$ and $-1$. To identify the last sum, write $\lambda=\Omega a$ in the toric Fourier formula. The pairing in its eight-fibre is $\exp(2\pi i\,{\rm Tr}_{K/\mathbf Q}(t\bar a/(8\delta)))$. The two split $2$-components give product $8\vartheta(a)$ on units and zero elsewhere: the factors from $\delta_+^{-1}$ and $-\delta_+^{-1}$ have product one under $\chi_8$, and $\tau(\chi_8)^2=8$. The completed $E_2$ series on the original sixteen points has instead factor $8^2$. Thus $\sum\vartheta(D)E(D)=A_8/8$ and (F3) follows. This calculation gives the complete equation (F2) at every $u$, retaining the two correlated edges. Its first edge is $C_t(q)$ with $t=u/(1-u)$. The second sees $v=-1/(1+t)$ and the third $-(1+t)/t$. Hence the original weight $W(\ell Nt)$ becomes a weight involving both $\ell N(1+v)$ and $\ell Nv$ on the second edge.

A concrete part of the second edge can be identified without changing the two-variable weight. Put $R=-T-S$. At each of the two odd primes, on the locus $S,R\ne0$, its transformed weight is
$$
 \chi(-1)\chi(1+R/S)
   =\sum_{\nu\in\widehat{k^\times}}
     \frac{\chi(-1)}{|k|-1}
       \left(\sum_{z\ne0}\chi(1+z)\bar\nu(z)\right)\nu(R)/\nu(S).
 \tag{F4}
$$
On $R=0$ one has instead the original value $\chi(-1)$, with $S\ne0$; all four cases at the two places must be combined. The $2$-component of $S$ is zero and that of $R$ carries just $\vartheta$. With $\nu_5=1$, $\nu_\delta=\chi_\delta$, the two Jacobi sums in parentheses are both $-1$, so this actual component has coefficient $-1/144$. It consists of the $5$-depleted physical functions of $X_0(49)$ and $X_0(49)^{(2)}$ in opposite slots. At their origins each $5$-depletion is $5\chi_\delta(5)-1=-6$. The two Cremona entries are $49{\rm a}1$ and $3136{\rm d}1$. The author's [allbsd.00000-09999 data](https://github.com/JohnCremona/ecdata/blob/6520c43b8d6ec6d2e76e8a9ea8789f066d544c76/allbsd/allbsd.00000-09999) report rank zero and floating values of $L/\Omega$ consistent with $1/2$ and $2$ respectively. Those decimal entries are identification evidence, not an independent exact-value certificate used in (F1)–(F4). Their physical common scaling is inherited from the $B$ lattice. Their order-zero nonvanishing does not determine their full mixed two-log moment, nor the other $143$ channels in the $144$-channel unit-unit row, the imprimitive strata and the entire third edge.

## Scope of the mixed boundary

The modular forms and the \(5\)-depleted functions in (F4) are components of the original complete two-variable transformation. Formula (F4) does not replace its other components by zero. In particular the second edge has weight involving both \(\ell N(1+v)\) and \(\ell Nv\), while the original native second moment has a single norm logarithm. An order-zero nonvanishing statement for one rank-zero component therefore supplies no vanishing or nonvanishing for this complete mixed moment.

The normalization and the fixed nonzero \(A_*\) are those already proved in [the original complete Sczech norm cycle](R1081-complete-norm-cycle-sczech-parabolic.md). The proof above is a direct Weierstrass/Fourier calculation and uses no new computational output.
