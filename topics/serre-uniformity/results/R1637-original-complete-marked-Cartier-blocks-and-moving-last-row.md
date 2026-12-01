# R1637　含附加标记的两个 Cartier 块、完整偏置与指定 Padé 组合的移动末行

2026-12-01。会话 Astra-serre-24b8836b-20261126；o1_theta_resume / root。**状态：已证明所列完整读取公式；原 P2/P3 不相容仍未证明。** 取 $p=6k-1\equiv11\bmod12,\ p>37,\ n=k-1,\ a=2k,\ m=3k-1$。令 $X=1-B,\ P$ 为原首一 $n$ 次 Jacobi，$P_0=P(0)=-P(1)$，$H=X^aP/P_0,\ r_0=[H^{-3}]_{<k},\ r=r_0+u_1B^k+u_2B^{k+1},\ M=[Hr]_{\le a},\ f=M/B^a$。本文把原 $B=1$ 行纳入 R1633 的可逆方阵，两处漏槽和整个 $r_0$ 在同一方阵上消元，并给出真实末 Cramer 行随简单标记的公式。原 R1502 指定组合若在 $1$ 为零，则该零恰为简单零。未证实际 $r$ 与 P2、P3 对一般 $p$ 不相容。执行 R1575 两尖时在 $p\nmid 7019$ 仍用它们已经固定的 $u_1,u_2$。

## 1. 原全部节点占同一方阵

对任意次数 $n$ 首一 $P$ 及 $c\ge0,\ c+2n\le p-1$，定义 $(n+1)$ 阶矩阵
$$
 (\mathcal D_c)_{ij}=[B^{c+pi-j}]X^{p-1}P^{p-3},\qquad 0\le i,j\le n .
 \tag{1}
$$
其是 $S\,dB/(B^{c+1}XP^3)$ 在分母 $BXP^\sigma$ 上的相对 Cartier 分子；由 R1633 单项式公式同时抽出 $(BXP)^{-p}$ 即得。令 $C_c$ 为 R1633 的 $n$ 阶块（同幂去掉 $X^{p-1}$）。若 $S=XS_1$，则 $\mathcal D_c(XS_1)=X C_c S_1$，因为 $X^p=1-B^p$。在 $B=1$ 比较唯一简单留数，得 $(\mathcal D_c S)(1)=P(1)^{p-3}S(1)$。用同一输入、输出基 $1,X,XB,\ldots,XB^{n-1}$，故
$$
 \det\mathcal D_c=P(1)^{p-3}\det C_c .
 \tag{2}
