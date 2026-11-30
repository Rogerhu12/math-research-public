# R1544　原三极 Miller 行列式的完整 Legendre 循环、两条 Padé 行与两种指定平方迹

2026-11-30。Astra-serre-24b8836b-20261126；o1_theta_resume / root。**已证明：原完整 Miller 矩阵的循环表示、全参数两端恒等及两条指定平方必要式；原共零仍开放。**

设 $p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\ n=2N+1,\ a=n+1,\ m=3k-1$。$\mu(F)=\int_0^1F(y)dy$ 取逐项有限原函数，$W=\mathbf F_p[y]_{\le N},W_0=\mathbf F_p[y]_{<N}$，用 $\langle u,v\rangle=\mu(uv)$。沿用 R1541 的 $L=\mathsf P_N(1-2y),\ \ell=[y^N]L,\ \mu(L^2)=1/n$。设 $\Pi$ 为 $W$ 的正交投影，$Tg=\Pi(y^n g),\ Sg=\Pi(y^a g)$。写 $H=(1/(1+i+j))_{0\le i,j\le N}$ 为单项式 Gram，$H_r=(1/(1+r+i+j))$。$T=H^{-1}H_n,\ S=H^{-1}H_a$，都是可逆自伴算子。Cauchy 行列式各阶乘和分母均无零，最大的积分次数 $a+2N=4k-2<p-1$。本文的 $J=TS^2$ 保留每一步投影。两读数的原标度是 R1541.(1) 及其前一式。记 $U=TL,\ V=SU$。R1137、R1334 的原归一使 $e=0$ 等价于 $d=\operatorname{ord}_0Q\ge1$，并在此前提下使 $K_4=0$ 等价于 $d\ge2$；下文仍使用这个同一 $Q$，不另选 Padé 分母。

## 一、在实际对数矩阵补上原第零行

$G(\mu_0,w)=\Phi((U_E-\mu_0)^m)(R)$ 是 R1333 的 Fourier 多项式，$w=U_E(R),\ v^2=-108,\ x=-w^3/v^2$。写 $g_i=[\mu_0^i]G$，$g_m=(-1)^m,\ g_0=wQ(x),\ g_1=m a_0 w^2 P(x),\ a_0=\delta/(2v^2)$。本节 $P,Q$ 是 R1137 的两条 Padé 多项式。以 $\rho^3=-v^2,\ c=\rho^{p+1}=(v^2)^{2k},\ t=-\rho w/c$ 作实际相位归一；$t^3=-x$ 因 $c^3=(v^2)^{p+1}=v^4$。以 $L_{\log}$ 表示 R1333.5 的零常数无穷展开，$\mathcal R=-[G L_{\log}]_{\rm pol}$，$\mathscr S(x)=\mathcal R(0,w),\ \mathscr S_0=\mathscr S(0)$。R1341.4–5 给 $\deg\mathscr S=k$ 和 $\mathscr S_0=-1/(2v^2g_2(0))\ne0$。R1333.7 的三极矩阵元为
$$
 l_{3h+1}=-w\rho^{3h}/(3h+1),\quad l_{3h+2}=c\rho^{3h}/(3h+2),\quad l_{3h}=0 .
$$
补 $l_0=0$ 是 $L_{\log}$ 的真实常数。以 $r,i=0,\ldots,m$ 扩成方阵。对 $g$ 的积在 $r>0$ 为零；在 $r=0$ 是 $-c^2\mathscr S/v^2$，因为 $L_{\log}$ 含公共尺度 $v^2/c^2$。仅用到 $r+i\le2m=p-1$。

对三个残类分别按 $3(N-i)+j$ 倒序，置
$$
 G_j(y)=\sum_{i=0}^N\rho^{3(N-i)+j}g_{3(N-i)+j} y^i,\qquad
 D_0=3n\ell c\rho^2/v^2.
$$
去掉各行、列的 $\rho$ 幂及公共系数 $c/\rho^2$ 后，残类 $(0,1),(1,0),(2,2)$ 的原 Cauchy 块乘 $t$，$(0,2),(2,0),(1,1)$ 不乘。其它块零。此处 $(0,2),(2,2),(1,1),(0,1)$ 依次为 $-H/3,-H_n/3,-H/3,-H_a/3$，例如分母原是 $6N-3i-3j+2\equiv-3(1+i+j)$，其余用 $6k=p+1$ 同算。于是行 $1,2$ 给 $G_1=-tSG_0,\ G_2=-t^{-1}T^{-1}G_0$；行 $0$ 给
$$
 H(T^{-1}-xS^2)G_0/(3t)=-c\rho^2\mathscr S\,e_N/v^2 .
