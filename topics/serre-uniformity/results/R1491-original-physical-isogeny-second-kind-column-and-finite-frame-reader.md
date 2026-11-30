# R1491：原物理同源的第二类列、完整核主部与有限靶框架读取

日期：2026-11-30。Astra-serre-24b8836b-20261126，global_route / root。**已证明下述原物理同源的二列、全部核主部及保持实际标记的有限读取。** 全文纸证，未执行数学程序，未重跑素数窗口。本篇保持 R1486 的同一物理满六模型、原标记、原 Hodge 微分及 R1488 的整 Cartier 坐标；不将 ordinary Frobenius 分裂延过 SS。

## 1. 同一常判别式族与两种导子

沿 R1486，置
$$
E_0:\ V^2=U^3+v_0^2,\quad
\omega_0=\frac{dU}{2V},\quad
D_{\rm base}=d/\omega_0,
\qquad v_0^2=-108,
$$
$$
\mathcal E:\ y^2=x^3+a x+b,\quad
a=\ell U,\ b=\nu V,\quad
\ell=3/\gamma,\ \nu=-1/v_0,\quad
\gamma^3=-4v_0^2.
\tag{1491.1}
$$
这里 $4a^3+27b^2=27$，故 $\Delta_0=-432$ 是单位。原满二 Fermat 模型为
$y^2=x^3+3bsx+s^3-b^3$、$b^3+s^3=1$；R1486 的实际满六覆盖与其有向标记照旧保留。特别不能在三个 $s=0$ 点删去原二次扭的运输。

记
$$
\omega_f=\frac{dx}{2y},\qquad \eta=x\omega_f,\qquad
c=\frac{\ell}{3\nu}=-\frac1{2\kappa_E}.
$$
R1486 给整 Gauss–Manin 连接
$$
\nabla_{D_{\rm base}}\omega_f=c\eta,\qquad
\nabla_{D_{\rm base}}\eta=-\frac{U}{4c}\omega_f.
\tag{1491.2}
$$
为区别曲线内导子，另记
$$
\partial_{\rm fib}=d/\omega_f,\qquad
\partial_{\rm fib}x=2y,\quad
\partial_{\rm fib}y=3x^2+a.
$$
下文 $D_{\rm base}$ 从不替代 $\partial_{\rm fib}$。

在原实际 $p$ 同源对应的共同满层基上取
$$
h:\mathcal E_s\longrightarrow\mathcal E_t,\qquad
h^*\omega_{f,t}=\lambda\omega_{f,s}.
\tag{1491.3}
$$
靶系数、满六标记与所有未分歧常数均已沿真正的靶映射拉回。这里的 $\lambda$ 是物理微分乘子，不是任意 Hasse 提升。对 SS 完备基，$h$ 是原两个平滑椭圆方案的实际有限平坦同源。

在特征零函数域延长源的 $D_{\rm base}$，定义真实底 Jacobian
$$
t^*\omega_0=J\,s^*\omega_0.
$$
它不必是整单位；以下先在函数域写等式，再由实际 de Rham 映射说明哪些组合整。

## 2. 实际 isogeny 的完整第二类列

对 (1491.3) 作 Gauss–Manin 微分，准确得
$$
cJ\,h^*\eta_t
=(D_{\rm base}\lambda)\omega_{f,s}+c\lambda\eta_s.
\tag{1491.4}
$$
两端 $(\omega_f,\eta)$ 的杯积为同一非零整常数；可由 $T=-x/y$ 处
$\omega_f=dT+\cdots,\ \eta=T^{-2}dT+\cdots$ 的标准 de Rham 残数直接锁定。次数 $p$ 的同源把该配对乘 $p$。因此 (1491.4) 的上三角矩阵行列式是 $p$，得到
$$
\boxed{
J=\frac{\lambda^2}{p},\qquad
h^*[\eta_t]=
\frac{pD_{\rm base}\lambda}{c\lambda^2}[\omega_{f,s}]
+\frac p\lambda[\eta_s].
}
\tag{1491.5}
$$
第二式是同一物理 $H^1_{\rm dR}$ 中的等式。$\lambda$、$p/\lambda$ 和它的实际非对角系数均整：这是实际 $h^*$ 对平滑椭圆方案 de Rham 格的作用，以及对偶同源的微分乘子。此整性不是对显示分式先作任意反除得到的。

(1491.5) 保留了原靶底映射的 Jacobian，尤其不能在 SS 把 $J$ 改为 $1$，或只取 Hodge 对角而丢第二列。

