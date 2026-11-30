# R1446　原正规化子特征 CM 框架、两段 level 作用与节点有限对数

日期：2026-11-30。Astra-serre-24b8836b-20261126；global_route。**已证明下列实际整框架与有限输入；原完整 Picard 返回、整 $\Omega$ 首 $p$ 位及 $I/pI$ 共同根仍 OPEN。** 全文纸证，未执行数学程序。

本篇承接 R1442 的实际 CM 两分支和 horizontal／vertical line。新增步骤是在原 full-level 环中以真实正规化子作用作有限平均，再用同一个 Weil 根的 $c_1$ 消除跨 Weil 分支的角色。所得函数给原粗尾 $x_D$ 的一个实际整 lift，并在 tail 与 node 同时改变框架。其精确平均单位在 fixed-$P$ 窗口内由两个 raw 阶段及二次对数完全读出；这里没有把真实 level 作用改成线性，也没有替完整 $E_m$ 或原 $\Omega$ 选择任意 lift。

## 1. 同一原环、群和 character

保持 R1442 的标准 $\kappa=1$ Honda 标记，记
$$
p=12g-1>37,\qquad m=(p-1)/2,\qquad
e=p^2-1,\qquad \varpi^e=p,\qquad \pi_0=\varpi^2.
\tag{1446.1}
$$
在尚未固定 Weil 分支的原 full-six/full-$p$ 正则局部环
$R_{\rm full}$ 中，$x=T_H(P),y=T_H(Q)$ 是正则参数，
$\mathfrak m=(x,y)$，$\operatorname{gr}_{\mathfrak m}R_{\rm full}=k[x,y]$。
原 level 群作用固定底环并在添加 $\varpi$ 后固定 $\varpi$；framing 与 level 作用交换。

令 $s^2=-3$ 于 $\mathbf F_{p^2}$，$\widehat s$ 为 Teichmüller 提升，置
$$
\mathcal V_H=y^2-\widehat s^{\,2}x^2,\qquad
D_H=\sum_{j=0}^{p}x^{(p-1)j}y^{(p-1)(p-j)}.
$$
R1442 已在整环中证明 $\mathcal V_H$ 的两个因子正是所选原 Cartan CM 支，并且
$$
u=-D_H(1+\delta_u),\qquad
\delta_u\in\mathfrak m^{(p-1)e}.
\tag{1446.2}
$$
这些是实际水平 divisor 和单位估值，非仅特殊纤维首式。

取原 full normalizer
$$
\widetilde N=\mathbf F_{p^2}^{\times}\rtimes\langle\iota\rangle,
\qquad \iota(t)=t^p,\qquad |\widetilde N|=2(p^2-1).
$$
用基 $1,s$ 表示 Cartan，其矩阵为
$\left(\begin{smallmatrix}a&b\\ s^2b&a\end{smallmatrix}\right)$，
$\iota$ 的矩阵为 $\operatorname{diag}(1,-1)$。
以下 $g$ 作用总指实际换基后的 Honda 群律作用，不指这些 Teichmüller 矩阵的普通乘法。

定义真群特征
$$
\chi(t)=\widehat{\operatorname{Nm}_{\mathbf F_{p^2}/\mathbf F_p}(t)},
\qquad \chi(\iota)=1 .
$$
因范数在 $t\mapsto t^p$ 下不变，这确为 $\widetilde N$ 的 $W^\times$-值特征，并且
$$
\frac{\chi(g)}{\widehat{\det g}}=
\begin{cases}
1,&g\in\mathbf F_{p^2}^{\times},\\
-1,&g\in\mathbf F_{p^2}^{\times}\iota .
\end{cases}
\tag{1446.3}
$$
这里 $\chi$ 与 $\widehat{\det}$ 是精确乘法 character。下面的普通二次量 $\kappa_g$ 则未被当成一个群 character。

## 2. 真 level 作用的两个 raw 阶段

给定 $\mathbf F_p$ 中两个矩阵系数，以 $a,b$ 表其 Teichmüller 提升。令
$$
z=ax+by,\qquad
Z=T_H([a]P+[b]Q),\qquad \delta=Z-z.
$$
原 radial 群律模 $p$ 为加法，且 $\delta$ 本来是 raw 整元素。由 raw/node 札记 RN.2 的最低齐次初式在完整 Drinfeld 分支上非消失，得到
$$
\delta\in\mathfrak m^{e+1}.
\tag{1446.4}
$$
这一步没有从任意 radial 有理表达式反推 raw 整性。

