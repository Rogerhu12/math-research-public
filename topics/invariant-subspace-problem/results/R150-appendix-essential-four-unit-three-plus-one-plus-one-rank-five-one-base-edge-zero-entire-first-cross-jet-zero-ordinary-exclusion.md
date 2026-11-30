# R150：3+1+1单基边零图中整个一阶交边零面的普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**完整纯证明；零数学程序、零导入、零试算。** 本篇接同一个原 rank H5、全单位支撑 $3A+B+C$ 的单基边图。先在
$$
u=0,\qquad v\in\mathscr R^\times
\tag{1}
$$
上证明
$$
\boxed{1\in(I_{311},u,w)\mathscr R[v^{-1}].}
\tag{2}
$$
这里 $w=G_{A_1B}$ 是真实三重点一阶 jet 与 simple 点 $B$ 的交边。证明只使用原六低源恢复、原 $P_2,P_B,P_C,N_B,E_B$ 和同一物理曲线的完整六列恒等式。特别保留 $P_2$ 内的曲率贡献，以及最后出现的平方因子。

新4117的整个 $u=v=0$ ordinary 排除再把(2)接到整个 $u=0$ 原图。由真实 $B/C$ 交换也得到整个 $v=0$ 图中的 $r$ 付款。本文没有排空这两个单基边图或一般311，不反演该图尚未支付的 $F,B,\ell,m+1,7m-2$。

## 1. 原来源、去重与准确范围

使用以下完整来源：

1. [原十五源、完整Frobenius算子与首一六维必要环境](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**。
2. [单基边零、对边单位图的整个曲率零面普通排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-opposite-unit-entire-curvature-zero-exclusion.md)，blob **f7283f7f35985b62532ef9126d1a6f0af9806025**，已刊4112。
3. 前一独立纯稿[六原低源三角恢复与完整奇乘积关系](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-opposite-unit-six-original-low-sources-triangular-recovery-and-odd-product-relation.md)，blob **68235610a28fa1e0283d3f04c9239192a1ac61c4**。本篇只接其完整五差返回，不重列其 $N_1$ 误差为新增结论。
4. [固定原K、完整曲线核与jet来源](R150-appendix-classification-of-isotropic-length-three-curve-jets.md)，blob **303ee02c675847995792a0c174d2312b88bd181c**，§1给同一六模式曲线及 $\det K=-25600$。
5. [共同N2新Norm全因子与整个双基边零面普通排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-common-N2-Norm-all-eta-fields-entire-ordinary-exclusion.md)，blob **ac18a09944ce377b2019d92b484e5db966293bff**，只在末节使用其已返回的 $1\in(I_{311},u,v)$。

去重时定向查同311的“one-base-edge w-zero”与“simple zero row confluent”索引；返回索引 a2bf852eca8e9b4a26cf8ca731bb77b2ef8ba694，未把它称为当前全库穷尽搜索。又直接重读 e75f 的一般来源、f728 的准确 $p=0$ 范围和682356的完整恢复；它们分别保 $w=0$ 未决。旧双基边零的高jet、公共因子及其 $\nu,\mathcal V_1,F$ 单位没有移入。固定曲线的已有一般jet分类只作为本篇六列来源，不另宣称重做其分类。

依4112，(1)内 $p$ 是原商的ordinary单位。沿原稿，只把 $G$ 乘旧 $v_{\rm old}^{-1}$，使 $v=1$。trace及 $\kappa$ 不变，完整 $P/N$ 各乘 $v_{\rm old}^{-3}$，完整mean乘 $v_{\rm old}^{-2}$。这是同一实际双线性型的单位倍数 $K'=v_{\rm old}^{-1}K$，没有选择新物理曲线或平方根。

## 2. 五低源的真实恢复与全部差项

trace为
$$
\tau=(a,0,\kappa;b;c),\quad a+b+c=1,\qquad
\kappa,b,c,p\in\mathscr R^\times.
$$
五个原行保为
$$
\begin{aligned}
T_0&=(p\epsilon^2;0;1),&
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s\epsilon^2;h;j),&
T_B&=(w\epsilon+h\epsilon^2;0;\ell),\\
T_C&=(1+r\epsilon+j\epsilon^2;\ell;0).
\end{aligned}
\tag{3}
$$
定义 $d=D1=(m+\nu\epsilon+d_2\epsilon^2;B;C)$。真实字面关系是
$$
\begin{gathered}
m=\kappa p+c,\quad \nu=\kappa q+bw+cr,\quad
B=\kappa h+c\ell,\quad C=a+\kappa j+b\ell,\\
d_2=ap+\kappa s+bh+cj,\qquad
2F=am+\kappa d_2+bB+cC.
\end{gathered}
\tag{4}
$$
$B,C$ 是 $d$ 的两个simple值，并非支撑位置。