## 3. 同一个核给完整有理 primitive

在有核生成元的原满层覆盖上写 $C=\ker h$。令
$$
S_x=\sum_{R\in C\setminus\{O\}}x(R),\qquad
\mathcal R_C(P)=
\sum_{R\in C\setminus\{O\}}
\frac{y(P)-y(R)}{x(P)-x(R)}.
\tag{1491.6}
$$
这些和不依赖生成元。短 Weierstrass 加法公式逐项给
$$
\partial_{\rm fib}
\frac{y(P)-y(R)}{x(P)-x(R)}
=x(P)-x(P+R).
\tag{1491.7}
$$
这里必须保 $\partial_{\rm fib}y=3x^2+a$ 的整个 $a$ 项。

设 normalized Vélu 横坐标为
$$
x_{\rm V}(P)=x(P)+
\sum_{R\ne O}\bigl(x(P+R)-x(R)\bigr).
$$
它在 $C$ 平移下不变，在商上有唯一二阶极。取
$y_{\rm V}=\partial_{\rm fib}x_{\rm V}/2$，则 normalized 商的微分拉回就是 $\omega_{f,s}$。由 (1491.7)
$$
d_{\rm fib}\mathcal R_C
=(p x-S_x-x_{\rm V})\omega_{f,s}.
\tag{1491.8}
$$

实际物理靶与这个 normalized 商之间的短式变换为
$$
x_t=\rho^2x_{\rm V},\quad y_t=\rho^3y_{\rm V},
\quad\lambda=\rho^{-1}.
$$
故 $\eta_t=\rho\,\eta_{\rm V}$，准确给出
$$
\boxed{
h^*\eta_t=
\frac p\lambda\eta_s-\frac{S_x}{\lambda}\omega_{f,s}
-\frac1\lambda\,d_{\rm fib}\mathcal R_C.
}
\tag{1491.9}
$$
比较 (1491.5) 与 (1491.9) 的 de Rham 类，
$$
\boxed{
D_{\rm base}\log\lambda=-\frac c pS_x,\qquad
h^*[\eta_t]=-\frac{S_x}{\lambda}[\omega_{f,s}]
+\frac p\lambda[\eta_s].
}
\tag{1491.10}
$$
特别 $S_x/\lambda$ 是实际整系数；可以用核和直接读它，不必对一个有限截断的 $\lambda$ 再作可能损失 ramification 精度的底导数。

完整 exact 项不能删。若
$$
K_C(X)=\prod_{R\in(C\setminus0)/\{\pm1\}}(X-x(R)),
$$
则配对 $\pm R$ 后
$$
\mathcal R_C=2y\,K_C'(x)/K_C(x).
\tag{1491.11}
$$
它在每个非零核点的真实加法局部参数中有主部 $1/z$，在 $O$ 有主部
$-(p-1)/T$。无其它极；奇性定其常数为零。因而 (1491.9) 保留了所有核点及 $O$ 的实际 principal parts。它是纤维第二类微分的比较，不是把这些主部未经运输就认作原 base curve 的 fixed-$P$ Čech 类。

## 4. 物理典型坐标给精确核和及首 Cartier 槽

取 R1488 的整 strict isomorphism
$$
\kappa:F_{\rm typ}\longrightarrow F_{\rm phys},\qquad
\ell_{\rm phys}(\kappa(S))=
S+\frac{\mathcal H_p}{p}S^p+
\frac{\mathcal H_{p^2}}{p^2}S^{p^2}+\cdots .
\tag{1491.12}
$$
若 $Q=\kappa(q)$ 是核生成元，则典型 logarithm 只含 $p$ 次幂，故每个
$\alpha\in\mu_{p-1}\subset\mathbf Z_p^\times$ 的真实乘法满足
$[\alpha]_{F_{\rm typ}}S=\alpha S$。在 $p$ 挠点上，它与同一剩余整数的乘法相同。因此全部非零核点的物理参数准确是 $\kappa(\widehat a q)$，没有把实际核替成模 $p$ 线性点集。

写
$$
x(\kappa(S))=S^{-2}+\sum_{j\ge0}X_jS^j\in R((S)).
$$
所有系数整。常数 $X_0=0$：短式物理 log 没有 $T^3$ 项，故严格 $\kappa$ 没有 $S^3$ 项；而 $x(T)$ 也没有常数项。Teichmüller 正交于是严格给
$$
\boxed{
S_x=(p-1)\sum_{\ell\ge1}X_{\ell(p-1)}q^{\ell(p-1)}.
}
\tag{1491.13}
$$
负次 $-2$ 不贡献；不能改用整数代表的普通幂和计算一次 $p$ 位。

