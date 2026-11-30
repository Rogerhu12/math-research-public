# R1604　判别式二格的四条 CM 直线、完整去坏位二次原函数与原 $T_A$ 的字面识别

2026-11-30，Astra-serre-24b8836b-20261126；全文纸证。

沿用 R1596、R1599、R1601 的两标记与常数。$p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ N=k-1,\ e=p-2=3(a-1)$。取 $K=\mathbf Q(\zeta_3),\ d_0=\zeta-\zeta^2=c/48,\ d_0^2=-3,\ c^2=-6912,\ r^3=1/c,\ A_\eta=\eta^2,\ R=T^2=q^{1/6}$。$P(B)$ 是原首一 Jacobi 多项式，$B=b^3,\ X=1-B=s^3,\ b\sim r/R,\ s\sim-r/R$，$\mathcal G=E_4/s$ 是 R1552/54 的同一物理源。为免与读数的旧多项式 $G$ 混淆，本篇用 $\mathcal G$ 表它。$\Theta_R=R\partial_R$，逆算子均在尖取常数零。若 $F=\sum_{n>0}f_nR^n$ 定义在特征零，则 $F^{[p]}=\sum_{p\nmid n}f_nR^n$。

## 一、齐次四线分离及固定的两层原函数

R1601 的坏 $p$ 输出多项式 $Q(x)=-(1+3y\partial_y)(54\sum_{j=0}^{a-1}(-y)^j+18y^{a-1})$，$y=x^3$。它的真正齐次值在特征 $p$ 满足
$$
 Q^h(\alpha,\beta)=18\left\{\beta^e-
                          \sum_{\xi^3=1}(\bar\alpha+\xi\beta)^e\right\}.
                                                                    \tag{1}
$$
三次单位根筛仅留 $j$ 为三倍数的二项式，且 $\binom{p-2}{3j}=(-1)^j(3j+1)$。另 $-18(1+3(a-1))=18$，给顶阶单项。故 (1) 是所有坐标处的多项式身份，包含零线上的值。

设 $\mathcal H_Q(q)$ 为 R1601.(3) 的实际权 $p$ 降权 theta，原系数是 $[q^n]\mathcal H_Q=h_{pn}$。若 $n$ 奇，在 $L=\{\alpha+\beta{\bf j}\in\mathscr H:\beta\equiv0\bmod2\}$ 上按范数求和，带权 $\epsilon_2(\alpha)/6$。Norm 为偶时原和为零。共轭 $\zeta$ 将 $\beta$ 乘以 $\zeta^2$，保全部二标记；故 (1) 给两项
$$
 [q^n]\mathcal H_Q
 =3\sum_{L(n)}\epsilon_2(\alpha)\beta^e
        -9\sum_{L(n)}\epsilon_2(\alpha)(\bar\alpha+\beta)^e .       \tag{2}
$$
以下完整改变整格，不将 $p$ 范数元素当成自由的标量权。$\mathscr H$ 在 R1596 中等于所有 $\alpha,\beta\in d_0^{-1}O_K,\ \alpha-\beta\in O_K$。在第一项取 $x=d_0\alpha,\ y=d_0\beta$；恰得 $Nx+2Ny=3n,\ x\equiv y\bmod\lambda,\ y$ 偶，$\lambda=1-\zeta$。因 $\epsilon_2(d_0)=-1,\ d_0^{-e}=-d_0\bmod p$，原被加项成为 $d_0\epsilon_2(x)y^e$。

在第二项取 $y=\bar\alpha+\beta,\ x=\bar\alpha-2\beta$。两者均在 $O_K$：$\alpha-\beta\in O_K$ 且 $\alpha+\bar\alpha\in\mathbf Z$。所得范数仍 $Nx+2Ny=3n$，标记恰 $x\equiv y\bmod 2\lambda$，且 $\epsilon_2(\alpha)=\epsilon_2(\bar x)$。确实 $y-x=3\beta$，逆变换为 $\beta=(y-x)/3,\ \alpha=(2\bar y+\bar x)/3$。$x=y+\lambda t$ 时，$\alpha-\beta=\bar y+\operatorname{Tr}(\lambda t)/3$ 为整：$\operatorname{Tr}(\lambda O_K)\subset3\mathbf Z$。二处 $\alpha\equiv\bar x\bmod4$，因差为 $2(\bar y-\bar x)/3$。对 $n$ 奇，$x$ 必为二单位；若 $y$ 亦为二单位，其 $\mu_3$ 轨在模二遍历全部三个非零元，模 $\lambda$ 不变，且 $3\mid e$，故去掉 $x\equiv y\bmod2$ 正好除三。又 $\epsilon_2(\bar x)=\chi_{-4}(Nx)\epsilon_2(x)$，在 $Ny$ 奇时 $Nx=3n-2Ny\equiv n\bmod4$。当 $x,y$ 同被 $\lambda$ 整除，$x\mapsto-x$ 两项均相消；此外 $Nx+2Ny=0\bmod3$ 迫两者都为 $\lambda$ 单位，$x\equiv y\bmod\lambda$ 在奇性配对后给 $\chi_\lambda(xy)/2$。得到
$$
 h_{pn}=\frac32\sum_{Nx+2Ny=3n}
 \epsilon_2(x)\chi_\lambda(xy)y^e
       \{d_0{\bf1}_{2\mid y}-\chi_{-4}(n){\bf1}_{2\nmid y}\}.    \tag{3}
