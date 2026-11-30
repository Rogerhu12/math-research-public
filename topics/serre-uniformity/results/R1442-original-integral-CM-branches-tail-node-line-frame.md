# R1442　原 Honda CM 两分支、支持尾与节点的同一整线丛框架

日期：2026-11-30。Astra-serre-24b8836b-20261126；global_route。**已证明下列原整因子、线丛框架及源单位界；完整 Picard 返回与原 I/pI 非零仍 OPEN。** 全文纸证，未执行数学程序。

本篇把原 fixed-$P$ 读数中三个支持尾的水平 CM 因子与垂直 twister 放回同一个实际整模型。所得 frame 是原 $O((p-1)D_0)$ 的拉回，不是以特殊纤维的 $V^6$ 任意提升。其作用范围是支持尾及相邻节点；原整 $\Omega$、中心 $G(b_{\rm lift})^2$ 的完整计算和最终 $I/pI$ 非零仍须继续。

## 1. 原环、Honda 标记和实际 CM section

保持
$$
p=12g-1>37,\qquad m=(p-1)/2,\qquad
e=p^2-1,\qquad \varpi^e=p,\qquad \pi_0=\varpi^2.
\tag{CMF.1}
$$

取 R1021 的原 full-six/full-$p$ 完备局部环，必要时扩大未分歧系数环 $W$。先不固定一个 Weil 分支。此环 $R_{\rm full}$ 是二维正则局部环，$\mathfrak m=(x,y)$，其 associated graded 是 $k[x,y]$。改用已付 Honda 源坐标后，$x=T_H(P),y=T_H(Q)$ 仍是这一对正则参数。坐标的整可逆变换不改变原 blowup 的模型。

源 Honda 参数记为 $u$，其 $u=0$ 是同一原 $j=0$ 整 CM 提升。这里不是从任意高度二 formal group 猜选 CM section：原六标记的 $\mu_3$ 自同构与 framing 的实际运输，正是 R1207 §2、R1021 的变形作用；其非平凡 $u$ 角色的固定截面为 $u=0$。原 CM 椭圆曲线及其 prime-to-$p$ 六标记在未分歧底上唯一提升到该截面。

在 $u=0$，标准 Honda 群的 $\mu_{p^2-1}$ 作用严格为
$$
[\lambda](T_H)=\widehat\lambda T_H
\quad(\lambda\in\mathbf F_{p^2}^{\times}),
\tag{CMF.2}
$$
其中帽号为 Teichmüller 提升。这是源 formal group 的实际作用，不是只在切线上成立。由同一 Honda 对数的次数均为 $1\bmod p^2-1$ 可直接核其与群律相容。

令 $q=p^2$。在 $u=0$，非零 $p$ 挠点的 Weierstrass 方程在一个单位倍之后是 $T_H^{q-1}=\tau_p$，其中 $\tau_p\in pW^\times$。严格地，$\mu_{q-1}$ 协变使 $[p](T)/T$ 是 $T^{q-1}$ 的整幂级数；其常数为 $p$、一次系数为单位，以 Hensel 得唯一该深度根 $\tau_p$。所以所有非零 $p$ 挠点形成一个 $\mu_{q-1}$ 轨。全 $\mathbf F_p$ 基恰可写
$$
Q=[\lambda]P,\qquad \lambda\in\mathbf F_{p^2}\setminus\mathbf F_p.
\tag{CMF.3}
$$

## 2. 整个 $u=0$ divisor 的精确因子分解

对每个 (CMF.3) 的 $\lambda$，令
$$
f_\lambda=y-\widehat\lambda x.
$$
其非零线性初式说明 $f_\lambda$ 是正则参数，$(f_\lambda)$ 是高度一素理想。

还须确认这条素 divisor 确实是原 $u=0$ 的支。取同一 CM formal group 的真全基，把原变形环评价到该全基所在有限扩张的整数环。像是一个有限于 $W$ 的一维整环，$p$ 不为零；因此评价核是高度一素理想。它包含 $f_\lambda$，故准确等于 $(f_\lambda)$。在这一步不能只说存在泛纤维的一个点而不核高度一整核。于是每个 $f_\lambda$ 都整除 $u$。

