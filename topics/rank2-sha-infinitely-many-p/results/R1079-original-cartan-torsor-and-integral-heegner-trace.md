# R1079 续卷 — 原 Cartan 扭体与整 Heegner 父迹

承接[原固定389导数卷](R1079-fixed389-derived-theta-and-quaternary-descent.md) §§1–17。主目标未完成；本卷保持同一原曲线、原类和通常全 Selmer 条件。

## 18. 原各层单素 Kolyvagin 类的全域 Cartan 扭体

固定原 $E=389{\rm a}1$ 及模参数 $\varphi:X_0(389)\to E$，取好普通 $p>5$，排原有限例外并令 $\bar\rho_{E,p}$ 满。设 $q\nmid389p$，$M=p^b\mid(q+1,a_q(E))$、$m=q+1$。本节构造一个真实满同态
$$
 \theta_b:J_Y[M]\longrightarrow E[M]
$$
并将原 Kolyvagin 类严格写成其对无权 Heegner 父迹的 Kummer 像。它不是只在一个研究位的原函数比较。

### 18.1. 全射影标架、扭体和尖点规范

$X$ 是带全射影 $q$ 标架及 $389$ 循环标的紧模曲线，$Y=X/T$。这是从定义在 $\mathbf Q$ 上、允许全部 Weil 配对的满 $\mathrm{GL}_2(\mathbf F_q)$ 标架曲线再除中央 $\mathbf F_q^\times$ 得到的模型。代数闭域上配对按平方类给两支，几何群是 $\mathrm{PSL}_2$；算术群 $\mathrm{PGL}_2$ 是常值甲板群。
$$
 T=\mathbf F_{q^2}^\times/\mathbf F_q^\times
$$
的 determinant 是范数模平方且满，故 $Y$ 几何连通，$T_{\rm geom}=T\cap\mathrm{PSL}_2$ 是指数二循环子群。不能把几何分支或该指数二默默删去。

固定 $T$ 生成元 $\tau$。令 $P_j(x)=\varphi(A/C_j)$、$P(x)=\varphi(A)$，取 $P_j(\tau x)=P_{j+1}(x)$。选 $\varphi(\infty)=0$；另一有理尖点的像为固定挠点，阶 $s$。排去有限 $p\mid s$，先用 $[s]\varphi$ 并在结论乘 $s^{-1}\bmod M$，故可严格令全部基曲线尖点像为零。Hecke 群值恒等
$$
                     \sum_{j=0}^{m-1}P_j=a_qP
$$
来自原 Jacobian 商；常数由两支尖点的零值消去。用真实整数代表定义
$$
 F=\sum_{j=0}^{m-1}jP_j,\qquad
 G=(m/M)P_0-(a_q/M)P.
$$
直接移位给
$$
 F(\tau x)-F(x)=MG(x),\qquad
 \sum_{u=0}^{m-1}G(\tau^ux)=0.
\tag{CT1}
$$
在实际扭体
$$
 \mathcal Z=\{(x,R):[M]R=F(x)\}
$$
上定义 $\tau(x,R)=(\tau x,R+G(x))$。由 (CT1)，它严格满足 $\tau^m=1$，且与 $E[M]$ 平移及 $G_{\mathbf Q}$ 交换。

在自由开集取商得到 $Y$ 上的 $E[M]$ 扭体。尖点惯性为 $q$ 幺幂，与 $T$ 无交；椭圆点稳定子阶至多三，其在纤维上的作用是本身阶的 $E[M]$ 平移，因 $(M,6)=1$ 只能平凡。因此它延伸并下降为整条紧曲线上的有限 étale 扭体 $\mathcal C_b$。各尖点上 $F=G=O$，$R=O$ 是规范零。

Tate 尖点取 $389$ 标 $\mu_{389}$、射影 $q$ 标于 $\mathbf Q(\zeta_q)$ 定义。令
$$
 D_0=(q-1)^{-1}
       \operatorname{Tr}_{\mathbf Q(\zeta_q)/\mathbf Q}(c)
$$
为有理 $\mathbf Z_{(p)}$ 系数度一零周期。$q-1$ 素于 $p$，其完整扭体评价为零；这里除的次数没有 $p$ 成本。