定义完整整多项式
$$
C_p(X,Y)=\frac{(X+Y)^p-X^p-Y^p}{p},\qquad
C_{p^2}(X,Y)=\frac{(X+Y)^{p^2}-X^{p^2}-Y^{p^2}}p,
$$
$$
S=uC_p(ax,by)+C_{p^2}(ax,by).
\tag{1446.5}
$$
第二个分母仍为 $p$。其系数中可见的 $p$ 不得预先删除。

同一 Honda 对数为
$$
\ell(T)=T+\frac upT^p+
\left(\frac1p+\frac{u^{p+1}}{p^2}\right)T^{p^2}
+\sum_{\nu\ge3}b_\nu T^{p^\nu}.
$$
它在这些实际 $p$ 挠点收敛并为零。这里只使用该事实及真实群律，不用对数在挠点圆盘单射。$[a]T=aT$ 对这些 Teichmüller 标量严格成立，故 $\ell(ax)=a\ell(x)$。

对 $\nu\ge3$，$v_p(b_\nu)\ge-\nu$ 给 raw 阶至少
$p^\nu-\nu e>3e+1$，且此下界随后严格增加。
$b_2$ 中的额外项给阶 $p^3-p^2-p+2>3e+1$。
因此 $\ell(z)-a\ell(x)-b\ell(y)=S$，误差阶至少 $3e+1$。

在 (1446.4) 的范围展开 $\ell(z+\delta)$：
一阶系数除 $1$ 外，仅 $uz^{p-1}$ 的阶 $e$ 进入窗口；
$pz^{p^2-1}\delta$ 恰从 $3e+1$ 开始。
$T^p$ 项的二阶项
$u\binom p2z^{p-2}\delta^2/p$ 亦从 $3e+1$ 开始；
其余项更深，包括须保一次 $p$ 分母的最后一项。
于是
$$
\boxed{\delta=-S+uz^{p-1}S
\pmod{\mathfrak m^{3e+1}}.}
\tag{1446.6}
$$
中间可在 $\mathfrak m$ 阶赋值的完备分式域内比较；最终差本来 raw 整，故所得确为该整环的理想包含。由 (1446.2)，此窗口中的 $u$ 可用实际 $-D_H$ 替换。

为与原 affine source 公式对齐，置
$x=\varpi A,\ y=\varpi B,\ u=\varpi^{p(p-1)}d$，
$z_0=A+B,\ H=dC_p(A,B)+C_p(A^p,B^p)$。
恒等式
$$
C_{p^2}(A,B)\equiv C_p(A^p,B^p)
+pC_p(A,B)(A^p+B^p)^{p-1}\pmod{p^2}
$$
给出
$$
\mathcal F_{\rm rad}(A,B)=A+B-pH+
p^2\{dz_0^{p-1}H-C_p(A,B)(A^p+B^p)^{p-1}\}
\pmod{p^3}.
\tag{1446.7}
$$
这精确保留先前 HS／PF 首修正的下一段。

## 3. 原 CM 因子的真实换基单位

先取 $g$ 的 Cartan 矩阵，令
$$
z_1=ax+by,\quad z_2=\widehat s^{\,2}bx+ay,\quad
\kappa_g=a^2-\widehat s^{\,2}b^2\in W^\times .
$$
普通线性部分准确满足
$z_2^2-\widehat s^{\,2}z_1^2=\kappa_g\mathcal V_H$。
另一陪集附加实际 $y\mapsto-y$，用同一方式定义其线性部分及 $\kappa_g$。
总有 $\kappa_g\equiv\chi(g)\pmod p$。

