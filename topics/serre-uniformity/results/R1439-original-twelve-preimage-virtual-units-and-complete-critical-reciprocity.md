# R1439：原十二个六同源原像的完整临界互反式与同一三根的反向读取

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume / root。**已证明所述全部必要行及原同源读取；未证明指定值不共同消失。**沿 R1437 的四个固定原点与充分大素数，以下只给同一原分母的必要条件。原始行保留椭圆第二位，五项分类在它非零的分支使用。所有代数均为纸证。

## 一　两侧的虚单位

写 $E:Y^2=X^3+1,\ K_0=\mathbf Q(\sqrt{-3}),\ \pi=\sqrt{-3},\ T=(0,1),\ T_i=(-\zeta^i,0)$，$\zeta=\zeta_3$。取 R1435 的 $W=-Q-\pi R,\ 2W=Q,\ \pi W=R,\ [2\pi]W=P$；$\Theta=\ker[2\pi]=E[2]\oplus\langle T\rangle$ 的十二个点全在 $K_0$。$H=H_2H_3$ 为 R1435 §6 的固定二十四次域。设 $P$ 为固定 $G_d$ 在这个模型上的点，存在原 $B_p=Z^p>1$，$p\equiv-1\bmod12$ 且在 $\mathbf Q(\sqrt{-d})$ 惰。$H/\mathbf Q(\sqrt{-d})$ 为 $C_4\times C_3$，由 R1366 §1、R1368 §1 及原交域，复共轭 $\iota$ 在两个循环因子上均取逆。故在 $K_0$ 惰、在 $\mathbf Q(\sqrt{-d})$ 惰的本题 $p$，Frobenius 是 $\iota$ 的共轭：在 $\iota r^b g^a$ 中，$K_0$ 惰迫四阶旋转指数 $b$ 偶，再用 $C_4\times C_3$ 的共轭。这给 $H/K_0$ 在 $p$ 全分裂。固定一个 Frobenius 等于 $\iota$ 的位置，$\iota W=-W$；用 $dX/(2Y)$ 写 $\tau=\overline{\log_E([p+1]W)/p}\in\mathbf F_{p^2}$，则 $\tau^p=-\tau$。$\tau$ 与原 $G_d$ 的第二位只差非零微分尺度，因 $[2\pi]$ 与原固定扭的尺度均为 $p$ 单位。

每个 $t\in\Theta$ 选 $h_t\in K_0(E)^\times$，除子 $6[t]-6[O]$；$6t=0$ 给主性，取原点首系数一便在 $K_0$ 定义，$h_O=1$。全部固定标记的函数与其平移满足
$$
             a_t=h_t(-[p]W)/h_t(W)\in H^\times
$$
的每个非 $p$ 赋值为 $p$ 倍。实付局部如下。对 $2,3,d$ 过固定好模型：在 $2$ 用 $X=2^{2/3}x',\,Y=1+2y',\,y'^2+y'=x'^3$，原 $P$ 约为 $x'=0$ 的非零三挠；在 $3$ 用 $X=-1+\sqrt3 x',\,Y=3^{3/4}y'$，$9\mid A+1$ 及 $Y(P)^2=A^3+1$ 给非零二挠 $(x',y')=(0,0)$（$v_3(Y(P)^2)=v_3(A+1)+1$）。在 $d$ 原好模型上 $\bar P$ 为非零二挠。故 $[2\pi]$ 在好模型延拓后，$W$ 与 $-[p]W$ 都不可能碰到任何水平核截面。光滑 proper 好模型的几何特殊纤维不可约；$h_t$ 的垂直重数因而在两处 section 评价中相同，比值为单位。这同时处理核截面彼此在坏剩余特征碰撞的情形。其余好位 $\ell\nmid 6dp$ 的 $\bar P\ne O$，$W$ 同样避开核；若 $-[p]W$ 遇其一截面，则 $\ell\mid Z$，原 $[2\pi]$ 在形式群上的微分为单位，接触深度精确为 $p v_\ell(Z)$，取整数赋值再乘当地分歧指数。只有这一水平深度可在比中存留。$p$ 位两点同约化而避全部核，实际首项为 $\ell(a_t)=-\tau(D\log h_t)(\bar W)$，$D=\omega^{-1}d$，$\ell$ 为杀 Teichmüller 后的 $\log/p\bmod p$。无需确定任何单位格的标量。