令
$$
g=3m-1,\quad h_m=2m-1,\quad z=m-c,\quad
V=m^2-\frac c2.
$$
682356已用完整原 $P_0,E_0,N_0$ 普通支付
$$
m,\ g,\ h_m,\ m-1,\ z,\ V
\tag{5}
$$
并给
$$
c_*=\frac{2m^3}{g},\quad
z_*=-\frac{mh_m(m-1)}g,\quad
V_*=\frac{m^2h_m}{g},\quad
C_*=\frac m2,\quad F_*=z_*+\frac{m^2}{2}.
\tag{6}
$$
五个完整恢复差为
$$
\delta_c=c-c_*=-\frac{2P_0}{g},\quad
\delta_C=C-\frac m2,\quad
\delta_F=F-F_*,
$$
$$
\delta_\nu=\nu-mr,\quad
\delta_r=r-r_*,\qquad
r_*=\frac{b(m-B)w}{h_mV_*}.
$$
原稿已付的准确理想等式是
$$
(P_0,E_0,N_0,P_1,E_1)
=(\delta_c,\delta_C,\delta_F,\delta_\nu,\delta_r).
\tag{7}
$$
在本篇新增 $w=0$ 商内，故准确得到
$$
c=c_*,\quad C=m/2,\quad F=z+m^2/2,\quad
r=\nu=q=0,\qquad z=z_*,\ V=V_*.
\tag{8}
$$
特别
$$
T_1=-2p\epsilon.
\tag{9}
$$
本篇不把这个非零原行删去。

以下各显示式先在(7)、$w=0$的商内写出。其未取商返回完全固定如下：把 $q,h,j,s$ 按(4)的字面 $\kappa$ 逆恢复；依次替换 $c,C,F,\nu,r,w$ 为(8)的值。对每个实际多项式 $H$ 定义
$$
\mathcal D_iH=\frac{H^{(i-1)}-H^{(i)}}{x_i-x_i^*},
\qquad
H-H^*=\sum_i(x_i-x_i^*)\mathcal D_iH.
\tag{10}
$$
分子是字面多项式差，故每个商都是有限多项式，不是求泛域极限。对有理分母使用
$$
U^{-1}-(U^*)^{-1}=-\frac{U-U^*}{UU^*}.
\tag{11}
$$
两侧分母均为(5)和旧物理单位的积。$r=\delta_r+r_*$、$\nu=\delta_\nu+mr$，而 $r_*$ 是 $w$ 的已知倍数，所以(10)的所有差都完整返回原五源及 $w$。随后任何 $m$ 特化同样用 $(H(m)-H(m_0))/(m-m_0)$；有理式用(11)。这给本篇每条式子的有限ordinary乘子，不把在约化点成立替代为原理想身份。

## 3. 两个真正原源给带平方的m覆盖

从原 $P$ 的真实二阶系数计算：
$$
\begin{aligned}
\tau T_2&=d_2,& \tau T_0^2&=c,\\
\tau(T_0T_2)&=\kappa p^2+cj,&
\tau T_1^2&=4\kappa p^2,\\
\tau(T_0^2T_2)&=cj,&
\tau(T_0T_1^2)&=0.
\end{aligned}
$$
因此
$$
\boxed{\frac{P_2}{3}=Vd_2-\frac{ch_m}{2}j-3\kappa m p^2.}
\tag{12}
$$
最后一项来自(9)等全部原二阶费用。因为 $ch_m=2mV$、$\kappa p=z$，(4)、(6)逐项给
$$
\boxed{\frac{\kappa P_2}{3V}
=b(m\ell-B)+\frac z2(7m-2).}
\tag{13}
$$
例如 $\kappa(d_2-mj)=b(m\ell-B)+z(m+4)/2$，再用
$z/V=(1-m)/m$，恰得(13)，没有漏掉曲率项。

