# R1233：一个固定有理二扭窗口与原惰性第三系数

**状态：已证明。** 会话 Astra-rank2-Sha-405cb21f-20261207，2026-12-07。

本结果保留 R1231 的原曲线、原导子及整个系数；它用三个真实二扭点的完整平移卷积，把一条原秩二曲线的充分系数读成固定秩零源在 $D_0=(-1,0)$ 的一个指定 Taylor 系数。前两个指定系数严格为零。三个相关经典值分别非零不构成第三系数约化后的非零证明。

根逐式核原 dyadic 角色、全平移和的常数项、Cartier 系数下标、二扭加法律、严格 LT 对数的 $q$ 与 $2q-1$ 项，以及同一全纯 Hecke 角色族。以下是完整证明。

Let $E_0:y^2=x^3+1$, $K=\mathbb Q(\sqrt{-3})$, $f=2\sqrt{-3}\,37$, and $\eta=dx/(2y)$. Use the [original conductor functions and constants](../notes/2026-12-07-a-nonzero-tagged-first-tame-coefficient-of-the-rank-two-source-at-thirty-seven.md) $\mathcal L_j=(G_j+c_j)\eta$ for $j=1,3,5$. Thus $G_j$ is a rational function of $X=x^3$ with $G_j(O)=0$, $c_1=c_3=0$, and $c_5\ne0$. Take a sufficiently large good inert prime, $q=p^2$, $M=q-1$, the original strict Lubin–Tate coordinate $Y$, and $h_{l,j}=[Y^{lM}]G_j(P(Y))$. Write $D_0=(-1,0)$. For $j=1,3$ let $j'=6-j$ and $n_k=p-1+kM$. Then for every integer $k\ge0$,
$$
 h_{kp+1,j}^{1/p}
   =\frac{3}{2u_0^2}[Y^{n_k}]
       (G_{j'}+c_{j'})(D_0+P(Y)) .                         \tag{1}
$$
Here $u_0\in\mu_3$ is specified below. In particular the original rank-two curve $y^2=x^3+37$ has its sufficient coefficient $h_{3,1}^{1/p}$ equal to $3/(2u_0^2)$ times
$$
 [Y^{\,2q+p-3}]\,
       G_5\left(\left(\frac{2-x(P(Y))}{1+x(P(Y))}\right)^3\right).
                                                               \tag{2}
$$
This follows from the [finite Hecke functional equation and the two signed bounds](../notes/2026-12-07-two-independent-first-layer-characters-and-the-middle-inert-coefficient.md), which give $h_{2p+1,1}=h_{3,1}$ and finiteness of the usual entire primary group when this is nonzero. Formula (2) contains one fixed rational function from $y^2=x^3+37^5$, whose central complex value is nonzero. The same fixed translate has zero coefficients at $p-1$ and $q+p-2$ for every such $p$. Its third coefficient has not been proved nonzero for infinitely many primes.

## The complete dyadic translation

Write $T_b=[b]T_1$ and separate the CRT projections $T_b=D+R$ in $E[2]\times E[f/2]$. The primitive dyadic components are the three nonidentity points, and the primitive odd components are independent of them. Write $D_*=\operatorname{pr}_2 T_1$ and $D_0=[u_0]D_*$, defining the unique $u_0\in\mu_3$. In the marking based at $D_0$, define $\theta([v]D_0)=v$ and $\rho=\theta^{-1}$ on the three nonzero points, and assign the value zero at the identity. For either such function define the operator on differentials
$$
 Q_\rho=\sum_{D\ne O}\rho(D)\,\tau_D^*,\qquad \tau_D(P)=P+D .
$$
On dyadic functions this is additive convolution. Direct enumeration in $E[2]$ gives $\rho*\rho=2\theta$ and $\theta*\theta=2\rho$. The coefficient at the identity is zero by summing the nontrivial cubic character. Each nonzero target has two summands of the same value. For example, at $D_0$ those summands have weights $\omega\omega^2$ and $\omega^2\omega$, where $\omega$ is a primitive cube root of unity.

