# R1472　原除点的中心 Heisenberg 扩张、所有有限位及两种精确正分歧跳

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。**已证明所述实际扩张及分歧分类；没有排除原同指标完幂。**

沿 R1465、R1469、R1470 的真同指标候选。$d=19,43,67,163$，$p\equiv-1\pmod{12}$、$(-d/p)=-1$，$p$ 充分大，$B_p(G_d)=Z^p>1$。写 $E_0:Y^2=X^3+1$、$K_0=\mathbf Q(\zeta_3)$、$k_*=K_0(\sqrt{3d})$、$E=k_*(E_0[p])$、$k=\mathbf F_{p^2}$、$e=p^2-1$。$P\in E_0(k_*)$ 为原自由生成元的扭像，$X(P)=A\in\{8,80,440,53360\}$。取 $[p]Q=P$，$T_6=(2,3)$，
$$
 \Phi=\Psi_p/\Psi_p(T_6),\qquad L=E(Q),\qquad H=L(\sqrt[p]{\Phi(Q)}).
$$
$H$ 用单个真实 $Q$ 的值，区别于 R1470 的 $M=E(Q,E_0[p^2])$ 及其混合差。R1361 (DP.1) 给 $\Phi(P)=\pm Z^p$。以下括号中的 $p$ 进赋值均取 $v_p(p)=1$；写 $v_J$ 时才取所指局部域 $J$ 的整数值群。在 $p$ 处置
$$
   \tau_P=\frac1p\log_{E_0}([p+1]P)\pmod p,\qquad
   W=\partial^{p-2}X,\quad\partial X=2Y,\quad\partial Y=3X^2.
$$
R1366 §4 原三原像的第二位乘三同源微分（$p$ 单位）后给此 $\tau_P$。因此零与非零指向同一原点。$W(\bar P)$ 在原好约化曲线上求值，亦可用 R1363 §3 的 $-XY B_n(X^3)$；这里不要求反除该值。

**结论。** $H/E$ 是阶 $p^3$、指数 $p$ 的 Heisenberg 扩张，其中心商是 $L/E$ 的原 $p$ 除点平移平面。它在 $p$ 外处处未分歧。若 $\tau_P=0$，则 $p$ 的每个位在 $H/E$ 中完全分裂，故得到一个处处未分歧且在 $p$ 完全分裂的非阿贝尔商。若 $\tau_P\ne0$，则 $p$ 的每个位在 $H/E$ 中完全分歧。令 $F=(k_*)_{\mathfrak p}=\mathbf Q_{p^2}$ 表示未分歧二次局部域，以帽表示同一位上的完备化；$\widehat E/F$ 全温和分歧，阶 $e$。$\widehat H/F$ 的两个正**上编号**跳和中心 $\widehat H/\widehat L$ 唯一的**下编号**跳 $s$ 为
$$
\begin{array}{c|c|c}
 &\widehat H/F\text{ 正上跳}& s\\ \hline
 W(\bar P)\ne0 & 1/e,\quad 1/(p-1)&p^3+1\\
 W(\bar P)=0 & 1/e,\quad 1/(p(p-1))&p+1 .
\end{array}
\tag{HB.1}
$$
本篇确定原算术标记选择的扩张与分歧，不先验排除任一行，也不把其跟 R1470 的混合中心扩张混用。

## 1　真实中心及全部非 p 位

按 R1470 §1 真 $\operatorname{Gal}(L/E)=E_0[p]$，作用为 $Q\mapsto Q+S$，其非零性由原自由生成元和素于 $p$ 的 $[E:\mathbf Q]=4e$ 支付。R1457 (ET.2) 的 $h_S$ 在 $E(E_0)$ 上满足
$$ h_S(U)^p=\Phi(U+S)/\Phi(U). $$
在 $U=Q$ 处可求值。R1470 §3 证明的 theta 交换子为 $e_p(S,T)^{-1}$，且每个提升的 $p$ 次幂为一。若 $\Phi(Q)$ 已是 $L$ 内 $p$ 次幂，则给每个 $S$ 的真正作用在所选根上与 $h_S(Q)$ 仅差 $\mu_p$；由此得到的二上同调类平凡，而非退化交换子给出矛盾。故 $[H:L]=p$，这些提升组成上述群。它在 $k_*$ 上正规：任一 $k_*$ 自同构保 $\Phi$ 和 $P$，送 $Q$ 到某 $Q+S$；(ET.2) 保所添的根域。它在 $E$ 上的中心正是作用于根的 $\mu_p$，温和 Cartan 的共轭作用为行列式 $\omega$。

