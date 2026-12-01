# R1747　原反向同源形状的对数微分、两物理端的 Cartier 及指定盘分部

2026-12-01，Astra-serre-24b8836b-20261126。设 $p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ N=k-1,\ h=3k$。取同一原靶 CM 参数 $X=t^3,\ b^3=1-X,\ b(0)=1$，首一 Jacobi 多项式 $P$、$P_0=P(0)=-P(1)$ 和 R1744.(1–3) 的 $R$。此处 $R(0)=0$、$\deg R\le N$，系数来自 R1741.(2–8) 中同一个实际反向 $p$ 同源。以下将该形状放回两原物理中心。正中心给出纯格元素，负中心在至少 $\lceil N/3\rceil$ 个点有非零主部。加真正坏素数权后，负中心所有内点极对同一 $U_p$ 标量的求和化到额外标记一。将形状转置回两个原 Abel 读数时，这两个中心共用一个正则向量场。

## 1. 同一物理形状是完整内节点的对数微分

写 $U=P_0^2(1-X)^{-a-1}/P^2,\ U_0=[U]_{\le a}$。R1744.(3) 除以 $[X(1-X)]^{a+1}P^2$ 得全有理恒等式
$$
 (R/P)'=(U_0-(1-X)^pU)/X^{a+1}.
$$
$1\le j\le N$ 时 $a+j<p$，所以右边 $X^{j-1}$ 槽是 $-[X^{a+j}]U$。左边积分用 $j$ 的逆和 $R(0)=0$。对 R1744.(7) 原 $c_j$，准确有
$$
 \sum_{j=1}^N c_jX^j=\frac{\mu^2}{3\bar\Lambda\bar B_0^2}\frac{R}{P}
                       \pmod {X^{N+1}}.                                      \tag{1}
$$
这里 $B_0=pF_a$ 是原移位周期首项的单位。对于每个 $P(\beta)=0$，令 $Z_\beta=\beta(1-\beta)$、$K_\beta=Z_\beta P'(\beta)$。R1549.(9)、R1559 给 $K_\beta\in\mathbf F_p^\times$，$\beta,1-\beta$ 是 $\mathbf F_{p^2}$ 中的立方，因而 $Z_\beta^a\in\mathbf F_p^\times$。R1744.(3) 在 $\beta$ 给 $R(\beta)=P_0^2(1-\beta)^p/(Z_\beta^aK_\beta)$。$R/(XP)$ 在零点正则、在无穷点为 $O(X^{-1})$，从而
$$
 \frac{R}{XP}=\sum_{P(\beta)=0}\frac{c_\beta}{X-\beta},\qquad
 c_\beta=\frac{P_0^2(1-\beta)^{p+1}}{Z_\beta^aK_\beta^2}\in\mathbf F_p^\times .
                                                                            \tag{2}
$$
这里 $c_\beta$ 与 (1) 的 Taylor 系数 $c_j$ 分开。Frobenius 置换各根且 $c_{\beta^p}=c_\beta$。取 $n_\beta\in\{1,\ldots,p-1\}$ 代表 $c_\beta$，则
$$
 M_{\rm SS}=\prod_{P(\beta)=0}(1-X/\beta)^{n_\beta}\in\mathbf F_p[X],\qquad
 M_{\rm SS}(0)=1,\qquad d\log M_{\rm SS}=R\,dX/(XP).
$$
故此微分被绝对 Cartier 固定。无穷处留数为 $-\sum c_\beta$；若 $\deg R<N$ 该和恰零。各 $c_\beta$ 都是同一原同源所定的数。

另给原正 Gram 的一条字面求法。仅在本式用旧 $C=b^3$，置 $\widetilde R(C)=R(1-C)$，$\deg L\le N$、系数在素域。由 R1259.(5) 和 R1549 的 $\epsilon_\beta=1$，
$$
 \frac{G(\widetilde R,L)}{6m^2}=R(1)L(0)+3P_0^2
 \left\{\frac{L(1)}{P(1)}-[C^{a-1}]\frac{L(C)}{(1-C)P(C)}\right\},
 \qquad m=(p-1)/2 .                                                        \tag{3}