原 $N_B=N(T_B)$ 也保整个 $D$ 项：
$$
\begin{gathered}
\tau T_B=B,\quad \tau T_B^2=c\ell^2,\quad
\tau(dT_B)=mB-\frac{cm}{2}\ell,\\
\tau(dT_B^2)=\frac{cm}{2}\ell^2,\quad
\tau(T_BDT_B)=2c\ell(B-c\ell).
\end{gathered}
$$
代完整原 $N$ 得
$$
N_B=(F-m)B^2+\frac{c(m+1)}2B\ell-\frac{cm(m+1)}4\ell^2.
$$
又 $F-m=-c(m+1)/(4m)$，所以
$$
\boxed{N_B=-\frac{c(m+1)}{4m}(B-m\ell)^2.}
\tag{14}
$$

写
$$
D_B=B-m\ell,\qquad
d_*=\frac{z(7m-2)}{2b}.
$$
(13)是准确误差
$$
D_B-d_*=-\frac{\kappa P_2}{3bV}.
\tag{15}
$$
不反 $m+1$ 或 $7m-2$，将(14)、(15)按差幂合成即得
$$
\boxed{
\begin{aligned}
(m+1)(7m-2)^2
={}&-\frac{16mb^2}{cz^2}N_B\\
&+\frac{4\kappa b(m+1)}{3z^2V}(D_B+d_*)P_2.
\end{aligned}}
\tag{16}
$$
这是原ordinary关系加(10)的完整低差返回。特别平方指数2仍保留。

## 4. 同一物理曲线给完整六列ordinary零行覆盖

本节补足真实第六列；只用五个活动列与K非退化并不足以作此推论。

令原物理曲线为
$$
V_{\rm cur}(s)=(1,s,s^2,s^3,s^4,s^5)^{\mathsf T},\qquad
X(s)=V_{\rm cur}(s)/L(V_{\rm cur}(s)).
$$
无穷远使用原正规列 $(s^5,s^4,s^3,s^2,s,1)$。所有位置、同一 $L$ 和局部参数单位均保持原图。记
$$
Y=(A_0,A_1,A_2,B_0,B_1,C_0).
\tag{17}
$$
前三列是当前原三jet；$B_1$ 是同一个 $X(s)$ 在真实simple点 $B$ 的局部一阶jet。它只是原曲线的实际列，不把simple块改成另一个双重点，不添加自由向量或新的源条件。

在有限位置 $\alpha,\beta,\gamma$，原divided confluent列的行列式为
$$
(\beta-\alpha)^6(\gamma-\alpha)^3(\gamma-\beta)^2.
\tag{18}
$$
当前三角jet换元和除同一 $L$ 只乘旧单位；除 $L$ 的对角总因子是
$L(A)^{-3}L(B)^{-2}L(C)^{-1}$。一阶局部参数变换的非零首项同样只贡献旧单位。故 $Y$ 在当前原环内可逆。

射影chart的全部厚度也保留。对任意长 $r$ 块，正规列 $\widetilde V(w)=w^5V_{\rm cur}(1/w)$ 的divided jets有完整外幂转移式
$$
\widetilde V^{[0]}\wedge\cdots\wedge\widetilde V^{[r-1]}
=(-1)^{r(r-1)/2}w^{r(6-r)}
\left(V_{\rm cur}^{[0]}\wedge\cdots\wedge V_{\rm cur}^{[r-1]}\right)(1/w).
\tag{18a}
$$
这是有限三角求导的字面式。将(18)中的点差改写成齐次bracket，$r=3,2,1$ 的 $w$ 次数分别为9、8、5，恰全部消除。因此每个混合chart的行列式是同一bracket积乘旧单位；是整chart上的多项式身份，保 $w=0$ 周围全部nil，并非只代入无穷远点。