### 18.2. 原全域同态、Hecke 角和满像

取几何扭体类，由 $\pi_1(\bar Y)^{\rm ab}/M=J_Y[M]$ 得到 $G_{\mathbf Q}$ 等变的 $\theta_b:J_Y[M]\to E[M]$。对任意域上的零周期 $D$，在每个闭点评价后取 corestr，则
$$
 \mathcal C_b(D)
  =\theta_{b*}\operatorname{Kum}_M
       ([D-\deg(D)D_0]).
\tag{CT2}
$$
确实，在尖点定义域以该尖点作 Abel 基点，两扭体的几何类与零点值相同，故相等；再从 $\mathbf Q(\zeta_q)$ 取迹并除 $q-1$ 即得 (CT2)。这样消去的是完整常数 $H^1$，不是只声明几何同构。

在满标上有 $\theta_b\pi_*=F_*\bmod M$。$G_{\mathbf Q}$ 等变几何类的 pullback 单射：限制到非分歧开集的核因子通过 $T_{\rm geom}$。Galois 在此循环群上的作用由 $T$ 的共轭给出而平凡，故不变同态必须取值于 $E[M](\mathbf Q)=0$。开曲线基本群满射到紧曲线基本群；满标的两几何分支已由同一 $T$ 作用兼容。

远离 $389pq$ 的 Hecke 对应与每个 $q$ 标记分支交换，故在满标上直接有、并由上述单射下降得
$$
 \theta_bT_\ell=a_\ell(f)\theta_b .
$$
正规化子 $n$ 把 $j$ 换为 $u-j$；因 $M\mid a_q,m$，$F(nx)+F(x)$ 是 $M$ 倍的真实群值态射。原 $W_{389}$ 使 $\varphi$ 变负号，尖点常数已消。因此在 $Y$ 上确有
$$
                 \theta_bn_q=\theta_bW_{389}=-\theta_b.
\tag{CT3}
$$

若 $\theta_1=0$，满标几何 Kummer 扭体平凡，故 $F=[p]H$ 为真实态射（常数可于代数闭域吸收）。好约化处 Néron 映射性质使其延拓，故 $F^*\omega_E\bmod p$ 应为零。以下给同一个 $F$ 的反证。

Tate 曲线的典范 $q$ 支参数为 $Q^q$，其余支为 $\zeta_q^rQ^{1/q}$，相应拉回微分因子为 $1/q$。补集上的权 $h(C_r)=j(C_r)\bmod p$ 非恒定，故离散 Fourier 变换有某个 $a\ne0$ 满足
$$
                    \sum_rh(C_r)\zeta_q^{ar}\ne0 .
$$
满像 $E[p]$ 的最大交换子域为 $\mathbf Q(\mu_p)$，与 $\mathbf Q(\mu_q)$ 不交。Chebotarev 可取真素 $\ell\equiv a\bmod q$ 且 $\mathrm{Fr}_\ell|E[p]=1$。在 $Q^{\ell/q}$ 的系数中没有典范支项，其余项为上述非零 Fourier 系数乘可逆的 $q$ 因子及 $a_\ell(f)=2\bmod p$。故 $F^*\omega_E\bmod p\ne0$，从而 $\theta_1\ne0$。剩余不可约性使 $\theta_1$ 满。

将上方扭体按 $[M/p]:E[M]\to E[p]$ 推前，(CT1) 的修正项变为
$$
 (m/p)P_0-(a_q/p)P,
$$
正是同一个 $\theta_1$ 的构造。Nakayama 因而给每个 $\theta_b$ 满。所有曲线及 Jacobian 在 $p$ 好约化；$e=1<p-1$ 的有限平坦满忠实性给 $\theta_b$ 的唯一有限平坦延拓。满标上其微分是 $F^*\omega_E\bmod M$。利用 $\omega_{J_Y[M]}=\omega_{J_Y}/M$ 并在满标的稠密 étale 开集忠实平坦下降，得到同一个明确微分
$$
             \omega_b^\sharp
              =\sum_jj\,\gamma_{C_j}^*\omega_f .