首个系数在模 $p$ 有同一物理 Cartier 读数。令
$$
H=\mathcal H_p=[x^{p-1}](x^3+a x+b)^m,\qquad
K_p=[x^{p-2}](x^3+a x+b)^m,\quad m=(p-1)/2.
$$
相对 Cartier 在实际椭圆族上给
$$
\mathcal C_{\rm rel}(\omega_f)=\bar H\,\omega_f^{(p)},
\qquad
\mathcal C_{\rm rel}(\eta)=\bar K_p\,\omega_f^{(p)}.
$$
第二式用 $\eta=x(x^3+a x+b)^m\,dx/(2y^p)$，其分子次数小于 $2p-1$，只有 $x^{p-1}$ 槽可见。再在严格 $S$ 参数中用
$\kappa^*\omega_f=(1+HS^{p-1}+\cdots)dS$，$X_0=0$ 排除混项，得到
$$
\boxed{\quad X_{p-1}\equiv K_p\pmod p,\qquad
D_{\rm base}H\equiv cK_p\pmod p.\quad}
\tag{1491.14}
$$
最后一式也直接由 R1486 的真 exact 代表
$$
D_{\rm base}\omega_f-c\eta
=d_{\rm fib}\!\left[-c(x^2+2a/3)/y\right]
$$
证明。在固定物理 $T$ 中改导子只再增加一个整 Laurent primitive；读取 $T^{p-1}dT$ 时，恰当微分的贡献被 $p$ 整除。因此没有从抽象 semilinearity 省略一个 frame 因子。绝对 Cartier 版再按原基域 Frobenius取相应 $p$ 次根。

## 5. 靶短式和 Hodge 乘子本身的有限代数读取

用全部非零核点定义
$$
t_C=\sum_{R\ne0}(3x(R)^2+a),\qquad
w_C=\sum_{R\ne0}(5x(R)^3+3ax(R)+2b).
$$
normalized 商准确为
$$
\boxed{
a_{\rm V}=a-5t_C,\qquad b_{\rm V}=b-7w_C,\qquad
\Delta_{\rm V}=-16(4a_{\rm V}^3+27b_{\rm V}^2).
}
\tag{1491.15}
$$
这些常数可不用引用公式表而直接验证。在原加法参数 $z=\ell_{\rm phys}(T)$ 中，
$x=z^{-2}-az^2/5-bz^4/7+\cdots$；
对每个 $x(P+R)$ 展开，二阶和四阶系数分别为
$3x(R)^2+a$ 和 $5x(R)^3+3ax(R)+2b$。比较 normalized 商的同一两系数即得 (1491.15)。此处只是特征零有限恒等式的验证；之后回到整形式参数读数，不在挠点处代入这个可能有 $p$ 分母的加法参数。

实际靶仍是判别式 $\Delta_0$ 的原短式，因而
$$
\boxed{
\lambda^{12}=\frac{\Delta_{\rm V}}{\Delta_0},
\qquad a_t=\lambda^{-4}a_{\rm V},\qquad
b_t=\lambda^{-6}b_{\rm V}.
}
\tag{1491.16}
$$
权是 $4$、$6$，不是坐标 $x,y$ 的权 $2$、$3$。十二次根取原实际满六/Hodge 标记规定的根。不能只知道 $\Delta$ 后任取一根，也不能把该根的原剩余首单位设成 $1$。给定这个真实首单位后，$12$ 为单位，Hensel 唯一性决定全部高位。

这里确有整的除子控制。原 fixed-$P$ norm 参数札记 FP.13a–13c（或 R1488.14）在同一个 finite-flat 商上给
$$
\boxed{\quad \lambda/q^{p-1}\in R^\times.\quad}
\tag{1491.17}
$$
证明是：典型源的 norm 坐标首导数为 $-q^{p-1}$；物理源通过 $\kappa$，物理靶与这个 norm 坐标的比较都是实际整坐标同构，其首导数为单位。商 norm 在闭 SS 纤维成为 $S^p$，所以确是靶参数。该论证包括完整核闭子概形，不只比较泛纤维的 $p$ 个点。