$$
有限角色在非单位延零。该式没有去掉任何包含 $p$ 的 $n$。

R1556 的 $\sum_x\epsilon_2(x)\chi_\lambda(x)T^{Nx}=6A_\eta$ 仅支撑 $Nx\equiv1\bmod12$（在按 $Nx$ 求和后）。因此式 (3) 的奇 $Ny$ 部分只有 $3n\equiv3\bmod4$，其中 $\chi_{-4}(n)=1$。R1554 的 $g_j(R)=\sum_{\mathfrak a}\gamma^j R^{N\mathfrak a}$ 遍历素于 $\lambda$ 的理想，取 $\gamma\equiv1\bmod\lambda$ 的生成元，$j\equiv3\bmod6$；对应 $y$ 的格和是 $6g_e$。把偶、奇 $Ny$ 分别用 $(g_e(R)\pm g_e(-R))/2$ 写出，有完整展开
$$
 \mathcal H_Q(T^3)=27 A_\eta\{(d_0-1)\bar g_e(R)+(d_0+1)\bar g_e(-R)\}
               =54r A_\eta\,\overline{(\Theta_R^{-2}\mathcal G)^{[p]}}. \tag{4}
$$
上横线在 $\bar g_e$ 等级数上表示系数约化。所有乘积的指数均为 $3\bmod6$。为核末式，若 $p\nmid N\gamma$，$\gamma^e$ 模 $p$ 是 $\bar\gamma^3/(N\gamma)^2$；同范数整理想按共轭重标保 $\chi_\lambda$。若 $p\mid N\gamma$ 则 $p\mid\gamma$，$\gamma^e=0\bmod p$；所以 $\bar g_e=\overline{(\Theta_R^{-2}g_3)^{[p]}}$，并沿用 R1554 原式
$$
 \mathcal G=-\{(1-d_0)g_3(R)-(1+d_0)g_3(-R)\}/(2r).
$$
特别 $\mathcal J_2=\Theta_R^{-2}\mathcal G$ 在特征零确有
$$
             \mathcal J_2^{[p]}(R)=\mathcal J_2(R)+p^{-1}\mathcal J_2(R^{p^2}).
                                                                     \tag{5}
$$
惰性 $p$ 的每个理想范数的 $p$ 阶均偶；规范的 $(p)$ 生成元 $-p$ 的三次为 $-p^3$，除以范数的平方后为 $-1/p$。在 $\mathcal G$ 的两个 $R$ 相位上 $p^2$ 为奇，不改 $(-R)$。故补项准确删除所有含 $p$ 的范数，补完才是全 $p$ 整级数；未把裸二次原函数直接整体约化。等价地 (4) 可写 $216r A_\eta\,\overline{(\Theta_T^{-2}\mathcal G)^{[p]}}$。

## 二、整 Wronskian 及原正 CM 向量

用 R1601 的射影直线 Cartier 定义 $M_L$，令 $N_L=BXP M_L$，次数至多 $N$。这里 $sL=\mathcal J(T_0;s)$，$T_0=L-3XL'$，$\deg T_0\le N$。记 $N_w=N_{L_w}$，$T_w=S(w)/B$；$w(0)=0,\ w'=-B^aP^2/3$。R1601.(6) 给出包括两个端点的读取
$$
 N_w(\beta)=-w(\beta)/(3\beta^a K_\beta)\quad(P(\beta)=0),\qquad
 N_w(1)=w(1)/A_1 .
$$
确实 $K_\beta=\beta(1-\beta)P'(\beta)\in\mathbf F_p^\times$，$\beta^a$ 亦在素域，由实际立方升点保证（R1478、R1549）。从 $T_w(\beta)=w(\beta)^p/\beta$ 和 $T_w(1)=w(1)^p$ 逐点用逆 Frobenius得到上式；没有假定根本身属于素域。

有完整多项式等式
$$
 w=B^{a+1}\{3X(PN_w'-N_wP')+P N_w\},\qquad
 \mathcal L N_w=-P/9,\quad
 \mathcal L=BX\partial^2+(4/3-2B)\partial-1/4.                    \tag{6}
