# R1683　原全部高 Hodge 读数的 Frobenius 误差与两条饱和测试的剩余首位

2026-12-01。沿 R1636、R1642、R1651、R1673–74、R1679、R1681–82 的同一原 good CM 截面、饱和 $\mathcal M$、$V=I/pI$ 及有限尾。$p=6k-1\equiv11\bmod12,\ p>37,\ n=k-1,\ m=3k-1$。本篇计算 (1651.18) 中**完整** $G_\star$ 的系数 Frobenius；实际高度二函数与高读数各自的外系数误差必须一起计算。所得误差恰是原第一行的一个标量倍。随后在 R1674 两条真正的 whole 输入可同时规范为有理首中心的分支，得到仅涉及实际 $Z_\Omega$ 的两条指定检验。

## 一、整核和两个不同的周期窗口

取原有理共同根 $w_0\in\mathbf F_p^\times$，$y_0=-3A_1^6w_0$。R1682 给可用的整核 $y=[y_0],\ x=A_\diamond^3 y$，其中 $A_\diamond=B_1\widehat\vartheta$，$\widehat\vartheta\equiv-1\bmod p^{p-1}$。记 $c=B_1^{p+1}\in W^\times$；由 $B_1=\chi\,\sigma\kappa_{\rm src}$、$\chi^3=1$ 有
$$
 \bar c=\overline{N(\kappa_{\rm src})}\in\mathbf F_p^\times,\qquad
       \lambda_c=\overline{\frac{\sigma c-c}{p c}}\in\mathbf k .
$$
不令 $c=[\bar c]$。R1676 的第二个常数比较与 $C_*\in\mathbf Z_p^\times$ 给 $\bar K_\diamond\in\mathbf F_p^\times$。

令 $z=\mathcal S(t),\ t=\widehat\vartheta\zeta,\ b=(1-z^3)^{1/3},\ F=F(z^3),\,G=G(z^3),\,\xi=zG/F$。$F,G$ 是特征零水平解，不先将高系数约模 $p$。对剩余首中心 $S$，任取整多项式提升 $\widetilde S$；设
$$
       S_F(z)=-z^2b^{-2}\widetilde S(b),\qquad
                     \rho=F^{p+1}S_F(z)\,dz .
$$
代 $\widetilde S$ 只为计算 $g_\Omega$ 的约化；不是将 (1651.17) 的实际 $\nu_{\rm ord}(\Omega)$ 首位替掉。定义 $\widetilde f(z)\in z^{-p-1}\mathbf Z_p[[z]]$ 为同一物理
$\mathfrak f=\mathcal V_p(b^3)/((1-b^3)^{2k}A(b)^{p+1})$ 的有理系数整 Laurent 提升。可逐系数提升 $\mathcal V_p,A$，因为 $A(1)=A_1$ 是单位，且 $(1-b^3)^{2k}=z^{p+1}$。所有计算独立于所取提升；先从整物理拉回取约化保证此点。

HT.(8),(13) 的标准实际周期按特征零的次数给
$$
 \phi_0(t)=1+t^{p+1}/p+O(t^{2p+2}),\qquad
 \phi_1(t)=t+O(t^{p^2}).
$$
确实递推中 $a_1=1+t^{p+1}/p$、后一个 $a$ 增量的次数至少 $p^3+1$；$t_1-t_0$ 的次数至少 $p^2$，之后不降。KH 与 (1651.2) 在这一同一标记上给 $\xi=B_1\phi_1/\phi_0$ 和 $L_H=F/\phi_0$。令 $u=\xi/A_\diamond$，组合反演与第二式遂给
$$
 \zeta=u\{1+(\xi/B_1)^{p+1}/p+O(\xi^{2p+2})\},\qquad
 \phi_0(t)^{-p-1}=1-(p+1)(\xi/B_1)^{p+1}/p+O(\xi^{2p+2}).
 \tag{1}