令 $\delta_1=g(x)-z_1,\ \delta_2=g(y)-z_2$，分别用 (1446.6) 计算。
因为 $g$ 保持 R1442 已识别的两个实际 CM 支的并，
$$
\Gamma_g=\frac{g(\mathcal V_H)}{\kappa_g\mathcal V_H}
\in R_{\rm full}^\times,\qquad
\nu_g:=\Gamma_g-1\in\mathfrak m^e.
$$
并有
$$
\boxed{
\nu_g=
\frac{2(z_2\delta_2-\widehat s^{\,2}z_1\delta_1)
+\delta_2^2-\widehat s^{\,2}\delta_1^2}
{\kappa_g\mathcal V_H}
\pmod{\mathfrak m^{3e}}.
}
\tag{1446.8}
$$
右边是唯一的整商类：其整性由实际 divisor 稳定性先行支付；乘 $\mathcal V_H$ 在 associated graded 中准确提高二阶，所以分子模 $\mathfrak m^{3e+2}$ 唯一确定整商模 $\mathfrak m^{3e}$。不能把各个表面分母分别解释为可随意去除的新极。

## 4. 原整正规化子特征生成元

作有限 Reynolds 平均
$$
\mathcal V_N=
\frac1{|\widetilde N|}
\sum_{g\in\widetilde N}\chi(g)^{-1}g(\mathcal V_H).
\tag{1446.9}
$$
群阶是 $W$ 单位；这是原整环的实际有限和。每个 summand 都被 $\mathcal V_H$ 整除，且其商模 $\mathfrak m^e$ 为 $1$。所以
$$
\boxed{
\mathcal V_N=\mathcal V_H U_N,\qquad
U_N=\frac1{|\widetilde N|}\sum_g
\frac{\kappa_g}{\chi(g)}\Gamma_g
\in1+\mathfrak m^e .
}
\tag{1446.10}
$$
特别，平均没有改变原水平或垂直 divisor。

按 $h g$ 重标有限和，得到严格等式
$$
h(\mathcal V_N)=\chi(h)\mathcal V_N
\qquad(h\in\widetilde N).
\tag{1446.11}
$$
这一步不依赖各 Teichmüller 矩阵普通乘积的闭性。
因原 framing 与 level 作用交换，$\mathcal V_N$ 与 $\mathcal V_H$ 具有同一 framing 权 $2$，$U_N$ 权为零。

这里还得到所需的有限计算式。记
$$
t_g=\kappa_g/\chi(g)-1\in pW.
$$
则
$$
U_N-1=\frac1{|\widetilde N|}\sum_g
(t_g+\nu_g+t_g\nu_g).
\tag{1446.12}
$$
用 (1446.8) 保到 $\mathfrak m^{3e}$ 即足够。
静态 $t_g$ 的首个 $p$ 位和 $t_g\nu_g$ 都保留；
$\log U_N$ 也不是各 $\log\Gamma_g$ 的平均。

## 5. 同一 Weil 根消去跨分支 character

令 $\zeta_p=e_p(P,Q)$，沿原 R1200 的固定槽序取
$$
c_1=\frac1{p-1}\sum_{a\in\mathbf F_p^\times}
\widehat a^{-1}(\zeta_p^a-1).
\tag{1446.13}
$$
这是已登记对偶挠点札记 IG.17 的实际有限系数。
对 $\zeta_p\mapsto\zeta_p^d$ 直接重标，精确得到
$$
g(c_1)=\widehat{\det g}\,c_1.
\tag{1446.14}
$$
有限和的首估值为 $v_p(c_1)=1/(p-1)$；
并且 $c_1^{p-1}/p\in\mathbf Z_p^\times$。
因此在选定一个 Weil 分支、扩大所需未分歧 $W$ 后，
$$
\gamma_{1,\mathfrak c}:=\frac{c_1}{\varpi^{p+1}}\in W^\times .
\tag{1446.15}
$$
这来自实际方程及其剩余根。指数是 $p+1$。
$\gamma_{1,\mathfrak c}$ 在每个分支是未分歧常数，但不同分支的这些常数按 (1446.14) 运输；它不是满 level 群固定的一个全局常数。

现在定义同一全分支上的亚纯函数
$$
\boxed{
\mathcal X_N=
\left(\frac{\varpi^{p-1}\mathcal V_N}{c_1}\right)^6.
}
\tag{1446.16}
$$
由 (1446.3)、(1446.11)、(1446.14)，$\mathcal X_N$ 严格为 $\widetilde N$ 不变量。
原剩余 CM $\mu_3$ 作用是实际 framing 的相应子群，固定 $\varpi$，在 $x,y$ 上权为 $1$。
此时 $\mathcal V_N$ 权为 $2$，$c_1$ 权为 $p+1\equiv0\pmod3$，所以 (1446.16) 也严格为该 $\mu_3$ 不变量。
这里保留的是原几何 $\mu_3$，不把算术 $\sigma$ 对 $\varpi$ 的作用混入。