好位 $\ell\nmid 6p$（包括 $d$）上，$P$ 取有限坐标且 $\bar P\ne O$。$[p]$ 的逆纤维有限 étale，所以 $L/E$ 未分歧。因 $[p]\bar Q=\bar P\ne O$，$\bar Q$ 不是任何 $p$ 挠点，亦非 $O$。$T_6$ 与非零 $p$ 挠不碰撞；除法多项式的首系数 $p$ 为单位，故 $\Phi(Q)$ 为单位。这样的单位的 $p$ 次根在未分歧扩域中。

二处按 R1361 §1 添 $u^3=2$，实取 $X=u^2x',Y=1+2y'$ 的好模型。$P,T_6$ 的 $x'$ 约为零，均约到非零三挠。三处添 $u^4=3$，用 $X+1=u^2x',Y=u^3y'$，$P,T_6$ 均约到 $x'=0$ 的非零二挠。两处皆有 $[p]\bar Q=\bar P\ne O$，故原 $Q$ 有限且不同于任一 $p$ 挠点的约化。对每一 $V\ne0$、模正负取一次，
$$
 \frac{X(Q)-X(V)}{X(T_6)-X(V)}
       =\frac{x'(Q)-x'(V)}{x'(T_6)-x'(V)}
$$
两端所用的差在好模型均是单位，因为横坐标相等只可能两点互为正负。这一完整乘积正是 $\Phi(Q)$，原缩放的竖直因子全消。$[p]$ 的有限 étale 纤维和单位开根在此两小扩域上仍均未分歧，而小扩域次数分别整除 $3,4$，素于 $p$。$H/E$ 是 $p$ 扩张，故原底亦未分歧。$p$ 处的 $Q$ 约化非零，$X(Q)$ 整，R1361 §2 证明 $\Psi_p(X)$ 在 $\mathbf Z_{(p)}[X]$ 模 $p$ 为非零常数。故 $\Phi(Q)$ 在所有有限位实际是**单位**。特别上述非 $p$ 断言对全部原 $Z$ 支撑成立。

## 2　p 位是全分裂或全分歧

在所选 $p$ 位 $(3d/p)=1$；$F$ 如上，$\bar P\in E_0(\mathbf F_p)$。好超奇异特殊纤维 $\operatorname{Frob}_p^2=[-p]$，故 $[p]\bar P=-\bar P$ 且整个 $E_0(k)$ 被 $p+1$ 消去。$\widehat E/F$ 为阶 $e$ 的全温和扩张，惯性在几何标记 $E_0[p]=k$ 上给满乘法群；这也由任一非零 $p$ 挠形式参数的深度 $1/e$ 与 CM 次数上界得出。

$\tau_P=0$ 时，$P$ 在 $F$ 内有 $p$ 逆点 $Q_0$。确实 $p+1$ 杀约化，而 $p>3$ 时形式对数等距地把 $\widehat E_0(p\mathcal O_F)$ 送至 $p\mathcal O_F$；$\log([p+1]P)\in p^2\mathcal O_F$，故 $[p+1]P$ 在该形式群内可除 $p$，再减去 $P$ 即得 $Q_0$。$\bar Q_0=-\bar P$，故 $X(Q_0)\equiv A\pmod{p\mathcal O_F}$。由 $\Psi_p$ 模 $p$ 的非恒定系数全零、$c_p$ 为单位，
$$ \Phi(Q_0)/\Phi(P)\in1+p^2\mathcal O_F\ \subset F^{\times p}.$$
(DP.1) 于是给 $\Phi(Q_0)\in F^{\times p}$。任何 $Q=Q_0+S$ 与此值只差 (ET.2) 的 $p$ 次幂，故整个 $\widehat H/\widehat E$ 分裂。

若 $\tau_P\ne0$，则 $P\notin pE_0(F)$，亦不在 $pE_0(\widehat E)$：若在后者，对点取迹再用 $(e,p)=1$ 即下传。当地 $\operatorname{Gal}(\widehat L/\widehat E)$ 是非零 Cartan 稳定平移子群，故为整个 $k^+$。此外它的未分歧商是温和惯性 $k^\times$ 的平凡模（$\widehat E/F$ 完全分歧，未分歧扩张来自 $F$ 的剩余域）；$k^+$ 无此商，故 $\widehat L/\widehat E$ 完全分歧。$\widehat H/\widehat E$ 的惯性满射到该平面，任两独立平移的提升给非零中心交换子。因此惯性等于整个 Heisenberg 群。此论证也给原 $p$ 上每个位同一分解类型。