在 R1437 原 $T_p^0=K_0(E[p])$ 中固定 $V_0\ne O$ 与同一 $\zeta_p$。该扩张全局次数 $p^2-1$，在 $p$ 全分歧；$H/K_0$ 在 $p$ 未分歧，故两域交仅 $K_0$。对 $u,b\in\Theta$，将 R1437 的两个 $\xi$ 换为 $X(W+u),X(W+b)$，保留同一实际挠标记 $V_v$、逆范数权 $h_v$ 及全部乘积，得 $w_{u,b}$。它也是 $p$ 虚单位。每个发生的好位碰撞在 $\pm V_v$ 的横坐标是简单参数，$[p]$ 和 $[2\pi]$ 都是当地 étale，深度精确为 $p v_\ell(Z)$。在上述 $2,3,d$ 的真好模型，原像的约化非 $O$，阶整除 $12\operatorname{ord}(\bar P)$，与 $\bar V_v$ 的阶 $p$ 不同；故好横坐标的差为单位，原横坐标的共同尺度在比中抵掉。$p$ 的规范、形式有限窗及 $p+1$ 临界层完全等同 R1437 §§2–3。写
$$
 Y_u=D_p(\overline{X(W+u)}),\qquad
 D_p(x)=-2\sum_{h=1}^{(p+1)/6} x^{3h}
          [z^{(p+1)/6-h}]P_0(z)^{-1}
$$
并沿 R1437 定 $\Gamma^p=-\Gamma$。当地 $(a_t,w_{u,b})_p$ 指数是公共非零因子乘 $\operatorname{Tr}(\ell(a_t)(Y_u-Y_b)/\Gamma^p)$。各非 $p$ 处均为两个 $p$ 虚单位的平凡驯符号。

## 二　十二位求和与全部标记的商

写二挠特征 $\chi_i$ 在 $T_i$ 为 $+1$，在其余两个非零二挠为 $-1$，在三挠为一。每个 $\sigma\in\operatorname{Gal}(H/K_0)$ 唯一给
$$
                   \sigma W=sW+u,\qquad u\in\Theta,\quad s=\chi_0(u).
$$
确实选择三循环 $gQ=Q+T$、固定 $H_2$，得 $gW=W-T$；对 $b=1,2$，提升翻 $r_b$ 而固定 $K_0$ 的元素使它在 $H_3$ 为指定换位 $Q\mapsto-Q$，因两个限制在交域均反号。实际 $R\mapsto-R+T_b$，于是 $W\mapsto-W+T_b$。十二个 $u$ 互异；同域中所有 $\Theta$ 截面固定。$\iota$ 固定 $T,T_0$，交换 $T_1,T_2$。

对两个非平凡的 $\Theta$ 字符 $\eta,\chi$，记
$$
 K_\eta=\tfrac16\sum_{t\in\Theta}\eta(t)^{-1}D\log h_t,\qquad
                 Y_\chi=\sum_{t\in\Theta}\chi(t)Y_t .
$$
商掉所有水平常数，$D\log h_t(Z+u)=D\log h_{t-u}(Z)-D\log h_{-u}(Z)$，由除子直接成立。因此 $K_\eta(Z+u)=\eta(u)^{-1}K_\eta(Z)$、$K_\eta(-Z)=-K_{\eta^{-1}}(Z)$。其十二个简单极均有非零留数。一切零组成平移自由的一个十二点轨；除子的点和为零给每个零点的十二倍为 $O$。固定 $W$ 非挠，故全部 $K_\eta(W)$ 均非零，约化后仅需删固定有限例外。

每一组整数权的互反式先作毕，再把所得 $\mathbf F_p$ 线性方程的外部标量延到 $\mathbf F_{p^2}$ 作 Fourier 分解。非平凡 $\chi$ 的和零，故恰由 $w_{u,b}$ 的差生成。若 $\eta\chi$ 非 $1,\chi_0$，平移中 $\chi_0=1$ 的六核上正交，故总和恒零。其余两种依序置 $\epsilon=+1,-1$，在下面写 $K_\eta$ 以代表原 $\bar W$ 处的值。在 $\tau\ne0$ 支，每行准确为
$$
 K_\eta Y_\chi+\epsilon K_{\eta^{-1}}Y_{\chi^{-1}}
 -
 K_{\eta^{-1}\circ\iota}Y_{\chi^{-1}\circ\iota}
 -\epsilon K_{\eta\circ\iota}Y_{\chi\circ\iota}=0.                    \tag{A}
$$
在一般支应保左侧整体乘 $\tau$。计算时，固定 $K_0$ 的十二个位置将 $K_\eta(W),Y_\chi$ 依序送至 $s\eta(u)^{-1}K_{\eta^s}(W),\,\chi(u)^{-1}Y_{\chi^s}$，同时 $\tau\mapsto s\tau$；故除公共标量前两项各重六。剩余域迹的另一个嵌入必须将外部的 Fourier 系数保持不动，因此先把两字符都取逆，再对实际值取 $p$ 次幂。实际 $K_\eta^p=-K_{\eta\circ\iota},\,Y_\chi^p=Y_{\chi\circ\iota},\,\tau^p=-\tau,\,(\Gamma^p)^p=-\Gamma^p$ 给 (A) 后两项。没有在 Hilbert 指数内以非素域数作幂。

