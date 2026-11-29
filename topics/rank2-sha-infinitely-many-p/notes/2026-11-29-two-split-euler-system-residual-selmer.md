# 两个分裂辅助素数给出的原整 Euler 系统与通常剩余 Selmer 界

会话：Astra-rank2-Sha-0b097461-20261127。日期：2026-11-29。

**已证明的是条件桥。** §8已补齐下述原源的整范数与上层未分歧输入；对一次固定整构造所得的原底类 $\kappa_1$，
\[
 \overline\kappa_1\ne0
 \ \Longrightarrow\
 \dim_{\mathbf F_p}\operatorname{Sel}_0(\mathbf Q,E[p])\le1
 \ \Longrightarrow\
 \Sha(E/\mathbf Q)[p^\infty]=0,
 \qquad E=389a1.
 \tag{S0}
\]
$\operatorname{Sel}_0$ 是**通常**剩余 Selmer 群再加 $p$ 处定位为零。
这里没有证明 $\overline\kappa_1\ne0$ 对任何指定 $p$ 或无穷多个 $p$ 成立。
下文只用原系统的四层 $1,q,t,qt$；不以有理系数的 Selmer 维数一替代有限系数结论。

**源端点核对与补齐（2026-11-29）。** 原文 §3.2 的严格三角条件确实排除本处等号；18:31 的更正记录保留于 log。现在 §8 直接证明端点的整构造、完整退化/norm 与上层未分歧性，因此 §§2–7 可以应用于这一真正原系统。原始完整底类在后续核验中被证明模p为零，见上方链接。

**后续核验（2026-11-29）：原底的非零入口已关闭。** [共同p标记与完整CM轨证明](2026-11-29-common-p-marking-and-original-base-vanishing.md)在本节相同假设下证明原\(\overline\kappa_1=0\)。下面的条件桥及原整norm仍成立；不能再将这个特定底类列为待证明的非零输入。后续改用保留真实p次环类方向的原导数。

## 1. 固定曲线、真正整格和原系统

取 $K=\mathbf Q(\sqrt{-43})$，类数一，单位 $\{\pm1\}$。
类数可直接由 Minkowski 界小于 5 验证：2、3 惰性，范数 4 的理想为主理想 $(2)$。
389 在 $K$ 惰性，因为 $(-43/389)=(2/43)=-1$。

取 $p\ge11$，满足：

- $p\equiv3\bmod4$，在 $K$ 惰性，且 $E$ 在 $p$ 普通；
- $a_p(E)\not\equiv\pm1\bmod p$，剩余像包含 $\operatorname{SL}_2(\mathbf F_p)$；
- $p\nmid2\cdot3\cdot43\cdot389(389^2-1)$，并排除固定 level 389 的有限同余素。

最后一项的同余例外是固定权二空间内，$E$ 与其余特征系的同余素；由每对不同特征系选一个不相等的好 Hecke 特征值并取差的代数范数，确为有限集合。

令 $h=(p-1)/2$、$j=(p+1)/2$。$E$ 的普通 Hida 局部代数在此为 $\Lambda=\mathbf Z_p[[T_{\rm wt}]]$：
权二平凡 nebentype 特化中，$p$-new 的 $U_p=\pm1$ 被上述条件排除；固定 level 389 的其余形式被有限同余例外排除；剩下的正是 $E$ 的唯一单位根稳定化，系数环为 $\mathbf Z_p$。整控制定理及 $\Lambda$-有限自由性遂给该局部代数秩一，含幺映射 $\Lambda\to\mathbb T^{\rm ord}_{\mathfrak m}$ 为同构。

取权 $k=p+1$ 的特化 $f$。其 associated newform 仍为 level 389、平凡 nebentype：权 $k>2$ 的平凡角色 $p$-new Steinberg 形式非普通，而 389 处真实剩余惯性阻止降 level。所定 $T(f)$ 有 $\mathbf Z_p$ 模型，剩余为 $E[p]$。任何原几何格与此模型的同构只在一次固定后使用，不随后任改缩放或 period。