\tag{CT4}
$$
这里 $\gamma_{C_j}$ 保留原 $389$ 方向。若先作了 $[s]$ 光滑，(CT2)–(CT4) 按上述单位恢复原 $\varphi$。

### 18.3. 真 CM 父、完整类群迹和原通常坏的蕴涵

令 $K$ 为虚二次域，单位为 $\{\pm1\}$，$(D_K,389p)=1$，$389$ 分裂且 $q$ 惰。$H$ 是 Hilbert 类域，$H_q$ 是导 $q$ 环类域。真实 CM 父标取 $389$ 的一个方向及 $\mathcal O_K/q\simeq\mathbf F_{q^2}$ 给的 $q$ 方向，得到 $y\in Y(H)$。

射影满标在 $H_q$ 上分裂。CM 互反律除去 $\mathbf F_q^\times$ 和全局 $\{\pm1\}$ 后给
$$
             \operatorname{Gal}(H_q/H)=T;
$$
这恰是全部 $q+1$ 导 $q$ 后继的同一扩张。选一满标 $x'$，$P_0(x')=\varphi(x_q)$，并取 $\sigma$ 使 $\sigma^jP_0=P_j$。扭体定义直接给
$$
 \operatorname{res}_{H_q/H}\mathcal C_b(y)
   =\operatorname{Kum}_M
       \left(\sum_{j=0}^{q}j\sigma^j\varphi(x_q)\right).
\tag{CT5}
$$
从 $H$ 至 $K$ 作 corestr，再限制至 $H_q$。利用 $H_q/K$ 阿贝尔，右边成为完整父类群求和，恰是 Zhang §3、(3.21) 中原 Kolyvagin 导出点的 Kummer。$H_q/\mathbf Q$ 广义二面体，而 $\bar\rho_{E,p}$ 满，故 $E[M](H_q)=0$。于是
$$
 H^1(K,E[M])\longrightarrow H^1(H_q,E[M])
$$
单射，故 (CT5) 已在原域中确定两类相等。记
$$
      \mathcal P_{q,K}=\operatorname{Tr}_{H/K}([y]-D_0).
$$
结合 (CT2) 得真正的全域公式
$$
             c_b(q)=
                \theta_{b*}\operatorname{Kum}_M(\mathcal P_{q,K}).
\tag{CT6}
$$
生成元、Artin 互反方向和原尖点光滑单位均按前述规范保留；改变发生元时只施同一个可逆定向单位。此式不要求 $p$ 在 $K$ 分裂，也不除以类数。

[Zhang, Selmer groups and the indivisibility of Heegner points](https://math.mit.edu/~wz2113/math/online/Kconj.pdf) 的 Theorems 1.1–1.2 及定理前的定义，直接使用固定原 $E$ 的每个真实 $c_b(q)$：其消失阶是存在某个允许 $b$ 的非零类所需的最少辅助素个数，并等于 $\max(r^+,r^-)-1$。在本处，$N^-=1$、$N^+=389$，$N$ 平方自由；$389$ 处 $I_1$ 的 Tate 参数赋值为一，剩余分歧条件成立。保 $p\ge5$ 普通、满像、$p\nmid389D_K$ 及上述 $q,b$ 条件，即满足所用原定理的假设。

若原通常 $\Sha(E/\mathbf Q)[p^\infty]$ 无限，因原有理秩至少二，$r^+=\operatorname{corank}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)>2$。因此每个允许的单素 $q$、每个 $b\le\min(v_p(q+1),v_p(a_q))$ 都有
$$
             \theta_{b*}\operatorname{Kum}_M(\mathcal P_{q,K})=0.
\tag{CT7}
$$
这里的各层量词来自原固定曲线的 Kolyvagin 系统，不借另一条升层 RM 曲线的高精度定理。$\theta_b$ 满及 (CT4) 非零，并不等于指定完整父迹 (CT6) 的像非零。无穷研究 $p$ 上的实际非零仍须继续证明。

## 19. 指定有理 Heegner 点的真实同源整除性

保持 §18 全部原标号和 $M=p^b$。写 $J=J_Y$，令
$$
 K_b=\ker(\theta_b:J[M]\to E[M]),\qquad
 B_b=J/K_b,\qquad \pi_b:J\longrightarrow B_b .
