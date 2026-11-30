# R1476　原移动 Cartier 两个形式系数、Legendre 共振及全部超奇点留数的消去

2026-11-30，Astra-serre-24b8836b-20261126。**已证明（以下恒等式、原形式来源与留数配对；共同零的排除仍OPEN）。**

仍取 R1475 的 $p=6k-1\equiv-1\bmod12,\ p>37$，$N=k-1,\ n=2k-1,\ m=3k-1,\ L=5k-1$。沿用
$$
 P={}_2F_1(-N,n+1;k+1;z),\quad Q={}_2F_1(-N,-m;n+2;z),\quad
 B^\circ_i=\frac{(k)_i(-m)_i}{(-n)_i i!}\quad(0\le i\le n),
 \qquad E=P\star B^\circ.
$$
$\star$ 为逐系数积，$H_h=k A_h/(k+h)$（$0\le h\le n$），$A={}_2F_1(-n,-m;k+1;z)$。R1475.1 给出的实际两读数为
$$
 U_n(k)=\frac{C_Na_0}{kW_{n,k}}E(1),\qquad
 e=0\ \Longrightarrow\
 M_N=-\frac{C_Nn g_0u_N}{k(n+1)}[z^N]\frac{E(z)(H(z)-1)}{1-z}.
 \tag{1}
$$
常数和 $M_N$ 到原 $K_4$ 的单位归一见 R1471.1、.4、.7、.11。本文在原六次盖上给出 $E$ 的整形式来源，再用其实际 $Q$ 将这两行送到同一有限 Beta 配对。

## 1. 有标记形式盘的两个整系数

在 $\mathscr Y_z:y^2=f(X^6,z)$、$f(T,z)=(1-T)(1-zT)$ 的 $X=0,y=1$ 整形式盘，令
$$
 c_h=\binom{2h}{h}/4^h,\qquad D_h(z)=[T^h]f(T,z)^{-1/2}
       =\sum_{i=0}^h c_i c_{h-i}z^i .
$$
取坐标 Cartier 系数选择 $\sum a_jX^j dX\longmapsto\sum_{r\ge0}a_{pr+p-1}X'^r dX'$，保持外系数，约化为相对 Cartier。整环上只使用这个有标记盘的系数选择。将输出乘回目标 $y'=1+O(X'^6)$，$X'^4,X'^1$ 系数均不变。原 $dX/y$ 的 $X'^4$ 来自 $6h=5p-1$，给 $D_L$；原 $X^3dX/y$ 的 $X'^1$ 来自 $3+6h=2p-1$，给 $D_n$。

定义有限 $\mathbf Z_{(p)}$ 多项式
$$
 \Pi(w)={}_2F_1(-n/2,-N;1/2-n;w).
$$
至 $N$ 的下参数无 $p$ 因子，且 $-n/2\equiv n+1,\ 1/2-n\equiv k+1$，故 $\bar\Pi=P$。展开 $f=1-(1+z)T+zT^2$，收集二次项出现 $j$ 次给
$$D_n=c_n(1+z)^n\Pi(4z/(1+z)^2).$$
具体相对 $c_n(1+z)^n$ 的系数来自 $(-1)^jc_j(1/2+j)_{n-2j}/((n-2j)!c_n)$，正为 $4^j\Pi_j$。另一端的整式为
$$
 D_L\equiv [T^L]f^m-\frac p2\{\mathscr B(z)+z^L\mathscr B(1/z)\}
 \pmod{p^2},\qquad
 \boxed{E=-\frac{2}{b_0}\overline{\frac{\Pi\star D_L}{p}}.}       \tag{2}
$$
这里 $\mathscr B=p^{-1}[T^L]f^m((1-T)^p-1)$ 与 $b_0=(-1)^{L+n}m!n!/L!$ 是 R1475.6 的真实整响应及单位。于 $T^{L+1}=0$，$(1-T)^p,(1-zT)^p$ 都是 $1+p$ 倍整多项式。由 $-1/2=m-p/2$ 在两分支分别展开逆平方根，所得两一阶项恰由互换分支互为倒数。$[T^L]f^m$ 和 $z^L\mathscr B(1/z)$ 的最低可能次均为 $L-m=n+1>N$。R1475.7 给 (2)，也证明逐项先除 $p$ 合法。此处没有假设全局晶体 Frobenius 的整分裂。

## 2. 同一系数的 Legendre 共振项

记 $J(t)=(t+t^{-1})/2$，$P_j^{\rm Leg}(x)$ 为值在 $1$ 规范为 $1$ 的普通 Legendre 多项式，简称 $\mathsf P_j$。从生成式 $(1-2xv+v^2)^{-1/2}$ 得
$$D_h(t^2)=t^h\mathsf P_h(J(t)),\qquad
 \Pi(t^{-2})=\mathsf P_n(t)/(2^nc_n t^n).$$