$$
确有 $P'(1-C)=P'(C)$，故在内根 $R(1-\beta)^p=P_0^2\beta/(Z_\beta^aK_\beta)$。以旧 Gram 的 $(1-\beta)^a$ 乘后，总和是 $P_0^2\sum_\beta L(\beta)/(\beta^a(1-\beta)P'(\beta))$。对 $L(C)dC/(C^a(1-C)P(C))$ 移留数到 $0,1$ 即得 (3)，无穷处正则。输入 $v_{\widetilde R}$ 与首中心为 $b\widetilde R$ 的向量在原 $\mathscr D$ 字典中相差微分算子，(3) 未将它们认同。

## 2. 正端在纯格，负端的全部简单极与真坏槽

令 $S_+=s_+ bP(b^3)$、$S_-=s_-D_*(X)$，$s_\pm$ 保 R1744.(6) 前两式的真正外因子及各自 Fourier 单位。取能够模 $p^2$ 遣出两端的原分支。在浅支，以下各 deck 作用先于原实际合并输入，其第三向量仍保。正形状 $S_+R/P=-s_+ bR$ 属于 R1560.(1) 的正纯中心。其 $\mathscr D$ 原像也可直接求：在 $X=1-b^3$ 下，
$$
 \mathscr D T=9b\,L T,\qquad L=X(1-X)\partial_X^2+(4/3-2X)\partial_X-1/4 .
$$
$L(X^j)$ 的同次项 $-(j+1/2)^2$ 对 $0\le j\le N$ 全为单位。故 $T=-s_+L^{-1}R/9$ 给出这个正中心；这一步不把该纯向量自动放入 whole 子格。

对负端取 $D_*$ 的原标记归一，即 $D_*(\beta)=6K_\beta w_J(\beta)^p/\beta,\ D_*(1)=2P_0w_J(1)$。R1612 §1 给 $N_w=T_A(1-X)$ 以及 $w_J(\beta)=-3\beta^aK_\beta N_w(\beta)$。直接代 (2)，$\omega_-=(D_*R/P)dX$ 于 $\beta$ 的留数为
$$
 6P_0^2(1-\beta)^{p+1}Z_\beta^{-a}w_J(\beta)^p/K_\beta .
$$
$w_J(0)=0,\ w_J'=-X^aP^2/3,\ \deg w_J=a+2N+1<p$，因此 $w_J$ 于零点有 $a+1$ 阶零，于每个使 $w_J(\beta)=0$ 的内根有至少三阶零。这类内根至多 $\lfloor2N/3\rfloor$。所以 $\omega_-$ 在至少 $\lceil N/3\rceil$ 个内根有非零简单留数，且
$$
 \mathcal C_{\rm abs}(\omega_-)
 =-18P_0^2\,\frac{\operatorname{rem}_P((1-X)^{2a}N_w P')}{P}\,dX\ne0 .       \tag{4}
$$
每个留数只对外系数取 $p$ 次根，上列乘 $w_J(\beta)^p$ 的因子属于 $\mathbf F_p$。用原 $w_J(\beta)$ 式即得 (4) 的留数，因为 $p+1-a=2a$。被核减的多项式部分次数至多 $N<p-1$，其绝对 Cartier 为零。$X=0,1$ 均无附加极；原函数在 $1$ 的值 $2P_0w_J(1)R(1)/P(1)$ 允许为零。无穷点的简单留数已含在 (4) 的总和中。

相反，用 R1610.(1) 的**真实坏素数高权**，置 $\Phi_D=A_\eta^{p+3}\tilde b^2D(X)$ 于该篇反射后的标记，$\tilde b^3=X,\ \tilde s^3=1-X$。在运回 R1610 原标记的宽六参数 $R_{\rm Tate}$ 取该篇原标度 $r_c,d,c$（$\tilde b\sim r_c/R_{\rm Tate},\ \tilde s\sim-r_c/R_{\rm Tate},\ r_c^3=c^{-1}$），对 $D=D_*R/P$，完整权给
$$
 S_R=[u^{a-1}](1-u)^aD_*(1-u)R(1-u),\qquad
 [R_{\rm Tate}^p]\Phi_D=-c^N S_R/r_c .                                     \tag{5}
$$
全部 $U_p$ 同 R1610.(2)，即 $(U_p\Phi_D)^{\sigma^{-1}}=(d^{-p-3})^{1/p} d^4 S_R^{1/p}A_\eta^4\tilde b$。确实在原 Igusa 曲线上提出 $v^{-p}(\tilde s/\tilde b)^p/(36d^{p+3})$ 后，尚余 $X^a(1-X)^{-a}P D\,dX$。现在 $PD=D_*R$，内根**逐点消极**，多项式部分次数至多 $2N<p-1$。$X=1$ 的留数为 $-S_R$，无穷的留数相反，绝对 Cartier 的结果为 $-S_R^{1/p}dX/(X-1)$。其余负槽极阶至多 $a<p$。这保持绝对与保系数 $U_p$ 的外 $\sigma$。整个物理负中心另乘其原 $s_-$，在外 $\sigma$ 公式中同步运输。若原仿射 $D(r)=\chi D_*$，(5) 的 $\chi S_R$ 可直接由完整原前缀算：
$$
 \chi S_R=P_0^{-1}[X^a]r(X)(1-X)^{a-1}W_R(X),\qquad
 W_R=S_{R,z}\!\left(\frac{g_J(X)A(z)-A(X)g_J(z)}{X-z}\right),
$$
其中 $A=(1-X)P,\ S_{R,z}(f)=[u^{a-1}](1-u)^aR(1-u)f(1-u)$。此即 R1589.(1–2) 的完整多项式核；它不删 $r_k,r_{k+1}$，P2 仍为 $[X^a](1-X)^{a-1}[Hr]_{\le a}=0$。式 (4) 的非零不推出 (5) 的标量非零。

## 3. 同一盘中的有界转置与完整两条实际首位

置 $\Xi=tG/F,\ Y=z^3=3A_1^6w$。R1744.(7) 的 $A_E$ 用于导数、$B_E$ 用于形状。原 $\bar L_0=\bar B_0^{-1}F/G$ 于所需窗。因 $A_E=-(3/2)z[t^h]E(1-z\bar\Xi)^{1/2}\bar\Xi$，由 (1) 得
$$
 B_E=-\frac{2\mu^2}{9\bar\Lambda\bar B_0}A_{E R/P}.
$$
$E$ 含 $X$，$z\bar\Xi(1-z\bar\Xi)^{1/2}$ 在所取三次角色从 $X$ 起；故所用形状槽至多 $k-2$，(1) 比所需多保一位。原 Wronskian 还给 $\Xi'(t)=(1-X)^{-2/3}/F^2$；$\bar G=bP/P_0$ 在此窗。因此
$$
 (\bar\Xi/\bar\Xi')R/P=t\,W,\qquad W=(1-X)\bar F R/P_0 .
$$
$\bar F$ 在这里可字面用 $F_{<a}$，因所有 Abel 抽取至多 $[X^k]$，且 $k<a$。$W$ 有这一固定多项式代表。将 $t\partial_t$ 在 $[t^h]$ 分部即给
$$
 A_{ER/P}=[t^h](h-t\partial_t)(E W)
                       \{(1-z\bar\Xi)^{3/2}-1\}.                            \tag{6}
$$
原两端 $E=C S_\pm$，$C=X b^{-2}(\bar F/\bar G)^h\overline{F^{p+1}}$。令 $T_R(S)=C^{-1}(h-3X\partial_X)(CWS)$。在共同的低窗有
$$
 S_+T_R(S_-)-S_-T_R(S_+)=-3XW(S_+S_-'-S_-S_+').
$$
(6) 对分式或合并测试均只到同一真实范围。最后的点态 Wronskian 没有交换两次 Abel 系数提取。

对指定共同首根的任一已付 whole 组合 $x$，R1744.(8) 成为
$$
 N(x)=-\bar K_\diamond\overline{\frac{\hat x_+J^0_++\hat x_-J^0_-}{p}}
       +x_+G_{\star,+}+x_-G_{\star,-}
       +\frac{\bar K_\diamond}{3\bar B_0}
             A_{(x_+\bar E_++x_-\bar E_-)R/P},
                                                                            \tag{7}
$$
其中共同的 $c_0$ 由同一 Hensel 导数数字携带，只有去公共导数的行采用显示式。$J^0$ 保留特征零指定迹和真正的 $C_\pm$ 首位，先在 $I$ 中加总再除 $p$。两导非全零且 $x=(-D_-,D_+)$ 可用时，(7) 是原楔行；两导同零则逐一读真正可达输入。若仅合并的整向量在 whole，按该向量自己的两 deck 使用 (6–7)，连同原等深修正。$G_\star$ 的上段与临界返回全部保留。(2)、(4)、(5)、(6) 分别给同一实际形状的全节点测度、原负前驱裸极、真正坏权和物理 Abel 有界转置。尚未证明 (7) 在每个原指定点非零。