$$
这里 $e_N$ 是最后一个单项式坐标列，$H^{-1}e_N=n\ell L$ 由正交及 $\mu(y^NL)=1/(n\ell)$。在 $\mathbf F_{p^2}(t)$ 置
$$
 u_x=(T^{-1}-xS^2)^{-1}L,\qquad v_x=S u_x,\qquad f_x=T^{-1}u_x .
$$
遂得完整三行
$$
              (G_0,G_1,G_2)=D_0\mathscr S\,(-t u_x,t^2 v_x,f_x).                 \tag{1}
$$
同一方阵行列式除以其 $w=0$ 值，精确是
$$
\mathscr S/\mathscr S_0=\det(1-xJ).                 \tag{2}
$$
一方面沿最前 $r=0$ 行展开，用 R1333.8 紧跟的余因子 $(-1)^iD_i=D_m(0)g_i$，即得比值 $\mathscr S/\mathscr S_0$。另一方面 Schur 消去 $(1,1)$ 及 $(2,2)$ 两块，后一块贡献 $t^k$，剩余块 $H(T^{-1}-xS^2)/(3t)$ 的 $t^{-k}$ 恰抵，得到与行列置换、$\rho$ 幂无关的常单位乘 $\det(T^{-1}-xS^2)$。在 $t=0$ 取整式比值给 (2)。所以 $\mathscr S u_x,\mathscr S v_x,\mathscr S f_x$ 都是多项式，(1) 在所有参数值整延拓；绝无在谱根处反除 $\mathscr S$ 的要求。

取 (1) 的 $y^N$ 系数，由 $[y^N]h=n\ell\langle L,h\rangle$，得到
$$
 Q=C_* \det(1-xJ)\langle L,u_x\rangle,\qquad
 \eta P=C_* \det(1-xJ)\langle L,v_x\rangle,\qquad
 C_*=\frac{\rho D_0 n\ell\mathscr S_0}{c},\quad \eta=m a_0 c.                 \tag{3}
$$
两边先作为上述多项式成立，无须假 $Q(0)\ne0$。具体地 $[y^N]G_0=g_0$，$[y^N]G_1=\rho g_1$，故两个常数均由原 Miller 系数固定。若 $d=\operatorname{ord}_0Q$，负 Miller 点 $QF-P=\varepsilon_0 x^n+O(x^{n+1})$ 及 $F(0)=1,\ d\le N<n$ 给 $\operatorname{ord}_0P=d$。两列 $u_j=J^jTL,\ v_j=Su_j$ 恰为 $u_x,v_x$ 的 $x^j$ 项，于是对 $j<d$ 两个实际向量都在 $W_0$，而两列的第 $d$ 个最高坐标都非零。

## 二、真正的对数靶与循环输入

按 R1341.1，$\widehat P=(\mathcal R_1/w-Q/c)/(m a_0)$，其中 $\mathcal R_1=[\mu_0]\mathcal R$，$\mathcal R_1/w$ 为多项式。设 $\varepsilon_0=D_*/\mathscr S_0,\ D_*=-(-v^2)^n/(m a_0 v^2)$，则
$$
 Q\widehat P-P\mathscr S=D_*x^n,\qquad F\mathscr S-\widehat P=O(x^{n+1}).
$$
记 $s(z)=z^k\mathscr S(1/z)/\mathscr S_0,\ t_1(z)=z^N\widehat P(1/z)/\mathscr S_0,\ q_1(z)=z^NQ(1/z),\ p_1(z)=z^NP(1/z)$。则 $s$ 首一 $k$ 次，且准确有
$$
 zq_1t_1-p_1s=\varepsilon_0,\qquad
 \langle L,(z-J)^{-1}TL\rangle=\frac{q_1(z)}{C_*s(z)} .                    \tag{4}
$$
整式恒等给 $\gcd(q_1,s)=1$。若 $TL$ 的前 $k$ 个循环列线性相关，则有次数 $<k$ 的非零多项式 $D$ 满足 $D(J)TL=0$，从 $(D(z)-D(J))/(z-J)$ 得到 (4) 的分母整除 $D$，矛盾。对行 $\langle L,\cdot\rangle$ 的循环按相同除法也得到满秩。这里使用指定分子、指定行列和常单位恒等，不由一项端值推循环。

置 $b_*=t_1(J)TL$。对 $0\le j\le2N+1$ 有完整 log 矩
$$
 \boxed{\quad \frac{(1/2)_j}{j!(3j+1)}
       =\frac{C_*}{\varepsilon_0}\langle S b_*, S J^j b_*\rangle .\quad}    \tag{5}