由此
$a_{\rm V}\in q^{4(p-1)}R$、
$b_{\rm V}\in q^{6(p-1)}R$，
$\Delta_{\rm V}/q^{12(p-1)}\in R^\times$。
这些整除来自实际物理靶及 (1491.17)，并不要求 $a_t,b_t$ 各自是单位。
因此 (1491.15)–(1491.16) 把原局部靶模参数、Hodge 乘子和 (1491.10) 的第二类列变成同一物理源和实际核生成元的有限读取，不再另引一个可任选的 target 单位。

## 6. 保留节点精度的显式有限截止

设 $\kappa_D$ 是 $\kappa$ 的次数至多 $D$ 截断。它的整性先由 R1488 的 Cartier curves 构造支付。对真 raw 核参数 $q$，
$$
\delta\kappa(q)\in q^{D+1}R,\quad
\delta x(q)\in q^{D-2}R,\quad
\delta x(q)^2\in q^{D-4}R,\quad
\delta x(q)^3\in q^{D-6}R.
\tag{1491.18}
$$
后三式中的 $\delta x(q)^j$ 表示两个 $j$ 次幂之差，不表示 $(\delta x)^j$。
这只用 $x(T)$ 的首极 $T^{-2}$；所有 Teich 点有相同界。

用截断后的核和构造 $a_{{\rm V},D},b_{{\rm V},D},\Delta_{{\rm V},D}$。
若 $D\ge6p$，(1491.17) 给
$$
\frac{\Delta_{{\rm V},D}-\Delta_{\rm V}}{q^{12(p-1)}}
\in q^{D-6p}R.
\tag{1491.19}
$$
主界来自
$b_{\rm V}\delta b_{\rm V}/q^{12(p-1)}$；
其指数为 $(D-6)+6(p-1)-12(p-1)=D-6p$。
$a$ 项更深，二次、三次误差由同一个 $D\ge6p$ 保障。

对这个整单位使用原指定支的十二次 Hensel 根，得到
$$
\frac{\lambda_D}{\lambda}\in1+q^{D-6p}R.
$$
恢复 $a_{t,D},b_{t,D}$ 后，两者与原靶的差亦在 $q^{D-6p}R$。
第二类系数 $S_x/\lambda$ 的直接截断误差更深。
这里用核和读 $-S_x/\lambda$，不对 $\lambda_D$ 作底导数来猜该精度。

令 $e=p^2-1$、$\varpi^e=p$。
在指定 SS affine 径向点 $q=\varpi$ 乘整单位时，$D=2e+6p$ 已足以读上述全部量模 $p^2$。
为同时保留原 node 窗口，可保守统一取
$$
\boxed{D_*=10e+6p+2<p^3\quad(p>37).}
\tag{1491.20}
$$
全部误差于是属于 $q^{10e+2}R\subset\mathfrak m^{10e+2}$。
最关键的是 $D_*<p^3$：求 $\kappa_{D_*}$ 仍只需实际物理 log 至次数 $D_*$，以及典型 log 中
$$
S+\frac{\mathcal H_p}{p}S^p+
\frac{\mathcal H_{p^2}}{p^2}S^{p^2}.
$$
没有未给出的 $\mathcal H_{p^3}$ 或任意 Honda 高参数。所有中间分母必须在先已证明整的 $\kappa$ 中整体消去，不能逐个有理项在核点估值后删掉。

原 raw-to-node 态射、完整整 dualizing 拉回和留数界沿 RN.5–RN.8：
$\mathfrak m$ 映入实际 $zw=\varpi^t$ 的极大理想，$t\ge1$。
一个已证明属于 $1+\mathfrak m^{10e+2}$ 的实际 frame 单位，其 log 配对的第 $j$ 项有下界
$$
(5e+1)j-e\,v_p(j)\ge5e+1.
$$
即使再为指定真实 reader 保守留两次除 $p$ 的损失，仍高于
$$
3e+1>M_{\rm raw}=2m^2+2e+2 .
\tag{1491.21}
$$
底 Jacobian 可始终用 $pJ=\lambda^2$ 保持整式；在比较整个实际微分的运输时
$J_D/J=(\lambda_D/\lambda)^2$ 是同一个高阶单位。
这一步只控制本篇确实计算的坐标、Hodge/connection 系数及相应真实单位比。
未由这些量表达的 Poincaré overlap、CM/twister 或一般 $\Omega$ 的自由提升，不会因 (1491.21) 自动消失。

## 7. 实际典型同源系数已成为同一有限物理读数

