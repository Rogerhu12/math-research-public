# unit211 单活动余根 H(A)=0 上 a=0 的完整原喷射、mean 与加权迹普通排除

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**纯手推证明；数学程序执行 0 次。** 在固定原 $K$、真实活动 $2A+B+C$、精确 e2 ruling、外部单位点 R 的同一 $H(A)=0$ 原图中，本篇证明
$$
\boxed{I_{\mathrm{phys}}+(H(A),a)=(1).}
\tag{1}
$$
所以 $a$ 只在该原图上付款。证明不使用另一篇 $a=1$ 排除，也不套旧 W 或其它零迹图的单位。

关键新原条件来自同一 A 的 P/N 真值及一次喷射。它在整个 $a=0$ mean 商上迫使 $\nu=1/2$ 和整个首一二次 $2j^2-2j-1=0$；完整原加权迹接着给 $5j-1=0$。末端显示普通常数 33，保全部底环厚度。

## 1. 精确同图来源与规范

使用：

- [H(A)=0 完整两参数 mean 恢复及非零原迹曲线](R150-appendix-unit211-single-A-residual-entire-means-two-parameter-recovery-and-nonzero-original-trace-curve.md)，原稿 blob **d5a668c194abbbe8c0967bc8000f210585c012f3**；§2–5 是所有恢复和分母的普通来源，§6 是完整五迹。
- [H(A)=0 的 r=0 完整原排除](R150-appendix-unit211-exact-double-ruling-single-A-residual-zero-Gram-head-original-weighted-trace-exclusion.md)，blob **b29a5c6e94ae37610bbe96a08bf7a51cb3bcaaf0**，发表 main **9ffcaaee2bb4f52f4f119fec7b01b5363be8fe5d**。
- [一般 R 完整 N、四 mean 和六 Gram 普通逆](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，发表 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**。
- [完整十六 P 与 nilpolar 普通恢复](R150-appendix-unit211-general-R-complete-sixteen-highest-original-nilpolar-trace-recovery-and-six-geometric-equations.md)，发表 blob **b67633c1e975b6513a2d65d672b9f12d56ea3158**。

已核的同图 pair 排除并未给本篇整 $a=0$ 边界。其它模型中同名零迹条件不用于这里。

沿前篇的旧 $u,d$ 单位规范，真实代数和迹写成
$$
\mathcal A=\mathcal O[\varepsilon]/(\varepsilon^2)\oplus\mathcal O\oplus\mathcal O,
\qquad \tau=(a,1;b,c),\qquad a+b+c=1,
$$
$$
G=\begin{pmatrix}
0&0&p&q\\
0&r&s&t\\
p&s&0&l\\
q&t&l&0
\end{pmatrix},\quad
g_A=(0,0,p,q),\quad g_1=(0,r,s,t).
\tag{2}
$$
$G$ 始终是同一原 K、实际活动位置与 germ 的 Gram。

定义
$$
Dh=\tau_T(G(\,\cdot\,,T)h(T)),\quad
\mathbf d=D1=(1,v,x,y),\quad f=\tau(\mathbf d)/2.
$$
完整原函数为
$$
P(h)=\frac12\{\tau h^3-3(\tau h)\tau h^2+2(\tau h)^3\},
$$
$$
N(h)=\frac12\tau((\mathbf d-f)h^2)-(\tau h)\tau(\mathbf d h)
+f(\tau h)^2+\frac14\tau(hDh).
\tag{3}
$$
原 $H(A)=0$ 返回 $J_A=DN(1)[g_A]=0$。前篇在同图已付
$p,q,p-q,b,c,r$，并有
$$
bp+cq=1,\quad bp^2+cq^2=2,\quad
\Sigma=p+q,\quad \Pi=pq,\quad
\Delta=\Sigma-2=(1-a)\Pi.
\tag{4}
$$
$\gamma=1-2a=bc(p-q)^2$ 也是已付单位。

本篇施 $a=0$，因此
$$
b+c=1,\quad \gamma=1,\quad \Sigma=\Pi+2,\quad
(p-q)^2=\Pi^2+4.
\tag{5}
$$
所有关系都在原局部化环中取商，不改为分式域。

## 2. a=0 的完整原 mean 表

保前篇定义
$$
\zeta=\frac{bcl-r/2}{\gamma},\quad
j=f-\zeta,\quad \theta=\frac{l}{(p-q)^2},\quad
\nu=f-1,\quad w=j-1,
$$
$$
C=2j^2-2j+1,\quad J=1+2j\nu,\quad
k=2\nu-2j+1=2\zeta-1.
\tag{6}
$$
$j,w,C,J,k,\nu,\theta$ 都已有普通原付款。特别没有预付 $a$，而是正在证明它的整个零面为空。

完整恢复在 (5) 中为
$$
\boxed{
\begin{gathered}
v=j,\quad f=j+\zeta,\quad x=pj+2\zeta,\quad y=qj+2\zeta,\\
s=x-cl,\qquad t=y-bl,\qquad
bcl=\theta,\quad l=(\Pi^2+4)\theta,\quad r=2(\theta-\zeta),\\
\theta=C\nu,\qquad
\Pi=\frac{2jJk^2}{C^2\nu},\qquad
r=2wJ.
\end{gathered}}
\tag{7}
$$
因此
$$
\boxed{P_A=\Pi/2,\qquad N_A=(j+\theta)P_A.}
\tag{8}
$$
$P_A$ 是原单位，$j+\theta$ 也由原 $N_A$ 支付。

原 $a$ 的完整参数关系是
$$
a=1+\frac{C(2\nu-j)}{jk^2}.
$$
将其分子记为
$$
\boxed{\Xi_a:=jk^2+C(2\nu-j)=a\,jk^2.}
\tag{9}
$$
这个名字只表示本篇多项式，不是此前位置多项式。其真实恢复误差均已在两参数稿给出；在本面 $\Xi_a=0$ 是原 $a=0$ 条件的普通返回。

真 dual mean 在这些恢复后准确为
$$
\boxed{
M_1:=E_1/2
=w(\theta\Sigma-2\zeta)-2k(\zeta-\theta).
}
\tag{10}
$$
下节会保留 (10) 的两项误差，不提前把 $E_1$ 当作另一个节点平方。

## 3. 真 P1/N1 给平方差，不遗漏 dual/D 交叉项

记
$$
e=\tau(g_Ag_1)=bps+cqt.
$$
由真实 (7) 和 (4)，
$$
\boxed{
e=2f-\theta\Sigma,\qquad
\tau g_1=j,\qquad bs+ct=j-r,
}
$$
$$
e_{21}:=\tau(g_A^2g_1)=\Sigma e-\Pi(j-r),
$$
$$
pt+qs=2j\Pi+2\zeta\Sigma-l.
\tag{11}
$$

因为 $\tau g_A=1,\tau g_A^2=2$，对 (3) 的真一次微分给
$$
\boxed{
P_1=DP(g_A)[g_1]
=\frac32\{\Pi e-\Pi(j-r)\}.
}
\tag{12}
$$
这里使用 $\Sigma-2=\Pi$，而非丢去一个头。

对 N，完整微分为
$$
\begin{aligned}
N_1={}&\tau((\mathbf d-f)g_Ag_1)
-\tau g_1\,\tau(\mathbf d g_A)
-\tau g_A\,\tau(\mathbf d g_1)\\
&+2f\,\tau g_A\,\tau g_1
+\frac12\tau(g_1Dg_A).
\end{aligned}
\tag{13}
$$
原 $J_A=0$ 给 $\tau(\mathbf d g_A)=2f$，相应两项准确抵消。其余各项的原值为
$$
\tau((\mathbf d-f)g_Ag_1)=j e_{21}+(\zeta-j)e,
$$
$$
\tau(\mathbf d g_1)=e+2\nu j-E_1/2,
$$
$$
\tau(g_1Dg_A)=2r+\theta(pt+qs).
\tag{14}
$$
最后一式中 $2r$ 来自 A 的真实 dual 乘积；没有漏掉它。

所以
$$
\boxed{
\begin{aligned}
N_1={}&j\{\Sigma e-\Pi(j-r)\}
+(\zeta-j-1)e-2\nu j+r\\
&+\theta\{j\Pi+\zeta\Sigma-l/2\}+E_1/2.
\end{aligned}}
\tag{15}
$$

定义同一点 jet 组合
$$
\boxed{K_1=N_1-\frac23(j+\theta)P_1.}
\tag{16}
$$
代 (11)–(12)、(15)，先得到
$$
K_1=2\zeta(\nu-1)-w\theta\Sigma+2\theta
+\theta^2(\Pi^2/2-2)+E_1/2.
\tag{17}
$$
另一方面，(10) 精确给
$$
w\theta\Sigma=2w\zeta+2k(\zeta-\theta)+M_1.
$$
用 $\nu=w+\zeta$、$k=2\zeta-1$，(17) 化为
$$
K_1=\frac{\Pi^2\theta^2}{2}
-2(\theta-\zeta)^2-M_1+E_1/2.
$$
两项 $-M_1+E_1/2$ 按定义完整抵消，故
$$
\boxed{2K_1=\Pi^2\theta^2-r^2.}
\tag{18}
$$
这是实际 mean 恢复后的普通身份；它保 (14) 的原 $E_1$ 误差，而不是在交叉项错误的模型里取商。

## 4. K1 的完整原标签与 ν 的普通恢复

保同一真实零列及尺度：
$$
F_{P,A}=P_A+\rho U_A^3,\quad
F_{N,A}=N_A+\rho mU_A^2,
$$
$$
F_{P,1}=P_1+3\rho U_A^2U_1,\quad
F_{N,1}=N_1+2\rho mU_AU_1.
$$
直接展开有
$$
\boxed{
3P_AF_{N,1}-2N_AF_{P,1}
-6\rho U_AU_1(mF_{P,A}-U_AF_{N,A})
=3P_AN_1-2N_AP_1.
}
\tag{19}
$$
由 (8)，右边是 $3P_AK_1$。若保恢复误差，差准确为
$-2\{N_A-(j+\theta)P_A\}P_1$，仍是已显示原来源。因此 $K_1$ 在完整原理想中；没有反 $U_1$。

代 (7) 到 (18)：
$$
2K_1=\frac{4J^2}{C^2}\{j^2k^4-C^2w^2\}.
\tag{20}
$$
注意字面恒等
$$
(j-2\nu)^2-w^2=k(2\nu-1).
$$
因此保全部 $\Xi_a$ 误差，
$$
\boxed{
2K_1-4J^2k(2\nu-1)
=\frac{4J^2}{C^2}
\{jk^2+C(j-2\nu)\}\Xi_a.
}
\tag{21}
$$
$C,J,k$ 均为同图旧单位，(19)、(21) 普通返回
$$
\boxed{2\nu-1=0.}
\tag{22}
$$
没有拆 $r-\Pi\theta$、$r+\Pi\theta$ 两分量，也没有根据约化点挑一个符号。

令
$$
Q_2(j)=2j^2-2j-1,\qquad t_\nu=2\nu-1.
$$
由 (6)、(9)，还有字面普通身份
$$
\boxed{
\Xi_a=wQ_2+t_\nu(jt_\nu-Q_2).
}
\tag{23}
$$
由于 $w$ 已付，(22)–(23) 返回整个
$$
\boxed{Q_2(j)=0.}
\tag{24}
$$
除去有理常数2后是首一二次；两根及全部底环厚度都保留。

## 5. 整二次中的真实恢复和五个有限迹

在 (22)、(24) 下只做首一短除：
$$
\boxed{
\begin{gathered}
j^2=j+\tfrac12,\quad \nu=\tfrac12,\quad
C=2,\quad J=1+j,\quad k=-2(j-1),\\
\zeta=\tfrac32-j,\quad \theta=1,\quad bcl=1,\quad
a=0,\quad f=\tfrac32,\quad v=j,\\
\Pi=r=2j-1,\quad \Sigma=2j+1,\quad
(p-q)^2=7,\quad l=7,\quad bc=1/7,\\
x=pj+3-2j,\quad y=qj+3-2j,\quad
s=x-cl,\quad t=y-bl.
\end{gathered}}
\tag{25}
$$
仍保 $p,q$ 的整个首一二次
$X^2-(2j+1)X+(2j-1)$ 及两种排序。没有把 $\sqrt7$ 或 $j$ 的一根放进基域。

完整原算子由 (2) 与 $a=0$ 给
$$
D=
\begin{pmatrix}
0&0&bp&cq\\
r&0&bs&ct\\
s&p&0&cl\\
t&q&bl&0
\end{pmatrix}.
\tag{26}
$$
两参数原稿对该真实 D 的全部五迹通式在本面为
$$
T_2=2j^2+4j\zeta+4\zeta^2,\qquad
A_2=2j+T_2,
$$
$$
A_3=3j+j^3(2\Sigma-\Pi)+12j^2\zeta+12j\zeta^2+8\zeta^3,
$$
$$
A_D=r+2T_2+4fj+
2\theta\{\Pi j^2+(2j\zeta-j)\Sigma+4\zeta^2-4\zeta\},
$$
$$
C_3=6r+6\theta\{2j\Pi+2\zeta\Sigma-l\},
$$
$$
S_3=3j(2\Sigma-\Pi)+12\zeta
-3\theta(\Sigma^2-2\Pi)+\theta l^2.
\tag{27}
$$
分别是
$\tau(\mathbf d^2),\tau(\mathbf d^3),\tau(\mathbf dD\mathbf d),
\operatorname{tr}D^3,\frac12\tau_i\tau_jG_{ij}^3$。

由 (25) 普通短除，准确得到
$$
\boxed{
A_2=10-2j,\quad A_3=35-\frac{19j}{2},\quad
A_D=28-8j,\quad C_3=24j-30,\quad S_3=55-9j.
}
\tag{28}
$$
以下小值可直接核查全部缩放：
$$
T_2=10-4j,\quad
j^2\zeta=\tfrac14,\quad
j\zeta^2=\tfrac34j-1,\quad
\zeta^3=\tfrac{41}{8}-\tfrac{15j}{4},
$$
$$
\Pi j^2+(2j\zeta-j)\Sigma+4\zeta^2-4\zeta
=\tfrac92-4j,
$$
$$
2j\Pi+2\zeta\Sigma-l=2j-4,\qquad
\Sigma^2-2\Pi=4j+5.
\tag{29}
$$
这不是数值点的迹；它们是整个二次商上的多项式等式。

## 6. 原完整加权迹返回常数 33

对原全 P/N、实际四活动 mean 和原零点 Z，前篇未取商身份为
$$
\mathcal T=\tau(F_P)-2\tau(F_N)-2\rho P(U)-\rho mE_Z,
$$
$$
\mathcal T=\mathcal T_0+
\tau\!\left((f-\tfrac52\mathbf d)E\right),
$$
$$
\mathcal T_0=S_3-3A_D-4A_3+12fA_2-8f^3-C_3/2.
\tag{30}
$$
其中 $P(U)$ 是真实原 Z 的 P 值，$E_Z=\tau U^2-2m^2$。没有在外部 R 或另一 H 根施加 mean；dual 迹始终保真实一次项。

代 (28)、$f=3/2$：
$$
\begin{aligned}
\mathcal T_0
={}&(55-9j)-3(28-8j)-4(35-19j/2)\\
&+18(10-2j)-27-(24j-30)/2\\
={}&\boxed{5j-1}.
\end{aligned}
\tag{31}
$$
所以 $5j-1$ 也是完整原理想的普通元素，误差仅为 (22)、(24) 和上述恢复差。

最后字面恒等
$$
\boxed{
(10j-8)(5j-1)-25(2j^2-2j-1)=33
}
\tag{32}
$$
将 (24)、(30)–(31) 返回普通常数33。乘有理单位 $1/33$ 即得 (1)。

## 7. 全部厚度、尺度和范围

本篇没有假定二次商为域，没有反演 $5j-1$、某个未知 jet 头或代数范数。唯一新必要源 $K_1$ 在 (19) 明确回到同一 A 的两个原值和两个真实喷射。其余新关系分别由 (21)、(23)、(30) 的完整来源给出。

若将恢复式写回未取商环：

- 两参数原稿的所有恢复差已有原 mean、$J_A$ 和真实定义标签；
- (14) 显示 $E_1/2$，(17)–(18) 显示它与 $M_1$ 的准确抵消；
- (21)、(23) 保 $a$ 与 $\nu$ 的普通误差；
- (25)、(28) 用首一 $Q_2$ 短除，不选根；
- 有理差只用已付单位的逆差和有限差幂乘回。

因而 (32) 是完整原局部化理想里的单位证书，不只是几何点集为空。原 $H(A)$ 的厚度、外部 H 的另一根及重根全保。

撤去 $u,d$ 规范只乘原单位正幂。对同一真实 germ 的变换
$g_1\mapsto\alpha g_1+\beta g_A$，$\alpha$ 为单位，
$3P_AN_1-2N_AP_1$ 只乘 $\alpha$；value 加项抵消。因此原坐标无穷远、导数尺度与活动列尺度均无遗漏。

本篇只在同一 $H(A)=0$ 原图付款 $a$，不向其它位置或旧权图迁移。一般 $a(1-a)$ 非零的两参数原迹曲线尚未由本篇排空；固定 K 与完整 P/N 的其余相容继续保持。全过程没有数学程序执行或旧冻结尾重放。