## 3　第一跳、Kummer 深度和温和角色

设 $\tau_P\ne0$，$t=T(Q+P)$ 为 $O$ 的真形式参数。则 $[p](Q+P)=[p+1]P$ 深度恰一。好超奇异 $p$ 系列模 $p$ 首项为单位乘 $T^{p^2}$，线性项为 $pT$，其余低次系数被 $p$ 除尽。故 $v_p(t)=1/p^2$：若深度 $\ge1/e$ 则 $p$ 倍深度严格大于一；若小于此界，$p^2$ 次项是唯一最低项。令 $\pi$ 为 $\widehat E$ 的 uniformizer。$v_{\widehat L}(p)=p^2e$，$v_{\widehat L}(\pi)=p^2$，$v_{\widehat L}(t)=e$，故 $\pi/t$ 是 $\widehat L$ 的 uniformizer。每非零 $g\in\operatorname{Gal}(\widehat L/\widehat E)$ 平移以非零 $p$ 挠点，整形式群加法给 $v_p(gt-t)=1/e$。从而
$$ v_{\widehat L}\bigl(g(\pi/t)-\pi/t\bigr)=p^2+p^2-2e=2 . $$
该平面扩张唯一跳为一（其上、下编号在这个跳相等）。

令 $K_p=(\Phi(X)-1)/p\bmod p$ 为 R1361 的真实归一，在特殊纤维 $D K_p=-W^p$。在 $-P$ 的整平移盘，以 $T$ 为相对于 $-P$ 的原形式参数，展开
$$
  \Phi(-P+T)/\Phi(-P)=1+p\sum_{j\ge1} b_j T^j,\qquad b_j\in\mathcal O_F .
$$
这在 $\mathcal O_F[[T]]$ 先成立，再代 $T=t$；$\Phi(-P)=\Phi(P)$ 已是 $p$ 次幂。归约后的级数 $\sum\bar b_jT^j$ 等于平移 $K_p$ 减其在 $-P$ 处的值。若 $W(\bar P)\ne0$，则 $\bar b_1\ne0$，所得 Kummer 代表在 $\widehat L$ 的深度恰为 $n=p^2e+e$，$p\nmid n$。若 $W(\bar P)=0$，则由 $D K_p=-W^p$ 及 $D$ 为单位乘 $d/dT$，该级数导数在 $T=0$ 消至至少 $p$ 阶。因此 $\bar b_1,\ldots,\bar b_{p-1}$ 全零，允许 $\bar b_p\ne0$。代入后深度至少 $p^2e+pe$，包括前 $p-1$ 项的额外因子 $p$，未令 $p$ 次幂项直接为零。