若 $\theta$ 是非平凡三挠字符，$\chi,\chi^{-1}$ 的两种写法互相重复。除自动行之外，(A) 的五种读数为：$\chi=\theta$ 配 $\eta=\chi_0\theta^{-1}$；$\chi=\chi_0\theta$ 配 $\eta=\theta^{-1}$；$\chi=\chi_1,\eta=\chi_1$；以及 $\chi=\chi_1\theta$ 分别配 $\eta=\chi_1\theta^{-1},\chi_2\theta^{-1}$。这里只是按对称性列出五种，未假其在指定原点线性独立。第一种与 R1437 的三原像必要行同源。最后两种须同时保留相同与相反二方向的 $\epsilon$ 以及 $\iota$，不从一个交叉项断言非零。这一组使用真实固定 Mordell 曲线的非零高 $p$ 挠，而先前射影模三札记中在指定临界槽相消的 $A_d/F$ 读取用另一条曲线。

## 三　反向读取与同一个三根函数

令 $W_j=W-jT,\ 2W_j=Q_j=(\xi_j,\nu_j)$，$\lambda_j=(1+\nu_j)/2$，并写
$$
     B_j^*=\sum_{t\in E[2]}\chi_0(t)D_p(X(W_j+t)).
$$
它在 $H_3K_0$ 的相应剩余域中：非平凡 $H/H_3K_0$ 自同构在 $W$ 上平移 $T_0$ 而 $\chi_0(T_0)=1$。固定 $H_3$ 而反转 $K_0$ 的 $\kappa$ 在此读数上变号，因为可取其提升 $W\mapsto W+T_1$，其余二标签的共轭交换保留 $\chi_0$。$\iota B_j^*=B_{-j}^*$。用实际低输入 $\lambda(-pQ_j)/\lambda(Q_j)$：其为两虚单位之比或同第一节以 $2W_j$ 拉回的除子；首系数是 $-(3\xi_j^2/2\lambda_j)\tau_Q$，$\tau_Q=2\tau$。固定 $K_0$ 的反射 $\iota\kappa$ 送 $\lambda_j$ 至 $1-\lambda_{-j}$、$\tau_Q$ 至 $-\tau_Q$ 且 $B_j^*$ 至 $-B_{-j}^*$。六位与剩余域迹给两项相加。因 $\lambda_j(1-\lambda_j)=-\xi_j^3/4$，得到
$$
                        \tau\sum_{j=0}^2 B_j^*/\xi_j=0 .               \tag{B}
$$

其核可与 R1437 的原三个 $n_j=n(w_j)$ 在特征零直接对照。选 $W_j$ 三个真实半根 $r_{a,j}^2=\xi_j+\zeta^a$、乘积 $\nu_j$，如 R1368 的切线构造。原射影三挠札记第三节给平方根 $\pi k\xi_j/(\xi_j-2)$，其中 $k^2=A+1$；它与 $r_{0,j}$ 的相对号对三个 $j$ 相同，因 $g$ 同时轮换所有原向量。故 $b_j=r_{1,j}r_{2,j}=\nu_j/r_{0,j}$ 满足 $b_j/\xi_j$ 等于同一非零常数乘 $n_j$，由 $n_j=c_K\nu_j(\xi_j-2)/\xi_j^2$。

四个 $H_t=X(W_j+t)$ 的首一多项式为 $F=u^4-4\xi_j u^3-8u-4\xi_j$，即真正倍点公式。按 $\chi_0(t)=\pm1$ 分成两个二次式
$$
 C(u)\mp 2b_j(u+1),\qquad C(u)=u^2-2\xi_j u+2-2\xi_j.
$$
用 $H_t=\xi_j+\sum r_{a,j}r_{b,j}$ 的相应变号直接可验。两对数导数相减，因 $(u+1)C'-C=u^2+2u-2$，得
$$
 \sum_t\frac{\chi_0(t)}{u-H_t}=\frac{4b_j(u^2+2u-2)}F.
$$
在同一 $E_0$ 以参数 $s$ 作特征零均匀化，$u=X(s)$、$Y=Y(s)$、$X'=2Y$、$X(2s)=u(u^3-8)/(4(u^3+1))$。置 $\mathcal C(s)=X'(s)\sum_j n_j/(X(s)-\xi_j)$。于是 (B) 与 R1437 经过同一 finite Taylor 截断，分别是
$$
 \tau[s^p]G(s)\mathcal C(2s)=0,\qquad
 \tau[s^p]\mathcal C(s)=0,\qquad
 G(s)=\frac{X(s)^2+2X(s)-2}{Y(s)Y(2s)} .