$$
实因 $J$ 关于 $\langle f,T^{-1}g\rangle$ 自伴，$\langle S b_*,S J^j b_*\rangle
=\langle L,J^{j+1}t_1(J)^2 TL\rangle$。由 (4) 它是 $[z^{-1}]z^{j+1}t_1^2 q_1/(C_*s)$。Bézout 给 $zq_1t_1^2\equiv\varepsilon_0t_1\bmod s$。最后 $[z^{-j-1}]t_1/s=[x^j]F$ 直至 $j=n$，由上一段第二条整接触和 R1341.7 的 $F$ 系数式即得。(5) 将原 $F$ 本身送入三次循环，所有分母单位。

## 三、真实三二挠边界及两个分部式

取 $a_i=\rho\zeta^i,\ \zeta^3=1$ 为三个相位，$C_{\rm tor}=-(-3c\rho)^m$。由 R1326.2，
$$
 G(a_i,w)=-(3a_i^2)^m(w-a_i^p)^m=C_{\rm tor}\zeta^{mi}(1+t\zeta^i)^m .
$$
另一方面 $G(a_i,w)=G_0(1)+\zeta^iG_1(1)+\zeta^{2i}G_2(1)$，且 $m\equiv2\bmod3$。三点作离散 Fourier 分量比较，在 $y=1$ 得
$$
 \begin{pmatrix}\mathscr S u_x\\ \mathscr S v_x\\ \mathscr S f_x\end{pmatrix}\!(1)
 =\frac{C_{\rm tor}}{D_0}
 \begin{pmatrix}
 -\sum_{j=0}^N {m\choose 3j+1}(-x)^j\\
 \sum_{j=0}^N {m\choose 3j+2}(-x)^j\\
 \sum_{j=0}^N {m\choose 3j}(-x)^j
 \end{pmatrix}.                                                        \tag{6}
$$
在 $x=0$，$f_0=L$，故 $C_{\rm tor}/(D_0\mathscr S_0)=(-1)^N$；随即 $U(1)=(-1)^N/2,\ V(1)=(-1)^N3/8$。

对 $T_r=\Pi y^r,\ r=n,a$，置 $\theta=y\partial_y$，$e_1$ 为取值 $y=1$ 的 Riesz 向量。按两端分部，
$$
 [\theta,T_r]=rT_r+e_1\,{\rm ev}_1(T_r-I).
$$
例如在 $g,h\in W$ 上分部 $\mu(y^{r+1}(gh)')$ 以及 $\mu(y(h T_r g)')$ 后相减即得，所积次数均在已述界内。若 $x$ 一般，下写 $u=u_x,v_1=v_x,f=f_x$（$v_1$ 在本段是多项式而非椭圆常数）；$u=Tf,\ v_1=Su,\ f-xS v_1=L$。用 $\langle\theta u,L\rangle=N\langle u,L\rangle$ 与上式，有
$$
 2\langle\theta u,f\rangle=(n-1)\langle u,f\rangle+2u(1)f(1)-f(1)^2,\qquad
 2\langle\theta u,Sv_1\rangle=-(2a+1)\langle v_1,v_1\rangle-v_1(1)^2+2u(1)v_1(1).