设 $\psi((\alpha))=\alpha^j$；$j$ 为偶数，故这是 $K$ 上导子一的真 Hecke 角色。取两条 CM 形式 $\theta_\psi$，权均为 $j+1$，允许固定不同的整旧退化测试。令
\[
 \eta((\alpha))=(\alpha/\bar\alpha)^j,\qquad
 T=T(f)(-h)\otimes\widehat\eta^{-1},\qquad
 \mathcal O=\mathbf Z_{p^2},\quad V=T/p.
\]
在所有素于 $p$ 的主理想上，$\bar\alpha=\alpha^p\bmod p$ 给
$\bar\eta=\bar\chi_{\rm cyc}^{\,h}$；故
\[
 V\simeq E[p]\otimes_{\mathbf F_p}\mathbf F_{p^2}
 \quad\text{作为 }G_K\text{ 表示}.
 \tag{S1}
\]
在这个**剩余**表示上，复共轭始终取 $c_E\otimes1$，而非系数域 Frobenius。

Marannino 的 Setting 3.21、Thm.3.24 及 Prop.3.29 是原构造的参照；§8已独立证明本处等号端点的延伸，给出以下 (S2) 及上层整未分歧性。这里 $(k-2,l-2,m-2)=(p-1,h,h)$，所有源阶乘是 $p$ 单位。先固定其 Thm.3.5/Cor.3.16 的一个全塔兼容整同构和整几何测试，之后始终用这一个系统。对 split $\lambda=\mathfrak l\bar{\mathfrak l}$，
\[
 \operatorname{cor}\kappa_{n\lambda}
 \equiv P_{\mathfrak l}(\operatorname{Fr}_{\mathfrak l}^{-1})
       \kappa_n \pmod{\lambda-1},
 \quad
 P_{\mathfrak l}(X)
 =1-\frac{a_\lambda(f)\eta(\mathfrak l)}{\lambda^{k/2}}X
       +\frac{\eta(\mathfrak l)^2}{\lambda}X^2 .
 \tag{S2}
\]
原文 (3.9) 右侧下标印为 $n\lambda$；其域型及紧前 Prop.3.22、证明确定为下层 $n$，本处按该实际证明使用。
系统可先从原完整 $p$-primary 环类层 corestrict 到下面所选的 $p$ 幂子层；逐层 norm 由传递性保留，不除子层指数。

在任一好辅助素上，原上层类整未分歧。理由是原 Prop.3.29 的有理当地 $H^1=0$，而格在该处未分歧：有理为零的整类来自 $(T\otimes\mathbf Q_p)/T$ 的连接，其惯性值确为零。这同样适用于已作原规范修正的 Euler 类。

上述环类层是阿贝尔扩张，大像的完美 $\operatorname{SL}_2$ 在其核中仍保留，因此 $H^0(K[n],T(f)/p)=0$。整系数正合列给 $H^1(K[n],T(f))$ 无 $p$ 挠，满足 Thm.3.24 的自由性要求。

原固定曲线及 rank 二输入见 [R1079 原卷](../results/R1079-fixed389-derived-theta-and-quaternary-descent.md)。其模型 $y^2+y=x^3+x^2-2x$ 的判别式为 $389$，后面的真实乘法约化使用此模型。