固定用于原 $x_{D,\xi}$ 标准化的分支 $\mathfrak c_\star$，保留 R1442 的 $\eta_\xi$，取真正的 $W$ 常数
$$
\eta_{\star,\xi}=(\eta_\xi\gamma_{1,\mathfrak c_\star})^6.
$$
则在该支
$$
\eta_{\star,\xi}\mathcal X_N
=\left(\eta_\xi\frac{\mathcal V_N}{\varpi^2}\right)^6
\longmapsto x_{D,\xi}.
\tag{1446.17}
$$
在别的 Weil 分支使用同一个 $\eta_{\star,\xi}$ 和实际 (1446.16)。
由于不变量已经在全分支上定义，不能再逐支任意重设 $\gamma_1$。

原 tame quotient 上，$\eta_{\star,\xi}\mathcal X_N$ 因而是原尾 $x_{D,\xi}$ 的实际亚纯 lift。它的 divisor 与 R1442 的原 line 一致；本篇只在该支持尾及节点的完成邻域作此断言，不声称它是整个模曲线的一个全局有理坐标。

## 6. 同一 line 的新 tail、node 与 centre 框架

仍记 $a_1=2,\ a_\zeta=a_{\zeta^2}=-1$。
在分支 $\mathfrak c$ 上，定义原 line 的 full 拉回框架
$$
e_D^N=
\varpi^{-12ma_\xi}
(\eta_{\star,\xi}\mathcal X_N)^{-ma_\xi}
=
\eta_{\star,\xi}^{-ma_\xi}
\gamma_{1,\mathfrak c}^{\,6ma_\xi}
\mathcal V_N^{-6ma_\xi}.
\tag{1446.18}
$$
由 (1446.16) 这是原正规化子与 $\mu_3$ 下的实际不变框架，
并沿 R1442 已付的粗 Cartier line 下降。
在标准分支上，它与原框架的比准确为
$$
e_D^N/e_D=U_N^{-6ma_\xi}.
\tag{1446.19}
$$
所以本篇给的是同一个线丛的实际整零上链换框，不另造 divisor。

在 R1442 的实际节点
$$
\varpi=xw,\quad y=xv,\quad
\mathcal V_H=x^2K_a,\quad K_a=v^2-\widehat{-3}\in\mathcal O_{\rm node}^{\times},
$$
保留原 $e_N=x^{-12ma_\xi}$、$e_I=G(b_{\rm lift})^{-2}$。
两条真实接口变成
$$
\frac{e_D^N}{e_N}
=
\eta_{\star,\xi}^{-ma_\xi}
\gamma_{1,\mathfrak c}^{\,6ma_\xi}
(K_aU_N)^{-6ma_\xi},
\qquad
\frac{e_N}{e_I}=x^{-12ma_\xi}G(b_{\rm lift})^2 .
\tag{1446.20}
$$
第一式是整个节点上的单位。在标准分支，其常数部分就是 R1442 的 $\eta_\xi^{-6ma_\xi}$。
无穷斜率节点换 $x,y$，完全相同。

也可以把整节点框架一并换为 $e_D^N$，使 tail–node 过渡为 $1$，另一条过渡相应乘上 (1446.20) 的第一式。两条必须同时运输；不能用这一换框删去 centre–node 项。

## 7. 完整节点留数为何只读二次对数

原 fixed-$P$ 札记使用
$$
a=m^2,\qquad e_0=m(p+1)=e/2,\qquad
M'=a+2e_0+1,\qquad M_{\rm raw}=2M'=2m^2+2e+2 .
\tag{1446.21}
$$
此处 $e_0$ 没有换成其它局部模型的指数。

在上述真实 full 节点，$\mathfrak m\mathcal O_{\rm node}=(x)$。
若 $f\in(x^L)$，原完整整 dualizing 微分写成
$H(x,w)\,dw/w$，则对所有 $j\ge1$，
$$
v_\varpi\operatorname{Res}\left(\frac{f^j}{j}\Omega\right)
\ge Lj-e\,v_p(j).
\tag{1446.22}
$$
证明是展开完整整系数：$x^L$ 迫 $x$ 指数至少为 $L$，留数要求 $x,w$ 指数相同，每对由 $xw=\varpi$ 贡献一个 $\varpi$；系数与额外 $\varpi$ 幂只提高估值。没有截掉 $\Omega$ 的未知高 normal，也不假设它只含一个 Laurent 单项。

