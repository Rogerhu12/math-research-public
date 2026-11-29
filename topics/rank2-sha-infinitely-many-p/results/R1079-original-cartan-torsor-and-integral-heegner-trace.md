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

## 20. 同一真实同源的全部局部条件恰为原横截 Selmer 条件

保留 §§18–19 的实际 $\theta_b,B_b,\lambda_b$，再排有限 $p\le389$。记 $V=E[M]$、$m=q+1$。本节证明对 $F=\mathbf Q$ 或 $K$，
$$
 \operatorname{Sel}(\lambda_b/F)
      =\operatorname{Sel}^{\operatorname{tr}(q)}(F,E[M]),
\tag{CT14}
$$
左边以 (CT9) 认作 $H^1(F,E[M])$ 中的同源 Selmer 群；右边只有 $q$ 处换为原环类横截条件，其余每处都是原 $E$ 的通常 Kummer 条件。证明包含整格及每个 $M=p^b$，没有只作特征零或模 $p$ 比较。

### 20.1. 在原 Hecke 整块中确定真实局部类型

先在 $T_pJ$ 上施 $(1-n_q)/2$、$(1-W_{389})/2$，再施远离 $389pq$ 的有限 $\mathbf Z_p$ Hecke 代数中对应原剩余系统的完备局部幂等元，得直和整格 $T$。这些算子交换，且由 (CT3) 有
$$
 \theta_b e=\theta_b,\qquad
 \theta:T\twoheadrightarrow V.
\tag{CT15}
$$
有限整代数的局部分解使用整幂等元，不按单个特征零本征形式分格，也不除合同理想。对于局部点的 $p$ 完备化，此作用可在任意有限精度用整 Hecke 对应实现。因此计算 $\theta_*\operatorname{Kum}_M$ 的像时可只用 $T$。