原典：[Hida 整控制 Thm.3.1/Cor.3.2](https://www.numdam.org/article/ASENS_1986_4_19_2_231_0.pdf)、[作者列出的 (C1)/(C2)](https://www.math.ucla.edu/~hida/TWrealv8.pdf)；[Marannino §§3.2–3.4](https://link.springer.com/article/10.1007/s40687-026-00651-w)。余下各节为有限系数的直接证明。

## 2. 可同时控制原类读数的辅助素

固定 $e\ge1$ 和 $B>e$。选 rational split 素 $q$ 及其一个 degree-one 位，使
\[
 q\equiv1\pmod{p^B},\qquad
 \widehat\eta(\operatorname{Fr}_{\mathfrak q})
       \equiv1\pmod{p^{e+1}},\qquad
 \rho_{T(f)(-h)}(\operatorname{Fr}_{\mathfrak q})
 \equiv
 A_e=\begin{pmatrix}1&1\\p^e&1+p^e\end{pmatrix}
 \pmod{p^{e+1}}.
 \tag{S3}
\]
可同时令 $q$ 分裂此次预置的任意有限可解控制域。

这里的大像与 Chebotarev 使用整精度。$\mathbf Z_p$ 格的剩余像含
$\operatorname{SL}_2(\mathbf F_p)$，所以闭导群含
$\operatorname{SL}_2(\mathbf Z_p)$。可从非平凡 unipotent 提升的 $p$ 次幂得到第一合同层的非零幂零方向，其共轭张成 $\mathfrak{sl}_2(\mathbf F_p)$；逐层取 $p$ 次幂给全部合同层，$p\ge5$ 排除低特征例外。又
$\operatorname{SL}_2(\mathbf Z/p^D)$ 完美，故在与任一可解控制域的共同像中，固定该可解域的核仍映满 $\operatorname{SL}_2$。于是 (S3) 的行列式一矩阵确可与全部标量角色平凡条件共存。

把所需系数层、圆分、$\eta$ 及预置可解域组成有限 Galois 域 $\mathcal F/K$。共同像含中心元素 $(-I,1)$，在 $V$ 上为 $-1$。Sah 引理（中心元减恒等为可逆的 $-2$）给
\[
 H^1(\operatorname{Gal}(\mathcal F/K),V)=0.
\]
每个非零 $V$ 值全局类限制到 $G_{\mathcal F}$ 仍非零；其值的 $\mathbf F_{p^2}$ 线性张成是整个 $V$，因为 $V$ 绝对不可约。指定 $A_e$ 的一维余不变商上的读数因此为非零线性函数。

给定任意两个非零全局类，按 $g\in G_{\mathcal F}$ 平移一个预选 Frobenius 提升，两类的读数各只排除一个真仿射子空间。$p>2$ 时两个这样的子空间不能覆盖联合值空间。因此可令两个读数同时非零；不要求两类线性独立。对它们实际有限余循环域应用 Chebotarev 即得辅助素。$K$ 中 degree $>1$ 素的密度为零，故可取真正 rational split 素，保所选的一侧。

对 $v=\mathfrak q,\bar{\mathfrak q}$，记 $F_v=T(\operatorname{Fr}_v)$，并取 (S2) 已定向的一侧的同一个标量 $P=P_{\mathfrak q}(1)$。由 (S3)，
\[
 v_p(\det(F_v-1))=e,\qquad
 P/\det(F_v-1)\equiv1\pmod p.
 \tag{S4}
\]
在所定向的一侧，商甚至准确为 $\eta(\mathfrak q)^2/q$；另一侧用 $\eta^c=\eta^{-1}$ 及指定整精度得到同一模 $p$ 单位。模 $p$ 的 $F_v-1$ 是秩一非零幂零矩阵，所以
\[
 \operatorname{adj}(F_v-1):
 V/(F_v-1)V\xrightarrow{\ \sim\ }V^{F_v=1}.
 \tag{S5}
\]

## 3. 环类子层和逐余循环下降

$K$ 类数一且单位 $\pm1$ 已在对角子群内，故 split $q$ 的完整环类群为
\[
 (\mathcal O_K/q)^\times/(\mathbf Z/q)^\times
 \simeq\mathbf F_q^\times.
\]
没有另一个除 2。取其阶 $d=p^B$ 的循环商扩张 $C_q/K$，生成元为 $\sigma$。$q$ 两处均全分歧；$c\sigma c^{-1}=\sigma^{-1}$。不同辅助素的相应商塔是直积，因它们各自在自己的素上全分歧。

令 $R_q=(\mathcal O/p^B)[G_q]$，用左 regular 约定作 Shapiro；
augmentation 对应 corestriction。设 $z$ 表示原底类，$z_q$ 表示原上层类。由 (S2) 可改变 $z_q$ 一个真实 coboundary，使
\[
 \operatorname{aug}_qz_q=Pz
\]
逐余循环模 $p^B$ 成立：只须把差的 0-链经满的 augmentation 提升。

写
\[
 N_q=\sum_{i=0}^{d-1}\sigma^i,\qquad
 D_q=\sum_{i=0}^{d-1}i\sigma^i,\qquad
 (\sigma-1)D_q=d-N_q.
\]
对 $M\le e$，$d$ 和 $P$ 均为零模 $p^M$，于是
\[
 D_qz_q=N_qz_q^D\pmod{p^M}
 \tag{S6}
\]
给出真实 $T/p^M$ 值全局余循环。群环中 $\sigma-1$ 的核正是“全部坐标相同”，故 $z_q^D$ 唯一；映入 $N_q$ 各坐标都为同一值，不除群阶。这个映射也与 $G_K$ 作用相容。

## 4. 原整有限—奇异公式

在 $v\mid q$ 取 tame 惯性 $\tau$ 映为 $\sigma^{\epsilon_v}$，
$\epsilon_v=\pm1$。取上层分解群中的算术 Frobenius $\phi$；全分歧使其仍代表原剩余域 Frobenius。

原上层类未分歧，其局部 Shapiro 标准代表 $Z_{\rm ur}$ 满足
\[
 Z_{\rm ur}(\tau)=0,\qquad Z_{\rm ur}(\phi)=N_qy.
\]
$q\equiv1\bmod d$ 使 Frobenius 在 coset 上不置换；产生的上层惯性也被未分歧类杀掉。写实际代表
$z_q=Z_{\rm ur}+\partial b$，对 augmentation 得
\[
 (F_v-1)\operatorname{aug}b
       =Pz(\phi)-dy\pmod{p^B}.
\]
由 (S6) 在惯性上读出
\[
 z_q^D(\tau)
 =-\epsilon_v\,\frac{P}{\det(F_v-1)}
             \operatorname{adj}(F_v-1)z(\phi)\pmod p.
 \tag{S7}
\]
除法在整格中支付：$(F_v-1)^{-1}$ 的分母至多 $p^e$，
所以 $p^B$ 误差和 $dy$ 在 $B>e$ 时模 $p$ 消失。
(S5) 说明它是当地完整 finite 线到 singular 线的单位同构。
与非零 finite 测试的局部 Tate 配对因此非零。

### 共轭的唯一相对号

同时取
$\tau_{\bar v}=c\tau_vc^{-1}$、$\phi_{\bar v}=c\phi_vc^{-1}$。
环类群反演给 $\epsilon_{\bar v}=-\epsilon_v$。先把 $\bar v$ 的整个配对按场同构搬回 $v$；Brauer 的局部 invariant 在这个搬运下保持。Weil 值上 $c$ 对 $\mu_p$ 的反演与 tame 定向同步，不能再人工加一次负号。例如令
$\zeta_v=\tau_v(q^{1/p})/q^{1/p}$，则
$\zeta_{\bar v}=c\zeta_v$，同时
$e_p(cX,cY)=ce_p(X,Y)$，两处用各自实际 $\zeta$ 的对数相同。

因此，对来自 $\mathbf Q$ 的严格通常 Selmer 类 $y$，
两处局部配对之和准确读取
\[
 z-cz
 \tag{S8}
\]
的 finite 值与 $y$ 的 finite 值，再施 (S7) 的同一单位。
这里仅在 $V\simeq E[p]\otimes\mathbf F_{p^2}$ 上用 $c_E\otimes1$；
无需把 $c$ 延拓到特征零 $T$ 或 $T/p^2$。

## 5. 一次导数先排除原底类的反号部分

令 $x=\overline\kappa_1$。固定曲线 rank $E(\mathbf Q)=2$，通常 $p$ 处 finite 空间为一维，故
$\operatorname{Sel}_0(\mathbf Q,E[p])$ 至少一维。

若 $x^-=(x-cx)/2\ne0$，取一个非零有理 strict 类 $y$。
用第 2 节选 $e=1,B=2$ 的 $q$，使 $x^-$ 与 $y$ 在所定向余不变线都非零。对 $z_q^D$ 和 $\operatorname{res}_K y$ 作全局 Tate 配对：
$q,\bar q$ 两处由 (S7)–(S8) 给非零和；其余贡献均为零。

这里在 $p$ 处因 $y$ strict 为零；在 389 的 $K$ 位，$E$ 是真实 split multiplicative、$v_{389}(\Delta_E)=1$，剩余大小为 $389^2$。排除 $p\mid389^2-1$ 后，$H^0$ 与由对偶得到的 $H^2$ 都为零，$\ell\ne p$ 的局部 Euler 特征给 $H^1(K_{389},E[p])=0$。其余素上两类未分歧，配对为零。全局互反矛盾，故
\[
 x=cx.
 \tag{S9}
\]

## 6. 第二辅助素和全部混合增广

现在设 $x=x^+\ne0$，反证
$\dim_{\mathbf F_p}\operatorname{Sel}_0(\mathbf Q,E[p])\ge2$。

第一素 $q$ 取 $e_q=2,B_q=3$，使 $\operatorname{loc}_{\mathfrak q}x\ne0$。精度表为：

| 素 | $v_p\det(F-1)$ | 环类子层阶 | 规范 norm 的精度 | 导数下降的系数 |
|---|---:|---:|---:|---|
| $q$ | 2 | $p^3$ | $p^3$ | $T/p^2$ |
| $t$ | 1 | $p^2$ | $p^2$ | $V$ |

第一导数 $z_q^D$ 在模 $p^2$ 真定义，其模 $p$ 在 $q$ 有非零 singular 值；由于 (S9)，搬回来的 $\bar q$ 值为相反数。故
\[
 \xi_q=\frac{z_q^D-cz_q^D}{2}\pmod p
\]
是真非零的反号全局类。原 $q$ finite 空间只有一维；由 strict 维数至少二，取 $0\ne y\in\operatorname{Sel}_0(\mathbf Q,E[p])$ 在 $q$ 整个当地 $H^1$ 中为零。它在 $\bar q$ 也为零。

选 $t$ 时，除第 2 节条件及 $\xi_q,y$ 两读数非零外，令 $t$ 完全分裂于
\[
 C_q,\quad
 K\bigl(\mu_{p^2},(\alpha_q/\bar\alpha_q)^{1/p^2}\bigr),
 \qquad (\alpha_q)=\mathfrak q.
\]
这些是有限可解控制域。第二条件使 $\mathfrak q$ 在 $C_t$ 的阶 $p^2$ 环类商中完全分裂：它的真实 ray 值就是
$\alpha_q/\bar\alpha_q\bmod\mathfrak t$，现在为 $p^2$ 次幂。
这不要求 $v_p(t-1)$ 恰等于 2；若更深，先从完整原类 corestrict 到所选子层。共轭位亦完全分裂。因此 $t$ 两位在 $C_q$ 裂尽，$q$ 两位在 $C_t$ 裂尽，两个 Euler 算子在另一群环上均真变为标量。

把四层原类都写成模 $p^2$ 的 Shapiro 余循环。
保持第一步从模 $p^3$ 约下来的 $z_q$。
可同时规范 $z_{qt}$ 使
\[
 \operatorname{aug}_t z_{qt}=P_tz_q,\qquad
 \operatorname{aug}_q z_{qt}=P_qz_t.
 \tag{S10}
\]
详细地，两差分别为 $\partial b_q,\partial b_t$；再作另一 augmentation，差是 $T/p^2$ 的不变量。由 $H^0(K,V)=0$ 及 $p$ 滤过，$H^0(K,T/p^2)=0$，所以
$\operatorname{aug}_qb_q=\operatorname{aug}_tb_t=b_0$。
群环 0-链
\[
 b_q\otimes1+1\otimes b_t-b_0(1\otimes1)
\]
同时提升二者；减去其边界即得 (S10)。这里的 $1$ 是 augmentation 为 1 的群环恒等元，绝非 $N_q$ 或 $N_t$。

由于 $P_q,d_q\in p^2$，第一方向给
\[
 D_qz_{qt}=N_q\beta_t\pmod{p^2},
 \qquad \operatorname{aug}_t\beta_t=P_tz_q^D.
 \tag{S11}
\]
$\beta_t$ 是真正 $T/p^2\otimes R_t$ 值余循环。
它在 $C_t$ 的 $t$ 位上整未分歧：$t$ 在 $C_q$ 裂尽，
故 $R_q$ 当地恒定；$D_qz_{qt}$ 的每个 $R_q$ 坐标都是原上层未分歧类的整线性组合，而 $N_q\beta_t$ 的任一坐标就是 $\beta_t$。这给类的未分歧性，足以再选第 4 节的标准代表，并非由某个商类猜出。

第二方向于是给全局类
\[
 D_t\beta_t=N_tz_{qt}^{DD}\pmod p.
 \tag{S12}
\]
应用 $e_t=1,B_t=2$ 的 (S7)，与 $y$ 配对时
$t,\bar t$ 的和读取
$z_q^D-cz_q^D=2\xi_q$。两条所选 finite 读数都非零，故该和非零。
$q,\bar q$ 因 $y$ 的整当地类为零而全消；$p$ 因 strict 全消；389 因当地 $H^1=0$ 全消；余处未分歧。再次与全局互反矛盾。

这一步从未构造或假设 $\beta_t^-$ 的整提升。
先在原 $T/p^2$ 中取真实 $D_t$，再在两个残余当地空间搬运 $c$，已经给出所需差值。

## 7. 返回通常全 Sha，以及剩余的主问题

已得 $\dim\operatorname{Sel}_0\le1$。$E(\mathbf Q_p)/p$ 在普通非异常条件下为一维，故通常剩余 Selmer 维数至多二。固定 $E(\mathbf Q)$ 的 rank 二 Kummer 子群已给二维，于是由通常 Kummer 正合列
\[
 \Sha(E/\mathbf Q)[p]=0.
\]
任一非零 $p$ 幂阶元素都有非零阶 $p$ 倍，故整个
$\Sha(E/\mathbf Q)[p^\infty]=0$，证明 (S0)。

其逆否命题可供后续使用：
\[
 \Sha(E/\mathbf Q)[p]\ne0
 \ \Longrightarrow\
 \overline\kappa_1=0
\]
对每一个满足上述要求、由同一兼容整构造实际取得的测试都成立。
但一条任意 residual socle、一个抽象同余本征向量或一个非零局部图项，尚不等于这里的 $\overline\kappa_1$。剩余工作是用原三腿、全部 43/389 标记和真实有限迹，证明该**完整底类**对无穷不同 $p$ 非零。当前没有将这一未付输入列为结论。

## 8. 原始系统在等号端点的整构造与全部范数

本节补齐前述端点更正中明确列出的输入，独立证明当前权重的延伸。仍固定同一个 ordinary lift、同一套整测试及 Marannino Thm.3.5/Cor.3.16 的全塔兼容整同构；不把其严格三角版本的 Thm.3.24 直接套在等号处。记
\[
 (r_1,r_2,r_3)=(2h,h,h),\quad r=2h,\quad
 (k,l,m)=(2h+2,h+2,h+2),\quad h=(p-1)/2.
\]

### 8.1 真行列式张量、循环和整格

采用 BSV (41) 的行列式次序，端点张量是
\[
 \Delta(x,y,z)=[x,y]^h[x,z]^h.
 \tag{E1}
\]
其 $x_1^{2h}y_2^hz_2^h$ 系数为 $+1$。同时 $GL_2$ 作用乘 $\det^{2h}$，所以它直接给 $\mathscr S_{\mathbf r}(r)$ 的整不变截面。此计算不依赖三角不等式的严格性，也不把 $[z,x]$ 的方向改动丢掉。

在仿射模曲线的三次积上，小对角的余维为二。对 (E1) 施整 Gysin，再施 Hochschild–Serre 边缘映射，就是所需类；几何 $H^4$ 因仿射曲线的乘积而为零。BSV (44) 的每一腿 $S_i\to L_i(-i)$ 的分母整除 $i!$；这里 $i\in\{2h,h\}$ 且 $2h=p-1$，全部为 $p$ 单位。因此 (45)–(46) 的 $2-r$ 扭可在整系数中使用。

这也来自真实广义对角循环：在 BSV (56)–(57) 取
\[
 A=\{1,\ldots,2h\},\quad B=\{1,\ldots,h\},\quad
 C=\{h+1,\ldots,2h\}.
\]
映射将 $P=(P_1,\ldots,P_{2h})$ 送到 $(P,P_B,P_C)$；$B,C$ 不相交，所以二三腿之间的重复指标集为空。三腿次数均为正。各腿 Scholl 幂等子的分母是 $2^{r_i}r_i!$，同样为单位；没有额外次数 $2r$ 的对称幂投影。BSV (58)–(60)、Prop.3.7 的循环类比较遂给上述整 Abel–Jacobi 类，方向以 (E1) 固定。

### 8.2 不除以群阶的整下降

沿用原文的同时 diamond 群 $\Delta_n$ 及有限 étale 扭体
\[
 q_n:Y_1(Nn)^2\longrightarrow W_n.
\]
以下几何上同调在 $\overline{\mathbf Q}$ 上。取 $R=\mathcal O/\varpi^a$，并取 (3.5) 中有限自由局部系统或其 Poincaré 对偶。覆盖空间是光滑仿射曲面。由 Artin 消失和 Poincaré 对偶，
$H_c^j(Y_1(Nn)^2,-)=0$ 对 $j<2$ 成立。

紧支撑 Cartan–Leray 谱序列总次数二只有 $(0,2)$ 项；进入它的微分有负第一指标，离开它的微分落在第二指标小于二处，均为零。因此 $q_n^*$ 在此次数把楼下紧支撑上同调同构到楼上不变量。有限环 $R$ 是 Frobenius 环，$\operatorname{Hom}_R(-,R)$ 在有限模上正合。再取此对偶并用 Poincaré 配对，所得真正伴随映射是
\[
 q_{n,*}:H^2(Y_1(Nn)^2,q_n^*\mathscr L_{\rm down})_{\Delta_n}
       \xrightarrow{\ \sim\ }H^2(W_n,\mathscr L_{\rm down}).
 \tag{E2}
\]
Tate 扭按 (3.5) 保留。各有限层映射与系数约化相容；有限生成模的 Mittag–Leffler 性及有限群余不变量给相应整逆极限同构。

仿射曲线可用次数 $0,1$ 的有限自由复形计算；故两条或三条曲线乘积的最高上同调分别就是两个或三个 $H^1$ 的张量。曲线与 $W_n$ 的最高次数也同样给 $H^1\otimes H^2$，无额外顶次 Tor 项。由此 (E2) 连同 Künneth 在 $p\mid|\Delta_n|$ 时仍整成立。

(E1) 在
$Y_1(N(n))\hookrightarrow Y_1(N(n))\times W_n$
的对角上直接下降。先在这个商空间作整 Gysin/HS，再用 (E2) 的逆、Künneth 及 $(\pi_2,1,1)_*$，便构造出原记号的
$\kappa^{(1)}_{n,\mathbf r}$ 和 $\kappa^{(2)}_{n,\mathbf r}$。
另一个覆盖 $\mu_n:Y_1(Nn)\to Y_1(N(n))$ 的次数是 $\phi(n)$，对拉回的零次截面取迹确实乘 $\phi(n)$，给出 (3.6) 的比较。这个因子只描述未改进类的像；改进类已经在商上整构造，未使用 $1/\phi(n)$ 或群平均。

### 8.3 所有真实退化映射

对一个真正的 $q$ 同源 $\varphi$（$q\nmid pN$），Weil 交替配对给
\[
 [\varphi y,\varphi z]=q[y,z],\qquad
 [\varphi^\vee x,y]=[x,\varphi y].
\]
所以同时移动三腿使 (E1) 乘 $q^{2h}$；移动第 $i$ 腿的补集，等于在第 $i$ 腿使用对偶同源并乘
\[
 q^{r-r_i}=1,\ q^h,\ q^h\quad(i=1,2,3).
 \tag{E3}
\]
例如第一等式直接是
$[x,\varphi y]^h[x,\varphi z]^h
=[\varphi^\vee x,y]^h[\varphi^\vee x,z]^h$。

将 (E3) 放入真正退化映射的 Cartesian 方块。令
$e_q=q-1$（$q\nmid n$）或 $q$（$q\mid n$），并令
$D_q=q^2-1$ 或 $q^2$，采用对应的同一分支。完整八个推前因子为：

| 移动的腿 | 在下层类上的算子 |
|---|---|
| 空集 | $D_q$ |
| $\{1\}$ | $e_qT_{q,1}$ |
| $\{2\}$ | $e_qT_{q,2}$ |
| $\{3\}$ | $e_qT_{q,3}$ |
| $\{2,3\}$ | $e_qT'_{q,1}$ |
| $\{1,3\}$ | $e_qq^hT'_{q,2}$ |
| $\{1,2\}$ | $e_qq^hT'_{q,3}$ |
| $\{1,2,3\}$ | $q^{2h}D_q$ |

这里 $e_q$ 数选定循环子群的真生成元，$D_q$ 是完整退化映射次数；BSV (173) 的两个矩阵分别对应同源和其 Weil 伴随，故没有暗换 $T_q,T'_q$。这逐项证明了当前端点的 Marannino Lemma 3.19。

在 $q\nmid nN$ 时再复合两次，扣除 $q+1$ 条返回循环线。令 $s_q=q(q-1)$，则 Lemma 3.20 次序中的四个算子实际为
\[
\begin{split}
&s_q\{T_{q,1}^2-(q+1)q^{2h}\langle q\rangle_1\},\\
&s_q\{q^{2h}(T'_{q,2})^2-(q+1)q^{4h}\langle q\rangle'_2\},\\
&s_q\{q^{2h}(T'_{q,3})^2-(q+1)q^{4h}\langle q\rangle'_3\},\\
&(q^2-1)q^{4h+2}.
\end{split}
 \tag{E4}
\]
这些都是同源恒等和真实映射次数的计算；$r-r_1=0$ 不使任何一步失效。

### 8.4 同一整商与完整 split 范数

CM 两腿的权 $l=m=h+2<p$。Thm.3.5/Cor.3.16 的 theta 整同构只用这两腿的条件，并不要求三腿严格三角。施先已固定的兼容 $\underline\nu_n$、Shapiro 及原 corestriction（此处 $c=1$），得到真类
\[
 \widetilde\kappa_n\in H^1(K[n],T),\qquad
 T=T(f)(1-k/2)\widehat\eta_1^{-1}.
 \tag{E5}
\]
$K[n]/\mathbf Q$ 可解，而残余第一腿及扭后目标的像在此限制后仍包含
$\operatorname{SL}_2(\mathbf F_p)$；因此没有残余不变量。
系数正合列给 $H^1(K[n],T)$ 无 $\varpi$ 挠。
所以由 (3.6) 在有理系数中得到的范数恒等，可返回 (E5) 的整格；没有在模 $p$ 群中消去 $\phi(n)$。

设 $q=\mathfrak q\bar{\mathfrak q}$ 分裂。两条真实 CM norm 映射为
$\operatorname{pr}_1-A\operatorname{pr}_q$、
$\operatorname{pr}_1-B\operatorname{pr}_q$，其中
\[
 A=\psi_1(\mathfrak q)[\mathfrak q]/q^{l-1},\qquad
 B=\psi_2(\bar{\mathfrak q})[\bar{\mathfrak q}]/q^{m-1}.
\]
将它们逐项展开，用 (E3)–(E4) 和固定 CM 商，所得下层乘子是
\[
 a_q(f)-q^{k/2-1}\eta_1(\mathfrak q)\operatorname{Fr}_{\mathfrak q}^{-1}
       -q^{k/2-1}\eta_1(\bar{\mathfrak q})\operatorname{Fr}_{\mathfrak q}
       +(1-q)q^{-2}\psi_1(\mathfrak q)\psi_2(\bar{\mathfrak q}).
 \tag{E6}
\]
最后项的 $q^{-2}$ 来自 $r-(l+m-2)=-2$，不能提前丢弃。

依原证明使用 Rubin Lemma 9.6.3，取
$u_{\mathfrak q}=-\eta_1(\mathfrak q)/q^{k/2}$、$d=1$。
它们都是实际整单位。归一后的完整多项式为
\[
 \widetilde P_{\mathfrak q}(X)
 =P_{\mathfrak q}(X)+(1-q)/q
  +(q-1)\frac{\psi_1(\mathfrak q)\psi_2(\bar{\mathfrak q})
                    \eta_1(\mathfrak q)}
                   {q^{(l+m+2)/2}}X,
\]
\[
 P_{\mathfrak q}(X)
 =1-\frac{a_q(f)\eta_1(\mathfrak q)}{q^{k/2}}X
        +\frac{\eta_1(\mathfrak q)^2}{q}X^2.
 \tag{E7}
\]
因此实际 corestriction 为 (E7) 在下层类上的作用；模 $q-1$ 给 (S2)，归一保持原底类。分母只有 $q$ 的幂；辅助素层的 $p$ 精度没有损失。

### 8.5 上层未分歧性与本节结论

在 $v\nmid p$，目标有理表示纯权 $-1$ 且共轭自对偶。对惯性不变量的 Frobenius 权和对偶表示用同一论证，给 $H^0=H^2=0$；当地 Euler 特征遂给 $H^1(K[n]_v,T\otimes\mathbf Q_p)=0$，正是 Prop.3.29 在非 $p$ 处的论证，与端点无关。

特别在新辅助素上 $T$ 本身未分歧。一个整上层类的有理当地像为零，故其当地类是挠的；向惯性限制的目标
$H^1(I_v,T)=\operatorname{Hom}_{\rm cont}(I_v,T)$ 无挠，所以限制确实为零。这给 §§4–6 所用的**原整上层未分歧性**。在 $p$ 处只与 strict 类配对，定位为零即可；并未套用需要 $j<k/2$ 的 ordinary/Bloch–Kato 比较，因为当前 $j=k/2$。

综上，(E1)–(E7) 为同一原底类提供 §§2–7 的全部整 norm 与局部输入。源端点缺口已补；仍需证明这个完整底类对无穷 $p$ 的残余非零，主目标尚未完成。

根复核还读取了 BSV 的两页勘误：涉及 (82) 后无穷权分布配对的完美性，以及 (92)/Remark 4.4 的改动；此处未使用那些断言。

**原始文献定位。** BSV, *Reciprocity laws for balanced diagonal classes*, §§3.1–3.2、(41)–(46)、(56)–(60)、Prop.3.7、(173)–(181)，[作者卷册](https://www.math.mcgill.ca/darmon/pub/Articles/Research/70.DR3/asterisque.pdf)；[作者勘误](https://www.esaga.uni-due.de/f/massimo.bertolini/publications/Errata-AstBSV1.pdf)。Marannino, *Diagonal cycles and anticyclotomic twists of modular forms at inert primes*, §§3.1–3.4、(3.5)–(3.9)、Lemmas 3.19–3.20、Prop.3.22/3.29，[原文](https://link.springer.com/article/10.1007/s40687-026-00651-w)。所有数学验证为上述逐公式证明，没有本地数学执行。