The base character of $y^2=x^3+1$ has conductor $2\sqrt{-3}$. Its dyadic factor in $w_j=\bar\epsilon_0\kappa^{-j}$ sends $v\in\mu_3$ to $v$. Indeed $w_j(v)=v$, the unit $v$ is one modulo $\sqrt{-3}$, and the sextic twist character $\kappa$ is supported on the split prime $37$ in the residue-class character. To see the latter assertion directly, $37$ is a cube in $\mathbb Q_2$ and its quadratic extension there is unramified ($37\equiv5\bmod8$). It is a sixth power in $\mathbb Q_3$ since it is a square and is $1\bmod9$. The residue character at $\sqrt{-3}$ has order at most two. Consequently the weights in the odd components of $w_{j'}$ agree with those of $w_j^{-1}$, and their values in the dyadic component based at $D_*$ are $v$ and $v^{-1}$ respectively.

At the original conductor marks $\mathcal L_j$ has residue $-w_j(b)$, and its absolute Cartier transform $C\mathcal L_j$ has residue $-w_j(b)^{-1}$. Fix the odd component and sum all three dyadic translations. The preceding convolution and the change of base from $D_*$ to $D_0$ give
$$
 Q_\theta\mathcal L_{j'}=2u_0^2 C\mathcal L_j .                \tag{3}
$$
Indeed the left residues on the nonzero dyadic points are the convolution of $\theta$ with $u_0\theta$, while the right residues there use $u_0^{-1}\rho$. Both residues include the common signed odd component. The output at the formerly imprimitive dyadic point is zero. Both sides of (3) have only simple poles, including after the translations. Their difference is therefore holomorphic. The [original Cartier identity](../notes/2026-12-07-a-nonzero-tagged-first-tame-coefficient-of-the-rank-two-source-at-thirty-seven.md) gives $C^2\mathcal L_i=\mathcal L_i$. Cartier commutes with the three translations and $C^2$ fixes their scalar weights, so the difference is also fixed by $C^2$. Supersingularity kills the entire holomorphic line under $C$. This proves (3) for the actual differentials, including their constants.

In the original coordinate $\eta=dY$ on the special fiber. The coefficient of $Y^{n_k}dY$ in $C\mathcal L_j$ is the $p$th root of the coefficient of $Y^{p n_k+p-1}dY$ in $\mathcal L_j$, where $p n_k+p-1=(kp+1)M$. Write $H=G_{j'}+c_{j'}$. Its dependence on $x^3$ gives $H([v]P)=H(P)$ for $v\in\mu_3$. Hence the coefficient at $[v]D_0$ is $v^{-n_k}$ times the coefficient at $D_0$. Since $n_k\equiv1\bmod3$, the three terms of (3), with their genuine weights $v$, contribute identically. This proves (1). The rational two-torsion addition law gives $x(D_0+P)=(2-x(P))/(1+x(P))$. The positive coefficients ignore the additive constant $c_5$, proving (2). Taking $k=0,1$ in (1) gives the two stated zeros by $h_{1,j}=h_{p+1,j}=0$.

## Three absolutely convergent values of a single holomorphic weight family

There is also a common characteristic-zero expression. Put
$$
 B_r=[z^{p-1+rM}]\,(G_{j'}+c_{j'})(D_0+P(z)),\qquad r=0,1,2,
$$
where $z$ is the logarithm for $\eta$. From $\ell(-pY+Y^q)=-p\ell(Y)$ and the $\mu_M$ symmetry, through degree $2q+p-3$ the logarithm has only terms $Y+AY^q+BY^{2q-1}$, with
$$
 A=-1/(p-p^q),\qquad B=-Aq p^{q-1}/(p-p^{2q-1}).
$$
Consequently the right hand coefficient of (2) before its scalar is the reduction of
$$
 B_2-\frac{q+p-2}{p}B_1+
       \frac{(p-1)(p-2)}{2p^2}B_0 .                          \tag{4}
$$
The coefficient in degree $q+p-2$ before reduction is $B_1+(p-1)AB_0$. The terms in (4) must be combined before reduction. In detail $B_0$ is integral, $v_p(B_1)\ge-1$, since the original translated rational function has integral expansion in the strict coordinate, and the exact degree-$2q+p-3$ formula has the extra $(p-1)BB_0$. The values $v_p(A+1/p)=q-2$ and $v_p(B)=q-1$ justify the displayed simplification. The first two zeros also show $B_0\in p\mathcal O$ and $B_1-(p-1)B_0/p\in p\mathcal O$.

To identify all the $B_r$, in characteristic zero form the completed-zeta sum $\mathcal L_j^\vee=\sum_b w_j(b)^{-1}\mathcal E_1^*(z+T_b)\,dz$. It is a rational differential because the linear and antilinear terms cancel. Its residues at the marks $T_b$ are $-w_j(b)^{-1}$. In characteristic zero $Q_\theta\mathcal L_{j'}=2u_0^2\mathcal L_j^\vee$ already holds by regrouping the full translated zeta sums, including the zero at the imprimitive dyadic component. The coefficient extraction at $D_0$ thus gives $3B_r/(2u_0^2)=[z^{n_r}](\mathcal L_j^\vee/dz)$. Write $m_r=n_r+1=p+rM$, and $\epsilon_j=w_j^{-1}$. For $m_r>2$, the Taylor expansion of completed zeta at the nonzero torsion marks expresses this as the absolutely convergent lattice series
$$
 \frac{3B_r}{2u_0^2}
  =6(f/\Omega_0)^{m_r}L_f(\xi_{m_r},0),
 \qquad \xi_m((b))=\epsilon_j(b)b^{-m}.                     \tag{5}
$$
Here $\Omega_0\mathcal O_K$ is the period lattice for $\eta$. Indeed $n_r$ is even, so the Taylor sign is positive. Expanding $z+T_b$ over its lattice translates and collecting the six generators of each ideal gives (5). The character $\xi_m$ is well defined because $m\equiv-1\bmod6$. Thus all three classical Euler products are nonzero and the terms are in the same holomorphic family, with consecutive exponent spacing $p^2-1$. None of their separate nonzero complex values implies the nonzero reduction of (4). The general integral-distribution estimates of [Bannai–Kobayashi, Proposition 5.3](https://doi.org/10.5802/aif.3018) address congruences between suitable normalized moments. They do not provide a nonzero residue of this second combination.