具体使用局部 Kummer 单位过滤如下。基域为 $\widehat L\supset\mu_p$，其 $v_{\widehat L}(p)=p^2e$；临界深度 $c=pv_{\widehat L}(p)/(p-1)=p^3(p+1)$。对于非平凡、全分歧的单位线，其最大可达深度 $n_*$ 满足 $0<n_*<c$ 且 $p\nmid n_*$，中心循环扩张的唯一跳为 $s=c-n_*$。代表的实际深度 $n<c$ 若素于 $p$，便是最大深度，因为任何非临界 $p$ 次主单位的首深度小于 $c$ 时为 $p$ 倍。见 Chandan Singh Dalawat, [Further remarks on local discriminants（2010年v2）, §1, pp. 1–2](https://arxiv.org/pdf/0909.2541#page=2)，其中写 $e_1=v_{\widehat L}(p)/(p-1)$。特别 $p\nmid s$。由上一段得
$$
 W(\bar P)\ne0:\ s=c-(p^2e+e)=p^3+1;\qquad
 W(\bar P)=0:\ 0<s\le c-(p^2e+pe)=p^2+p .
$$

最后补上后一个不等式所缺的**实际角色**。$\widehat H/F$ 已证明 Galois 且全分歧，$v_{\widehat H}(p)=p^3e$。其阶 $e$ 温和商在任一 $\widehat H$ 均匀元首系数上的作用记为 $\theta$，这是阶恰 $e$ 的字符。$\zeta_p-1$ 在 $\widehat H$ 的整数深度恰 $p^3(p+1)$；温和元在其首系数的作用一方面是 $\theta^{p^3(p+1)}$，另一方面是 $\omega$。故 $\omega=\theta^{p+1}$，因为 $p^3(p+1)\equiv p+1\bmod e$。此推导不必在两个互为 $p$ 共轭的 CM 标号中选一条。中心循环群的唯一跳 $s$ 也是它嵌入 $\widehat H/F$ 后所处的最后下编号（下编号与子群相交相容）。取中心生成元 $z$，其在均匀元 $\varrho$ 上满足 $z(\varrho)/\varrho=1+b\varrho^s+\cdots$，$\bar b\ne0$。惯性的共轭作用正乘 $\theta^s$；亦即局部群 $G_s/G_{s+1}$ 的标准均匀元嵌入，见 [Darrin Doud, Wild ramification in number field extensions of prime degree（2003）, §4](https://mathdept.byu.edu/~doud/Papers/Note.pdf#page=3) 所引 Serre《Local Fields》Ch. IV §2, Prop. 9。中心在根上是实际 $\mu_p$，故 $\theta^s=\omega=\theta^{p+1}$，即
$$                       s\equiv p+1\pmod{e} . $$
在 $0<s\le p^2+p$ 中仅有 $p+1,p^2+p$ 两项。后者被 $p$ 整除，与全分歧单位 Kummer 线矛盾，所以小跳准确为 $p+1$。这一步允许 $p$ 次 Taylor 项改变代表，不曾以其未化简深度作为真实跳。

由上编号的商相容性，$\widehat H/\widehat E$ 在上编号一之前全群；其后在最终消失前正是中心（中心的下跳均大于一）。首跳的下编号也是一。以后从下到上斜率是 $1/p^2$，故其次上跳为 $1+(s-1)/p^2$。再经全温和 $\widehat E/F$ 除以 $e$，即 (HB.1)。对 $\widehat H/\widehat L$ 本身上下跳相等；表中没有将它的下跳直接除 $e$。

此判据依赖原 $Q$ 与 $\Phi(P)=\pm Z^p$，将固定值 $W(\bar P)$ 识别为指定中心的两种精确分歧类型。已登记的奇权值、$\tau_P$ 的无条件非零以及原异常点的全排均未由此推出。全文数学纸证。

## 来源与范围

- [R1361](R1361-original-equal-index-division-polynomial-and-supersingular-derivative.md) §§1–3及(DP.1, DP.3)：同一除多项式、小素数好模型、模p常数及 $\partial K_p=-W^p$。
- [R1363](R1363-original-equal-index-truncated-primitive-and-Legendre-Hasse-condition.md) §3：同一 $W=-XYB_n(X^3)$；[R1366](R1366-original-three-isogeny-preimage-units-and-elliptic-second-digit.md) §4：原第二位与 $\tau_P$ 的单位尺度。
- [R1457](R1457-original-even-division-translation-and-rational-Tate-residue.md) (ET.2)、[R1470](R1470-original-oriented-division-factors-and-mixed-Weil-commutators.md) §§1、3：原除点平移群、真函数提升、Weil交换子及指数p。R1470的混合域M另含p²挠点，本篇没有将其混同L。
- Chandan Singh Dalawat, *Further remarks on local discriminants*, arXiv:0909.2541v2，2010-11-25，§1，PDF pp.1–2：[原文](https://arxiv.org/pdf/0909.2541)。这里用混合特征局部Kummer过滤；未引用该文等特征的Prop.14。
- Darrin Doud, *Wild ramification in number field extensions of prime degree*, *Archiv der Mathematik* 81 (2003), 646–649，§4：[作者原文](https://mathdept.byu.edu/~doud/Papers/Note.pdf)、[作者书目信息](https://uamte.math.byu.edu/~doud/Note.html)；Jean-Pierre Serre, *Local Fields*, GTM67 (1979), Ch.IV §2, Prop.9。仅使用温和共轭在下编号层的角色公式，不套用Doud关于次数p扩张的整体分类到Heisenberg群。

所有局部值、两种编号与原曲线规范均在正文固定。$\tau_P=0$、$W(\bar P)=0$ 两支以及原奇权首层同时为零的情形全部保留；O0–O6继续开放。
