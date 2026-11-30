# unit211 整个 H(A)=0 原图：真喷射降至常数二次、真实零列迹与四维普通单位排除

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯手推证明；数学程序执行 0 次。** 本篇在固定原 K、真实活动 $2A+B+C$、精确 e2 ruling、外部单位点 R 的同一原图中证明
$$
\boxed{I_{\mathrm{phys}}+(H(A))=(1).}
\tag{1}
$$
这是整个单 A 活动余根面的普通排除；$H(A)$ 的幂零厚度和外部 H 的另一根、重根都保留。它不声称一般 unit211 已全部完成。

证明使用同一真实 Gram、四活动 mean、A 的真 P/N 值与一次喷射，以及真实定义 $m=\tau U$。先付 $\nu=1/2$，再由完整原迹付整个 $2j^2-j+1$；最后保全部两个二次根的四维常数代数，以一个手算的 7 整模型证明原节点组合为单位。没有执行矩阵消元、gcd 或任何数学程序，也没有重开旧有限尾。

## 1. 同图旧来源及完整规范

使用：

- [H(A)=0 完整两参数 mean 恢复与全 P/N 回填](R150-appendix-unit211-single-A-residual-entire-means-two-parameter-recovery-and-nonzero-original-trace-curve.md)，blob **d5a668c194abbbe8c0967bc8000f210585c012f3**，发表 main **658d52de1dce3bb973cfb6040c03965b9dd873e7**。其 §2–5 给全部头、分母和恢复差；§6 给原五迹。
- [同 H(A)=0 图的 r=0 完整原排除](R150-appendix-unit211-exact-double-ruling-single-A-residual-zero-Gram-head-original-weighted-trace-exclusion.md)，blob **b29a5c6e94ae37610bbe96a08bf7a51cb3bcaaf0**，发表 main **9ffcaaee2bb4f52f4f119fec7b01b5363be8fe5d**。
- [一般 R 完整 N、四 mean 和六 Gram 普通逆](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，发表 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**。
- [完整十六 P 与 nilpolar 原恢复](R150-appendix-unit211-general-R-complete-sixteen-highest-original-nilpolar-trace-recovery-and-six-geometric-equations.md)，发表 blob **b67633c1e975b6513a2d65d672b9f12d56ea3158**。

本篇不依赖另两篇 $a=0$、$a=1$ 排除。它们保持各自独立原来源；这里始终保一般 a。

按两参数原稿的旧 $u,d$ 单位规范，真实代数与迹为
$$
\mathcal A=\mathcal O[\varepsilon]/(\varepsilon^2)\oplus\mathcal O\oplus\mathcal O,
\qquad \tau=(a,1;b,c),\qquad a+b+c=1.
$$
真实 Gram 与两 A 行是
$$
G=\begin{pmatrix}
0&0&p&q\\
0&r&s&t\\
p&s&0&l\\
q&t&l&0
\end{pmatrix},\qquad
g_A=(0,0,p,q),\quad g_1=(0,r,s,t).
\tag{2}
$$
所有列仍来自同一固定 K 和实际位置、germ。全单位是 $(1,0,1,1)$，不是四个坐标都等于1。

定义
$$
Dh=\tau_T(G(\,\cdot\,,T)h(T)),\quad
\mathbf d=D1=(1,v,x,y),\quad f=\tau(\mathbf d)/2,
$$
$$
P(h)=\frac12\{\tau h^3-3(\tau h)\tau h^2+2(\tau h)^3\},
$$
$$
N(h)=\frac12\tau((\mathbf d-f)h^2)-(\tau h)\tau(\mathbf d h)
+f(\tau h)^2+\frac14\tau(hDh).
\tag{3}
$$
原 $H(A)=0$ 的完整一次 N 系数普通返回
$J_A=DN(1)[g_A]=0$。与 $E_0$、原 $P_A$ 单位一起，前篇给
$$
bp+cq=1,\quad bp^2+cq^2=2,\quad
\Sigma=p+q,\quad \Pi=pq,\quad \Delta=\Sigma-2=(1-a)\Pi,
$$
$$
\gamma=1-2a=bc(p-q)^2.
\tag{4}
$$
$p,q,p-q,b,c,\gamma,r$ 都有同图原付款。只在原活动和 Z 使用 mean。

## 2. 保一般 a 的完整 jet 组合

沿用两个参数及其原恢复：
$$
w=j-1,\quad \nu=f-1,\quad
\zeta=\nu-j+1,\quad k=2\zeta-1,\quad
C=2j^2-2j+1,\quad J=1+2j\nu,
$$
$$
\theta=C\nu,\quad
v=j+ak,\quad f=j+\zeta,\quad
x=pj+2\zeta,\quad y=qj+2\zeta,
$$
$$
r=2\gamma(\theta-\zeta),\quad
l=(p-q)^2\theta,\quad bcl=\gamma\theta,\quad
s=x-ap-cl,\quad t=y-aq-bl.
\tag{5}
$$
$j,w,\nu,C,J,k,\theta,\theta-\zeta$ 均已付。最后一个直接由 r 和 $\gamma$ 支付。

完整 mean 组合为
$$
\boxed{
M_1:=\frac{E_1}{2\gamma}
=w(\theta\Sigma-2\zeta)-2k(\zeta-\theta).
}
\tag{6}
$$
同一点的原值满足
$$
P_A=\gamma\Pi/2,\qquad N_A=(j+\theta)P_A.
\tag{7}
$$

记
$$
e=\tau(g_Ag_1),\qquad e_{21}=\tau(g_A^2g_1).
$$
真实有限乘法给
$$
\boxed{
\begin{aligned}
e&=2(f-a)-\gamma\theta\Sigma,\\
e_{21}&=\Sigma e-\Pi(v-r),\\
pt+qs&=2(j-a)\Pi+2\zeta\Sigma-l.
\end{aligned}}
\tag{8}
$$
由 $\tau g_A=1,\tau g_A^2=2$，真三次一次项为
$$
\boxed{
P_1=DP(g_A)[g_1]=\frac32\{\Delta e-\Pi(v-r)\}.
}
\tag{9}
$$

N 的完整微分必须保其 D 项：
$$
\begin{aligned}
N_1={}&\tau((\mathbf d-f)g_Ag_1)
-\tau g_1\,\tau(\mathbf d g_A)
-\tau g_A\,\tau(\mathbf d g_1)\\
&+2f\,\tau g_A\,\tau g_1+\frac12\tau(g_1Dg_A).
\end{aligned}
\tag{10}
$$
$J_A=0$ 给 $\tau(\mathbf d g_A)=2f$；其余实际项为
$$
\tau((\mathbf d-f)g_Ag_1)=j e_{21}+(\zeta-j)e,
$$
$$
\tau(\mathbf d g_1)=e+2\nu v-E_1/2,\qquad
\tau(g_1Dg_A)=2r+\gamma\theta(pt+qs).
$$
因此保完整 $E_1$ 误差，
$$
\boxed{
\begin{aligned}
N_1={}&j\{\Sigma e-\Pi(v-r)\}
+(\zeta-j-1)e-2\nu v+r\\
&+\gamma\theta\{(j-a)\Pi+\zeta\Sigma-l/2\}+E_1/2.
\end{aligned}}
\tag{11}
$$
A 的 dual 乘积准确贡献 $2r$；没有把 $g_1$ 作为新的简单节点。

取
$$
K_1=N_1-\frac23(j+\theta)P_1.
$$
先从 (9)、(11) 得完整中间式
$$
\begin{aligned}
K_1={}&(\nu-\theta\Delta)e+\theta\Pi(v-r)-2\nu v+r\\
&+\gamma\theta\{(j-a)\Pi+\zeta\Sigma-l/2\}+E_1/2.
\end{aligned}
\tag{12}
$$
将 (4)、(5)、(8) 逐项代入，使用
$(p-q)^2=\Sigma^2-4\Pi$，准确收为
$$
K_1=\gamma\left\{
2\zeta(\nu-1)-w\theta\Sigma+2\theta
+\frac{\theta^2}{2}(\Delta^2-4)
\right\}+E_1/2.
\tag{13}
$$
再用 (6)、$\nu=w+\zeta$、$k=2\zeta-1$：
$$
\boxed{
K_1=\frac{\gamma}{2}
\{\theta^2\Delta^2-4(\theta-\zeta)^2\}
-\gamma M_1+E_1/2.
}
\tag{14}
$$
最后两项按定义准确抵消。这明确保一般 a 及真 $E_1/M_1$ 差，不能用错误的 $\tau(g_1^2)$ 替代。

## 3. 原四 source 返回 K1，普通付 ν=1/2

原同点来源为
$$
F_{P,A}=P_A+\rho U_A^3,\quad
F_{N,A}=N_A+\rho mU_A^2,
$$
$$
F_{P,1}=P_1+3\rho U_A^2U_1,\quad
F_{N,1}=N_1+2\rho mU_AU_1.
$$
直接展开得
$$
\boxed{
3P_AF_{N,1}-2N_AF_{P,1}
-6\rho U_AU_1(mF_{P,A}-U_AF_{N,A})
=3P_AN_1-2N_AP_1.
}
\tag{15}
$$
由 (7)，右边为 $3P_AK_1$；若保恢复差，再加
$-2\{N_A-(j+\theta)P_A\}P_1$。$P_A$ 已付，所以 $K_1$ 有完整普通原标签，不反 $U_1$。

令
$$
d_\theta=\theta-\zeta,\quad
h_-=\theta\Sigma-2\zeta,\quad
h_+=\theta\Sigma-4\theta+2\zeta.
$$
由 (6)、(14)：
$$
\boxed{2K_1=\gamma h_-h_+,\qquad
M_1=wh_-+2kd_\theta.}
\tag{16}
$$
$k,d_\theta,\gamma,w$ 均已付。无需先挑因子，字面普通组合为
$$
\boxed{
h_+=\frac{h_+}{2kd_\theta}M_1
-\frac{w}{\gamma kd_\theta}K_1.
}
\tag{17}
$$
同时
$$
\boxed{M_1-wh_+=2d_\theta(2\nu-1).}
\tag{18}
$$
所以整个当前原商中
$$
\boxed{\nu=1/2,\qquad f=3/2.}
\tag{19}
$$
没有把 $h_+$ 或 $h_-$ 的未知范数取逆，没有取约化支集或分裂因子。所有未取商恢复差沿前篇来源和 (12)–(18) 返回。

## 4. 真正的一参数恢复及完整五迹

由 (19)，定义
$$
w=j-1,\quad C=2j^2-2j+1,\quad J=j+1,\quad D_*=12jw+1.
$$
前篇完整模型成为
$$
\boxed{
\begin{gathered}
a=\frac12-\frac1{4jw},\quad \gamma=\frac1{2jw},\quad
\zeta=\frac32-j,\quad \theta=C/2,\quad k=-2w,\\
f=\frac32,\quad v=1+\frac1{2j},\quad
r=\frac{J}{j},\quad l=\frac{2D_*}{C},\\
\Sigma=\frac{2(4j^2-2j-1)}C,\quad
\Pi=\frac{16jJw^2}{C^2},\quad
(p-q)^2=\frac{4D_*}{C^2},\\
b=\frac{2-q}{p(p-q)},\quad c=\frac{p-2}{q(p-q)},\\
x=jp+3-2j,\quad y=jq+3-2j,\quad
s=x-ap-cl,\quad t=y-aq-bl,\\
M:=N_A/P_A=j+\theta=j^2+\frac12.
\end{gathered}}
\tag{20}
$$
保完整首一 $X^2-\Sigma X+\Pi$ 及两种排序。$a$、$1-a$ 未因定义而预付。

设
$$
A_2=\tau(\mathbf d^2),\ A_3=\tau(\mathbf d^3),\
A_D=\tau(\mathbf dD\mathbf d),\
C_3=\operatorname{tr}D^3,\
S_3=\tfrac12\tau_i\tau_jG_{ij}^3.
$$
这些是同一实际算子的迹。两参数稿 §6 的有限展开在 (20) 下准确为
$$
\boxed{
\begin{aligned}
A_2={}&8-\frac1j,\\
A_3={}&24-2j-\frac5j+\frac{8j^3wJ}{C^2},\\
A_D={}&23-\frac2j+\frac{2-8j}{C},\\
C_3={}&\frac{24Jw^2}{jC},\\
S_3={}&80-\frac{12j^2+42+4/j}{C}
+\frac{4J(2-3j)}{jC^2}.
\end{aligned}}
\tag{21}
$$
为明确 (21) 的代入源，原式仍是
$$
T_2=2j^2+4j\zeta+4(1-a)\zeta^2,\quad A_2=a+2v+T_2,
$$
$$
A_3=a+3v+j^3(2\Sigma-\Pi)+12j^2\zeta+12j\zeta^2+8(1-a)\zeta^3,
$$
$$
A_D=r+2T_2+4fv+
2bcl\{\Pi j^2+(2j\zeta-j)\Sigma+4\zeta^2-4\zeta\},
$$
$$
C_3=6r+6bcl\{\Pi(2j-a)+2\zeta\Sigma-l\},
$$
$$
S_3=(3j-2a)(2\Sigma-\Pi)+12\zeta
-3bcl(\Sigma^2-2\Pi)+bcl^3.
\tag{22}
$$
最后的 $bcl^3$ 指 $(bc)l^3=(bcl)l^2$。

例如 (21) 的压缩可用
$$
bcl=1-a=\frac C{4jw},\quad
2\Sigma-\Pi-4=\frac{8wJ}{C^2},\quad
D_*=6C-5.
$$
因此全部迹都是显示的普通有理恒等式，不是某个程序输出表。

## 5. 完整原加权迹付整个常数二次

前篇的未取商原返回为
$$
\mathcal T=\tau(F_P)-2\tau(F_N)-2\rho P(U)-\rho mE_Z,
$$
$$
\mathcal T=\mathcal T_0+
\tau((f-\tfrac52\mathbf d)E),
$$
$$
\mathcal T_0=S_3-3A_D-4A_3+12fA_2-8f^3-C_3/2.
\tag{23}
$$
$P(U)$ 和 $E_Z$ 都是实际 Z 来源；没有外部 mean。所有活动 dual 一次项保留。

代 (21)、$f=3/2$，先收为
$$
\begin{aligned}
jC^2\mathcal T_0={}&
(8j^2+32j+8)C^2\\
&+(-24j^3+36j^2-36j-16)C\\
&+4J(2-3j)-32j^4wJ\\
={}&8j(j-1)(j+1)(2j^2-j+1).
\end{aligned}
\tag{24}
$$
其中展开后的非零系数依次为
$16j^5-8j^4-8j^3+8j^2-8j$，可直接与右边相乘核对。
$j,w,J,C$ 都已付，所以
$$
\boxed{Q_H(j):=2j^2-j+1=0}
\tag{25}
$$
有完整普通原标签。

## 6. 整个四维常数代数与全部原单位像

对 (25) 仅作首一短除，得到
$$
\boxed{
\begin{gathered}
j^2=(j-1)/2,\quad C=-j,\quad
a=(7-2j)/8,\quad \gamma=(2j-3)/4,\\
r=2-2j,\quad v=3/2-j,\quad l=22-20j,\quad f=3/2,\\
\Sigma=6-12j,\quad \Pi=-8-40j,\quad
\delta_p^2=4(22j-1),\quad M=j/2,\\
P_A=8(j+1),\quad N_A=6j-2,\quad
P_1=24(j-1),\quad N_1=-4(j+1).
\end{gathered}}
\tag{26}
$$
最后两个喷射也直接由 (8)–(11) 返回；例如
$e=2j-1$、$v-r=e/2$，所以
$P_1=\tfrac32 eP_A=24(j-1)$。

完整常数代数取
$$
\boxed{
B=\mathbb Q[j,p]\big/
\bigl(2j^2-j+1,\ p^2-(6-12j)p-8-40j\bigr).
}
\tag{27}
$$
它具有自由基 $(1,j,p,jp)$。令 $q=\Sigma-p$，然后按 (20) 恢复 b、c、x、y、s、t，保两个二次的全部根。

所需逆都在这个整体代数有普通来源；特别
$$
\Pi(10j-7)=256,\qquad
\delta_p^2(5-11j)=464
\tag{28}
$$
是 (25) 模下的直接乘法。因此
$$
p^{-1}=q(10j-7)/256,\quad
q^{-1}=p(10j-7)/256,\quad
\delta_p^{-1}=\delta_p(5-11j)/464.
$$
另有 $j^{-1}=1-2j$、$(j+1)^{-1}=(3-2j)/4$。
这些恒等式都能将短除余商乘回 (25)；没有反未知参数头或未付范数。

(28) 还使全部后续公式位于有限自由的
$$
B_{(7)}=\mathbb Z_{(7)}[j,p]/
\bigl(2j^2-j+1,\ p^2-(6-12j)p-8-40j\bigr),
\tag{29}
$$
因为 256、464 均为 7 整单位。以下模7仅用来证明一个固定有理常数行列式非零，绝不是把模7临界图冒升成特征零原图。

## 7. 真实零列定义给一个无 NB/NC 分母的新原来源

保原实际 $U_A,U_1,U_B,U_C$ 和定义
$$
D_m:=m-aU_A-U_1-bU_B-cU_C=0.
\tag{30}
$$
它来自真实 $m=\tau U$；没有任意指定四个 U 值。

对 $i=A,B,C$ 定义原组合
$$
C_i:=mF_{P,i}-U_iF_{N,i}=mP_i-U_iN_i.
$$
另定义
$$
L_1:=U_AF_{P,1}-3U_1F_{P,A}
=U_AP_1-3U_1P_A,
$$
$$
E_m:=C_A/P_A=m-MU_A,\qquad M=N_A/P_A.
\tag{31}
$$
这里只除原 $P_A$ 单位；M 与 (20)、(26) 的恢复差有此前来源。

取
$$
R_*=3P_A(N_BN_C-bP_BN_C-cP_CN_B),
$$
$$
\boxed{
T_{\mathrm{node}}=
N_BN_C\{3P_A(M-a)-P_1\}
-3P_AM(bP_BN_C+cP_CN_B).
}
\tag{32}
$$
逐项展开 (30)–(31) 得完整普通身份
$$
\boxed{
\begin{aligned}
U_AT_{\mathrm{node}}
={}&3P_AN_BN_CD_m-E_mR_*-L_1N_BN_C\\
&-3P_A(bN_CC_B+cN_BC_C).
\end{aligned}}
\tag{33}
$$
所以 $T_{\mathrm{node}}$ 是完整原理想的元素。只使用旧 $P_A,U_A$ 逆，没有倒 $N_B$、$N_C$、$P_B$ 或 $P_C$。

在 (26) 中，也可写成
$$
T_{\mathrm{node}}
=-6\{(3j+1)N_BN_C
+(3j-1)(bP_BN_C+cP_CN_B)\}.
\tag{34}
$$
$P_B,N_B,P_C,N_C$ 继续由真实 (2)、(3) 定义，不替换成独立常数。

## 8. 全四维 7 整代数中的手算原表

在 (29) 模7：
$$
2j^2-j+1=2(j-2)^2.
$$
令 $\epsilon=j-2$，则 $\epsilon^2=0$。模 $\epsilon$ 后，p 的整个二次为
$$
p^2-3p+3=(p-6)(p-4).
\tag{35}
$$
两个因子差为单位；我们会保两者，然后保完整 $\epsilon$ 厚度。

取第一排序 $p=6,q=4$。由 (20)、(26)、(28)，在 $\mathbb F_7$ 中真实数据为
$$
a=3,\quad b=1,\quad c=4,\quad
r=5,\ s=2,\ t=6,\ l=3,\quad
\mathbf d=(1,3,4,0),\quad f=5,\quad M=1.
$$
因此实际矩阵为
$$
G=\begin{pmatrix}
0&0&6&4\\
0&5&2&6\\
6&2&0&3\\
4&6&3&0
\end{pmatrix},\quad
D=\begin{pmatrix}
0&0&6&2\\
5&0&2&3\\
6&6&0&5\\
4&4&3&0
\end{pmatrix}.
\tag{36}
$$
这里全单位仍是 $(1,0,1,1)$，所以 $D1=(1,3,4,0)$。

三条真实活动行及 D 值为
$$
\begin{array}{c|c|c}
i&g_i&Dg_i\\ \hline
A&(0,0,6,4)&(2,3,6,4)\\
B&(6,2,0,3)&(6,4,0,4)\\
C&(4,6,3,0)&(4,5,4,0)
\end{array}
\tag{37}
$$
用 $\tau=(3,1;1,4)$ 的真实 dual 乘法，完整原迹表是
$$
\begin{array}{c|rrrrrrrr}
i&\tau g_i&\tau g_i^2&\tau g_i^3&
\tau(\mathbf d g_i)&\tau((\mathbf d-f)g_i^2)&
\tau(g_iDg_i)&P_i&N_i\\ \hline
A&1&2&3&3&1&2&3&3\\
B&4&0&6&3&2&3&4&5\\
C&0&0&3&0&5&6&5&4
\end{array}.
\tag{38}
$$
所有数都在模7理解。

为显示 (38) 的尺度和 D 项，B 行例如满足
$$
\tau g_B=3\cdot6+2+4\cdot3=4,\quad
\tau g_B^2=3\cdot6^2+2\cdot6\cdot2+4\cdot3^2=0,
$$
$$
\tau g_B^3=3\cdot6^3+3\cdot6^2\cdot2+4\cdot3^3=6.
$$
故 $P_B=(6+2\cdot4^3)/2=4$。其 N 值完整为
$$
N_B=2/2-4\cdot3+5\cdot4^2+3/4=5.
$$
C 行相同原公式给
$P_C=3/2=5,\ N_C=5/2+6/4=4$；
A 行给
$P_A=(3-3\cdot2+2)/2=3,\
N_A=1/2-3+5+2/4=3$。
因此没有只检查 P 或遗漏 $\tau(g_iDg_i)/4$。

真 A 喷射 $g_1=(0,5,2,6)$ 还满足
$e=3,e_{21}=1$，所以 (9) 给 $P_1=3$。
完整 N 的三个剩余项为 $5,-6,6/2$，给 $N_1=2$，也与 (26) 一致。

从这些实际值，
$$
3P_A(M-a)-P_1=0,\qquad
bP_BN_C+cP_CN_B=4,\qquad 3P_AM=2.
$$
因此
$$
\boxed{T_{\mathrm{node}}=6.}
\tag{39}
$$
另一排序 $p=4,q=6$ 是原 B/C 互换，同时交换 b/c、s/t、x/y 和对应 P/N。定义 (32) 对这个交换不变，所以其值仍是6。没有省去第二根。

## 9. 从完整重复二次到 QQ 普通伴随返回

由 (35) 的两个不同线性因子及其普通 CRT，(39) 证明
$$
T_{\mathrm{node}}-6\in(\epsilon)
\quad\hbox{于 }B_{(7)}/7B_{(7)}.
$$
而 $\epsilon^2=0$。所以在整个四维模7代数中
$$
T_{\mathrm{node}}=6+\epsilon W
$$
对某个元素 W 成立。特别它为单位；此论证包括重复的 j 根和全部 p 根，绝不是只在约化支集宣告可逆。

先在 (32) 中将全部数据按 (26) 写成 j、p，并用 (28) 的显式多项式逆替代 $p^{-1},q^{-1},\delta_p^{-1}$，得到实际多项式
$T_\star(j,p)\in\mathbb Z_{(7)}[j,p]$。它在 (27) 中代表原 $T_{\mathrm{node}}$。替代差有明确的普通来源：例如 $pq-\Pi$ 只差 p 的首一关系，$\delta_p^2-4(22j-1)$ 只差该关系及 QH；(28) 的两乘积余差则是 QH 的倍数。乘回旧分母即得全部替代误差，不把模代表字面冒作原式。

令 $\mathsf M_T$ 是 $T_\star$ 在固定自由基
$(1,j,p,jp)$ 上的乘法矩阵，由 (2)、(3)、(20)、(26)、(28)、(32) 完全定义。它在 $\mathbb Z_{(7)}$ 上有条目。模7，乘法算子为 $6I+\mathsf N$，$\mathsf N^2=0$，故
$$
\boxed{\det\mathsf M_T\equiv6^4=1\pmod7.}
\tag{40}
$$
因此这个固定有理常数 $\det\mathsf M_T$ 非零。不需要实际计算其十进制值或展开四阶矩阵。

设 $e_0=(1,0,0,0)^T$，令
$$
\mathbf v=\frac{\operatorname{adj}(\mathsf M_T)e_0}{\det\mathsf M_T},
\qquad V=v_0+v_1j+v_2p+v_3jp.
$$
则在整个 (27) 中 $T_\star V=1$。按两个首一关系的固定短除，得到完全普通多项式身份
$$
\boxed{
T_\star V-1
=A(j,p)(2j^2-j+1)
+B(j,p)\{p^2-(6-12j)p-8-40j\},
}
\tag{41}
$$
其中 A、B 是实际有限短除的有理多项式。伴随矩阵、基和全部输入都在正文固定；(40) 已纯手推证明其常数分母合法。没有在某个新参数域中取逆，也没有选择根。

## 10. 回完整原梯度、厚度及最终范围

(41) 的两个关系各有原来源：

- 第一个由 (15)–(25) 的真实 A 喷射、完整 mean、完整原加权迹返回；
- 第二个由真实 $p+q=\Sigma,pq=\Pi$、两参数原恢复以及 (25) 的普通短除返回。

$T_{\mathrm{node}}$ 的全部原标签在 (33) 显示；$T_\star-T_{\mathrm{node}}$ 按 §9 的显式逆替代误差普通返回两条常数关系。实际 m 定义保留，不把零列 U 自由化。所有有理恢复差以有限差幂和已付单位的逆差回填；(28) 的两个固定逆乘积误差也只是 QH 的普通倍数。

所以把 (41) 逐次代回 (33)、(23)、(15) 与前篇恢复差，得到完整原局部化理想中的普通 $1$，证明 (1)。整个过程不需要原位置投影是平坦、无需选择外部 H 的某个根，也没有把点集空性当作厚度证明。

前篇 $r=0$ 排除只用于当前 H(A)=0 的 r 付款；所有其它恢复均同图。撤去 u/d 规范只乘旧单位正幂。真实 germ 的 value 加项由
$$
3P_AN_1-2N_AP_1
$$
的协变性完整抵消，原坐标无穷远和列尺度均保留。固定 K 的实际列一直存在；我们证明一个完整原条件子系统已含单位，因此它的原物理闭子图同样为空，未从任意自由 Gram 表迁移单位。

结论同时删除此前活动交集中的整个 $H(A)^2$ 厚分量：由 (1)，H(A) 在原临界环中已有普通逆，其平方也有逆。其余单 B、单 C 或无活动余根图不由本篇自动排空。

本篇所有算术均为显示的有限手算。没有数学程序首试、试跑、gcd、自动矩阵消元或任何旧冻结目标的续做。