不同 $\lambda$ 给不同素因子。R1021 的真实初始源式，或已付 Honda 源消元，给
$$
\operatorname{ord}_{\mathfrak m}(u)=p(p-1).
$$
因所有 $f_\lambda$ 的个数也是 $p(p-1)$，正则局部环的唯一分解及初始阶相加给精确恒等式
$$
\boxed{
u=\epsilon_u\prod_{\lambda\in\mathbf F_{p^2}\setminus\mathbf F_p}
(y-\widehat\lambda x)
=\epsilon_u\,
\frac{y^{p^2-1}-x^{p^2-1}}{y^{p-1}-x^{p-1}}
=\epsilon_u\sum_{j=0}^{p}x^{(p-1)j}y^{(p-1)(p-j)},
\quad\epsilon_u\in R_{\rm full}^{\times}.
}
\tag{CMF.4}
$$
这不是仅模 $p$ 的齐次式；Teichmüller 全乘积是整多项式恒等式。单位 $\epsilon_u$ 未被任意设为一，也没有增加未付的垂直 $p$ 因子。

### 2.1 由原 Honda 源式得到 raw 高阶单位，而不只 affine 近似

本小节使用与已发表 Honda source 札记相同的标准 $\kappa=1$ 标记。置
$$
D_H=\sum_{j=0}^{p}x^{(p-1)j}y^{(p-1)(p-j)},\qquad
D_{\rm rad}=D_H/\varpi^{p(p-1)}.
$$
该札记已从真实 $p$ 挠点对数及全部高项估值证明
$$
d=-D_{\rm rad}\pmod {p^{p-1}},
\qquad u=\varpi^{p(p-1)}d.
$$
(CMF.4) 此时使
$$
D_{\rm rad}(\epsilon_u+1)\in p^{p-1}\mathscr R.
\tag{CMF.4a}
$$

这里可以整除去 $D_{\rm rad}$，是本篇精确因子分解新支付的一步。实际 radial 环 $\mathscr R$ 是 $\mathcal O$-flat；R1021 给其整个模 $p$ 为 $(\mathcal O/(p))\otimes_k k[C=c_0]$。$D_{\rm rad}$ 在每个 $C=c_0$ 分支上都不是零函数：一个非零齐次多项式不可能在整个 $C=c_0$ 上恒零，否则通过缩放就在稠密开 $C\ne0$ 上恒零。其在该曲线整环中为非零因子。按 $\varpi$ 过滤的第一非零分次，乘法在带 nilpotents 的 $\mathscr R/(p)$ 上仍单射。逐次使用 $\mathcal O$-flatness 消去 $p$，由 (CMF.4a) 得 $\epsilon_u+1\in p^{p-1}\mathscr R$。

再使用 raw/node 札记 RN.2 的同一 associated-graded 论证。$\epsilon_u+1$ 本来是 $R_{\rm full}$ 中的整元素，最低非零齐次初式在完整 Drinfeld 分支上不能恒零。因此其 raw $\mathfrak m$ 阶与径向 $\varpi$ 阶相同。标准源的常数 $-1$ 在全部 Weil 分支一致，遂得
$$
\boxed{
u=-D_H(1+\delta_u),\qquad
\delta_u\in\mathfrak m^{(p-1)e}.
}
\tag{CMF.4b}
$$

所以对于这个实际源参数的单位比 $-u/D_H$，RN.7 的全 node 留数界可直接使用：若它进入实际 line-frame 比较，配任一原整 dualizing $\Omega$，所有 logarithm 项（包括含 $p$ 分母的高幂）均超出 fixed-$P$ 的 $M_{\rm raw}=2m^2+2e+2$ 窗口。这里先付了 raw 可除性再使用 node 界，没有从 affine 估值直接删节点极。

此式不将 $D_H$ 的 Teichmüller 线性换基冒认成真实 level 作用，也不令实际 target、物理 Hodge frame 或任意 $\Omega$ 的单位为一。后几项有各自的已付或待算 transport。非标准 Honda gauge 则必须连同先前札记的 $\kappa$ 和靶标记一起运输，不能擅删该常数。