$$
此处余项允许 $p$ 分母。它们由**次数**排除；不先对逐项含 $1/p$ 的幂级数作有限域换元。原 integral Hodge 行相应的字面微分为
$$
 \widehat g_{\widetilde S}(\zeta)\,d\zeta
       =K_\diamond A_\diamond^{-m-1}\rho\,\phi_0(t)^{-p-1}.
 \tag{2}
$$
这里 $d\mathcal S/dt$ 与 $dt=\widehat\vartheta\,d\zeta$、$H_1=B_1H_F'(0)$ 都已计入。(2) 左侧的约化是原 $g_\Omega$，全部系数整，最低阶至少二。

## 二、实际 top 与高度二主部的同一系数比较

对 $j=3i,\ 1\le i\le k$ 写
$$
\begin{split}
 L_j&=\operatorname{Res}_0\rho\,\xi^{j-m-1},&
 H_j&=\operatorname{Res}_0\rho\,\xi^{j-m-p-2},\\
 F_j&=\operatorname{Res}_0\rho\,\widetilde f\,\xi^{j-m-1},&
 V_j&=\operatorname{Res}_0\rho\,\widetilde f\,\xi^{j-m+p}.
\end{split} \tag{3}
$$
$L_j,V_j$ 只需 $z$ 次数至 $m$ 以内的安全系数，故整；$H_j,F_j$ 不分开先约化。对有理 $\widetilde S$ 它们都是 $\mathbf Q_p$ 元。取 $a_j=j-m-p-2,\ d_j=j-m-2p-3$。用 (1–2) 在物理参数中求留数，把 $x^i$ 中的 $A_\diamond^j$ 与变量替换的幂合并：
$$
\begin{array}{ll}
 (K_\diamond y^i)^{-1}x^i[\zeta^{m-j}]\widehat g_{\widetilde S}
       =L_j,\\[2pt]
 (K_\diamond y^i)^{-1}x^i[\zeta^{m+p+1-j}]\widehat g_{\widetilde S}
       =\widehat\vartheta^{p+1}\{cH_j+d_jL_j/p\},\\[2pt]
 (K_\diamond y^i)^{-1}x^i[\zeta^{m-j}]\widetilde f(\mathcal S(t))\widehat g_{\widetilde S}
       =F_j+a_j V_j/(pc).
\end{array} \tag{4}
$$
例如第二行的 $\zeta$ 幂是 $j-m-p-2$，再乘 Hodge 项 $-(p+1)$ 正得 $d_j$。第三行虽是 $m$ 槽，却因 $\widetilde f$ 有 $p+1$ 阶极，须保带 $a_j$ 的同一补项。余项含 $\xi^{2p+2}$，乘 $\rho$ 阶至少二，即使再计高槽或 $p+1$ 阶物理极，$j\ge3,\ m<p$ 仍使所有漏项的留数为零。对 $j=m+1$，$L_j=0$ 而 $H_j,F_j$ 仍可能有贡献；这里从未删除原临界列。

因为 (4) 第二行整，
$$
       p c H_j\equiv-d_j L_j\pmod p.                              \tag{5}
$$
为核第三行的分子还须使用实际 display (1642.22)：$\mathfrak f(\mathcal S(t))=t^{-p-1}+Z(t)-Z(t)^p$，$Z(t)$ 在 CM 正则。故 $t^{p+1}\mathfrak f(\mathcal S(t))=1+O(t^{p+1})$ 模 $p$。特征零 (1) 给 $\xi=B_1t(1+O(t^{p+1}))$，其中 $0,\ldots,m$ 的有限窗整，且 $\mathcal S$ 为整可逆参数。于同一低窗
$$
         \xi^{p+1}\widetilde f(z)\equiv c\pmod{p,z^{m+1}},
              \qquad V_j\equiv cL_j\pmod p .                       \tag{6}
$$
第一式表示先截到 $z^m$ 再约化；没有把整条 $\xi$ 当作 $\mathbf Z_p$ 形式参数。相乘取 (3) 所列有限留数即给第二式。由 (4) 第三行也可知 $pF_j$ 整。这样两个高阶有理矩均至多有简单 $p$ 分母。