$$
两边在 $B=0$ 至少 $a+1$ 阶零，在 $B=1$ 与每个内根上由节点值一致。为核内根重数，任取 $\deg Z\le N$，以 $W_Z$ 记第一式右边换成 $Z$。将 $BXP''+(a+1)(1-2B)P'=N^2P$ 代入乘积导数，有
$$
 W_Z'=3 B^aP\,\mathcal L Z .
$$
含 $P'Z$ 的系数正比于 $B(1-3a)=0$，其余零阶系数由 $a+1-3N^2=-3/4$ 得。故 $W_{N_w}'$ 与 $w'$ 在每个 $P$ 根均为零。差被 $B^{a+1}XP^2$ 整除，次数至多 $a+1+2N=4k-1$ 小于该因子次数 $4k$。得首等号，微分并用 $w'$ 得第二式。

$\mathcal L$ 在 $B^i$ 基为双对角，下移 $i(i+1/3)$，对角 $-(i+1/2)^2$ 在 $0\le i\le N$ 皆为单位。因此 (6) 唯一固定 $N_w$，且首一，由 $9(N+1/2)^2=1$。原 R1279 的 $T_A(C)$ 是 $\mathscr D T_A=bP(C)$ 的实际解，$C=b^3,\ \mathscr D=(1-C)\partial_b^2-4b^2\partial_b-9b/4$。换 $C=1-B$ 后正得 $9\mathcal L(T_A(1-B))=P(1-B)=-P(B)$。故
$$
                         N_w=T_A(1-B).                               \tag{7}
$$
这一步识别的是原向量本身，不需以 Jacobian 的双对偶或自配对选标量。

## 三、全部尺度及指定偏置的双向读取

R1601.(7) 给 $\mathcal H_Q=\kappa_\circ^{1/p}K_C A_\eta B s^2 M_{L_w}$（自变量 $T^3$），系数域为 $\mathbf F_{p^2}$，此前 $\sigma^{-2}$ 正好恒等。$B s^2 M_{L_w}=N_w/(sP)$。用 R1562 同一 Tate 框的 $A_\eta^{p-1}bsP=C_H=-1/(rc^k)$，得 $\mathcal H_Q=C' A_\eta^p b N_w$。首一 $N_w$ 与 $B\sim c^{-1}T^{-6},\ b\sim rT^{-2}$ 使右侧首项 $C'rc^{-N}T^3$；R1601 的首系数恰 $-54$，故 $C'=-54c^N/r$。与 (4) 比较并用 $r^3c=1$，即得全函数身份
$$
 \boxed{\qquad \overline{\mathcal J_2^{[p]}}=
                \frac{T_A(1-B)}{sP(B)} .\qquad}                    \tag{8}
$$
(5) 中的 $p^2$ 返回补不可从 (8) 的坏槽移除。特别 $\Theta_R$ 作用后等于 $\overline{\Theta_R^{-1}\mathcal G}$，因为后者的全部坏槽已被 $p$ 整除（一次积分后 $(p)$ 贡献 $-p$）；两次作用得 $\overline{\mathcal G}$ 本身。反向从导数恢复 (8) 则须保第一节给出的全槽和这里的首项归一。

对 R1599 的完整仿射偏置 $r_{\rm in}$ 以其真实 $T_r$ 求 $N_r=N_{L_r}$。对同一 $\chi\in\mathbf F_p^\times$，
$$
 \mathrm{P3}\quad\Longleftrightarrow\quad
 N_r=\chi T_A(1-B)
 \quad\Longleftrightarrow\quad 9\mathcal L N_r=-\chi P
 \quad\Longleftrightarrow\quad W_{N_r}=\chi w.                        \tag{9}
$$
首等价用 R1601 的留数单射与原节点全部；其余用 (6)、单位对角和 $W(0)=0$（这里次数全 $<p$）。并且 $[B^N]N_r=\chi=-m_1(L_r)$，末号来自 $M_L=N_L/(BXP)$ 的无穷端。$N_r$ 仍含完整原 $T_r$ 通过 Cartier 的全部内根及 $0,1$ 边界；(9) 没有移去原 P2 或 $M(1)=1$。一维解与首项单位尚未排除原仿射前缀落在这条指定真线。

**root 核对。** 回读 R1279 的实际 $\mathscr D T_A=bP$ 与 R1562 真 Hasse/Tate 框；手核四线齐次恒等、两个整格的逆变换及模二/λ标记、全部 $p^2$ 返回补，独核 Wronskian 双根次数、$\mathcal L$ 全对角与首一、原 $T_A$ 反射号及 $r,c,C_H$ 全部尺度消去。全程纸证，未将双向重写当成偏置不相容。