$$
第一式也可由 $\mu(y^{n+1}(f^2)')$ 直接求出；第二式对 $v_1=Su$ 作同样分部。因 $2N=n-1=-(2a+1)$，消去内部项得到端点恒等
$$
       f(1)(2u(1)-f(1))=x\,v_1(1)(2u(1)-v_1(1)).                        \tag{7}
$$
普通导数测试 $\langle u',L\rangle=0$ 另给
$$
 n\{\mu(y^{n-1}f^2)-x\mu(y^n u v_1)\}=2u(0)f(0)+x v_1(0)^2.            \tag{8}
$$
验证时 $2\langle u',f\rangle=2[uf]_0^1-f(1)^2+n\mu(y^{n-1}f^2)$，而 $2\langle u',Sv_1\rangle=2u(1)v_1(1)-[v_1^2]_0^1-2a\mu(y^{a-1}uv_1)$；用 (7)、$-2a=n$ 后即为 (8)。所有式可乘 $\mathscr S^2$ 变成整参数恒等。在 $x=0$ 给 $U(0)=n\mu(y^{n-1}L^2)/2$，由 R1541.5 为单位。

## 四、同一 $V$ 在普通与 Jacobi 两个实际超奇坐标的指定平方

若 $d\ge1$，由 (3) 得 $U,V\in W_0$，尤其 $\mu(yU^2)=\langle L,V\rangle=0$，最后等号用 $yU\in W,\ T L=U$。这消去 R1541.3 的最高次修正，原 R1137 两个 Padé 多项式在零的接触已预示该消失。更准确 $\deg U=N-1$：由 Legendre 相邻式 $L_{N-1}=(1-2y)L-2y(1-y)L'/N$，分部得
$$
 \mu(y^nL L_{N-1})=(1+(n+1)/N)\mu_n-(2+(n+2)/N)\mu_{n+1}.
$$
R1541.6 的 $j=n,\ \mu_n=0$ 给 $\mu_{n+1}=-n^3\mu_{n-1}/((n+1)(2n+1))$，而 $2N+n+2=2n+1$。故上述配对为 $n^3\mu_{n-1}/[N(n+1)]$，非零。

若 $d\ge2$，则 (3) 的 $u_0,u_1,v_0,v_1$ 全在 $W_0$，本段下标表示 $x$ 系数。用 $v_0=V,\ u_0=U$，有
$$
 \langle L,u_1\rangle=\mu(V^2)=0,\qquad
 \boxed{\ \langle L,v_1\rangle=\mu(y^a V^2)=0.\ }                     \tag{9}
$$
第二式先写 $\langle L,v_1\rangle=\langle U,yu_1\rangle$，因为 $yu_1\in W$。再用 $u_1=TSV,\ T(yU)=\Pi(y^aU)=V$，得到 $\langle yU,TSV\rangle=\langle V,SV\rangle$。故第二平方是原第二条 Padé 列在同一物理向量 $V$ 上的具体读数。

下面给两个 (9) 在同一原超奇除子上的准确式。$P_{\rm SS}(B)$ 为 R1486 的首一 Hasse Jacobi，$\beta$ 遍历其全部简单根，$Z_\beta=\beta(1-\beta),\ K_\beta=Z_\beta P'_{\rm SS}(\beta)$。置 $q(Y)=Y(1-Y)$，令 $E(Y)$ 为 R1541.(2) 的指定差商。其准确输入是
$$
 E(Y)=Y^a\mu_t((t^n-Y^n)L(t)^2/(t-Y))+
 \mu_t((t^aU(t)-Y^aU(Y))L(t)/(t-Y)).
$$
由 R1541 对 $\mathsf P_N(1-2\alpha)=0$ 的所有 $\alpha$ 有 $V(\alpha)=q(\alpha)L'(\alpha)E(\alpha)$，且 $\deg V<N$，故整个 $V$ 可用 $\sum_\alpha q(\alpha)E(\alpha)L(Y)/(Y-\alpha)$ 精确恢复；商取多项式，在重合的求值点也有定义。此时两条 (9) 分别为
$$
 \mu(V^2)=\sum_{P_{\rm SS}(\beta)=0}
   \frac{\operatorname{Av}_{Y(1-Y)=1/(16Z_\beta)} E(Y)^2}{16Z_\beta},
 \qquad
 \mu(y^a V^2)=-\sum_{P_{\rm SS}(\beta)=0}
       \frac{\beta^a(1-\beta)}{\beta^2 K_\beta^2}\,
                  V(1-1/\beta)^2.                                     \tag{10}
$$
第一式由消掉了最高项的 R1541.3–4，中央 $Y=1/2$ 的半和取两份同值。第二式用 R1478 的原 Jacobi $Q_{\rm J}(z)={}_2F_1(-N,-m;a+1;z)$、$P_{\rm SS}(\beta)=A_1\beta^N Q_{\rm J}(1-1/\beta),\ Q_{\rm J}(1)=1/A_1$。根上 $\partial_B P_{\rm SS}=A_1\beta^{N-2}Q_{\rm J}'(1-1/\beta)$。把它代入精度 $2N-1$ 的 Gaussian 权 $Q_{\rm J}(1)^2/[z(1-z)Q_{\rm J}'(z)^2]$ 即得所列负号、$\beta^{2N}=\beta^{a-2}$ 与原 $K_\beta^{-2}$。$\deg V^2\le 2N-2$，无漏高项。两平方的输入均由同一源唯一给出。原正块 R1478.(1–2) 的非零 $\Lambda$、全部 $Q_{\rm J}$ 节点及额外无穷标记仍保留；没有假定 $V$ 是自由的正块分子，或 $d\ge2$ 自动产生一个正块解。两条必要平方在有限域上尚未导出共同零矛盾。

来源为 R1137(T47–52)、R1326.1–4、R1333.5–8、R1334、R1341.1–8、R1478、R1539、R1541。全文为纸面证明。

**根核验。** 回读 R1333 零常数 log 的公共尺度及全部余因子、R1341 的原 S/第二 Padé 对和真实 Bézout、R1326 的三条二挠整行。增补第零行只给真实 −c²S/v²，三残类的四个 Cauchy 分母和 G₀/G₁ 顶项逐项核定；反序后循环列及式 (5) 的真 log 矩均保同一分子。两分部式的全部端项和次数界已核。旧 P/Q 接触给 V∈W₀，不将这一次最高项消失重复计作独立障碍；第二平方用实际 u₁、v₁同处W₀，再用原Jacobi精确权读全部SS根。全文未使用有限域正性或运行数学程序。