## 三、全 $G_\star$ 的 Frobenius 误差

先对 $\widetilde S\in\mathbf Z_p[b]$。写 $B_j=\binom{3/2}j,\ C_j=\binom{5/2}j$，均在 $\mathbf Z_p$。代 (4) 入 (1651.18)，除去剩余 $\bar K_\diamond$ 后，第 $i$ 个 summand 是下列**整和**的约化：
$$
 y^i\left[
 -B_j\{F_j+a_j V_j/(pc)\}
 +(B_j-\tfrac35 C_j)\{cH_j+d_j L_j/p\}
 +C_{\rm high}[w_0]^{2k}\frac{B_j L_j}{j+1}\right] .             \tag{7}
$$
写 $C_{\rm high}$ 时任选其有理整提升。原 $G_\star$ 第二括号第一项有因子 $\vartheta^{-p-1}$，整个 (4) 第二行有 $\widehat\vartheta^{p+1}$，二者剩余均为一，且整括号先合再约简；故 (7) 不损失 $\widehat\vartheta$ 的高槽 carry。$C_{\rm high}$ 与 $j+1$ 项是完整上尾，皆有理；$j=m+1$ 时其零只来自 $L_j=0$。两个 binomial 的组合保原 critical 四分之一。

对 (7) 作 $\sigma-1$，$F_j,H_j,V_j,L_j,y$ 均为有理数，只有 $c$ 需比较。$\sigma c-c\in pW$，(5),(6) 使归一到 $\lambda_c y_0^i\bar L_j$ 的系数为
$$
 B_j a_j-(B_j-\tfrac35 C_j)d_j
       =(p+1)B_j+\tfrac35 d_j C_j
       \equiv -\tfrac12 B_j\pmod p .                               \tag{8}
$$
这里 $a_j-d_j=p+1$，$d_j\equiv j-5/2$，而 $(j-5/2)C_j=-(5/2)B_j$ 是字面有理二项式恒等式。分母均为单位，亦不以 $B_j L_j\ne0$ 为前提。把 $\bar K_\diamond\in\mathbf F_p^\times$ 乘回、对 $i$ 求和，(4) 首行给原 $R_0(x_0)$。于是对任何物理首中心 $S$，有
$$
 \boxed{\quad G_\star(S)^p-G_\star(S^{(p)})
                  =-\tfrac12\lambda_c\,R_0(x_0;S^{(p)}).\quad}     \tag{9}
$$
其中 $S^{(p)}$ 只对多项式的外系数施 $p$ 次幂；右侧按同一 $w_0$、原 $x_0=w_0/\bar\beta_{\rm src}$、两个实际物理框评价。一般式由在 $\mathbf F_p$ 定义的 $\mathscr D$ 输入基逐项扩标得到。没有对相应 SS 节点或 $x_0$ 擅施 Frobenius。特别当 $S\in\mathbf F_p[b]$ 且 $R_0(x_0;S)=0$ 时，含全临界、top、$\mathfrak f$ 与上尾的 $G_\star(S)$ 本身在 $\mathbf F_p$。

## 四、两条实际 whole 输入余下的算术读数