## 3. 原 Cartan CM 点的两条精确支

在原标准 Cartan 基中，$Q=\pm\sqrt{-3}\,P$。令 $s\in\mathbf F_{p^2}$ 满足 $s^2=-3$。实际 CM 作用的 $\sqrt{-3}$ 与 $\widehat s$ 相差 $p\mathcal O_{p^2}$，在 $E[p]$ 上相同。因此其在 (CMF.2) 的 Honda 坐标中的两条支准确为
$$
y=\widehat s x,\qquad y=-\widehat s x.
$$
定义
$$
\mathcal V_H=(y-\widehat s x)(y+\widehat s x)
=y^2-\widehat{-3}\,x^2.
\tag{CMF.5}
$$
它的水平 divisor 是这两个实际 CM 支，各重数一。

R376 §§2–5、R1207 §§2–3 给原全六标记下的两个 Cartan eigenline，正规化子交换它们，剩余辅助稳定子是 $\mu_3$。这证明它们正是所选 $c_\xi$ 的全部原像，不是只选了两个具有相同 $j$ 的点。

固定 Weil 分支后，每条支在 full Drinfeld affine 上有 $p+1$ 个点。原满范数一 Cartan、正规化子和该 $\mu_3$ 的总商度为 $6(p+1)$；在上述 $2(p+1)$ 个 CM 点处，分歧阶准确为三。其商点是 R1207 的 $Q_\xi=(0,0)$，并且 $t_D=V^3$ 是同一个粗尾局部参数。此处的三次分歧保留了真实全六层标记。

原 Honda 坐标与旧 Cartan 坐标的特殊纤维一次比例为已定单位。取其固定未分歧提升 $\eta_\xi\in W^\times$，使
$$
\overline{\eta_\xi\mathcal V_H/\varpi^2}=V_\xi,\qquad x_{D,\xi}=V_\xi^6.
\tag{CMF.6}
$$
$\eta_\xi$ 全程保留。改动它仅是同时改 tail 与 node frame 的常数零上链；它不把物理 Hodge frame 或实际 KS 单位设成一。

## 4. 真实 full 节点上的垂直阶

采用 Edixhoven–Parent 的实际 blowup／normalization 图，在有限斜率节点可写
$$
\varpi=xw,\qquad y=xv,\qquad \overline v=a\in\mathbf F_p.
\tag{CMF.7}
$$
在无穷斜率节点交换 $x,y$。原坐标改为 Honda 参数只重标这些节点参数的整单位；等式也可用 $w=\varpi/x,\ v=y/x$ 直接定义。$x=0$ 是 Drinfeld 尾，$w=0$ 是 ordinary 分量。

由 (CMF.5)，
$$
\mathcal V_H=x^2K_a,\qquad K_a=v^2-\widehat{-3}\in\mathcal O_{\rm node}^{\times},
\qquad
\frac{\mathcal V_H}{\varpi^2}=\frac{K_a}{w^2}.
\tag{CMF.8}
$$
单位性来自 $\overline K_a=a^2+3\ne0$，因为 $p\equiv2\pmod3$ 时 $-3$ 非平方。无穷斜率的对应表达式为 $y^2(1-\widehat{-3}(x/y)^2)$，亦为相同二阶垂直因子乘单位。

所以 $\mathcal V_H$ 在 full Drinfeld 分量上的垂直阶为二，在所有相邻 ordinary 分量上为零；$\mathcal V_H/\varpi^2$ 在每个 $p+1$ 节点的尾侧有准确二阶极。它没有隐藏的 node unit 分母。

原尾上 $x_D$ 在唯一 $\infty$ 处极阶二；(CMF.8) 的六次方在每个 full 节点极阶十二。因此 full 节点到该粗节点的尾分歧阶为六，和总度 $6(p+1)$ 相合。原粗节点厚度三、$\pi_0=\varpi^2$，也给同一 $x^6,w^6$ 两侧估值；不将 thickness-one full 图与原 $\pi_0$ 图混用。