第二式由上节二项展开，亦由 $\mathsf P_n$ 的奇次幂展开直接得。置 $\mathcal R=(\mathsf P_L-\mathsf P_N)/p$。在 $(1-x)/2$ 坐标的系数为 $(-j)_i(j+1)_i/(i!)^2$，对于 $j=L$ 和 $N$，因 $L+N+1=p$ 逐项模 $p$ 相等，全长 $i\le L<p$。$\mathcal R$ 因而整于 $p$，其 $L$ 次系数为 $\binom{2L}L/(p2^L)$，因 $p\le2L<2p$ 是单位。记 $\mathscr D=((1-x^2)\partial_x)'$ 表示 $y\mapsto ((1-x^2)y')'$。有
$$
 (\mathscr D+N(N+1))\bar{\mathcal R}=-4k\,\mathsf P_N,\qquad
 (1-x^2)(\mathsf P_N\bar{\mathcal R}'-\mathsf P_N'\bar{\mathcal R})
 =4k\left(\frac{x^p}{n}-\int_0^x\mathsf P_N(v)^2\,dv\right).     \tag{3}
$$
第一式用 $L(L+1)-N(N+1)=4kp$，第二式微分即得右侧被积项。两边次数至多 $N+L+1=p$；$\mathsf P_L,\mathsf P_N$ 同为奇，故误差只有 $x^p$ 项。在 $1$ 处左侧为零，Legendre 规范 $\int_0^1\mathsf P_N^2=1/(2N+1)=1/n$ 锁定显示系数。为校准该规范，由 Rodrigues 公式在 $[-1,1]$ 分部 $N$ 次，顶导数 $N!\binom{2N}N/2^N$，所得范数为 $2/(2N+1)$，再用偶性。所有原函数分母至多 $2N+1<p$。

整式 $D_L(t^2)-t^{L-N}D_N(t^2)=p t^L\mathcal R(J(t))$。同乘 $\Pi(t^{-2})$ 读常数项时，$L-N=4k>2N$ 使第二项严格无贡献。于是 (2) 给出原指定值
$$
 E(1)=-\frac{2}{b_0\,2^nc_n}\,[t^{n-L}]\mathsf P_n(t)\bar{\mathcal R}(J(t)).
 \tag{4}
$$
这里 $2n<p$ 使 $c_n$ 为单位。式 (3) 的 $x^p$ 补偿是同一 $L$ 阶整差分商所强迫。

## 3. $Q$ 全部根上的二阶极和有界有理原函数

以下在 $\mathbf F_p$。$Q(0)=1$，$Q(1)=\binom{2m}N/\binom mN$ 是单位。$Q$ 的度数恰 $N$，在 $0,1$ 以外其 Gauss 方程首项为单位。若有重根，则最低非零 Taylor 阶 $2\le j\le N<p$ 给系数 $j(j-1)\ne0$ 的矛盾，故全部根简单。置
$$
 \omega=\frac{z^{-n-2}\,dz}{(1-z)Q(z)^2},\quad c=Q(1)^{-2},\quad S=z^{n+1}Q .
$$
在每个根 $\alpha$，Gauss 方程给
$$
 Q''(\alpha)/Q'(\alpha)=-(n+2)/\alpha+1/(1-\alpha).
$$
确因 $-N-m+1\equiv n+3$。这正是分子 $z^{-n-2}/(1-z)$ 的对数导数，故双极的留数逐点为零。在 $\infty$ 正则，$1$ 的留数为 $-c$，全局留数定理给 $0$ 的留数 $c$。故有唯一 $R(\infty)=0$ 满足
$$
 dR=\omega-c\,d\log(z/(z-1)),\qquad
 (R)_\infty\le (n+1)[0]+\sum_{Q(\alpha)=0}[\alpha].
$$
直接在分裂域作部分分式即可，$0$ 的极阶至多 $n+2<p$，无简单极项，其余双极可积；在 $\infty$ 没有多项式源。上述极界和归一消去所有 $p$ 次幂常数，并保证下降到 $\mathbf F_p$。