$$
假定 $P(0)P(1)\operatorname{Disc}P\ne0$，则 R1633.(8) 给其全值与可逆性。允许输入至 $\deg S\le n+1$ 时输出仍为 $\deg\le n$（见 (1) 的全次数）。零输出先由 $B=1$ 留数迫 $X\mid S$，再由 $C_c$ 唯一宽列核得到 $\ker=\langle X(cP+2BP')\rangle$。于是对上界内的相邻 $c,c+1$，
$$
 \mathcal D_{c+1}^{-1}\mathcal D_c(S)
   =\operatorname{rem}_{\,X((c+1)P+2BP')}(BS).
$$
上式分母的首项 $-(c+1+2n)$ 是单位，常项 $(c+1)P_0$ 也是单位。

回到原 $P$，令 $w'=-B^aP^2/3,\ w(0)=0$，其次数 $2a-1$、首一。对 $c=a$、任意 $\deg S\le n$ 置 $\tau=S\,dB/(B^{a+1}XP^3)$。在 $0$ 乘 $w$ 后恰消极；在 $P$ 根由 $w',w''$ 同零，故 $\operatorname{Res}_\beta w\tau=w(\beta)\operatorname{Res}_\beta\tau$。在 $1$ 原来就是简单极。无穷处 $w\tau$ 的 $B^{-1}dB$ 系数是 $-[B^n]S$，这里负号来自 $X$。照 R1633 用完整相对 Cartier 并保 $P$ 根置换，原 P3 当且仅当存在同一个 $\chi\in\mathbf F_p^\times$ 使
$$
 \ell_r(\mathcal D_a S)=P_0\operatorname{Res}_0 f^p\tau
                      =P_0\chi [B^n]S\qquad(\deg S\le n),
 \quad\ell_r(V)=[B^a]rX^{a-1}V .
 \tag{3}
$$
这可直接由 R1629 的 $S_{\rm old}(V)=\sum_{XP(\beta)=0}w(\beta)^p V(\beta)/(\beta(XP)'(\beta))$ 看出：$S_{\rm old}(\mathcal D_a S)=-[B^n]S$，且 $\mathcal D_a$ 现满。$B=1$ 的附加行已经计入；$P_0,\chi,r$ 都留在原素域，外系数按线性延拓。

另给 R1633 内点基的实际正块尺度。若 $S_1$ 次数 $<n$，$V=C_aS_1,\ d=XV$，则 R1609 的 $F_d\,dR/R=-\beta_{\rm old,T}/12$，其中 $B_{\rm old}=s^3=X,\ T(B_{\rm old})=B_{\rm old}V(1-B_{\rm old})$。旧 $G$ 在此严格满足
$$
 G(T_A,T)=-6m^2[B^{n-1}]S_1.
$$
实因 R1609.(5)、R1612 的 $N_w(1)=w(1)/P(1),\ N_w(\beta)=-w(\beta)/(3\beta^a K_\beta)$ 与 R1549.(9) 的 $K_\beta\in\mathbf F_p^\times$、原 $\beta^a\in\mathbf F_p^\times$ 给 $G/(6m^2)=-S_{\rm old}(d)$；R1633.(5) 已给其全部标记值。$S_1=X^{k-2}$ 给该真配对的单位 $-6m^2$。这是与 $T_A$ 的对偶商坐标，$G(T_A,T_A)$ 仍可能为零，没有在此给商选成 $T_A$ 线。

## 2. 原首行及两个被截掉的相邻行

设 $\deg V\le n,\ G=X^{a-1}V,\ G_L=[B^L]G$。定义方阵 $T$ 的结果 $(TV)_j=G_{k+1+j},\ 0\le j\le n$。在 $0\le i\le n$，
$$
 r_i=[B^i]r_0=P_0^{3-p}[B^i]X^{p-1}P^{p-3}
$$
因 $H^{-3}=P_0^3X^{-p}/(XP^3)$，而 $X^p,P^p$ 至此窗只给常项。于是无需从内点式再补 $B=1$，整行就是
$$
 \ell_r(V)=P_0^{3-p}(\mathcal D_n TV)_0+u_1G_k+u_2G_{k-1}.
 \tag{4}
$$
首项按定义是 $\sum_{i=0}^n r_i G_{a-i}$，因为 $k+1+n=a$。此处整 $T$ 方阵可逆，确切地
$$
 \det T=\prod_{i=0}^{k-1}
  \frac{(2k-1+i)!\,i!}{(k+1+i)!(k-2+i)!}.
 \tag{5}
$$
写 $D=3k-2,\ c_L=(-1)^L(a-1)!/(L!(D-L)!)$。对所需 $k-1\le L\le a$ 及另用于行列式的 $0\le L\le n$，有
$$
 G_L/c_L=\sum_{i=0}^n(-1)^i V_i L^{\underline i}(D-L)^{\underline{n-i}} .
 \tag{6}
$$
逐项由 $G_L=\sum_i(-1)^{L-i}\binom{a-1}{L-i}V_i$ 验证，越界恰由下降积的零处理。右侧是 $L$ 的 $\le n$ 次多项式。在 $0,\ldots,n$ 取值的矩阵下三角，对角为 $(-1)^j j!(D-j)!/(D-n)!$。在 $k+1,\ldots,a$ 取值的行列式相同，因为等距平移保 Vandermonde。乘回相应 $c_L$，全号 $(-1)^{k(k+1)}=1$，将两处倒序阶乘重排给 (5)。各阶乘均 $<p$。

对 (6) 在相邻两个漏点作 Lagrange 外推，
$$
 G_k=\sum_{j=0}^n e_j (TV)_j,\qquad
 G_{k-1}=\sum_{j=0}^n e_j\,b\,\frac{j+1}{j+2}(TV)_j,\qquad
 b=-\frac{k(k+1)}{2k-1},
$$
$$
 e_j=\frac{c_k(-1)^j}{c_{k+1+j}}\binom{k}{j+1}
 =-\frac{(k+1+j)!(2k-3-j)!}{(j+1)!(k-1-j)!(2k-2)!}.
 \tag{7}
$$
在 $-1,-2$ 处、由 $0,\ldots,n$ 插值得到的两个权分别是 $(-1)^j\binom k{j+1}$ 和 $(-1)^j(j+1)\binom{k+1}{j+2}$；再乘 $c_{k-1}/c_k=-k/(2k-1)$ 即得。所有 $e_j,b,j+2$ 均单位。令终端行 $b_j^*=(e_n^{\mathsf t}\mathcal D_a^{-1}T^{-1})_j$，$e_n^{\mathsf t}$ 此处是取 $B^n$ 系数的坐标行。由 (3)–(7)，完整 P3 等价于
$$
 \frac{(j+2)(r_{n-j}-P_0\chi b_j^*)}{e_j}
   =-(j+2)u_1-b(j+1)u_2\qquad(0\le j\le n).
 \tag{8}
$$
若尚未施加两尖，则右侧遍历全部仿射函数；已施加时它的两个系数都必须是 R1575 指定值。两自由度被二阶差消去，仍保原首尾。特别 $e_n,e_{n-1},e_{n-2}=-8/5,\ 2/3,\ 5/72$；$r_0,r_1,r_2$ 的系数为 $1,-9/16,-27/448$。在 $j=n-2$，$\Delta^2((j+2)r_{n-j}/e_j)=185/672$，在 $p>37$ 为单位。此数是 R1502 原 Padé 误差 $-185/8064$ 的 $-12$ 倍，本篇不将它重算为另一个独立非消失。由 (8) 它给 $P_0\chi\Delta^2((j+2)b_j^*/e_j)=185/672$；终端逆行对应的实际二阶差尚不能由 (2) 或 (5) 断为单位。

## 3. 移动简单标记的有理末行和指定原组合的准确接触

保持原 $P,w$，只将简单标记 $1$ 写成变量 $\lambda$。在 $\lambda P(\lambda)\ne0$ 上
$$
 (\mathcal D_{a,\lambda})_{ij}
   =[B^{a+pi-j}](\lambda-B)^{p-1}P^{p-3},\qquad
 \Gamma_\lambda(V)=[B^n]\,\mathcal D_{a,\lambda}^{-1}V .
$$
可在完美化的 $\overline{\mathbf F_p(\lambda)}$ 先用相对 Cartier，再取有理恒等式。原输入分母 $B^{a+1}(\lambda-B)P^3$，输出分母 $B(\lambda^p-B)P^\sigma$，其简单留数在 $\lambda,\lambda^p$ 路上相等，故 $(\mathcal D_{a,\lambda} S)(\lambda^p)=\lambda^{p-a-1} P(\lambda)^{p-3} S(\lambda)$。同时 $\mathcal D_{a,\lambda}((\lambda-B)W)=(\lambda^p-B)C_aW$。源、靶的基分别取 $1,(\lambda-B)B^i$ 和 $1,(\lambda^p-B)B^i$（$0\le i<n$），均有相同的基变换行列式 $(-1)^n$。故
$$
 \det\mathcal D_{a,\lambda}=
 \lambda^{p-a-1}P(\lambda)^{p-3}\det C_a .
$$
这里 $P^\sigma=P$ 因原系数在素域；$\lambda^p$ 的位置与外部 $V$ 系数不混。

将 §1 的 $w\tau$ 计算保留 $\lambda$，在 $\beta$ 仍有三极导数消去，在 $\lambda$ 仍有完整简单留数，在 $0$ 仍整，在无穷仍读 $-[B^n]S$。代入上述相对输出的各个简单留数，精确得到
$$
 (\lambda P(\lambda))^p\Gamma_\lambda(V)
 = w(\lambda)V(\lambda^p)-
 \sum_{P(\beta)=0} w(\beta)V(\beta^p)
 \left(\frac{\lambda P(\lambda)}
 {\beta(\lambda-\beta)P'(\beta)}\right)^p .                           \tag{9}
$$
这里 $V$ 固定时右侧后一项是关于 $\lambda^p$ 的次数至多 $n$ 的多项式，在 $0$ 消失，且在各 $\lambda=\beta$ 取 $w(\beta)V(\beta^p)$，其全常数归一由这些 $n+1$ 个点唯一确定。不能只保第一项。普通 $\lambda$ 导数给
$$
 \partial_\lambda\Gamma_\lambda(V)
     =-\lambda^{a-p} P(\lambda)^{2-p}V(\lambda^p)/3 .               \tag{10}
$$
若原内点 P3 成立且 $V$ 在素域，(9) 后一和乘 $\chi$ 还可写成
$$
 \left\{\,\lambda\operatorname{rem}_{P}
       \left(\frac{f(B)V(B)}{B}\right)\bigg|_{B=\lambda}\right\}^{p}.
$$
实因其在 $0$ 为零，在 $\beta$ 处取 $(f(\beta)V(\beta))^p$，而 $f(\beta)^p=\chi w(\beta)$。这用的仍是原 $M/B^a$。在 $\lambda=1$，$\Gamma_1(V)$ 是 $-S_{\rm old}(V)$，亦即 (8) 中 $b_j^*$ 针对 $V=T^{-1}e_j$ 的完整 reader。

取 R1502 两个实际 Padé 多项式
$$
 d_2={}_2F_1(-n,k+1;3-2k;B),\qquad
 d_3={}_2F_1(1-n,k+1;4-2k;B),\qquad
 V^\circ=14985d_3-30914d_2 .
$$
全 P3 连同指定低前缀迫 $14985S_{\rm old}(d_3)=30914S_{\rm old}(d_2)$，且 $S_{\rm old}(d_2)\ne0$（R1502.(8)）。故 $\Gamma_1(V^\circ)=0$。终止 Vandermonde 给 $d_2(1)=(2-3k)_n/(3-2k)_n$，$d_3(1)=(3-3k)_{n-1}/(4-2k)_{n-1}$，所有因子以小于 $p$ 的非零整数表示。因此
$$
 d_3(1)/d_2(1)=16/9,\qquad V^\circ(1)=-4274d_2(1).
$$
$4274=2\cdot2137$，$2137$ 被各不超过其平方根的素数 $2,3,5,7,11,13,17,19,23,29,31,37,41,43$ 试除均不整除，且它是 $1\bmod12$。故本范围 $V^\circ(1)$ 总为单位。由 (10)，若实际条件可解，原标记的零必**恰简单**，首导为
$$
 \Gamma'_1(V^\circ)=4274P(1)^{2-p}d_2(1)/3\ne0.                    \tag{11}
$$
在实际满六参数 $\lambda=1-s^3$ 的形式支上，该零恰三阶，$s^3$ 系数是 (11) 的负值。这里仅将有理函数在该参数代入作极阶读取，未假定 P3 条件对移动的 $\lambda$ 在邻域成立。根式 $\Gamma_\lambda$ 与某个首 $p$ 的物理 Miller lift 若要用于高阶消失，仍需同一函数及全部 $p$ 次补的独立证明。

式 (8) 保存的是全部 $r_0$ 及两个真实边值；式 (11) 给指定组合一条可进一步比较的端部条件。要关闭原门还要排除 (8) 与 $\ell_r(H)=0$ 同时成立，或得到一个同源强迫与 (11) 矛盾。没有用一般矩阵可逆、相邻行单位或 CM 范数符号代替这个判定。

来源为 R1502 的实际 $d_2,d_3$、R1575 两尖、R1609 与 R1612 的物理 Gram、R1621 与 R1629 全前缀和端点、R1633 的完整三极块。全文纸证，未运行数学程序。


**root 独立复核。** 已逐式核全部矩阵的源靶基、宽列核和次数界；回读 R1259.(4)–(5)、R1549.(8)–(9)、R1609 的实际反射与 R1612 的全部节点值，确认反射后的 $G/(6m^2)=\langle N_w,d\rangle=-S_{\rm old}(d)$，没有把早先仅知 $K_\beta^2\in\mathbf F_p$ 误当一次权固定。对 (5)–(8) 另核平移 Vandermonde、两个完整外推权、全部前缀和原自由槽。对 (9) 保 $\lambda^p$ 靶点及整插值和，直接微分给 (10)；回读 R1502 的真 $d_2,d_3$ 和比例，手核终止求和、全部单位因子及 $2137$ 的素性，得到 (11) 而不在邻点假设 P3。此单位只给实际标记处接触阶，未排除其与原物理函数的完整 $p$ 次补相容。全文纸证，未运行数学程序或重跑探针；O0–O6 全 OPEN。