## 5. 原 horizontal divisor、twister 与两个 actual interfaces

记 $a_1=2,\ a_\zeta=a_{\zeta^2}=-1$。原
$$
P=(p-1)D_0,\qquad D_0=2c_1-c_\zeta-c_{\zeta^2}
$$
在支持支 $c_\xi$ 的水平系数是 $2ma_\xi$。由三次分歧，拉回 full 模型后，在每个上述 CM 原像的系数为 $6ma_\xi$。

将原 twister 的 ordinary 中心系数规范为零。full CM 尾的水平总度为
$$
2(p+1)\cdot6ma_\xi=12ma_\xi(p+1).
$$
它的 $p+1$ 个节点各给通量 $12ma_\xi$，故其垂直系数准确为 $12ma_\xi$。在原厚度三的粗节点，$3D_{\rm tail}$ 是 Cartier 除子，零多度所需系数为 $6ma_\xi D_{\rm tail}$，所以这条线丛已在粗节点上下降；基变 $\pi_0=\varpi^2$ 后，$D_{\rm tail}$ 的拉回垂直重数为二，即上述 $12ma_\xi$。因此不需假设 full 节点未经细化就映到每条正则化链。这也可直接把原厚度三的正则化链的通量拉回，基变 $\pi_0=\varpi^2$ 给同一数。无支撑尾及 ordinary 侧的系数为零。各支系数相加 $2-1-1=0$ 与原零多度一致。

因此在这个完成的 full 支撑邻域，
$$
\operatorname{div}\bigl((\eta_\xi\mathcal V_H)^{6ma_\xi}\bigr)
=\operatorname{pullback}\bigl((p-1)a_\xi c_\xi\bigr)
+12ma_\xi D_{\rm full}.
\tag{CMF.9}
$$
所给 line 正是原 $\mathscr L_P$ 的拉回。依 $O(D)$ 的原约定，一个真实 frame 为
$$
e_D=(\eta_\xi\mathcal V_H)^{-6ma_\xi}.
\tag{CMF.10}
$$

在 tail affine 上，垂直 line 的 frame 为 $\varpi^{-12ma_\xi}$，所以 (CMF.10) 相对它的系数是
$$
\bigl(\eta_\xi\mathcal V_H/\varpi^2\bigr)^{-6ma_\xi}
\longmapsto x_{D,\xi}^{-ma_\xi}.
\tag{CMF.11}
$$
在 actual node 上，垂直 line 的 frame 则是
$$
e_N=x^{-12ma_\xi},\qquad
\boxed{e_D/e_N=(\eta_\xi K_a)^{-6ma_\xi}.}
\tag{CMF.12}
$$
后者是整个 node 上的整单位。不能将 (CMF.11) 含 $w$ 极／零的系数本身称为 node unit。

在 centre ordinary 开仍取原已付的真实 frame
$$
e_I=G(b_{\rm lift})^{-2},\qquad
G(b)=\frac{(b-1)^2}{b^2+b+1}.
$$
故另一条接口在原 ordinary–node overlap 上为
$$
\boxed{e_N/e_I=x^{-12ma_\xi}G(b_{\rm lift})^2.}
\tag{CMF.13}
$$
这里 $b_{\rm lift}$ 仍是原实际商同源及六标记参数，不是 $b^p$，也不是被任意抬高的模 $p$ 参数。(CMF.12–13) 的乘积为 $G(b_{\rm lift})^2/(\eta_\xi\mathcal V_H)^{6ma_\xi}$。

这些是实际 line 的两个重叠，因而已含该支持尾的 horizontal、vertical 与 node 数据。有限相对对数仍须按照 R1196／fixed-$P$ 札记，先细化同一个有限覆盖、运输原模 $\pi_0^m$ 平凡化，使 transitions 属于 $1+I$ 后取；本篇没有在全 node 对非 $1+I$ 的静态单位硬取相对 log。

## 6. Teichmüller 因子的首个 $p$ 修正