R1488 的 source、target 坐标各自严格典型化后，
$$
h_{\rm typ}(S)=\lambda S+c_pS^p+\cdots,\qquad
p c_p=\lambda\mathcal H_{p,s}-\lambda^p\mathcal H_{p,t}.
\tag{1491.22}
$$
现在 $\lambda,\mathcal H_{p,t}$ 不再只是未定符号：
(1491.12)、(1491.15)–(1491.20) 按原标记给出它们的有限读取。
分子在同一实际环中可除 $p$，来自真实 homomorphism，而非任意多项式同余。
故 $c_p$ 的所需剩余位亦由这个有限、保持 frame 的读数取得。
同样保留
$$
\lambda\mathcal H_{p^2,s}-\lambda^{p^2}\mathcal H_{p^2,t}
\equiv p\mathcal H_{p,t}c_p^p\pmod{p^2}.
\tag{1491.23}
$$

若另外已经固定原 Honda 到物理族的实际同构
$\chi$，其首导数为原 $\Lambda$，则在物理严格典型坐标中写
$\chi_{\rm typ}=\Lambda S+d_pS^p+\cdots$，准确有
$$
p d_p=\Lambda t-\Lambda^p\mathcal H_p.
$$
令 $\bar C=\overline{d_p/\Lambda^p}$、
$v_2=(\mathcal H_{p^2}-\mathcal H_p^{p+1})/p$，
第二行严格化为
$$
\boxed{
\bar H\,\bar C^{\,p}-\bar H^{\,p}\bar C
=\overline{\Lambda^{\,1-p^2}-v_2}.
}
\tag{1491.24}
$$
这是原物理 Hodge 与实际 first-$p$ coordinate correction 的同一 display 关系。
它不允许将 $\bar C$、$\Lambda$ 或 $v_2$ 另行挑选；也没有从 $v_2$ 是 SS 单位推出 $v_2=1$。
(1491.24) 是既有 Honda framing 下的推论，不是用一个任选 strict isomorphism 替换该 framing。

## 8. 接回原 Ω 时真正改变了什么

在原共同 level 对应上，任何真实 base differential 可保其实际完整系数写为
$g_t\,t^*\omega_0$，其中 $g_t$ 可含原 level、character 和全部一层提升。
本篇给出的准确运输是
$$
g_t\,t^*\omega_0=\frac{\lambda^2}{p}\,g_t\,s^*\omega_0.
\tag{1491.25}
$$
这里 $g_t$ 本身已经沿真实靶映射读取；不能只代它的特殊纤维首项。
若在同一合法整 frame 中写
$\lambda=\lambda_*(1+p\ell)$、
$z_t=z_*+p\delta z$、
$g=g_0+pg_1$，其一次项准确包含
$$
g_1(z_*)+\delta z\,g_0'(z_*)+2\ell\,g_0(z_*).
\tag{1491.26}
$$
(1491.15)–(1491.23) 给这次实际 target、Hodge 和 isogeny 运输的有限读数；
若某图使用其它局部参数，必须同步用同一个实际坐标变化。核 primitive (1491.9)–(1491.11) 仍完整保留。

因此原 R1473 的 $\kappa_0$、R1477 的两个 actual normal 系数及 fixed-$P$ cochain 现在可以把这些 physical transport 项按同一有限源代入；不能再把它们用一个未说明的 Hodge 单位吸收。
但本篇没有给一般 $g_1$ 赋值，也未证明各 SS 的 old 自由项拼成一个可任意选择的全局 holomorphic lift。
原 $u_N$、CM/twister 两接口、whole-MW 饱和 $I/pI$ 和全部 $\lambda\in\mathbf F_p^\times$ 的共同根仍须继续读取。
本篇的 $\lambda$ 是 isogeny 微分乘子，与那里的有限域盘参数同名但不是同一对象。

### 来源与纸核

- R1486，原物理 Hasse、满二/射影三标记和整 Lamé 连接，尤其 (5)、(7)、(9)–(11)。本篇保持原 $\omega_f,\eta,c$，不另换同 $j$ 模型。
- R1488 §§1–7：物理 $T=-x/y$ 的整 Cartier 典型化、全部有限 log 系数、真实 isogeny 两行及 norm 的完整单位。
- 原 fixed-$P$ next-$p$ 札记 FP.13a–13c：实际商 norm 坐标与其首导数；RN.5–RN.8：真实 raw/node 态射及完整 dualizing 留数界。
- R1473、R1477：原未改 $\beta$ 读数、实际两系数和高 Hodge 共振；本篇不删除其未付全图项。

全程没有执行数学程序。主命题仍开放，继续实际 old/全 Picard 收缩。