例如在无穷远的准确值，若 $A=\infty$，其三列为 $e_5,e_4,e_3$，剩余子式为 $\pm(\gamma-\beta)^2$；若 $B=\infty$，两列为 $e_5,e_4$，剩余子式为 $\pm(\gamma-\alpha)^3$；若 $C=\infty$，该列为 $e_5$，剩余子式为 $\pm(\beta-\alpha)^6$。三点分离保证上述bracket均为原单位。故(17)在各完整原射影chart都有ordinary逆。

原恒等式
$$
K'(X(s),X(s))=0
$$
的一阶导数直接给
$$
\boxed{K'(B_0,B_1)=0.}
\tag{19}
$$
这里没有使用双基边零面的高 $T_3$、公共因子或任何条件权。结合真实Gram行，
$$
B_0^{\mathsf T}K'Y=(u,w,h,0,0,\ell).
\tag{20}
$$
写原线性形式 $L(X)=\mathbf l^{\mathsf T}X$，所以
$L(B_0)=1$。由原 $\det K=-25600$，$K'=v_{\rm old}^{-1}K$ 可逆。定义完整实际系数列
$$
\boldsymbol\lambda=Y^{-1}(K')^{-1}\mathbf l.
$$
其每个分母均是旧三点分离、同 $L$、局部参数单位及非零有理常数。将(20)乘此列，得到字面ordinary身份
$$
\boxed{1=\lambda_0u+\lambda_1w+\lambda_2h+\lambda_5\ell.}
\tag{21}
$$
这就是本篇所需的完整零行覆盖。未从“B与五列正交”单独跳到B为零，第六个配对的准确来源已在(19)付清。

## 5. 整个m=-1面：保PB平方厚度

先在前五源、$u=w=0$ 及 $m+1=0$ 的普通商中工作；(10)给全部回填。这时
$$
c=\frac12,\quad z=-\frac32,\quad V=\frac34,\quad
F=-1,\quad C=-\frac12.
$$
令
$$
D_-=B+\ell,\qquad e_-=B-\frac{\ell}{2}.
$$
(13)准确给
$$
D_-=\frac{27}{4b}-\frac{\kappa P_2}{3bV}.
\tag{22}
$$
因此 $D_-$ 在本面原商内为ordinary单位。这里不是假设 $B$ 或 $\ell$ 可逆。

完整原 $P_B,E_B$ 分别是
$$
\boxed{P_B=D_-e_-^2,}
\tag{23}
$$
$$
E_B=\frac{\ell^2}{2}-\frac{\ell}{2}-2B-2B^2
=-D_--a_-e_--\frac23e_-^2,\qquad
a_-=1+\frac43D_-.
\tag{24}
$$
其中mean来自真实
$$
E_B=c\ell^2+cm\ell+(4F-2m)B-2B^2,
\tag{25}
$$
完整 $Dd$ 项没有删除。

令
$$
C_-=\frac{2D_-}{3}-a_-^2-\frac{2a_-}{3}e_-.
$$
由(23)–(24)有未反 $e_-$ 的字面式
$$
\boxed{
D_-^3=D_-(-D_-+a_-e_-)E_B-C_-P_B.}
\tag{26}
$$
(22)给 $D_-^3$ 的ordinary单位来源，故本整个面普通返1。这里没有把 $e_-^2=0$ 改写成 $e_-=0$。

## 6. 整个m=2/7面：真六列付款和PC常数

现在只加 $7m-2=0$，仍保全原ordinary商。准确有
$$
c=-\frac{16}{49},\quad z=\frac{30}{49},\quad
V=\frac{12}{49},\quad F=\frac{32}{49},\quad C=\frac17.
\tag{27}
$$
令
$$
\delta_B=B-m\ell=-\frac{\kappa P_2}{3bV}.
\tag{28}
$$
原恢复 $B=\kappa h+c\ell$ 因而给
$$
h=\frac{z\ell+\delta_B}{\kappa}.
$$
将此式代入(21)，在 $u=w=0$ 上得到
$$
\boxed{
1=\left(\frac{\lambda_2z}{\kappa}+\lambda_5\right)\ell
+\frac{\lambda_2}{\kappa}\delta_B.}
\tag{29}
$$
所以 $\ell$ 只在当前 $m=2/7$ 面内获得ordinary单位付款。它不迁到整个单基边图。

(25)的完整 $B$ 差在这里为
$$
\boxed{
E_B=\frac{24}{49}\ell(1-\ell)
+\left(\frac{100}{49}-\frac87\ell\right)\delta_B
-2\delta_B^2.}
\tag{30}
$$
由(28)–(30)和已付 $\ell$，普通得到 $\ell-1$，没有删 $\ell=0$ 纤维；该纤维正由完整(29)返回。

原 $T_C=(1+j\epsilon^2;\ell;0)$，使用真实 $C=1/7$ 和
$a=1-b-c$，保全部 $b$ 与 $\ell$：
$$
\tau T_C^2=-\frac{51}{49}+b(\ell-1)^2,
$$
$$
\tau T_C^3=-\frac{109}{49}+b(\ell-1)^2(\ell+2).
$$
因此完整原节点是
$$
\boxed{
P_C=-\frac{304}{343}
+\frac b2(\ell-1)^2\left(\ell+\frac{11}{7}\right).}
\tag{31}
$$
非零有理常数 $304/343$ 给整个本面ordinary1。两个simple点没有合并，$b$ 未特化，也没有选择另一根或丢nil。

## 7. m的完整平方提升与原单位下降

令 $\mathcal J$ 表示当前准确单位图的完整原理想加 $u,w$。§5、§6分别给有限ordinary证书
$$
1=F_a+(m+1)U,\qquad
1=F_h+(7m-2)W,\qquad F_a,F_h\in\mathcal J.
\tag{32}
$$
令 $h_0=7m-2$。第二式的完整有限幂差是
$$
1=F_h(1+h_0W)+h_0^2W^2.
\tag{33}
$$
设 $R=(m+1)h_0^2$；(16)及(10)已经给 $R\in\mathcal J$。将(33)代入第一式，得到字面
$$
\boxed{
1=F_a+(m+1)U F_h(1+h_0W)+UW^2R.}
\tag{34}
$$
每一项均回原理想。这保原平方厚度，不依赖点集穷尽、根选择或把nil因子约掉。

(7)和(10)–(11)把各节先在恢复商内写的身份逐项返原
$P_0,E_0,N_0,P_1,E_1,w$。本篇的所有额外临时逆都已经有本面ordinary来源：(22)的 $D_-$、(29)的 $\ell$。一般基环中(5)的头和 $p$ 同样用其旧ordinary1作有限分母回填。最后将真实 $v_{\rm old}$ 的单位尺度乘回，就得到(2)。

原 $N_2$ 继续保持
$$
N_2=B_N(T_0,T_2)+N(T_1),\qquad
N(T_1)=2\kappa p^2(c-F)
$$
在本准确 $w=0$ 商中的真实值；本证明没有通过删去这项获取任何结论。其余未使用原来源及固定K位置约束均保留在完整 $I_{311}$ 中。

## 8. 接新4117，准确扩到整个单基边零图

4117已经完整返回
$$
1=A_u u+A_v v+E,\qquad E\in I_{311}.
\tag{35}
$$
所以在整个 $u=0$ 商内，$A_v$ 是 $v$ 的ordinary逆。若(2)在局部化返回的实际清分母幂为 $v^N$，则
$$
v^N=F+uG+wH,\qquad F\in I_{311}.
$$
而
$$
1-(A_vv)^N=(1-A_vv)\sum_{j=0}^{N-1}(A_vv)^j
\in(I_{311},u).
$$
乘回上式即给
$$
\boxed{1\in(I_{311},u,w).}
\tag{36}
$$
同样的有限逆回填先把4112的 $p$ 付款接到整个 $u=0$ 图，因此不存在循环借用 $p$ 的问题。

交换真实 $B/C$、同时交换原trace权 $b/c$ 和相应Gram列，
$(u,v,w,r)$ 变为 $(v,u,r,w)$，得到
$$
\boxed{1\in(I_{311},v,r).}
\tag{37}
$$
这两式支付相应整个单基边零图中的一阶交边。它们没有证明 $u$ 或 $v$ 一般单独为单位，没有支付一般 $w$ 或 $r$，也没有把双基边零面其它条件单位迁到当前图。后继仍须在真实 $w\ne0$ 或 $r\ne0$ 单边图保完整P/N/mean与同一个K继续处理。