先设一条实际 whole $\Omega$ 有 $S=\mathcal S(\bar\Omega)\in\mathbf F_p[b]$。唯一 $\mathscr D T=S$ 的原规定次数 $T$ 在 $\mathbf F_p[b]$，可逐系数选 $\widetilde T\in\mathbf Z_p[b]$。R1682 的真 $W_\pm$ 于 $\mathbf Z_p$，所以 R1673 的 $\overline{\tau(\mathscr D\widetilde T)/p}$ 与 $\mathcal B_\star(T)$ 均在 $\mathbf F_p$；前项须先用该整 whole 中 $C_\star\bmod p=0$ 后除。后一项是三 CM 的总留数，$B_H(T)$ 保真实 $E=\overline{\mathscr D\mathcal A/p}$，全核为有理定义。$D(\Omega)=\bar\beta_{\rm src}^{-1}R_0'(x_0;\Omega)$ 同样在 $\mathbf F_p$，因为 (4) 第一行给 $w$ 的多项式 $\bar K_\diamond\sum_i B_{3i}(-3A_1^6w)^i\bar L_{3i}$。若 (1682.6) 通过，$N_y(\Omega)\in\mathbf F_p$；合 (9) 和 (1673.16) 得严格的必要行
$$
 \boxed{\qquad \mathcal A_\star\big(Z_\Omega^{(p)}-Z_\Omega\big)=0 .\qquad}
 \tag{10}
$$
这里取 $Z_\Omega$ 的原有界多项式系数 Frobenius，留数核的系数在 $\mathbf F_p$。由 (1673.19) (10) 即
$$
 \sum_{j=0}^{k-1}(3j+1)[X^{-j}](\bar\Psi_y/G)\,
 \left( [X^j]Z_\Omega((1-X)^{1/3}) \right)^{p}
 =
 \sum_{j=0}^{k-1}(3j+1)[X^{-j}](\bar\Psi_y/G)\,
             [X^j]Z_\Omega((1-X)^{1/3}).
$$
未删去 $j=0$。此条件消除了整个 $G_\star$ 以及有理参考首位；$Z_\Omega$ 仍由原 $\nu(\Omega)$ 确定。若换有理 $\widetilde T$，$Z$ 之差是 $\mathbf F_p$ 上的 $\mathscr K(U)$，不改 (10)；若换同类 whole 提升，加上的项经 $\mathcal A_\star$ 后由原共同根为零。(10) 仅判指定收缩的有理性；即便两条满足仍须同一有理数字并满足完整 (1682.6)，特别 $D=0$ 要求 $N_y=0$。

说明 (10) 确有两条指定输入。在 (1674.2–7) 的 $l=0<t,\ \bar c_h=0$ 分支，置
$$
 A_i=\ell_A S_{L^ig},\quad
        L_i=L_{\rm per}(\mathscr D^{-1} A_i),\qquad 0\le i\le3 .
$$
(1674.5) 中 $A_0=A,\ A_1^{\rm row}=-D_*(1-b^3)$，后两行来自同一 $\mathcal V_p$ 的线性 Cartier 和真实最高槽投影，皆在 $\mathbf F_p[b]$；此处行标 $A_1^{\rm row}$ 区别于尖常数 $A_1=P(1)$。R1264 §1 的 $L_{\rm per}(T)=[Y^k](T/A)(X(Y))$，$Y=X(G/F)^3$，明确给 $L_i\in\mathbf F_p$。R1674 的原配对给 $\bar b_i=\epsilon\kappa_{1233}L_i/\ell_A$。故用剩余单位 $(3\bar d_\zeta\epsilon^2\gamma^2\kappa_{1233}/\ell_A^2)^{-1}$ 的同一整提升乘实际 $\Omega_{\rm C}$、$\Omega_2$，其首中心逐字为
$$
 L_1 A_0-L_0 A_1^{\rm row},\qquad
 L_1 A_2-L_0 A_3+L_3 A_0-L_2 A_1^{\rm row}.                         \tag{11}
$$
两者均是实际饱和格的输入；该分支内 (1674.3) 已证明两者独立。两条 (10) 因而直接适用于 (11)。原 P3 成立时，$A_1^{\rm row}=-\chi^{-1}D(r)(1-b^3)$，$A_2,A_3$ 保原同一 $r=[H^{-3}]_{<k}+\rho_1 X^k+\rho_2 X^{k+1}$ 的下一、再下一 Cartier 行与真实最高项校正；没有更换原 P2 的加权端。即使 $\bar c_h=0$，其整 $p$ 位仍含在 $\Omega_2$ 的 $Z$；$v_p(\eta)=1$ 同理。其它 $t=l,\ l\ge1$ 或 $\bar c_h\ne0$ 的分支保 (1672.2)、(1674.2) 所有整项及任一真实可归一中心，不对实际高位 period 强加有理性。两条 (10) 可能同时为零；本文没有证明其一在所给 $w_0$ 必不为零。