对 $U_N-1\in\mathfrak m^e$，取 $L=e$。
当 $j\ge3$ 时 $j-v_p(j)\ge3$，且
$$
3e>M_{\rm raw}.
$$
故该实际单位对当前完整节点读数的贡献只须取
$$
\boxed{
\log U_N\equiv
(U_N-1)-\frac12(U_N-1)^2
}
\tag{1446.23}
$$
并按 (1446.12) 保留所有静态 $t_g$ 和交叉项。
(1446.8) 的 $\mathfrak m^{3e}$ 误差也全部超出窗口。

(1446.23) 是原合法相对覆盖或共同 annulus 上的留数精度结论，不声称含 $1/j$ 的每项都是全节点正则函数。先由整单位作实际换框，再在原 $1+I$ 重叠上取有限 log；其中 tail 侧 $w$ 可逆，$x=\varpi/w$ 使这些单位确为 $1+p(\cdots)$。centre 侧是 $x$ 可逆，不能由此断言 $U_N\in1+p\mathcal O$；该接口仍须先运输原相对平凡化。非 $1+I$ 的静态框架仍按原模 $\pi_0^m$ 平凡化一起运输。

所有 level pull–push 仍作用于完整 Picard／$H^1$ 类；若同时运输微分，其完整 Jacobian 和实际 $g^*\Omega$ 也保持。此有限输入没有令原 $\Omega$ 首 $p$ 位为零，没有把 $p e_{V_m}e_N$ 与整个 $E_m$ 混同，也没有把只在一块上的 Q-only 消去推广到全 Čech 类。

## 8. 已付范围与后继

新付的实质是 (1446.9–20)：原 CM divisor 有一个真正的正规化子特征生成元，用实际 Weil $c_1$ 后得到全分支上的不变粗尾 lift 和两个明确的 line 接口。其整单位可由 (1446.6)、(1446.8)、(1446.12)、(1446.23) 在当前窗口内有限计算。

尚未求值的是这些实际输入与原 centre／SS 补偿及整 $\Omega$ 在 fixed-$P$ 总类中的收缩。原纯返回 $\Psi_T-\text{reference}$ 的补偿、低 $p$ digits、全部 inactive 分量和真正 $I/pI$ 共同根继续保留；本篇不将一个局部不变 frame 等同于全局纯 cuspidal lift。

### 来源与纸核

- [R1442](R1442-original-integral-CM-branches-tail-node-line-frame.md)，特别 (CMF.4–4b)、(CMF.8–13)：原整 CM 两线、标准源高阶单位、实际 full 节点、粗 Cartier twister 和两个接口。
- R1021 §§1–4、R1195 §§2、7：同一 raw level/framing 作用、全部 Weil 分支及原 full-six quotient；不把 radial 模 $p$ 线性作用冒认成 raw 全线性作用。
- Honda source 札记（commit 848772ed461d166ca5a6d02ddbf0bd379a5b0ea1），HS.10–20：实际挠点对数收敛、全部高项及有限群律。
- 对偶挠点／有界 Cartier character 札记（commit 79f8c1314d429c9b7ea93153368c8bdbd7ac4e20），IG.15–19：原 Weil 槽序、$c_1$ 及其精确角色和未分歧 $\gamma_1$。
- 原 raw Cartier/node 源注（commit 88873df1ec28b988c99b0623652bca6c710ded87），RN.2、RN.5–8：raw 齐次非消失、实际 Edixhoven–Parent 节点及完整 log 分母界。
- 原 fixed-$P$ 下一 $p$ 札记（commit b38bceac718a5156a9b4a63dfdb42c532df105e6）：同一 $M'$、全类上先投影再除 $p$ 和原相对 Picard 复形。
- O2 已独核 (1446.6–7) 的 Taylor 截止和符号，以及给定实际节点后的 (1446.22–23)；O2 另独核 (1446.9–20) 的群投影、真实 character、六次幂及跨 Weil 分支量词；特别保留原 level 群固定 $\varpi$、framing 与 level 的两侧作用交换。