$$
这是定义在 $\mathbf Q$ 上的真实阿贝尔簇和同源。因为 $[M]$ 杀掉 $K_b$，它唯一分解为
$$
 J\xrightarrow{\pi_b}B_b\xrightarrow{\lambda_b}J,
 \qquad \lambda_b\pi_b=[M].
\tag{CT8}
$$
§18 的满性给实际 $G_{\mathbf Q}$ 模同构
$$
 \ker\lambda_b=J[M]/K_b\xrightarrow[\theta_b]{\ \sim\ }E[M].
\tag{CT9}
$$
不对 Hecke 合同模除任何可能含 $p$ 的指标。

对任意特征零域 $F$ 和 $z\in J(F)$，在代数闭域中取 $[M]R=z$。$\pi_b(R)$ 是 $z$ 的 $\lambda_b$ 原像，所以同一个 cocycle 直接给
$$
 \delta_{\lambda_b,F}(z)=
       \theta_{b*}\operatorname{Kum}_{M,F}(z).
\tag{CT10}
$$
同源余核被 $M$ 杀掉，故此式唯一延伸至 $J(F)\otimes\mathbf Z_{(p)}$，而其核恰为
$\lambda_b(B_b(F)\otimes\mathbf Z_{(p)})$。这里用 $\mathbf Z_{(p)}$ 只支付前节真实尖点次数和下面的二次迹，不改变 $p$ 整除性。

令 $c$ 是 $K/\mathbf Q$ 的非平凡元，定义具体有理点
$$
 \mathcal P_q^{\mathbf Q}
      =\frac12\operatorname{Tr}_{K/\mathbf Q}\mathcal P_{q,K}
      \in J(\mathbf Q)\otimes\mathbf Z_{(p)}.
\tag{CT11}
$$
原 $E=389{\rm a}1$ 的根号是 $+1$。在
[Zhang, §3.7, (3.23)–(3.24)](https://math.mit.edu/~wz2113/math/online/Kconj.pdf)
中，原单素类的复共轭号是
$\epsilon(E)(-1)^{\nu(q)+1}=+1$；因此 $c\,c_b(q)=c_b(q)$。
由 (CT6)、(CT10) 和限制与迹的相容性，
$$
 \begin{aligned}
 \operatorname{res}_{K/\mathbf Q}
       \delta_{\lambda_b,\mathbf Q}(\mathcal P_q^{\mathbf Q})
   &=\tfrac12\left(c_b(q)+c\,c_b(q)\right)\\
   &=c_b(q).
 \end{aligned}
\tag{CT12}
$$
这个论证直接使用全域类的已知共轭号；无须另行猜测几何 CM 点在正规化子、$W_{389}$ 及尖点常数下的代表。

因为 $[K:\mathbf Q]=2$ 与 $p$ 互素，corestriction 与 restriction 的复合为可逆的 $2$，故
$$
 H^1(\mathbf Q,E[M])\longrightarrow H^1(K,E[M])
$$
单射。于是得到精确等价
$$
 \boxed{\quad
 c_b(q)\ne0
 \quad\Longleftrightarrow\quad
 \mathcal P_q^{\mathbf Q}
   \notin\lambda_b\bigl(B_b(\mathbf Q)\otimes\mathbf Z_{(p)}\bigr).
 \quad}
\tag{CT13}
$$
若在 $J\otimes\mathbf Z_{(p)}$ 先施真正交换的双负幂等元
$e=(1-n_q)(1-W_{389})/4$，则由 (CT3) 有 $\theta_b e=\theta_b$；
用 $e\mathcal P_q^{\mathbf Q}$ 替换 (CT11) 不改变 (CT12)–(CT13)。

特别地，原通常 $\Sha(E/\mathbf Q)[p^\infty]$ 无限时，(CT7) 使每个允许 $q,b$ 的这个指定点都落入上述实际同源的像。这里既没有把 $B_b$ 的任意 Mordell–Weil 非零点当成 $\mathcal P_q^{\mathbf Q}$，也没有由 $\theta_b$ 满射推出该点的像非零。后者仍是接续要证明的实质。

