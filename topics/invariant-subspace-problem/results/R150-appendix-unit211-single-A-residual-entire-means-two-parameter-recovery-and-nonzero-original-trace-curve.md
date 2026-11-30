# unit211 单活动余根 H(A)=0 的完整两参数原 mean 恢复、非零加权迹曲线与全 P/N 回填

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行 0 次。** 继续固定原 $K$、真实 $2A+B+C$、光滑 $(1,4)$、真实单位点 $R$、精确二重 ruling 的原图。本篇始终保留 $H(A)=0$。前篇已由全原梯度排除该面上的 $\mathfrak r=G_{11}=0$，所以这里只在这个已付 $\mathfrak r$ 单位的原面工作，不向其它图迁移。

新结果是：

- 四个真实活动 mean 在 $H(A)=0$ 的原 $J_A$ 来源下，恢复为两个参数 $j,\nu$ 及一个保全部根的有序二次 $p,q$；
- 全部恢复分母都有普通原付款；$a$、$1-a$、$f$ 和下文 $\zeta$ 均允许为零；
- 完整加权原 $P-2N$ 迹给一个明确非零、总次至多 $17$ 的二元必要多项式；
- 保同一实际位置与六个 Gram 匹配、真实零列和完整十六 P / 十一 N 系数后，全部恢复有普通反向，不只是一个自由 Gram 必要模型。

本篇没有证明整个 $H(A)=0$ 为空。未执行新计算，也未续任何旧有限尾。

## 1. 已刊原来源与有逆规范

使用：