$$
确实 $\sum_t\chi_0(t)=0,\ \sum_j n_j=0$，故对每个 $s^{p+1}$ 的对数槽求导后无公共 $X'/X$ 项；末尺度 $p+1$ 是单位。唯一提取对象是所述有限系数。$G(s)=8s^2+O(s^4)$，因为 $X(s)\sim s^{-2},Y(s)\sim-s^{-3}$。这并不把 $G$ 的后续系数截去。

这里两种低层投影同样能从原十二标签严格下降。对 $\alpha=2,\pi$ 写 $X([\alpha]Z)=A_\alpha(X(Z))/B_\alpha(X(Z))$。固定 $U\notin E_{\rm tors}$，多项式 $A_\alpha(X)-X(\alpha U)B_\alpha(X)$ 的全部根为 $X(U+t)$，$t\in\ker\alpha$，互异、次数 $N(\alpha)$，首系数独立于 $U$。在两个 $U,V$ 的比中清掉首项和 $B_\alpha$，再将 $X=X(s)$ 代入。取有限对数 $s^{p+1}$ 槽，$[\alpha]$ 的形式对数尺度恰 $\alpha$，给
$$
 \sum_{t\in\ker\alpha}\!\big(D_p(X(U+t))-D_p(X(V+t))\big)
 =\bar\alpha^{p+1}\big(D_p(X(\alpha U))-D_p(X(\alpha V))\big).
$$
此处均为同一形式有限段中的 $p$ 整运算；$\bar\alpha$ 是所选处的剩余值，非另作共轭。故对非平凡剩余平移字符，取核和与原三点、四点读值一致，只差已写出的非零同源尺度。

在另一个纯半点行，置 $R=\pi W,\ a=k,\ b=r_1,\ c=r_2$，$X_{\epsilon}=A+a(\epsilon_1b+\epsilon_2c)+\epsilon_1\epsilon_2bc$。由 R1368 (HU.3) 同一 $\tau_R$ 或两个虚单位的直接 Taylor，在非零分支有
$$
       \sum_{\epsilon_1,\epsilon_2=\pm1}
                 (b\epsilon_2-c\epsilon_1)D_p(X_\epsilon)=0 .
$$
这是 $H_2/K_0$ 四个真位的符号迹；$U_1$ 对 $\epsilon_2$ 取负、$U_2$ 对 $\epsilon_1$ 取负，剩余 Frobenius 交换两者。其权除去 $a(\zeta-\zeta^2)/(bc)$ 后严格是 $(X_\epsilon^2-2AX_\epsilon+2-2A)/(X_\epsilon^2+2X_\epsilon-2)$：置 $v=\epsilon_1b+\epsilon_2c$，则 $(X_\epsilon+1)v^2=X_\epsilon^2-X_\epsilon+1$、$2av=(X_\epsilon^2+2X_\epsilon-2)/(X_\epsilon+1)$，直接代入。全部固定分母只排有限 $p$。未证明这几行或 (A) 的两个本原十二次行在四个指定的超奇异输入不能同时为零；$\tau=0$ 的整支也仍保留。

## root 核验及保留范围

root 从 R1366/R1368 的实际四阶与三阶标记、R1435 共同 W 及 R1437 的有限 Taylor/临界 Steinberg–AS 窗逐项核验。固定 H/K₀ 的十二个位置全分裂，H 与满 Cartan 挠域的交由 p 未歧/全分歧排除；2、3 的真正好模型及 d 的非零二挠约化均核。每个水平接触的深度是原 p vℓZ，垂直因子只在同一函数的两个 section 比中抵消，未删任何有限位。

独核 Kη 平移/取负、每个 Θ 点的非零留数、12 零点自由轨及 [12] 零结论。十二位中 τ 与 K 各有同一 s 号而相消；每个六元陪集的权给 A 的 ε，另一剩余嵌入须先对两个外字符取逆，才对实际值施 Frobenius。逐个十一非平凡 χ 分类得到五种行，未把其非零或线性独立当作已经成立。

对 (B) 的原低 λ 输入，六位的两分母准确合成 1/(λ(1−λ))=−4/ξ³，余迹乘二；两半点二次因子的乘积、对数导数分子 u²+2u−2 及 b_j/ξ_j 的共同 n_j 尺度全核。G(s) 中 X′(2s) 指在 2s 的不变导数值，并非再乘链式因子二；显示的 G(s) 来自完整通分，保其全部有限槽。两同源的首系数只在同一 U/V 比中消，α^(p+1) 未变成另一个共轭。纯半点权的两条 v 恒等式及最终有理商亦直接核准。

所有原始行都保 τ；只在明确 τ≠0 的支上除它。全部 a=1、τ=0、固定单位 p-log 全零支和变化指标问题仍在原 open 中；本篇不由五型、非零 Kη 或某个交叉项推四固定点排除。全文纸证，未执行数学程序。