这个必要条件在未饱和的原偶 Hecke 轨上不需 $l=0<t$。R1233.(10–20) 对每个 $j\ge0$ 已给同一算术整 whole 行 $\lambda_j(x)=\mathscr B(D_\delta Q_{\mathcal H}^{\,2j+1}v_{\mathcal H},x)$；把凑成的两角色同时除去该文的公共单位 $d_\zeta\kappa_{1233}/\gamma^2$，其原输入为
$
         T_j=b^2(A_C B_C)^j t_--(B_C A_C)^j t_+,\qquad
 t_+=G_+^{-1}A_C^t\ell_-,\quad t_-=G_-^{-1}B_C^t\ell_+ .
$
(1233.5–13) 逐式给 $A_C,B_C,G_\pm,\ell_\pm$ 在 $\mathbf F_p$ 定义，故除去相同的物理 $-3\gamma^2$ 首中心尺度后，$\mathscr D T_j$ 都在 $\mathbf F_p[b]$。同一个单位取整提升足以同时规范整个轨，故 (10) 也适用于其每个实际成员。$0\le j<n$ 经 (1233.19–20) 张成这条轨的剩余像；不据此称它整地张成饱和 $\mathcal M$，也须为每个成员按真实 $\nu_{\rm ord}$ 计算 $Z$。在这一条未饱和实轨上可以进一步判定 (10) 的性质。

## 五、原偶轨上首位收缩的有理性由算术下降强制

用 $\alpha$ 表示 R1220 §5 的算术下降，在 $W$ 上是 $\sigma_W$，固定 $\pi_0$。R1218 §§1–3 在保留全部 Weil 分支的原有理底上构造 $f$，所选 $p$ 槽的系数在 $\mathbf Z_p$。R1220.(18–23) 给 $\alpha$ 与 crystalline $F$ 相容，保持原主拟极化，$\alpha\delta\alpha^{-1}=\delta^{-1}$。两 tame 特征格分别为 $\alpha$ 稳定：$\alpha$ 把 tame 生成元送到其 $p$ 次幂，同时在相应特征值上作 $p$ 次幂，两个变化匹配。原 Hodge 图为 $\{z+\pi_0^{2m}Tz\}$，其唯一性及 $\alpha(\pi_0)=\pi_0$ 给 $\alpha T=T\alpha$。因此 $\Pi=F\alpha^{-1}$ 在完整晶体上、$Q_{\mathcal H}=T\Pi$ 在原 Lie 格上均交换 $\alpha$，并有 $\mathscr B(\alpha v,\alpha x)=\sigma_W\mathscr B(v,x)$。这里没有把 $\Pi$ 单独限制为 Hodge 商端同态。

R1010.(2) 的 $D_0=2[c_1]-[c_\zeta]-[c_{\zeta^2}]$ 为有理除子类。R1222.(15–19) 中 $E_m$ 为上述稳定特征的投影，$e_{\rm new}=1-(1+\delta+\delta^2)/3$ 亦稳定，故
$
v_{\mathcal H}=\pi_0^{-(m^2+2m)}e_{\rm new}\log_{\mathcal H}(f(E_m(p-1)D_0))
$
为 $\alpha$ 固定的实际整向量。取半线性对偶作用 $(\alpha\lambda)(x)=\sigma_W(\lambda(\alpha^{-1}x))$，因 $D_\delta=\delta-\delta^{-1}$ 反号，得到 $\alpha\lambda_j=-\lambda_j$ 对每个 $j\ge0$ 成立。$d_\zeta=\zeta-\zeta^2$ 亦反号，故 $\lambda_j/d_\zeta$ 整地固定。再由 R1213 §1 的 $\nu=(-3)^{(m-1)/2}(2\gamma)^{m-1}$、R1220.(22) 的 $\gamma^2\in\mathbf F_p^\times$ 和 $m$ 为奇数，知 $\nu\in\mathbf F_p^\times$。R1233.(6) 的 $\kappa_{1233}=-24\gamma^2 2^m\nu(m+1)(m+2)/A_1$ 也在 $\mathbf F_p^\times$。在 R1233 原余切转移 $\mathcal D=\pi_0^{-2m}f^*$ 下，统一取规范 $\Omega_j=\mathcal D(-\lambda_j/(3d_\zeta[\kappa_{1233}]))$；则 $\alpha\Omega_j=\Omega_j$ 且 $\mathcal S(\bar\Omega_j)=\mathscr D T_j$。