- [一般 R 完整 N、四 mean 及六 Gram 普通逆](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，发表 blob a5be88d5ad766175a70d02ef6157b602a98308e7；
- [H(A)=0 的真实 Gram 头零面普通排除](R150-appendix-unit211-exact-double-ruling-single-A-residual-zero-Gram-head-original-weighted-trace-exclusion.md)，blob b29a5c6e94ae37610bbe96a08bf7a51cb3bcaaf0，发表 main 9ffcaaee2bb4f52f4f119fec7b01b5363be8fe5d；
- [A、B / A、C 活动余根普通排除](R150-appendix-unit211-exact-double-ruling-active-residual-A-B-A-C-original-collision-exclusion.md)，blob 8b0328b6863636c22d7c389dbd661994699b132d；
- [一般 R 完整十六最高系数和 nilpolar 恢复](R150-appendix-unit211-general-R-complete-sixteen-highest-original-nilpolar-trace-recovery-and-six-geometric-equations.md)，发表 blob b67633c1e975b6513a2d65d672b9f12d56ea3158。

原迹为 $\tau=(a,d;b,c)$，$a+b+c=1$，$d,b,c$ 为旧单位。沿前篇已经付款的 $u=bp+cq$ 作有逆规范
$$
(p,q,\mathfrak r,s,t,l)\mapsto
(p/u,q/u,d^2\mathfrak r/u,ds/u,dt/u,l/u).
\tag{1}
$$
双点基同时改为 $n/d$。以下迹导数权写成1，且 $bp+cq=1$；完整 mean 只除 $u^2$，完整三次节点源和加权迹只除 $u^3$，true dual 一次项另保其 $d$ 因子。最后可按 (1) 普通乘回。

规范后的同一实际 Gram 仍记
$$
G=\begin{pmatrix}
0&0&p&q\\
0&r&s&t\\
p&s&0&l\\
q&t&l&0
\end{pmatrix},\qquad r\text{ 为本面已付单位}.
\tag{2}
$$
它始终由真实 $K$、活动位置和实际 germ 给出。定义
$$
Dh=\tau_T(G(\,\cdot\,,T)h(T)),\quad
\mathbf d=D1=(1,v,x,y),\quad f=\tau(\mathbf d)/2.
$$
完整 $P,N,E$ 的定义与前篇相同，尤其保 $N$ 的 $\tau(hDh)/4$ 和双点 mean 的交叉项。

原 $H(A)=0$ 上，完整 N 的真实一次 R 系数给
$J_A=DN(1)[g_A]=0$。前篇 (9)–(11) 是未取商的普通来源。它与 $E_0=0$、原 $P_A$ 单位支付
$$
p,\quad q,\quad \delta_p:=p-q
\tag{3}
$$
各自为单位，并准确给
$$
bp+cq=1,\quad bp^2+cq^2=2.
$$
因此
$$
\boxed{
b=\frac{2-q}{p\delta_p},\qquad
c=\frac{p-2}{q\delta_p},\qquad
\Sigma=p+q,\quad \Pi=pq,\quad\Delta=\Sigma-2,
}
$$
$$
\boxed{
a=1-\frac{\Delta}{\Pi},\qquad
\gamma:=1-2a=bc\delta_p^2.
}
\tag{4}
$$
$\gamma$ 是已付单位；它不是原列尺度 $\gamma_i$。不倒 $\Delta$、$a$ 或 $1-a$。

## 2. 保 r 的完整原线性恢复

真实定义为
$$
v=r+bs+ct,\quad x=ap+s+cl,\quad y=aq+t+bl,
$$
$$
f=a+v-r/2+bcl.
\tag{5}
$$
令
$$
\boxed{
\zeta=\frac{bcl-r/2}{\gamma},\qquad
j=f-\zeta,\qquad
\theta=\frac{l}{\delta_p^2}.
}
\tag{6}
$$
此时没有假定 $\zeta,j,l,\theta$ 非零。

由 $J_A=0$、(4) 和 (5) 的两行普通逆，得到
$$
\boxed{
\begin{aligned}
x&=pj+2\zeta,&y&=qj+2\zeta,\\
v&=j-a+2a\zeta,&f&=j+\zeta,\\
s&=x-ap-cl,&t&=y-aq-bl,\\
r&=2\gamma(\theta-\zeta).
\end{aligned}}
\tag{7}
$$
最后一式也直接来自 (6)。每个恢复差只用旧 $p,q,\delta_p,b,c$ 和原 $J_A,E_0$ 返回，没有倒未知头。

还要保原 A 节点的真实 N 单位。完整未取商身份是
$$
\boxed{
N_A-fP_A-r\Pi/4
=(\Sigma-2)\{(1-2f)J_A-fE_0/2\}.
}
\tag{8}
$$
它由原 N 的全部 $\tau(hDh)/4$ 项展开得到：特别
$bx+cy=f-r/2+bcl$，不能漏掉 $r/2$。另一方面 (4) 给
$$
P_A=\frac{\gamma\Pi}{2},\qquad
\boxed{N_A=\frac{bc\Pi}{2}V,\qquad
V:=\delta_p^2j+l.}
\tag{9}
$$
完整原 $N_A+\rho mU_A^2=0$、旧 $\rho,m,U_A$ 单位因而支付 $V$。这不是某个形式 N 范数的逆。

## 3. 三个剩余原 mean 与三个新头的普通付款

下面均为完整原 mean 在 (4)、(7) 后的准确值。定义
$$
\boxed{
\begin{aligned}
M_-&=a\Pi+2\zeta\Delta
+(j-1)(2\Pi j+2\zeta\Sigma-l),\\
M_+&=2\delta_p^2j\zeta+
l\{l-\Sigma(1+j)-4\zeta+2\}.
\end{aligned}}
\tag{10}
$$
两简单点 mean 的原组合正是
$$
\boxed{
bE_B-cE_C=-2bc\delta_p M_-,
\qquad bE_B+cE_C=2bcM_+.
}
\tag{11}
$$
真双点一次项为
$$
\boxed{
E_1=
2\gamma\zeta\Delta(j-1)
+r\{\Sigma(j-1)+4\zeta-2\}.
}
\tag{12}
$$
其直接来源仍是
$E_1=2(bps+cqt)-2(r+bsx+cty)-4v+4fv$。
没有把它改成 $g_1$ 的平方。

先支付 $l$。从 (6)、(9)、(10)，未取商就有
$$
\boxed{
rV=l\{2bcV+\gamma[l-\Sigma(1+j)-6\zeta+2]\}
-\gamma M_+.
}
\tag{13}
$$
$rV$ 已是单位，所以 (13) 在原 mean 商中给 $l$ 的普通逆。

其次
$$
\boxed{
M_- -M_+/l
=\Pi+j\{2\Pi(j-1)+(2\zeta+1)\Sigma-l
-2\delta_p^2\zeta/l\}.
}
\tag{14}
$$
故 $j$ 为单位；这里刚付的 $l$ 有 (13) 的原 witness。

最后令
$$
A_1=2\gamma\zeta\Delta+r\Sigma,\qquad
B_1=2\Pi j+2\zeta\Sigma-l,\qquad w=j-1.
$$
(10)、(12) 精确给
$$
\boxed{
\Pi=M_--\frac{\Delta}{2r}E_1
-w\left(B_1-\frac{\Delta A_1}{2r}\right).
}
\tag{15}
$$
所以 $w=j-1$ 为单位。以上三个付款都保其整个零面厚度，而不是按点删去 $l=0,j=0,j=1$。

## 4. 同一 mean 的两项低次组合与完整乘积误差

现在 $\theta=l/\delta_p^2$ 为单位，$\theta-\zeta=r/(2\gamma)$ 也是单位。定义
$$
\mathfrak q=\theta\Sigma,\quad
k=2\zeta-1,\quad C=1+2jw=2j^2-2j+1.
$$
暂不反 $k$、$C$。将 (10)–(12) 重写为
$$
\boxed{
M_1:=\frac{E_1}{2\gamma}
=w(\mathfrak q-2\zeta)-2k(\zeta-\theta),
}
$$
$$
\boxed{
Q:=\frac{E_1+bE_B+cE_C}{2\gamma}
=\delta_p^2\theta^2-2\mathfrak q+4\zeta(1-\zeta).
}
\tag{16}
$$
另一个完整组合是
$$
\boxed{
L:=\Pi\theta C+jk(\mathfrak q-2\zeta)
=\theta M_-+wQ+M_1.
}
\tag{17}
$$

令 $\Gamma=w+\zeta-\theta$。只用
$\mathfrak q^2-\delta_p^2\theta^2=4\Pi\theta^2$，
可得以下未取商平方差：
$$
\boxed{
E_\times:=
\Pi\theta^2w^2-k^2(\zeta-\theta)\Gamma
=\frac{M_1^2+2k(w+2\zeta-2\theta)M_1-w^2Q}{4}.
}
\tag{18}
$$
左边第一项为已付单位。由 (18)，$k$ 与 $\Gamma$ 同时付款；既没有假定平方自由，也没有先选某个因子。

更强地，保全部误差，
$$
\boxed{
\Gamma wL-jk\Gamma M_1+2jE_\times
=\Pi\theta w\{C(w+\zeta)-\theta\}.
}
\tag{19}
$$
右侧前因子已付，故原 mean 商中
$$
\boxed{\theta=C(w+\zeta).}
\tag{20}
$$
因 $\theta$ 是单位，(20) 普通支付 $C$ 和 $w+\zeta=f-1$ 两个因素。没有反演 $f$。

## 5. 完整两参数模型及全有序二次

取两个参数
$$
j,\qquad \nu=f-1.
$$
全部量现在如下定义：
$$
\boxed{
\begin{aligned}
w&=j-1,&
\zeta&=\nu-j+1,&
C&=2j^2-2j+1,\\
J&=1+2j\nu,&
k&=2\nu-2j+1,&
\theta&=C\nu,\\
\Omega&=\zeta^2-kJ.
\end{aligned}}
\tag{21}
$$
这里的 $k$ 是参数多项式，不是固定核 $K$。由 (20)，
$\zeta-\theta=-wJ$；因 $r=2\gamma(\theta-\zeta)$，$J$ 为单位。

(16)–(20) 给
$$
\boxed{
\Sigma=\frac{2(\zeta-kJ)}{C\nu},\qquad
\Pi=\frac{2jJk^2}{C^2\nu},\qquad
\delta_p^2=\frac{4\Omega}{C^2\nu^2}.
}
\tag{22}
$$
所以 $\Omega$ 也由原 $\delta_p$ 单位支付。保整个首一二次
$$
\boxed{X^2-\Sigma X+\Pi=0}
\tag{23}
$$
及其两种排序：取 $p$ 为其完整根，令 $q=\Sigma-p$。不选择一个代数根，不丢任何底环厚度。$\Pi,\delta_p$ 的旧单位同时保其与0、重根的真实边界。

原迹权和全部真实 Gram 比值恢复为
$$
\boxed{
\begin{aligned}
a&=1+\frac{C(2\nu-j)}{jk^2},&
\gamma&=\frac{j+4(j-1)\nu-4j\nu^2}{jk^2},\\
b&=\frac{2-q}{p(p-q)},&
c&=\frac{p-2}{q(p-q)},\\
f&=1+\nu,& v&=j-a+2a\zeta,\\
x&=pj+2\zeta,&y&=qj+2\zeta,\\
l&=\frac{4\Omega}{C\nu},&
r&=2\gamma(j-1)J,\\
s&=x-ap-cl,&t&=y-aq-bl.
\end{aligned}}
\tag{24}
$$
实际 $\gamma=1-2a$ 不反 $a$。$b,c$ 仍是原单位；原全位置/权重支持继续保留。

新增原支持可集中写为
$$
j(j-1)\nu C J k\Omega\,(j+C\nu)\ne0.
\tag{25}
$$
最后一个因子由 (9) 支付，因为
$$
\boxed{\frac{N_A}{P_A}=j+\theta=j+C\nu=:M.}
\tag{26}
$$
$\gamma$、$p,q,p-q,b,c$ 也继续按实际旧支持保单位。不能从 (25) 支付 $a,1-a,f,\zeta$ 或 $\Delta$。

这不只是必要的自由表。在同一实际 (2) 上，(24) 与所有恢复差一起是普通双向呈示：

- 正向已由 (9)–(20) 给出每个新参数、头与分母的原组合；
- 反向由 (22)–(24) 直接恢复 $bp+cq=1$、$bp^2+cq^2=2$、真实 $\mathbf d=D1$ 和 $f=1+\nu$，所以 $E_0=J_A=0$；
- (21)–(22) 使 $M_1=Q=L=0$。由 (17) 和 $\theta$ 单位恢复 $M_-=0$，由 $Q=M_1+M_+/\delta_p^2$ 恢复 $M_+=0$。因此 (11)–(12) 恢复全部 $E_1,E_B,E_C$。

所有替换误差用显示身份与有限差幂回原，没有把某个未知参数头当作场元素。

## 6. 非零加权原迹的完整二元必要式

完整加权迹来源直接沿用前篇的未取商身份：
$$
\mathcal T=\tau(P(g_i)-2N(g_i))
=\tau(F_P)-2\tau(F_N)-2\rho P(U)-\rho mE_Z,
$$
$$
\mathcal T=
\mathcal T_0+\tau((f-\tfrac52\mathbf d)E),
\tag{27}
$$
$$
\mathcal T_0=
\mathcal S_3/2-3\tau(\mathbf dD\mathbf d)
-4\tau(\mathbf d^3)+12f\tau(\mathbf d^2)
-8f^3-\operatorname{tr}D^3/2.
$$
$P(U)$ 是真实原 $Z$ 值；全部双点一次项在迹中保留，不在外部余根施 mean。

下面给出 (24) 中实际算子的全部有限迹公式。令
$$
\Lambda=bcl=\gamma C\nu,\qquad
T_2=2j^2+4j\zeta+4(1-a)\zeta^2.
$$
定义
$$
\boxed{
\begin{aligned}
A_2={}&a+2v+T_2,\\
A_3={}&a+3v+j^3(2\Sigma-\Pi)
+12j^2\zeta+12j\zeta^2+8(1-a)\zeta^3,\\
A_D={}&r+2T_2+4fv
+2\Lambda\{\Pi j^2+(2j\zeta-j)\Sigma+4\zeta^2-4\zeta\},\\
C_3={}&6r+6\Lambda\{\Pi(2j-a)+2\zeta\Sigma-l\},\\
S_3={}&(3j-2a)(2\Sigma-\Pi)+12\zeta
-3\Lambda(\Sigma^2-2\Pi)+\Lambda l^2.
\end{aligned}}
\tag{28}
$$
这些量分别正是
$$
A_2=\tau(\mathbf d^2),\quad
A_3=\tau(\mathbf d^3),\quad
A_D=\tau(\mathbf dD\mathbf d),\quad
C_3=\operatorname{tr}D^3,\quad S_3=\mathcal S_3/2.
$$

为明确 (28) 的真实来源，原算子为
$$
D=
\begin{pmatrix}
0&0&bp&cq\\
r&0&bs&ct\\
ap+s&p&0&cl\\
aq+t&q&bl&0
\end{pmatrix}.
\tag{29}
$$
双点部分分别给 $a+2v$、$a+3v$；B/C 部分直接用 $x=pj+2\zeta,y=qj+2\zeta$ 展开。对 $A_D$，按两点真实乘积先得
$$
(D\mathbf d)_A=2f,\quad
(D\mathbf d)_1=r+T_2-2af-\Lambda(x+y),
$$
而 B/C 值为 $x+pv+cl(y-1)$ 及其对称式；合并正是 (28) 的 $A_D$。
三步循环新增的 $A$–dual–B/C 项为 $6r$，不能遗漏；其余是 $6\Lambda(a\Pi+pt+qs)$。
最后
$$
\mathcal S_3/2
=a(bp^3+cq^3)+3(bp^2s+cq^2t)+bcl^3,
$$
$$
bp^2s+cq^2t=(j-a)(2\Sigma-\Pi)+4\zeta-\Lambda(\Sigma^2-2\Pi),
$$
准确给 (28) 的 $S_3$。

将 (21)、(22)、(24)、(28) 作为定义，得到明确有理函数
$$
T(j,\nu)=S_3-3A_D-4A_3+12fA_2-8f^3-C_3/2.
$$
其所有分母由
$$
D_T=j^2k^4C^2\nu^2
$$
统一清除，故
$$
\boxed{\mathfrak T(j,\nu):=D_T\,T(j,\nu)\in\mathbb Q[j,\nu].}
\tag{30}
$$
这是完整定义，不需要运行符号展开才能确定多项式。逐项分母核查只涉及
$a,\gamma$ 的 $jk^2$、$\Sigma,l$ 的 $C\nu$、$\Pi$ 的 $C^2\nu$；(28) 中最多两个 $a,\gamma$ 因子和至多两个 $l,\Sigma$ 因子，所以 $D_T$ 确实足够。

同样按显示分子次数，$D_T$ 总次12，(28) 最高的 $A_D$ 相对总次至多5，故
$$
\deg\mathfrak T\le17.
$$
原 $D_T$ 是单位，(27) 使 $\mathfrak T=0$ 成为完整原最高、二阶与 mean 的普通必要式。

它不是恒零多项式。对 (30) 的有理定义作**形式**特化 $j=1$，没有选择任何原物理点，也没有重开已闭的 $r=0$ 图。此时 $C=1$，(28) 正回前篇已经逐项证明的五迹，故
$$
\boxed{
\mathfrak T(1,\nu)
=-2\nu(2\nu-1)^5(2\nu+1)^3\ne0.
}
\tag{31}
$$
因此规范两参数数据还落在一条真正的二元代数曲线上。这里没有据曲线条件声称有限或空，也没有把 $j=1$ 当作本开图的许可物理特化。

## 7. 真实零尺度恢复与全十六 P、十一 N

继续使用同一个实际零列 $U$、真实活动五列和固定 $K$。在 (24) 中
$$
P_A=\gamma\Pi/2,\qquad N_A=M P_A,\qquad M=j+C\nu,
$$
全部为原单位。原 (5) 因而恢复
$$
\boxed{
\rho_*=-\frac{P_A}{U_A^3},\qquad
m_*=M U_A.
}
\tag{32}
$$
未取商的两个差为
$$
\rho-\rho_*=\frac{F_{P,A}}{U_A^3},\qquad
m-MU_A=\frac{F_{N,A}-MF_{P,A}}{\rho U_A^2}.
\tag{33}
$$
因此反向必须保留真实线性定义
$$
L_m:=\tau U-MU_A=0
$$
和原零点 mean $E_Z=\tau U^2-2(\tau U)^2=0$。不能把 $U$ 的四个值自由化。

在全参数曲线上保以下两条完整多项式的全部系数：
$$
\boxed{
\mathscr P_*=
P(q)-P_A\left(\frac{\mathcal U}{U_A}\right)^3,
}
$$
$$
\boxed{
\mathscr N_*=
N(q)-MP_A\left(\frac{\mathcal U}{U_A}\right)^2.
}
\tag{34}
$$
这里 $q,\mathcal U$ 是同一原 $K$ 与原位置所得的真实截面。分别保所有16和11个齐次系数，连降头和字面零项均不挑选。

原两多项式与 (34) 的差准确为
$$
\boxed{
\mathscr P-\mathscr P_*=(\rho-\rho_*)\mathcal U^3,
}
$$
$$
\boxed{
\mathscr N-\mathscr N_*=
\{\rho L_m+MU_A(\rho-\rho_*)\}\mathcal U^2.
}
\tag{35}
$$
这给全部系数的普通双向运输，且保真实 $m=\tau U$。$P(U)$ 仍是 (34) 在原 $Z$ 的值，未添加外部 mean。

## 8. 与固定 K 相容的精确原模型

最终模型须同时保：

1. 原位置、真实 $g=A^2BC$、原单位点 $R$、整个 $H$、精确 e2 相位、实际无基点、$H(A)=0$ 及此前已付的几何支持；
2. 原实际 Gram 经 (1) 后的六个值，与 (24) 的六个值逐一相等；原真实迹权也与 (24) 相等；
3. 整个有序二次 (23)、(25) 及全部原支持；不挑一个根；
4. (32)–(35) 的真实零尺度与 m 定义、原 $E_Z$、完整16个 P 系数、11个 N 系数。

(30) 可以作为有完整原标签的冗余必要式保留；它不是替代第4项的投影目标。原完整 mean 在 (24) 下已由 §5 的反向普通恢复，因此上述四组与当前原图给同一个局部化理想；所有辅助变量都有显示有逆定义。

特别地，实际六 Gram 匹配仍是固定 $K$ 的位置约束，不允许只运行或讨论一个自由对称矩阵。原 A 的导数尺度及 value 加项、所有旧坐标无穷远、另一个 H 根和原位置重数都由同一真实列运输保留。适配 R 的选择不把原端点结论搬到一般 R。

本篇没有把规范 Gram 的曲线参数化当作原临界概形维数或长度结论；位置与物理尺度的所有相容仍需处理。整个两参数曲线、完整原 P/N 与固定 K 的剩余空性继续开放。没有启动任何数学程序或重跑任何旧冻结尾。