令 $B_{\rm geo}=-(n+1)S R$，则为 $\deg\le m-1$ 的多项式，且
$$
 \begin{split}
 z(1-z)Q' B_{\rm geo}&\equiv n+1\pmod{Q},\\
 (1-z)z^{-n}(B_{\rm geo} S'-B_{\rm geo}' S)&=(n+1)(1-c z^{n+1}Q^2),\\
 D_B B_{\rm geo}&=(n+1)c z^n((n+1)Q+2zQ'),\qquad
 B_{\rm geo}=B^\circ+O(z^{n+1}).                                  \tag{5}
 \end{split}
$$
第一式由 $R$ 在 $\alpha$ 的简单极主项得。第二式直接代 $R'$。R1475 §3 的 $D_B=z(1-z)\partial^2+[-n-(k-m+1)z]\partial+km$ 满足 $D_BS=0$；对第二式求导，其左端为 $-z^{-n-1}S D_BB_{\rm geo}=-Q D_BB_{\rm geo}$。零点处 $R=-z^{-n-1}/(n+1)+O(z^{-n})$，故 $B_{\rm geo}(0)=1$。以第三式从 $z^0$ 至 $z^{n-1}$ 递推，各下项 $(i+1)(i-n)$ 为单位，所得正是 $B_i^\circ$。互素结论是 $B_{\rm geo}$ 与 $Q$；本论证允许 $A,Q$ 有公共根。

## 4. 全部中间留数的消去及两个原 Beta 配对

对不受 Frobenius 作用的变量 $x$ 定义
$$
 T_x(y)=\int_0^y t^n P(x/t)Q(t)\,dt .
$$
被积多项式最低次 $\ge n-N=k$，最高次 $\le n+N=m-1$，故原函数存在。由 (5)，因 $\deg P=N$，
$$
 E(x)=\operatorname{Res}_0 P(x/y)B_{\rm geo}(y)\,dy/y
 =(n+1)\operatorname{Res}_0 T_x\omega .
$$
的确第一留数为 $-(n+1)\operatorname{Res}_0 R\,dT_x$，分部后 $d\log$ 项因 $T_x(0)=0$ 无留数。于 $Q(\alpha)=0$，$\operatorname{Res}_\alpha\omega=0$ 并且 $T_x'(\alpha)=0$，故 $T_x\omega$ 的每个双极留数全为零；$\deg T_x\le m$ 保 $\infty$ 正则。在 $1$ 余留 $-c T_x(1)$。因此
$$
 E(x)=(n+1)c\int_0^1 y^n P(x/y)Q(y)\,dy .                         \tag{6}
$$
也可逐项由同一 $Q$ 核查。Rodrigues 形式为
$$Q(y)=\frac{y^{-n-1}}{(n+2)_N}\,\partial_y^N[y^m(1-y)^N].$$
其系数因 $m+1\equiv-m,\ m-N=n+1$ 为原 $Q$ 系数。对 $0\le i\le N$ 将 $N$ 个导数移到 $y^{-i-1}$，两端边界消失，得
$$
 \int_0^1 y^{n-i}Q(y)\,dy
 =\frac{(i+1)_N}{(n+2)_N}\frac{(n-i)!N!}{(n-i+N+1)!}
 =\frac{Q(1)^2}{n+1}B_i^\circ .
$$
末等式的 $i=0$ 常数由 $Q(1)=(-1)^N N!/(n+2)_N$ 校准，逐 $i$ 相邻比为 $(i+N+1)(i-m)/[(i+1)(i-n)]$。所有阶乘下标都小于 $p$。

写 $P^\vee(y)=y^N P(1/y)$，$h_s=\sum_{j=1}^s H_j$，$h_0=0$。由 (6) 对 $x$ 逐项比较可得
$$
 \begin{split}
 E(1)&=(n+1)c\int_0^1 y^k Q(y)P^\vee(y)\,dy,\\
 [x^N]E(x)(H(x)-1)/(1-x)
 &=(n+1)c\int_0^1 y^k Q(y)\sum_{s=0}^N h_s[y^s]P^\vee\,y^s\,dy. \tag{7}
 \end{split}
$$
这里 $n-N=k$。第二式只用 $0\le s\le N$ 的真实反向前缀，同时 (1) 的第四槽用途仍有 $e=0$ 条件。在 Gauss 参数上，若 $P={}_2F_1(-N,b;c;z)$，则 $P^\vee/P_N={}_2F_1(-N,1-c-N;1-b-N;y)$。本例 $b=n+1,c=k+1$，所以该式给 $(-N,-n;-n-N)$，对应规范 Jacobi 参数 $(3k,0)$ 模 $p$，而 $Q$ 的参数是 $(2k,0)$；不需要交换两套 Jacobi 权以推出 (7)。两式皆来自原移动族的同一 $Q$，未付这两个指定有限积分非同时零。全文为纸证。

## 来源

- [R1471](R1471-original-fourth-Hahn-arm-double-summation-and-common-terminating-reader.md)：原两个物理读数、完整末项及各单位尺度。
- [R1475](R1475-original-moving-sextic-Hasse-family-and-integral-branch-log-response.md)：同一移动六次盖、实际Hasse各槽、整分支响应与高尾。

全文使用纸面系数、Rodrigues及有理留数恒等式；未重跑已登记的有限素数窗口。