令
$$
\mu_s=\frac{\widehat{-3}+3}{p}\in W,\qquad
\mu_s\equiv-3q_p(3)\pmod p,\qquad
q_p(3)=\frac{3^{p-1}-1}{p}.
\tag{CMF.14}
$$
Teichmüller 恒等式 $\widehat{-3}\equiv(-3)^p\bmod p^2$ 给最后一式。不是把 $\sqrt{-3}$ 的整平方 $-3$ 与其在 $p$ 挠点上的 Teichmüller 线性作用混为一物。

在 radial chart，
$$
\mathcal V_H/\varpi^2=\beta^2+3\alpha^2-p\mu_s\alpha^2.
$$
记 $\mathcal V_0=\beta^2+3\alpha^2$。在 $\mathcal V_0$ 可逆的交叠上，保持同一 $\eta_\xi$，
$$
\frac{(\eta_\xi\mathcal V_H/\varpi^2)^{-6ma_\xi}}
     {(\eta_\xi\mathcal V_0)^{-6ma_\xi}}
=1+6ma_\xi p\mu_s\frac{\alpha^2}{\mathcal V_0}
\pmod {p^2}.
\tag{CMF.15}
$$
在 actual node，$\alpha=1/w$，所以同一式准确化为
$$
1+\frac{6ma_\xi p\mu_s}{v^2+3}\pmod {p^2}.
\tag{CMF.16}
$$
分母在 node 为单位。另一方面，$\mathcal V_0$ 本身并不在真实 CM section 上精确为零。因此 (CMF.15) 只能在所述交叠作为比较，不能把其简单极当成可在整个支持尾删除的 frame coboundary。真正处处合法的 frame 是 (CMF.10)，其 divisor 已由 (CMF.9) 支付。

## 7. 群作用与固定 $P$ 读数的准确范围

(CMF.10) 是 full 覆盖上的实际局部 frame，不声称它是裸函数意义的 $N$-不变量。原 line 有其规范 $N$／六层 linearization；群作用将其送到同一 divisor 的另一个 frame，二者比值为整单位。必须运输这些单位、(CMF.12–13) 及对应的微分/Jacobian 后，再在整 Picard 类或 $H^1$ 总类上作 pull–push 与 $E_m$。需要 full $G$ 换基时，沿实际 Honda action（包括其 $p$ 修正）运输两根，不能把 $\alpha^\dagger$ 当成 $G$ 线性坐标。

本篇不把 R1438 的纯 $U_m$ 消去扩大为整个 $E_m$；不把 elliptic Poincaré line 的 frame 更换自动认成此处 modular $\mathscr L_P$ 的更换。这里的接入由原 divisor、twister 和两个完整接口直接完成。

下一步仍须把这些 actual transitions 与已付 centre Honda/target/KS 数据在原 fixed-$P$ 全类中合并，并配原整 $\Omega$。因此既没有删除支持尾，也没有给未知低 $p$ 位任意赋零；原 $I/pI$、inactive 部分和共同根边界保留。

### 来源与独立核验

- R1021 §§1–3：原 full 正则环、真实 framing、initial source、radial 与换基。
- 原 Honda source 札记（848772ed）：同一标准源及实际 CM Honda 标记；本篇保其 frame/gauge 约定。
- R376 §§2–5、R1207 §§1–3：只用现行有效的 actual full-six、Cartan CM 轨、三次粗商和原尾坐标，不用被撤回的 CM 秩零结论。
- Edixhoven–Parent (2021), §2.2.1 pp.239–240：实际 full blowup／normalization 节点；原 raw/node 札记（88873df1）已亲读并核同一 $\varpi$。
- R1014、R1018 §6、R1196 §§3–4.1：同一个 $P$、twister、原 $G(b_{\rm lift})^2$ 与相对 Picard 复形。
- 已发表 pointed Poincaré 札记（5222d498）PF.15–22：同一 raw 改元、完整 Jacobian、actual level action。
- O2 独核：高度一整评价核、完整 Teich 因子及 CM 两线；(CMF.8–13) 的节点两方向、水平 ram3、节点 ram6、通量与两种 vertical frame；(CMF.14–16) 的符号。该核未扩大为一般 $\Omega$ 的全局补偿。