R1184.(18–25) 已在 $\mathbf Q_p$ 上构造整个实际截面 $x(w)$，$x(0)=c_1$。该篇的 $b=1+p^3w$ 正是这里源端的粗坐标 $a=1+p^3w$。因 $x,c_1$ 有理，原积分从 $c_1$ 取零常数，其 $\pi_0^{-m^2}$ 归一也被 $\alpha$ 固定。R1636、R1679 的积分系数在 $W$，故在固定的 $\Omega_j$ 上实际归一积分的系数属于 $W^{\sigma_W}=\mathbf Z_p$。只用 $w_0$ 是全格的首层根便有 $\mathbf F([w_0])(\Omega_j)/p\in\mathbf Z_p$；这里按实际物理余切评价，若通过 $\Phi,\iota$ 写成 $I$ 值，需一并带回 R1635、R1679 的共同 $-d_\zeta$。由 (1682.5) 及 $\bar C_*,u_\ell,w_0,D(\Omega_j)\in\mathbf F_p$，$N_y(\Omega_j)\in\mathbf F_p$。代 (9)、(1673.16)，(10) 对这一实轨自动成立，毋需先有共同第二位。此处只证明指定收缩下降；没有对 $Z_{\Omega_j}$ 各个系数或饱和格中其它成员作下降结论。

这一实轨现须比较实际的有理数字。令 $N_i=N_y(\Omega_i)$、$D_i=D(\Omega_i)$。两行至少有一条 $D_i\ne0$ 时，共用有理数字当且仅当 $D_1N_2-D_2N_1=0$。两导皆零时须 $N_1=N_2=0$。未证明这个指定行列式在实际共同首根处非零；仍须在整个饱和格满足 (1682.6)。


来源：HT.(8),(13)，KH.(5–11)，R1264 §1，R1611.(11–13),(18–27)，R1636.(18),(21)，R1642.(6–25)，R1651.(2–18)，R1672–74，R1676，R1679，R1681–82。

## 独立核验

O2 对 0c937686b8560ffef522fe9f6626e4e08d3a5643 的 §§1–4 全文独核 PASS，随后对最终 57588691e2622ff8a5d32f0556d1a74b52ac909d 新增 §5 独核 PASS；亲回读 R1233.5–20、R1651、R1220 §5、R1213 §1、R1222 原向量及 R1184.18–25。root 全文终核，另亲读 R1233 与 R1264 全文、R1218 §§1–3、R1220 §§4–6、R1213 §1 和 R1184 的整个原有理盘来源。两个周期窗口在变换留数后分别产生 d_jL_j/p 与 a_jV_j/(pc)，高源总误差的 −1/2、临界 L_j=0 时仍保 H_j/F_j、原上尾及所有实际因子均逐项核算。整实际 α 下降先固定原偶轨规范化输入，才用有理盘推出指定收缩自动有理；不从首中心有理直接宣布整输入有理。所有式子保原饱和格、统一 −d_ζ 与 whole 内除 p。全文纸证，无数学程序；下一任务是原公共数字行列式，不能用已经自动成立的单行条件排根。