以下局部分类用
[Mercuri–Schoof, Proposition 2.1](https://reneschoof.github.io/mcom3503.pdf)
及
[Loeffler–Weinstein, §1.1, Proposition 3.4, Theorems 3.5、3.9, Remark 3.11](https://math.stanford.edu/~conrad/JLseminar/refs/LW.pdf)。
非分裂 Cartan 在 $\mathbf P^1(\mathbf F_q)$ 上传递，所以未分歧主级数的 Cartan 不变线是常数线，正规化子号为 $+$；普通 Steinberg 没有 Cartan 不变向量。其余主级数、Steinberg 扭的惯性角色因子通过 $\mathbf F_q^\times$。因 $p\nmid q-1$，非平凡此类角色不能约化为原未分歧 $E[p]$。故在上述双负原剩余块中只剩深度零超尖点类型。其惯性角色为非平凡的
$$
 \chi,\chi^{-1}:\mathbf F_{q^2}^{\times}/\mathbf F_q^\times
                   \longrightarrow\overline{\mathbf Q}_p^\times
$$
且阶为 $p$ 的幂：剩余惯性平凡排除了所有素于 $p$ 的角色部分。这样的角色是 even，其 Cartan 不变线的正规化子号确为负。

设 $\tau$ 是驯 $p$ 惯性的生成元，$\Phi$ 是算术 Frobenius 的提升。局部 Langlands 的未分歧 rectifier 不改惯性。每个特征零二维成分中，$\Phi$ 交换两条不同的惯性线，故迹为零；协变 Tate 表示的行列式为 $q$。因此在整个整格上严格有
$$
 \tau^m=1,\qquad
 \Phi\tau\Phi^{-1}=\tau^{-1},\qquad
 \Phi^2=-q.
\tag{CT16}
$$
这里第三式由每个特征零成分上的 Cayley–Hamilton 推至整格；不是选择某个未分歧平方根的归一假设。

### 20.2. 消掉所有层的 Frobenius 进位

置 $X=\tau-1$。因为没有平凡惯性成分，$X$ 在 $T\otimes\mathbf Q_p$ 上可逆，并有
$$
 1+\tau+\cdots+\tau^{m-1}=0.
$$
将 $\tau=1+X$ 代入，先得 $mT\subset XT$，再除一次 $X$ 得真实整恒等
$$
 mX^{-1}
   =-\binom m2-\binom m3X-\cdots-X^{m-2}.
\tag{CT17}
$$
$p$ 为奇数，故 $\binom m2\in m\mathbf Z_p$。结合 $mT\subset XT$，得更强的
$$
                       mX^{-1}T\subset XT.
\tag{CT18}
$$
此式在整格成立，足以同时支付所有 $M\mid m$，没有丢掉高层进位。

令 $C=T/XT$，它被 $m$ 杀掉，且 $\theta$ 因子通过满射 $C\to V$。取唯一
$$
 a=\sqrt{-q}\in1+p\mathbf Z_p,\qquad a-1=-m/(a+1).
$$
$\Phi$ 的两个根 $\pm a$ 之差为单位，所以 $T$、$C$ 都整分成 $\Phi=\pm a$ 两块。又
$$
 (T\otimes\mathbf Q_p/T)^I=X^{-1}T/T
          \xrightarrow[\ X\ ]{\sim} C.
\tag{CT19}
$$
在右边，真实 Frobenius 作用是 $-\Phi$：这是
$X\Phi=\Phi(\tau^{-1}-1)$ 直接给出的作用，模 $XT$ 后不能把该负号删掉。因 $a\equiv1\pmod m$，$G_{\mathbf Q_q}$ 不变部分恰对应 $C^-$。

取 $c\in T^{\Phi=-a}$，置
$$
                  y=X^{-1}c+c/2.
$$
由 $(\tau^{-1}-1)^{-1}=-1-X^{-1}$，有 $\Phi y=ay$；同时
$Xy\in T$、$(a-1)y\in T$，所以 $[y]\in T\otimes\mathbf Q_p/T$ 是真正有理局部点的 $p$ 初级挠类。用真实 $M$ 除点 $[y/M]$ 计算 Kummer 后施 $\theta$，两生成元坐标为
$$
 \tau\longmapsto\theta(c),\qquad
 \Phi\longmapsto
     \theta\bigl((a-1)y\bigr)=0.
\tag{CT20}
$$
末个零是 (CT18) 和 $mT\subset XT$ 的整后果。由 (CT15)，$C^-\to V^{\Phi=q}$ 满，故惯性坐标取遍这一秩一 $\mathbf Z/M$ 模。换 $\Phi$ 为 $\tau^u\Phi$ 只添 $V^{\Phi=q}=(\Phi-1)V$ 中的 coboundary，不改变该局部条件。

由于 $q\ne p$，$J(\mathbf Q_q)$ 的 $p$ 完备化是其有限 $p$ 初级挠点部分：开 pro-$q$ 子群唯一 $p$ 可除。因此 (CT19)–(CT20) 已覆盖全部局部点，而非只找到了一个包含于像的子群。其像恰为原横截秩一线。

### 20.3. 在真实惰性二次局部域得到整条环类横截像

现在 $K_q/\mathbf Q_q$ 未分歧二次，算术 Frobenius 为 $\Phi^2=-q$。每个 $c\in T$ 可用 $y=X^{-1}c$；其类由 $G_{K_q}$ 固定。实际 Kummer 坐标是
$$
 \tau\longmapsto\theta(c),\qquad
 \Phi^2\longmapsto-\theta(mX^{-1}c)=0.
\tag{CT21}
$$
所以其惯性坐标取遍整个 $V$，而均匀化参数方向为零。

这正是原导 $q$ 环类扩张的局部条件。该局部商的 $p$ 部分来自
$$
 K_q^\times/
   \bigl(\mathbf Q_q^\times(1+q\mathcal O_{K_q})\bigr);
$$
它杀掉主单位和均匀化参数，保留非分裂 Cartan 的 $q+1$ 惯性商。局部类域论中 $\operatorname{rec}_{K_q}(q)$ 是 $\operatorname{rec}_{\mathbf Q_q}(q)$ 的 transfer，即 $\Phi^2$。换提升造成
$(\tau^u\Phi)^2=\tau^{(q+1)u}\Phi^2$，此项在 $V$ 中为零。因此 (CT21) 给的是这个真实环类横截条件，并非另选一个抽象补空间。

### 20.4. 其余每一处都保原通常条件

若有限位 $v\nmid389pq$，$J$、$B_b$ 和原 $E$ 均好约化。$\lambda_b$ 的核是未分歧有限 étale 群，整点的同源 Kummer 像恰为 $H^1_{\rm ur}(F_v,E[M])$：在整环的同源长正合列中，阿贝尔概形的 $H^1$ 由有限剩余域 Lang 定理及 Hensel 提升为零。原 $E$ 的通常 Kummer 像也恰为此群。

若 $v\mid p$，$p\nmid389qD_K$，三个阿贝尔簇仍好约化，$F_v/\mathbf Q_p$ 未分歧。$\lambda_b$ 延为阿贝尔概形同源，其有限平坦核的泛纤维是 $E[M]$。由
[Raynaud, Corollaire 3.3.6](https://numdam.org/item/10.24033/bsmf.1779.pdf)
的 $e=1<p-1$ 满忠实性，(CT9) 唯一延为有限平坦群概形同构。整同源长正合列、Lang 及 Hensel 因而给
$$
 \operatorname{im}\delta_{\lambda_b,F_v}
      =H^1_{\rm fppf}(\mathcal O_{F_v},E[M])
      =\operatorname{im}\operatorname{Kum}_{M,E/F_v}
      \subset H^1(F_v,E[M]).
\tag{CT22}
$$
泛纤维限制在此单射：有限平坦扭体若在泛纤维有截面，有限性与整环正规性使截面延伸。此处没有把“ordinary 一条线”替代完整通常 Kummer 条件。

在 $389$ 处，原 $E$ 是分裂乘法 $I_1$，Tate 参数赋值一。因此 $V^I=\mu_M$，Frobenius 在其上为 $389$。因为 $p>389$，$H^0(\mathbf Q_{389},V)=0$；Weil 自对偶给 $H^2=0$，局部 Euler 公式再给 $H^1=0$。$389$ 在 $K$ 分裂，所以两域各该位均无额外条件。无穷位因 $p$ 奇也为零。

这些逐位等式连同 (CT10) 证明 (CT14)。§19 的指定点因此确实落在原通常局部条件只于 $q$ 改横截的 Selmer 群中。此识别仍不证明其同源 Kummer 像非零；下一步要排除的正是 (CT13) 对所有允许 $q,b$ 的可整除性。

## 21. 原双局部标的整 Heegner 除子级数

固定 $N=389$，保持 §§18–20，另取 $q\equiv1\pmod4$。该条件与原
$\rho_{E,M}(\mathrm{Fr}_q)\sim\operatorname{diag}(1,-1)$ 相容：大 $p$ 的满模 $M$ 像的最大交换商为 determinant，而 $\mathbf Q(i)$ 不含在 $\mathbf Q(\mu_M)$ 中。以下只在同一个 $Y,J,\theta_b,\lambda_b$ 上构造级数，保留 $q$ 的 Cartan 方向与 $N$ 的循环方向。

### 21.1. 实际判别格和两处标记

取 $\varepsilon$ 在 $q$ 处为非平方单位，考虑
$$
 X=\begin{pmatrix}B&2C\\-2A&-B\end{pmatrix},\qquad
 Q(X)=\frac{B^2-4AC}{4Nq^2}.
$$
定义
$$
 \begin{aligned}
 L^\vee&=\{(A,B,C)\in\mathbf Z^3:
       N\mid A,\ q\mid B,\ q\mid A+\varepsilon C\},\\
 L&=\{X\in L^\vee:
       2N\mid B,\ q^2\mid A-\varepsilon C\}.
 \end{aligned}
\tag{CT23}
$$
这是签名 $(2,1)$ 的偶格及其真实对偶。其极化为
$(BB'-2AC'-2A'C)/(2Nq^2)$。在 $q$ 处，$L$ 的一般向量可写为
$C=qc,\ A=q\varepsilon c+q^2a,\ B=qb$；逐 $a,b,c$ 配对恰给 (CT23) 的三个对偶条件。在 $N$ 处只余 $N\mid A'$，在 $2$ 处为 $A',B',C'$ 整数，故没有隐藏指标。

判别模为
$$
 \mathscr D=L^\vee/L\simeq\mathbf Z/(2Nq^2),\quad
 s=(B\bmod2N,\ A-\varepsilon C\bmod q^2).
$$
若 $u\equiv1\pmod{4N}$、$u\varepsilon\equiv1\pmod{q^2}$，则
$$
                     Q(s)=\frac{u s^2}{4Nq^2}\pmod{\mathbf Z}.
\tag{CT24}
$$
$q$ 处使用恒等式
$\varepsilon(B^2-4AC)-(A-\varepsilon C)^2
 =\varepsilon B^2-(A+\varepsilon C)^2$；
$2N$ 处由 $N\mid A$ 直接核验。

令 $J_0=\left(\begin{smallmatrix}0&1\\\varepsilon&0\end{smallmatrix}\right)$。
第二标签为 $-\operatorname{tr}(XJ_0)/2$。若 $g$ 模 $q$ 属于实际 Cartan，则
$gJ_0g^{-1}=J_0+qU$。平方并取迹给
$\operatorname{tr}(J_0U)\equiv0\pmod q$；又 $X\bmod q$ 与 $J_0$ 共线，故第二标签模 $q^2$ 不变。这个证明允许任意 determinant。正规化子的另一陪集将此标签改负。$N$ 处上三角群保 $B\bmod2N$ 的本地根，实际 Fricke 将它改负。因此
$\Gamma_{\rm ns}(q)\cap\Gamma_0(N)$ 固定整个判别模，而
$n_q,W_N$ 分别只翻 $s_q,s_N$。两处的 adelic 代表在另一处取原 compact 群。

### 21.2. 实际整除子和有理性

对 $D<0$ 及 $s\in\mathscr D$，令 $Z(D,s)$ 为 (CT23) 中
$B^2-4AC=D$、标签为 $s$ 的全部向量轨道所给的正交 CM 点除子；保正、负向量两支。用真实 orbifold 重数，若有稳定子只除其阶 $2$ 或 $3$。设
$$
 Z^\circ(D,s)=[Z(D,s)-\deg Z(D,s)D_0],
\tag{CT25}
$$
其中 $D_0$ 是 §18 的原度一尖点零周期，分母 $q-1$ 素于 $p$。

这些完整无向除子在 $\mathbf Q$ 上定义。CM 的有限 idele 中央化子通过 Shimura 互反置换完整轨道；上面的全 determinant 检验保证两处标签均保留。复共轭由
$z\mapsto g\bar z$ 表示，可用 CRT 及 $\mathrm{SL}_2(\mathbf Z)$ 的模满性选 determinant 为 $-1$ 的整矩阵 $g$，使其在两处属于指定 compact 群。共轭的 $gXg^{-1}$ 标签不变，交换两种实方向。此处保的是全部轨道，适用于非本原向量。于是
$$
       Z^\circ(D,s)\in J(\mathbf Q)\otimes\mathbf Z_{(p)}.
\tag{CT26}
$$

当 $D$ 为与 $Nqp$ 互素的基本判别式，且 $s_N,s_q$ 都是单位时，$N$ 在 $K_D$ 分裂、$q$ 惰性。正向量给指定两处方向的完整 $\operatorname{Pic}(\mathcal O_{K_D})$ 父迹，负向量给两方向同时反向的共轭父迹。每个根模 $q$ 唯一提升为 (CT24) 所要求的模 $q^2$ 根。故在同一个 $p$ 整格中
$$
 Z^\circ(D,s)=
     \mathcal P_{q,K_D}+c\mathcal P_{q,K_D}
       =2\mathcal P_{q}^{\mathbf Q}.
\tag{CT27}
$$
这正是 [Kohen–Sirolli, Proposition 10.2](https://arxiv.org/pdf/1905.05048)
的正负二次型配对在两处标上的逐点版本；没有各自平均两处方向。
单位额外的 $D=-4$ 被 $q\equiv1\pmod4$ 排除，$D=-3$ 被
$389\equiv2\pmod3$ 排除，故此处没有额外单位次数。特别
$\delta_{\lambda_b}Z^\circ(D,s)=2\delta_{\lambda_b}\mathcal P_q^{\mathbf Q}$，
保原导出类及其完整父迹。

### 21.3. 先在整 Mordell–Weil 格中成级数，再施实际同源

[Borcherds, Theorem 4.5 与 Example 5.1](https://math.berkeley.edu/~reb/papers/gkz/gkz.pdf)
给这些真实 Heegner 除子的权 $3/2$ 模性。对本格的 compact 化可逐步用
[Kohen–Sirolli, Proposition 10.1 的证明](https://arxiv.org/pdf/1905.05048)：
$\Delta$ 的零极只在尖点，消去常数 Hodge 项；degree-zero 尖点差为挠。
Borcherds 的有限阶字符条件按其更正保留，取有理系数后才消其主除子关系。
因此所得级数在
$$
        (J(\mathbf Q)\otimes\mathbf Q)\otimes
             S_{3/2}(\rho_L^\vee)
$$
中。此处也使用同一原证明中所引 McGraw 的有理基定理。
不从含 $p$ 因子的全标覆盖取平均。

令 $e$ 为 §20 的真实双负、原剩余 Hecke 整幂等元，置
$$
                  A=e\bigl(J(\mathbf Q)\otimes\mathbf Z_p\bigr).
$$
$eJ[p]$ 的所有 Galois 组成因子都是原绝对不可约 $E[p]$，所以它没有有理不变量，$A$ 因而为有限自由 $\mathbf Z_p$ 格。尖点差的挠在 $A$ 中为零。因此在此格中严格有
$$
 eZ^\circ(D,s^q)=-eZ^\circ(D,s),\qquad
 eZ^\circ(D,s^N)=-eZ^\circ(D,s),
\tag{CT28}
$$
其中上标分别翻一处标签；并非只有模 $p$ 的符号。

取 $S_{\rm int}$ 为该权、该 Weil 型中所有 Fourier 系数均在
$\mathbf Z_p$ 的形式格。它有限自由且满秩：有理形式基的有界分母给下格，有限多个独立 Fourier 坐标给上格。也可直接从素于 $p$ 的 full-level 整模型取得同一格。由 (CT26)，在 $A$ 的任一整基下，每个级数坐标的全部系数本来都整，故
$$
 \mathcal H=
   \sum_{D<0,s}eZ^\circ(D,s)\,
       Q^{-D/(4Nq^2)}\mathbf e_s
       \in A\otimes_{\mathbf Z_p}S_{\rm int}.
\tag{CT29}
$$
这里的 $Q=e^{2\pi i\tau}$ 是 Fourier 参数，与二次型 $Q(X)$ 由上下文区分。

最后，(CT10) 在 $J(\mathbf Q)\otimes\mathbf Z_p$ 上连续延伸，给真实有限像
$C_b=\delta_{\lambda_b}A\subset H^1(\mathbf Q,E[M])$。把 (CT29) 沿
$A\to C_b$ 推前，得到 $S_{\rm int}\otimes C_b$ 中的整级数，其每个系数逐字就是
$\delta_{\lambda_b}eZ^\circ(D,s)$。这是先在自由整格中构造再映有限同源商；
没有将 $\operatorname{Pic}\otimes\mathbf Q$ 直接张量到 $p$ 挠群。
原母在这个有限商中是否非零，仍须独立证明。

## 22. 原通常坏迫整个整 Heegner 级数消失

继续 §21。假定原通常 $\Sha(E/\mathbf Q)[p^\infty]$ 无限。证明对每个原允许的 $q\equiv1\pmod4$、每层 $M=p^b$ 及全部 $D<0,s$，
$$
               \delta_{\lambda_b}eZ^\circ(D,s)=0.
\tag{CT30}
$$
这里包括 $p\mid D$ 和 $q$ 非本原标签。对这些新父点没有套用要求 $p\nmid D$ 的 Zhang 定理；它们由同一个整级数的饱和检测取得。

### 22.1. 先付所有 $p$ 不分歧、$q$ 本原系数

若 $D$ 为与 $pNq$ 互素的基本判别式，$s_N,s_q$ 均为单位，(CT7)、(CT12)、(CT27) 已给该系数为零。推广到所有
$$
                         p\nmid D,\qquad q\nmid s_q
\tag{CT31}
$$
无需任何类数除法。

先把 $(A,B,C)$ 按真实公因子分层。因两个标签本原，公因子与 $Nq$ 互素；(CT31) 又使其素于 $p$。每层 primitive 二次型对应某个真阶
$\mathcal O_c\subset K_D$，$(c,pNq)=1$。以 $\sqrt{D_K}$ 归一两处方向，令 $P_c$ 为该方向的完整父类群和，导子增大时同步乘两标签。对 $\ell\nmid Nq$ 的全部真实 $\ell$ 同源，
$$
 \begin{aligned}
 P_{\ell c}
   &=(T_\ell-1-\chi_{K_D}(\ell))P_c
                      &&(\ell\nmid c),\\
 P_{\ell c}
   &=T_\ell P_c-[H_c:H_{c/\ell}]P_{c/\ell}
                      &&(\ell\mid c).
 \end{aligned}
\tag{CT32}
$$
第一式的 $1+\chi(\ell)$ 条水平支只置换完整父类群，其余每个下降父出现一次；第二式的唯一向上支对每个旧父出现真实域次数次，其余仍为全部下降父。故式中只有整乘子。此计数也包括 $\ell=2$ 和 $\ell\mid D_K$；两个额外单位域已在 §21 排除。degree 及尖点项施 $e$ 后为零。由
$\theta_bT_\ell=a_\ell(E)\theta_b$，(CT32) 逐导子保持同源 Kummer 像为零。再对所有公因子相加即得 (CT31) 的零。

若 $s_N=0\bmod N$，翻 $N$ 标签不变，而 (CT28) 为负；因 $p$ 奇，原整格系数本身为零。所以此例也已纳入 (CT31)。

### 22.2. 保同一 Weil 型的模 $p$ 检测

先证明一个独立的整形式引理。令
$g\in S_{\rm int}$ 为权 $3/2$、型 $\rho_L^\vee$ 的形式，且在 $q$ 标签上为奇。若满足 (CT31) 的每个系数均在 $p\mathbf Z_p$，则
$$
                              g\in pS_{\rm int}.
\tag{CT33}
$$

令 $\partial=Q\,d/dQ$。不能直接把特征零导数称为同型模形式。这里用全 level 的 normalized $E_{p-1}\equiv1\pmod p$：对权 $k$ 的同型形式，以
$$
       \mathcal D_k(g)
         =-\frac{[g,E_{p-1}]_1}{p-1},\qquad
       [g,E_{p-1}]_1
         =k g\,\partial E_{p-1}-(p-1)E_{p-1}\partial g.
$$
这是同一 Weil 型、权 $k+p+1$ 的真正整形式，模 $p$ 恰为 $\partial g$。
分母只有 $2$ 及 $p-1$。迭代 $p-1$ 次后，取得真实同型形式的归约
$$
                           G=\partial^{p-1}g\bmod p.
$$
Fourier 指数的分母为 $4Nq^2$，素于 $p$；因此 $G$ 杀掉 $p\mid D$ 的项，保留其余项。假设遂使 $G$ 在 $q$ 标签上仅支撑
$$
                     I=q\mathbf Z/q^2\mathbf Z.
\tag{CT34}
$$

须把这项系数消失合法传到另一个 cusp。根据
[Bruinier–Stein, §2, (2.3)–(2.8)](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/bruinier/publikationen/weil5.pdf)，
各坐标的平方是 tame principal level $4Nq^2$ 的整数权标量形式；Weil 矩阵的根单位及所有分母在 $p$ 处都是单位，所以全部 cusp 展开均整。固定一个几何连通的 full-level 特纤维，q 展开原理使在一个 cusp 为零的坐标平方全局为零。在剩余系数域中平方零即自身零，因此
$\rho_L^\vee(S)G$ 同样只支撑 $I$。

$q$ 部分的 $S$ 矩阵是非退化加法 Fourier 变换，且
$I=I^\perp$。对一个向量，若它与其 Fourier 变换都支撑 $I$，Fourier 反演即使它在 $I$ 的平移下不变，故在 $I$ 上常值。$2N$ 部分的独立 Fourier 矩阵可逆，可逐该部分解开后应用同一结论。另一方面 $q$ 标签的反号作用仍使 $G$ 为奇，$p\ne2$，所以这个常值只能为零。得到 $G=0$。

于是 $g$ 每个坐标模 $p$ 只含 $p$ 倍指数。其平方为权 $3$ 的 tame scalar 形式，Katz 算子 $\Theta$ 杀它。
[Katz, A result on modular forms in characteristic p, §II, Corollary (3)](https://web.math.princeton.edu/~nmk/old/modformcharp.pdf)
在任意素于 $p$ 的 full level 上说明：权 $1\le k\le p-2$ 的 holomorphic 形式中 $\Theta$ 单射。此处 $k=3$、$p>389$，故各坐标平方为零，各坐标也为零。按 $S_{\rm int}$ 的定义，$g/p$ 仍在同一整格，证明 (CT33)。

此处只在一个剩余域上用“平方零推出零”，没有对非约化的 $\mathbf Z/p^b$ 环使用这一断言。

### 22.3. 饱和到全部 $p^b$，并回到真实有限同源商

由 (CT33) 对 $g/p$ 反复应用，若 (CT31) 的全部系数在 $p^a\mathbf Z_p$，则
$$
                              g\in p^aS_{\rm int}.
\tag{CT35}
$$
每次仍是同一特征零形式空间、同一 Weil 型及同一整奇性，不调用模 $p^a$ 的 Katz 定理。

现在取任意加性角色
$\chi:C_b=\delta_{\lambda_b}A\to\mathbf Z/p^a$。因为 $A$ 自由，复合
$A\to C_b\to\mathbf Z/p^a$ 可按一组整基提升为 $\widetilde\chi:A\to\mathbf Z_p$。
施于 (CT29) 得真正的整形式
$g=\widetilde\chi(\mathcal H)$。在 $A$ 中已成立的 (CT28) 保其 $q$ 奇性；
§22.1 的原坏零使其 (CT31) 系数全部在 $p^a$ 中。(CT35) 因而使全部系数都在 $p^a$ 中。所有有限角色分离 $C_b$ 的点，所以得到 (CT30)。

这一结论提供了原通常坏对真实 $p$ 分歧 CM 父的额外必要零。它没有证明 (CT29) 在有限同源商中非零。下一步仍须在同一原曲线、同一标记、同一 $\lambda_b$ 上找到实际非零系数；这些新父不能仅由形式的非零微分或另一空间的非零形式代替。


## 23. 在 p 分歧的真实 CM 域上，原双导数仍由通常坏条件杀掉

**已证明。** 本节始终固定 $E=389a1$、$N=389$ 及以无穷尖点为零的原参数化
$\phi:X_0(N)\to E$。取充分大的 $p\equiv3\pmod4$，使 $K=\mathbf Q(\sqrt{-p})$ 中
$N$ 分裂、$\rho_{E,p^2}$ 满，并且 $E$ 在 $p$ 普通且
$a_p(E)\not\equiv\pm1\pmod p$。令 $V=E[p]$。本节证明
$$
 \dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\ge3
 \quad\Longrightarrow\quad
 c(qr)=0
 \quad\Longrightarrow\quad P(qr)\in pE(H_{qr})
\tag{CR1}
$$
对每一对不同的好惰性 Kolyvagin 素 $q,r$ 成立。这里
$p\mid q+1,a_q,r+1,a_r$，$H_n$ 是实际导子 $n$ 的环类域，
$P(n)$ 和 $c(n)$ 是下文保完整父迹的原点及原类。通常全
$\Sha[p^\infty]$ 无限时，原秩二曲线当然满足左端条件。
不把 $p\nmid D_K$ 的定理直接套给本节的 $D_K=-p$。

### 23.1. 原完整点、唯一下降和 p 处条件

对平方自由允许导子 $n$，有实际环类群正合列
$$
 1\longrightarrow G_n^0=\prod_{s\mid n}T_s
 \longrightarrow G_n=\operatorname{Pic}(\mathcal O_n)
 \longrightarrow\operatorname{Pic}(\mathcal O_K)\longrightarrow1,
 \qquad T_s=\mathbf F_{s^2}^{\times}/\mathbf F_s^\times .
$$
固定实际生成元 $\tau_s$，令
$$
 D_s=\sum_{j=1}^{s}j\tau_s^j,\qquad
 P(n)=\sum_{a\in S_n}a\prod_{s\mid n}D_s\,\phi(y_n)\in E(H_n),
\tag{CR2}
$$
$S_n$ 是所有最大阶父类的完整代表集，$y_n$ 是固定 $N$ 取向的真 CM 点。
原范数关系及群环恒等式是
$$
 \operatorname{Tr}_{s}\phi(y_n)=a_s\phi(y_{n/s}),\qquad
 (\tau_s-1)D_s=(s+1)-\operatorname{Tr}_{s}.
\tag{CR3}
$$
故 $\prod D_s\phi(y_n)$ 模 $p$ 在每个 $T_s$ 下不变。
任意 $G_n$ 元只把 $S_n$ 换成另一套完整父代表，代表差由同一个
$G_n^0$ 的作用产生；于是 $P(n)\bmod p$ 在全 $G_n$ 下不变。

$K$ 是 $\mathbf Q(\mu_p)$ 的二次子域，而
$$
 \operatorname{Gal}(\mathbf Q(V)/K)
   =\{g\in\mathrm{GL}_2(\mathbf F_p):
                (\det g/p)=1\}
$$
含 $\mathrm{SL}_2(\mathbf F_p)$ 及 $-I$。环类扩张阿贝尔，
而 $p>3$ 时 $\mathrm{SL}_2(\mathbf F_p)$ 完美，故
$E(H_n)[p]=0$。膨胀限制因此把 $\kappa_p(P(n))$ 唯一下降为
$c(n)\in H^1(K,V)$。这里唯一的是下降类；在代数闭包选取的
$p$ 除点本身不唯一。

复共轭在环类群上取逆，原 Fricke 作用为 $-1$；
尖点差的像为零。由 (CR3) 取逆，每个 $D_s$ 模 $p$ 再贡献一个
负号，得到
$$
                 c(n)^c=(-1)^{1+\nu(n)}c(n).
\tag{CR4}
$$
这是原完整 Heegner 类的符号计算；见 W. Zhang,
*Selmer groups and the indivisibility of Heegner points* (2014),
[§3.7, (3.20)–(3.24)](https://math.mit.edu/~wz2113/math/online/Kconj.pdf)。
本节下面直接补上其分歧 $p$ 的局部论证。

设 $\pi=\sqrt{-p}$。素于 $n$ 的可逆理想
$\mathfrak p_n=(\pi)\mathcal O_K\cap\mathcal O_n$ 满足
$\mathfrak p_n^2=(p)\mathcal O_n$；这是素于导子的理想扩缩双射。
因此 $p$ 在 **全环类群** $G_n$ 的 Frobenius 阶至多二，
$H_{n,w}/K_p$ 未分歧且次数至多二。限制后的 $c(n)_p$ 为真实
Kummer 类，再用 corestriction 和次数的模 $p$ 逆，知
$c(n)_p$ 属于完整有限 Kummer 条件。

在 $v\nmid npN$，良约化和未分歧环类扩张给未分歧条件。
在 $N$，原曲是分裂 $I_1$，$p>N+1$ 使 $H^0(K_v,V)=0$；
局部对偶和 Euler 特征给 $H^1(K_v,V)=0$。故本节只容许
$n$ 的素因子处改变条件。未要求这些素因子处已经有一套
$p\nmid D_K$ 的横截定理。

### 23.2. 同时检测正负两类的真实辅助素

反设 $z=c(qr)\ne0$。由 (CR4)，$z$ 属于负号。
$\operatorname{Sel}_p(E/K)^+$ 与原有理 Selmer 群相同。
每个惰性 $q,r$ 的正有限槽至多一维，所以可选非零
$$
 u\in\operatorname{Sel}_p(E/K)^+,\qquad
                   \operatorname{loc}_q u=\operatorname{loc}_r u=0.
\tag{CR5}
$$
置 $M=\mathbf Q(V)$。中央元 $-I$ 在 $V$ 上为负，Sah 引理给
$H^1(\operatorname{Gal}(M/K),V)=0$。因此 $u,z$ 的限制都是非零
等变同态；若线性相关，下降后会使相反共轭符号的两类相关，矛盾。
两个非零像各为整个 $V$。绝对不可约性及
$\operatorname{End}_{G_K}(V)=\mathbf F_p$ 表明它们的联合像为
$V\oplus V$：否则子直积只能是一个标量图像。

这两个核的合扩张在 $\mathbf Q$ 上正规。它与
$\mathbf Q(E[p^2])/M$ 无非平凡交：后者的共轭模是
$\operatorname{ad}V$ 的子商，$-I$ 作用恒等；前者两个 $V$ 上
$-I$ 为负，不存在共同非零子商。故可同时规定两类的值和真正
$p^2$ 层 Frobenius。

取真复共轭 $c$，其模 $p$ 矩阵为 $C=\operatorname{diag}(1,-1)$。
在两类核扩张中选 $h\in G_M$；对 $\gamma=hc$，
$$
 u(\gamma^2)=(1+C)u(h),\qquad
 z(\gamma^2)=(1-C)z(h).
$$
联合像满，故可使二者都非零；同时规定 $\gamma$ 在 $E[p^2]$ 上为
$\operatorname{diag}(1+p,-1-p)$。Chebotarev 给新的好素数
$\ell\nmid npN$ 实现这个共轭类。于是
$$
 a_\ell\equiv0,\qquad \ell+1\equiv-2p\pmod{p^2},
 \qquad F_\ell^2-1\equiv2pI\pmod{p^2},
\tag{CR6}
$$
且 $\ell$ 在 $K$ 惰性，$u_\ell,z_\ell$ 的有限槽都非零。

### 23.3. 不借分歧版本定理的有限—奇异计算

令 $n=qr$、$P=P(n)$。有理主理想 $(\ell)$ 使惰性 $\ell$
在 $H_n/K$ 完全分裂，而 $H_{n\ell}/H_n$ 在 $\ell$ 全分歧，
惯性阶为 $\ell+1$。取保留所有父代表与 $D_qD_r$、仅去掉
$D_\ell$ 的实际点 $Q$，则
$$
 \operatorname{Tr}Q=a_\ell P,\qquad
                         \overline Q=F_\ell\overline P.
\tag{CR7}
$$
第二式是原惰性 $\ell$ 同源在特殊纤维为 Frobenius，逐父相加所得。

选任意 $pR=D_\ell Q$，令 $\sigma$ 为映至 $\tau_\ell$ 的惯性元。
由 (CR3)，下降类在 $\sigma$ 上的代表为
$$
 (\sigma-1)R-\frac{\ell+1}{p}Q+\frac{a_\ell}{p}P.
\tag{CR8}
$$
整校正点由 (CR3) 给出。惯性在代数闭剩余域上平凡，
所以 $(\sigma-1)R$ 的约化为零；此处没有假定 $R$ 有理或唯一。

(CR6) 使 $E(\mathbf F_{\ell^2})[p^\infty]=E[p]$：
两个 $p$ 进 elementary divisor 的赋值都恰一。
因此有限 Kummer 类 $z_\ell\ne0$ 等价于
$\overline P$ 的 $p$ 初级分量非零。把 (CR6)、(CR7) 代入
(CR8)，奇异值严格为
$$
                        2F_\ell(\overline P)_p\ne0.
\tag{CR9}
$$
由 (CR4)，$c(qr\ell)$ 属于正号。局部 Tate 配对在正有限线和
正奇异线之间完美，故 (CR5) 的 $u_\ell$ 与 (CR9) 配对非零。
在 $q,r$，$u$ 严格为零；其余处两类都有限且有限条件自正交。
全局互反遂给矛盾。于是 $c(qr)=0$；限制到 $H_{qr}$ 再用
Kummer 单射，即得 (CR1) 的实际全域点可除性，发生在取局部迹之前。

本节只证明原坏条件杀这些指定双导数。它对其它满足输入的曲线也有
同样形式，不能由参数化非零或局部函数非恒推得某个双导数非零；
下一节须保完整父迹去读取原指定周期。

## 24. 分歧反迹、原权二 CM 字典及全周期的二阶赋值

**已证明。** 保持 §23 的固定曲线、实际点、$p,K,q,r$ 和全部取向。
本节把其全域可除性转成一个完整代数 CM 周期的估价条件，
不把局部非恒性或特征零非零当作最小赋值非零。

### 24.1. 真全环类群的双对数

令 $h=h_K$。Minkowski 的理想代表界和初等理想计数给
$h\ll\sqrt p\log p$，故充分大时 $h<p$。
每个 $T_s$ 的实际指数 $\operatorname{ind}_s$ 唯一延拓为
$$
 \ell_s:G_n\longrightarrow\mathbf F_p,\qquad
 \ell_s(a)=h^{-1}\operatorname{ind}_s(a^h),\quad n=qr .
\tag{CS1}
$$
定义保全部 $G_n$ 元的实际点
$$
              T_{qr}=\sum_{a\in G_n}\ell_q(a)\ell_r(a)\phi(y_n^a)
                         \pmod {pE(H_n)}.
\tag{CS2}
$$
取任意整数代表不会改变该点模 $p$。

在每个父代表 $b$ 上，(CR2) 的权为
$(\ell_q(a)-\ell_q(b))(\ell_r(a)-\ell_r(b))$。
它与 (CS2) 的权之差的每一项，至少在一轴无权。
沿这一轴取 **全部** $T_s$ 迹，(CR3) 给因子 $a_s\equiv0\pmod p$。
所以
$$
                 T_{qr}\equiv P(qr)\pmod {pE(H_n)}.
\tag{CS3}
$$
由 §23，通常坏条件给 $T_{qr}\in pE(H_n)$，而非只给某个
局部总和可除。

### 24.2. 反迹消掉公共锚，留下原 f 的一阶值

令 $\pi=\sqrt{-p}$、$F_0=\mathbf Q_{p^2}$、$F=F_0(\pi)$，
$\sigma\in\operatorname{Gal}(F/F_0)$ 为非平凡元，$\sigma\pi=-\pi$。
§23 的真实局部度界把全部 CM 父子点放在这个固定 $F$ 中。
原普通条件给
$$
                 \#E(\mathbf F_{p^2})=(p+1)^2-a_p(E)^2\in\mathbf Z_p^\times .
$$
因此从任意点延拓的原形式对数满足
$\log_E E(F)\subset\pi\mathcal O_F$。由 (CS3)，
$$
       \frac{\log_E T_{qr}-\sigma\log_E T_{qr}}{2\pi}
                                      \equiv0\pmod\pi .
\tag{CS4}
$$

对某个 CM 点 $y$，令 $C$ 为其超奇异约化，保其原 $N$ 线。
虽然源曲线的全局阶为 $\mathcal O_n$，在 $p$ 可除群上仍有真实整作用
$$
                   x=n^{-1}\iota(n\pi),\qquad x^2=-p.
$$
所选 Hodge 特征值为 $\pi$。在辛基 $e_1,e_2$ 中，$e_1$
张 Hodge 线；模 $p$ 的 $x$ 是非零秩一幂零算子，核、像都为该线。
写 $xe_2=B e_1$，其中 $B\ne0$。张量
$$
                         D_x=B e_1^{\otimes2}\in\omega_C^{\otimes2}
\tag{CS5}
$$
与辛基无关：$e'_1=u e_1$ 时 $B'=B/u^2$。

这里只需要平方零增厚。原 CM 的 $p$ 可除群是
$\mathcal O_{K_p}$ 高一形式模，存在于 $K_p$ 的最大未分歧扩张上的
规范提升。依据 B. Gross, *On canonical and quasi-canonical liftings*
(1986), [Proposition 2.1、§3](https://archive.mpim-bonn.mpg.de/id/eprint/3578/1/preprint_1985_30.pdf)
（合订预印本最后一篇）；明确的基环及唯一性亦见
S. Wewers, *Canonical and quasi-canonical liftings* (2007),
[§1.3, Definition 1.2](https://smf.emath.fr/system/files/filepdf/AST_2007__312__R1_67-86.pdf)。
这里没有附加分歧次数。

在同一晶体基中，模 $\pi^2$ 的 Hodge 线可写为
$e_1+t e_2$。$x$ 的两个特征值 $\pm\pi$ 给
$$
                         t_\pm=\pm\pi/B\pmod{\pi^2}.
$$
任何共同的未分歧基点偏移在两式相减时消失。固定
Kodaira–Spencer 的全局符号使 $dt=\operatorname{KS}(e_1^2)$，
置 $f_\phi=\operatorname{KS}^{-1}(\phi^*\omega_E)$，即同一原权二形式。
对数的一阶 Taylor 式遂给
$$
 \frac{\log_E\phi(y)-\sigma\log_E\phi(y)}{2\pi}\bmod\pi
                         =\frac{f_\phi(C,L)}{D_x}.
\tag{CS6}
$$
可先在素于 $p$ 的细模上计算；两边对比例自同构不变，所以式子
下降到原粗 CM 点。于是 (CS4) 精确为
$$
 \boxed{\displaystyle
       \sum_{a\in G_n}\ell_q(a)\ell_r(a)
                      \frac{f_\phi(C_a,L_a)}{D_{x_a}}=0 .}
\tag{CS7}
$$
公共锚和二阶导数均已消掉；没有挑一个超奇异顶点代替全和。

### 24.3. 特征零的真实代数周期及代表独立性

固定 $\overline{\mathbf Q}\hookrightarrow\overline{\mathbf Q}_p$。
对素于 $p$ 的分式理想 $\mathfrak a$，写 $\mathfrak a^h=(z)$，
定义 $\Xi(\mathfrak a)$ 为
$$
       \Xi(\mathfrak a)^h=z/\bar z,\qquad
                         \Xi(\mathfrak a)\in1+\pi\mathcal O_{K_p}.
\tag{CS8}
$$
$h$ 为 $p$ 单位，且 $z/\bar z\equiv1\pmod\pi$，故 Hensel 唯一性
给存在、乘法性和
$\Xi((w))=w/\bar w$。单位 $\{\pm1\}$ 不改变比值。
这些值落在固定有限个父代表的 $h$ 次根生成的数域中；这是实际
无限型 $(1,-1)$ 的代数 Hecke 角。需要在 $\mathfrak p=(\pi)$
延拓时取 $\Xi(\mathfrak p)=-1$；以下仍只用素于 $p$ 的理想。

取最大阶父 $C_*$、同一 $N$ 取向及 $p$ 整且约化非零的代数微分
$\omega_*$。对每个素于 $pNqr$ 的父代表 $\mathfrak a$，令
$\beta_{\mathfrak a}:C_*\to C_{\mathfrak a}$ 为实际理想同源，
$d=N\mathfrak a$。再遍历全部 $q$、$r$ 循环线，令
$\eta:C_{\mathfrak a}\to C_{\mathfrak a,L}$ 为度 $n=qr$ 的复合。
这恰有 $h(q+1)(r+1)$ 个原环类终点。定义
$$
 \Phi_n(a)=\Xi(\mathfrak a)^{-1}
        \frac{(\eta\beta_{\mathfrak a})^*
                    f_\phi(C_{\mathfrak a,L})}
                    {nd\,\omega_*^{\otimes2}} .
\tag{CS9}
$$
父代表换为 $(w)\mathfrak a$ 并按实际同源输送线时，
分子乘 $w^2$，范数乘 $w\bar w$，$\Xi$ 乘 $w/\bar w$；
三项精确抵消。因此 (CS9) 是全 $G_n$ 上的真实代数值。
所有度数素于 $p$、微分非零、$\Xi\equiv1$，给所选 $p$ 位的整性。

对素于 $p$、度 $m$ 的实际 CM 同源 $\alpha$，若
$\alpha^*e'_1=u e_1$，极化给
$\alpha^*e'_2=(m/u)e_2+\cdots$。由 $x\alpha^*=\alpha^*x'$，
有 $B'=mB/u^2$，从而
$$
                    \alpha^*D_{x'}=mD_x .
\tag{CS10}
$$
故所有父子共同满足
$$
 \overline{\Phi_n(a)}
      =\frac{D_{x_*}}{\bar\omega_*^{\otimes2}}\,
                         \frac{f_\phi(C_a,L_a)}{D_{x_a}},
\tag{CS11}
$$
前面的因子是同一个非零单位。它不是随父点任择的框。

### 24.4. 全 primitive 双角色的准确首二阶

令 $t=\zeta_p-1$、$\chi_s(a)=\zeta_p^{\ell_s(a)}$，并置
$$
                   \mathcal P_n(\chi)=\sum_{a\in G_n}\Phi_n(a)\chi(a).
\tag{CS12}
$$
这些是含全部父类的原周期；$\chi_q\chi_r$ 在两轴都本原。
删除一个轴时，全部惰性邻线都是真实升导子线，且权二 Hecke 规范为
$$
                         s^{-1}\sum_\alpha\alpha^* f_\phi=a_s f_\phi .
$$
(CS9) 已保这个 $s^{-1}$。另一轴角色从父层膨胀，所以
$\mathcal P_n(\chi_q)$、$\mathcal P_n(\chi_r)$ 和
$\mathcal P_n(1)$ 均为 $p$ 的整倍数。另一方面，
$$
 \begin{aligned}
 t^{-2}\bigl(&\mathcal P_n(\chi_q\chi_r)
      -\mathcal P_n(\chi_q)-\mathcal P_n(\chi_r)+\mathcal P_n(1)\bigr)\\
       &=\sum_a\Phi_n(a)\,
             \frac{\chi_q(a)-1}{t}\,\frac{\chi_r(a)-1}{t}
 \end{aligned}
\tag{CS13}
$$
逐项整，约化正是 (CS7) 乘 (CS11) 的共同单位。

估价始终在所选研究 $p$ 位，规范为 $v_t(t)=1$；
$v_t(p)=p-1>2$，$v_t(\pi)=(p-1)/2$。故
$$
 \boxed{\quad
  \text{原通常全 }\Sha[p^\infty]\text{ 无限}
      \ \Longrightarrow\
           v_t\bigl(\mathcal P_{qr}(\chi_q\chi_r)\bigr)>2 .
       \quad}
\tag{CS14}
$$
无坏条件时同一完整差商仅给 $v_t\ge2$。
要用此式完成主目标，仍须在无穷个研究 $p$ 上找到真实 $q,r$
使指定全周期赋值恰二。本节没有付这个非零门，
也未把传统中央 $L$ 值公式中的分歧因子或 Gauss 因子预设为单位。

## 25. 同一分歧双导数的全部 p 幂层

**已证明。** 保持 §§23–24 的原 $K=\mathbf Q(\sqrt{-p})$，
并取原满 $p$ 进像的研究素 $p$。
若原通常 $p^\infty$-Selmer 余秩至少三，则对任意 $b\ge1$ 及
$p^b\mid q+1,a_q,r+1,a_r$ 的两不同好惰性素，
$$
 c_b(qr)=0\in H^1(K,E[p^b]),\qquad
              P_b(qr)\in p^bE(H_{qr}).
\tag{CT1}
$$
$q,r$ 可随 $b$ 改变。这里不从各层不同周期的整除性推出一个固定
周期趋于零。

令 $V_j=E[p^j]$。环类域上的 $V_j$ 不变量仍为零。
(CR2)、(CR3) 原样以 $p^b$ 代 $p$，给全域唯一下降及相同共轭号。
$p$ 处的实际局部度仍至多二，因此每层都在完整有限条件中。
其它旧位的同一局部论证亦逐层成立。

### 25.1. 保原满阶正类，不假定有限系数 H¹ 自由

原通常 Selmer 最大可除子群的正号部分含
$(\mathbf Q_p/\mathbf Z_p)^3$。其 $p^b$ 挠通过真正有限系数
Kummer 图给一个自由 $(\mathbf Z/p^b)^3$ 子模。
在 $q,r$ 各自的正有限槽都是循环自由 $\mathbf Z/p^b$ 模：
Frobenius 特征多项式模 $p^b$ 为 $X^2-1$，两根差为单位。
对这两个实际限制映射作整 Smith 变换，得到满阶
$$
 u\in\operatorname{Sel}_{p^b}(E/K)^+,\qquad
 \operatorname{ord}(u)=p^b,\qquad u_q=u_r=0.
\tag{CT2}
$$
无需从一个已经不本原的严格向量开始。

反设 $z=c_b(qr)\ne0$，其阶为 $p^j$。准确系数列
$$
 0\longrightarrow V_j\longrightarrow V_b
       \longrightarrow V_{b-j}\longrightarrow0
$$
及各层 $H^0=0$，表明 $z$ 唯一来自同阶的
$z'\in H^1(K,V_j)$。确实，$p^j:V_b\to V_b$
经 $V_{b-j}$ 分解，后一个嵌入在 $H^1$ 上单射，故
$p^jz=0$ 先使其商像零，再用正合性取回 $z'$。

而 $z'\bmod p\ne0$。由
$0\to V_{j-1}\to V_j\to V_1\to0$，
约化的核来自指数至多 $p^{j-1}$ 的
$H^1(K,V_{j-1})$；满阶 $p^j$ 元不能落在其中。
此论证允许 $H^2$ 的有限层项，未假定 $H^1(K,V_j)$ 自由。
同理 $u\bmod p\ne0$；两类的正负号相反。

### 25.2. 真实高层 Chebotarev 和整配对

照 §23 的 Sah、子直积论证，两条剩余类可同时在新惰性素
$\ell$ 被非零检测。还可规定真正高层矩阵
$$
       F_\ell\equiv
           \operatorname{diag}(1+p^b,-1-p^b)\pmod {p^{b+1}}.
\tag{CT3}
$$
其相容性不只是一句独立性假设：
$\mathbf Q(E[p^{b+1}])/\mathbf Q(E[p])$ 的连续合同层都属于
$\operatorname{ad}V_1$ 的子商，中央 $-I$ 共轭作用恒等；
两条剩余 Kummer 核的 $V_1$ 上它作用为负，所以无共同非零
简单子商。两扩张的指定作用因此可以一起实现。

(CR6) 的准确高层式为
$$
 a_\ell\equiv0,\quad \ell+1\equiv-2p^b\pmod {p^{b+1}},
 \qquad F_\ell^2-1\equiv2p^b I\pmod {p^{b+1}}.
$$
所以 $E(\mathbf F_{\ell^2})[p^\infty]=V_b$。
$u_\ell$ 的有限值满阶 $p^b$，$z_\ell$ 的有限值阶为 $p^j$：
前者由其非零约化，后者由 $z'$ 的非零约化及实际嵌入
$V_j\hookrightarrow V_b$ 得到。

在原全部父点上作 (CR7)–(CR8) 的相同计算，以 $p^b$ 为除数。
奇异值是
$$
 \left(\frac{a_\ell}{p^b}
       -\frac{\ell+1}{p^b}F_\ell\right)(\overline P_b)_p.
\tag{CT4}
$$
括号模 $p$ 为 $2F_\ell$，是单位算子；故此奇异值仍恰有阶
$p^j$。正有限线与正奇异线的整 Tate 配对完美；
满阶元与非零 $p^j$ 阶元配对不能为零。
$q,r$ 处由 (CT2) 为零，全部其它处有限条件自正交，
全局互反矛盾。这证明 (CT1)。

最后，$p\nmid h_K$ 使 (CS1) 唯一延拓到
$\ell_s:G_n\to\mathbf Z/p^b$。
(CS3) 的每个父代表偏移仍经真实 $a_q$ 或 $a_r$ 范数消掉，
所以同样得到
$$
       \sum_{a\in G_n}\ell_q(a)\ell_r(a)\phi(y_n^a)
                                         \in p^bE(H_n).
\tag{CT5}
$$
因此真分歧反迹可在各层读取更高精度；仍必须计算其全部 Taylor
项及真实同源因子，不能手动给 §24 的矩多乘一个 Hasse 或属角色。
