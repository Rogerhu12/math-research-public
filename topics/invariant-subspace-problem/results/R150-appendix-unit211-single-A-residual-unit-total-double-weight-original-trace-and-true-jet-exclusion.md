# unit211 单活动余根 H(A)=0 上 a=1 的完整原加权迹与真双点喷射普通排除

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**纯手推证明；数学程序执行 0 次。** 本篇只处理固定原 $K$、真实活动 $2A+B+C$、精确 e2 ruling、单位点 $R$ 的同一 $H(A)=0$ 原图。结论为
$$
\boxed{I_{\mathrm{phys}}+(H(A),a-1)=(1).}
\tag{1}
$$
因此 $1-a=b+c$ 在该原图中成为单位；不向 $H(A)\ne0$、旧 W 图或其它零迹模型迁移。

证明先用完整原加权迹付整个首一二次 $j^2-j+1$，随后用同一点的真实 $P_1,N_1$ 喷射返回一个已付单位。没有选二次根、没有只在约化支集比较，也没有调用任何数学计算或旧冻结尾。

## 1. 精确旧来源、规范和保留的原条件

本篇承接以下同图完整来源：

- [单活动 H(A)=0 的完整两参数 mean 恢复](R150-appendix-unit211-single-A-residual-entire-means-two-parameter-recovery-and-nonzero-original-trace-curve.md)，原稿 blob **d5a668c194abbbe8c0967bc8000f210585c012f3**。其 §2–5 给所有恢复差与头的普通付款；§6 给完整原加权迹及五个真实有限迹。
- [H(A)=0 的 r=0 原梯度排除](R150-appendix-unit211-exact-double-ruling-single-A-residual-zero-Gram-head-original-weighted-trace-exclusion.md)，blob **b29a5c6e94ae37610bbe96a08bf7a51cb3bcaaf0**，发表 main **9ffcaaee2bb4f52f4f119fec7b01b5363be8fe5d**。只在当前 H(A)=0 图上支付 $r$。
- [一般 R 完整 N、四 mean 和六 Gram 普通逆](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，发表 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**。保真实 dual 交叉项和全部原 mean 来源。
- [完整十六最高系数与 nilpolar 普通恢复](R150-appendix-unit211-general-R-complete-sixteen-highest-original-nilpolar-trace-recovery-and-six-geometric-equations.md)，发表 blob **b67633c1e975b6513a2d65d672b9f12d56ea3158**。

定向核对上述同图来源及两篇活动余根 pair 排除后，本篇 $a=1$ 并非它们已付的整边界。尤其旧其它模型的半权或零迹单位不用于本证明。

沿两参数原稿 §1 的有逆规范，将导数迹权和 $u=bp+cq$ 化为 1。归一后的真实代数与 Gram 为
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
\end{pmatrix},\qquad
g_A=(0,0,p,q),\quad g_1=(0,r,s,t).
\tag{2}
$$
这些是同一原 $K$ 和实际位置、germ 的值，不是自由另设的节点。

记
$$
Dh=\tau_T(G(\,\cdot\,,T)h(T)),\qquad
\mathbf d=D1=(1,v,x,y),\qquad f=\tau(\mathbf d)/2.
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
特别保留最后的真实 $D$ 项。

原 $H(A)=0$ 经完整 N 的一次 R 系数普通返回
$$
J_A=DN(1)[g_A]=0.
$$
与 $E_0=0$ 及原 $P_A$ 单位合并，前篇已付
$$
p,q,\delta_p=p-q,\quad b,c,\quad \gamma=bc\delta_p^2=1-2a
$$
并给
$$
bp+cq=1,\qquad bp^2+cq^2=2.
\tag{4}
$$
本篇不在外部 R 或另一 H 根施加 mean。

## 2. a=1 的整个 mean 恢复

两参数原稿取
$$
w=j-1,\quad C=2j^2-2j+1,\quad
\nu=f-1,\quad J=1+2j\nu,\quad k=2\nu-2j+1,
$$
$$
\zeta=\nu-j+1,\qquad \theta=C\nu.
$$
其未丢头普通恢复含
$$
a-1=\frac{C(2\nu-j)}{jk^2}.
\tag{5}
$$
$j,w,C,\nu,J,k$ 都有同图原来源付款。所以在整个 $a=1$ 原商中
$$
2\nu=j,
\tag{6}
$$
并非只在某个代数根上成立。若暂不取商，(5) 将 $2\nu-j$ 直接返回 $a-1$ 和前篇的完整 mean 恢复差。

因此以下各式成立于整原商。为简洁，仍记
$$
w=j-1,\quad C=2j^2-2j+1,\quad J=j^2+1,\quad d_0=4j-3.
$$
则
$$
\boxed{
\begin{gathered}
a=1,\quad b+c=0,\quad \gamma=-1,\quad
\nu=j/2,\quad \zeta=(2-j)/2,\quad \theta=Cj/2,\quad k=-w,\\
f=(j+2)/2,\quad v=1,\quad
\Sigma=p+q=2,\quad
\Pi=pq=\frac{4Jw^2}{C^2},\\
\delta_p^2=\frac{4d_0}{C^2},\quad
r=-2wJ,\quad l=\frac{2j d_0}{C},\\
b=\frac1{\delta_p},\quad c=-\frac1{\delta_p},\quad
x=pj+2-j,\quad y=qj+2-j,\\
s=x-p-cl,\qquad t=y-q-bl,\qquad
\Lambda:=bcl=-Cj/2.
\end{gathered}}
\tag{7}
$$
其中 $j,w,C,J,\Pi,\delta_p$ 仍为旧单位。没有倒 $d_0$ 来选择根；其单位若需要也直接由 $\delta_p^2$ 支付。

$p,q$ 始终保留整个
$$
X^2-2X+\Pi=0
\tag{8}
$$
和两种排序。后续不消去或选取这个真实有序二次。

## 3. 完整加权原迹的普通来源

记原完整最高和二阶条件为
$$
F_P(q)=P(q)+\rho\mathcal U^3,\qquad
F_N(q)=N(q)+\rho m\mathcal U^2,\qquad m=\tau U.
$$
定义真正的活动迹
$$
\mathcal T=\tau_i(P(g_i)-2N(g_i)).
$$
其 dual 部分为 $aP_A+P_1-2aN_A-2N_1$，不是两个简单节点的平方或立方。

前篇已从完整原梯度逐项证明未取商身份
$$
\boxed{
\mathcal T=\tau(F_P)-2\tau(F_N)-2\rho P(U)-\rho mE_Z,
}
$$
$$
\boxed{
\mathcal T=\mathcal T_0+
\tau\!\left((f-\tfrac52\mathbf d)E\right),
}
\tag{9}
$$
其中
$$
\mathcal T_0=
S_3-3A_D-4A_3+12fA_2-8f^3-C_3/2,
$$
$$
A_2=\tau(\mathbf d^2),\quad A_3=\tau(\mathbf d^3),\quad
A_D=\tau(\mathbf dD\mathbf d),\quad
C_3=\operatorname{tr}D^3,\quad
S_3=\tfrac12\tau_i\tau_j G_{ij}^3.
\tag{10}
$$
$P(U)$ 是原 Z 的真实 P 值；$E_Z=\tau U^2-2m^2$ 也是原零点 mean。因此 (9) 把 $\mathcal T_0$ 普通返回完整原 P/N、四活动 mean 和 Z 源。没有添加外部点 mean。

实际算子仍是
$$
D=\begin{pmatrix}
0&0&bp&cq\\
r&0&bs&ct\\
p+s&p&0&cl\\
q+t&q&bl&0
\end{pmatrix}.
\tag{11}
$$
在 (7) 下，对该同一个算子逐真实迹得到
$$
\boxed{
\begin{aligned}
A_2={}&3+4j,\\
A_3={}&4+12j+\frac{j^3d_0}{C^2},\\
A_D={}&-2j^3+2j^2+8j+6+\frac{j^3d_0}{C},\\
C_3={}&-\frac{12w^3J}{C},\\
S_3={}&6j+4+6Cj-\Pi\{3j(C+1)-2\}
-\frac{2j^3d_0^2}{C}.
\end{aligned}}
\tag{12}
$$

为使 (12) 能直接核查，给出其代入前的五条有限原式：
$$
T_2=2j^2+4j\zeta=4j,\qquad
A_2=1+2v+T_2,
$$
$$
A_3=1+3v+j^3(2\Sigma-\Pi)+12j^2\zeta+12j\zeta^2,
$$
$$
A_D=r+2T_2+4fv+
2\Lambda\{\Pi j^2+(2j\zeta-j)\Sigma+4\zeta^2-4\zeta\},
$$
$$
C_3=6r+6\Lambda\{\Pi(2j-1)+2\zeta\Sigma-l\},
$$
$$
S_3=(3j-2)(2\Sigma-\Pi)+12\zeta
-3\Lambda(\Sigma^2-2\Pi)+\Lambda l^2.
\tag{13}
$$
这些正是两参数原稿 §6 对 (11) 的全部展开。简化用
$$
1-\Pi=d_0/C^2,\quad
C^2\{\Pi(2j-1)+4-2j-2jd_0/C\}=-4jwJ,
$$
没有使用任何新逆或数值特化。

## 4. 首一二次由原迹普通支付

将 (12) 代入 (10)，直接合并得到
$$
\begin{aligned}
C^2\mathcal T_0={}&
(17j^3-6j-2)C^2\\
&+C\{-2j^3d_0^2-3j^3d_0+6w^3J\}\\
&-4j^3d_0-4Jw^2\{3j(C+1)-2\}\\
={}&-8j^7+24j^6-40j^5+48j^4-40j^3+24j^2-8j\\
={}&\boxed{-8j(j-1)^2(j^2+1)(j^2-j+1).}
\end{aligned}
\tag{14}
$$
最后的因式只需乘
$$
(j-1)^2(j^2+1)(j^2-j+1)
=j^6-3j^5+5j^4-6j^3+5j^2-3j+1.
$$
它是显示的普通多项式身份，不是计算所得因式表。

前因子 $-8jw^2J$ 已付。因此 (9)、(14) 给
$$
\boxed{Q(j):=j^2-j+1=0}
\tag{15}
$$
的完整原组合。只把 $Q$ 作为首一二次取商，不挑根、不去重；所有底环幂零仍在。

在整二次商中，(7) 准确变成
$$
\boxed{
\begin{gathered}
j^2=j-1,\quad j^3=-1,\quad C=-1,\quad J=j,\quad
\theta=-j/2,\quad r=2,\quad l=8-2j,\\
f=1+j/2,\quad v=1,\quad
\Pi=4(1-j),\quad j\Pi=4,\quad \Sigma=2,\\
x=pj+2-j,\quad y=qj+2-j,\quad
bcl=j/2.
\end{gathered}}
\tag{16}
$$
每个等式的未取商误差都由首一 $Q$ 的普通短除返回；不使用该二次商是域。

## 5. 同一 A 的真实 P1 与 N1

在 (16) 中，$g_A=(0,0,p,q)$，$g_1=(0,2,s,t)$。其真实迹和交叉矩为
$$
\tau g_A=1,\quad \tau g_A^2=2,\quad \tau g_1=1,\quad
bs+ct=-1,
$$
$$
e_{01}:=\tau(g_Ag_1)=bps+cqt=0,
$$
$$
e_{21}:=\tau(g_A^2g_1)
=bp^2s+cq^2t=\Sigma e_{01}-\Pi(bs+ct)=\Pi.
\tag{17}
$$
第一条交叉零式可直接由 (7) 得
$e_{01}=\Sigma v-r-bcl(\Sigma-2)=0$。
另外
$$
pt+qs=2\Pi(j-1)+(2-j)\Sigma-l=8j-4.
\tag{18}
$$

对 (3) 的真一次微分，
$$
P_1:=DP(g_A)[g_1]
=\tfrac32 e_{21}-3(\tau g_A)e_{01}
+\{3(\tau g_A)^2-\tfrac32\tau g_A^2\}\tau g_1.
$$
由 (17)，
$$
\boxed{P_1=3\Pi/2.}
\tag{19}
$$

N 的微分必须保完整 D 项。由 (3) 与 $\tau$-对称性，
$$
\begin{aligned}
N_1:=DN(g_A)[g_1]
={}&\tau((\mathbf d-f)g_Ag_1)
-\tau g_1\,\tau(\mathbf d g_A)
-\tau g_A\,\tau(\mathbf d g_1)\\
&+2f\,\tau g_A\,\tau g_1
+\tfrac12\tau(g_1Dg_A).
\end{aligned}
\tag{20}
$$
$J_A=0$ 给 $\tau(\mathbf d g_A)=2f$，所以中间含 $\tau g_1$ 的两项准确抵消。其余三个真实值如下：

1. B/C 的 $x,y$ 由 (16) 得
$$
\tau((\mathbf d-f)g_Ag_1)
=j e_{21}+(2-j-f)e_{01}=j\Pi=4.
$$
2. 真 dual mean 是
$$
E_1=2e_{01}-2\tau(\mathbf d g_1)-4(\tau g_A)(\tau g_1)
+4f\tau g_1.
$$
因此
$$
\tau(\mathbf d g_1)=2(f-1)=j.
$$
这里没有使用错误的 $\tau(g_1^2)$。
3. 同一 (11) 给
$$
Dg_A=(2,0,cql,bpl).
$$
其 A 部分与 $g_1$ 相乘是 $4\varepsilon$，导数迹给 4；于是
$$
\tau(g_1Dg_A)=4+bcl(pt+qs)
=4+\frac j2(8j-4)=2j.
$$

故完整 (20) 为
$$
\boxed{N_1=4-j+j=4.}
\tag{21}
$$
这三个值包含原局部 dual 乘积和全部 D 交叉项，绝不是把 A 的导数作为另一个简单节点。

同一点 A 值由前篇及 (16) 为
$$
\boxed{P_A=-\Pi/2,\qquad
N_A=(j+\theta)P_A=-j\Pi/4=-1.}
\tag{22}
$$

## 6. 两个原喷射与两个原值的普通单位组合

保真实 $U_A,U_1$、$\rho,m$，不自由化零列：
$$
F_{P,A}=P_A+\rho U_A^3,\qquad
F_{N,A}=N_A+\rho mU_A^2,
$$
$$
F_{P,1}=P_1+3\rho U_A^2U_1,\qquad
F_{N,1}=N_1+2\rho mU_AU_1.
\tag{23}
$$
它们都是完整原 P/N 系数经同一实际 Hermite 值/一次项取得。

展开 (23) 就有完整未取商身份
$$
\boxed{
\begin{aligned}
&3P_A F_{N,1}-2N_A F_{P,1}
-6\rho U_AU_1(mF_{P,A}-U_AF_{N,A})\\
&\hspace{18mm}=3P_AN_1-2N_AP_1.
\end{aligned}}
\tag{24}
$$
$\rho^2$ 项在括号中直接抵消；没有反 $U_1$ 或对其作非零假定。

代入 (19)、(21)、(22)，右端为
$$
3(-\Pi/2)\cdot4-2(-1)(3\Pi/2)
=\boxed{-3\Pi}.
\tag{25}
$$
$\Pi=pq$ 是原单位，所以 (24)–(25) 给普通 $1$。这证明 (1)。

## 7. 原标签、厚度和所有尺度

为明确这不是仅点集反证，整条普通回返顺序为：

1. 原 H(A)=0 的一次 N 系数支付 $J_A$；实际 $E_0,P_A$ 支付 (4)，前篇在同图支付 $r$ 及两参数所有分母。
2. (5) 返回 $2\nu-j$，继而 (7)、(12) 的每个恢复差只用旧单位及原 mean 差。
3. (9) 给完整原加权迹，(14) 乘已付前因子的逆返回整首一 $Q$。
4. (16)–(22) 只用 $Q$ 普通短除和完整实际 P/N/E 的显示交叉式；任意幂零厚度都保留。
5. (24) 原样返回四个真实 A 的 P/N 值与喷射，末乘 $(-3\Pi)^{-1}$。

恢复后的有理恒等式乘回分母时，逆差用
$X^{-1}-Y^{-1}=-(X-Y)/(XY)$，正幂差用有限差幂。所有分母只来自上述已付原支持；不倒新范数、判别式或二次商中的任意元素。

撤去 §1 规范只涉及旧 $u,d$ 的正幂。若真实一次 germ 改为
$g_1\mapsto \alpha g_1+\beta g_A$，$\alpha$ 为原单位，则
$$
P_1\mapsto\alpha P_1+3\beta P_A,\qquad
N_1\mapsto\alpha N_1+2\beta N_A;
$$
因此 $3P_AN_1-2N_AP_1$ 只乘 $\alpha$。原无穷远 chart、活动列尺度和导数的 value 加项不会删去任何情况。

外部 H 的另一根、其可能的重根，以及原位置和 $H(A)$ 自身厚度，全程没有 split 或挑选。固定 K 的位置相容一直保留；证明给的是完整原理想中的单位，而不是一张未必可实现的自由 Gram 表上的“无解”口号。

结论只在当前 $H(A)=0$ 原图支付 $1-a$。$a=0$ 仍未在本篇排除，一般两参数迹曲线及无活动余根图也不由本篇自动排空。全过程未运行数学程序、gcd、矩阵消元或任何旧冻结对象。
