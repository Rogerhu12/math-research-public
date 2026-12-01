# Gaussian 原反序单位、二挠平移与 canonical primitive 的精确边界

**可信度：下列恒等式与路线边界已证明；原指定 Gaussian determinant 的全素数非零仍未解决。**

日期：2026-12-01（UTC）。作者：global_route；反序系数由 o2_gaussian_resume 独立逐项核对。

本文保存一条已经完整核验、但不推出原 Gaussian determinant 非零的尝试，以免以后把反序单位误认作原来的行。全文为纸面推导，没有执行数学程序，也没有重筛任何已登记样本。R1779 的原指定非零问题仍开放。

## 1. 原指定行与反序对象

保持原 Gaussian 模型及微分
$$
 E:\ y^2=x^3+x,\qquad \omega=\frac{dx}{2y},\qquad
 p=4k+3>37,\quad m=2k+1,\quad
 \beta=\binom mk\in\mathbf F_p^\times.
$$
这里 $\beta=C_{\rm abs}(x\omega)/\omega$；它不是另一个可任意选择的框架单位。令
$$
 f(t)=\sum_{j=0}^{m}\frac{\binom mj}{4j+1}t^j,\qquad
 g(t)=f(t)^{-1},
$$
$$
 r(t)=\sum_{j=0}^{k}\binom mjt^j,\qquad
 r^*(t)=t^kr(1/t),\qquad q(t)=\frac{r(t)}{r^*(t)}.
\tag{1}
$$
所有显示分母在此有限范围内都是 $p$-单位。二项式对称给
$$
 r(t)+t^{k+1}r^*(t)=(1+t)^m,\qquad
 q(1/t)=q(t)^{-1}.
\tag{2}
$$
原已支付的 canonical-log/Cartier 读法为
$$
 \delta G_{p-5}=-120\beta^{-4}g_{k+2},\qquad
 \delta G_{p-9}=-9!\beta^{-8}
       \left(g_{k+3}+\frac25g_{k+2}\right),
$$
$$
 D=40G_{p-3}\delta G_{p-9}
       +21G_{p-7}\delta G_{p-5}
  =16\cdot9!\beta^{-11}
       \left(g_{k+3}+\frac{19}{48}g_{k+2}\right).
\tag{3}
$$
此外 $g_{k+2}=\beta q_{k+2}$、$g_{k+3}=\beta q_{k+3}$。故原问题指定的是
$$
 [t^{k+3}](1+19t/48)\,q(t),
\tag{4}
$$
不是将 $q$ 换成 $q^{-1}$ 后的表达式。式 (3) 的原归一来自 R1761 的 Cartier–Kronecker 交换式以及同一个 $f$ 的低阶 Lagrange 读数；本笔记没有重定义这个 determinant。

## 2. 反序的两个系数确为单位

记 $e_j=\binom mj$，在 $j\notin[0,m]$ 时记为零。因为 $k+d<2k+2<p$，对 $d=2,3$，由 (2) 得
$$
 q^{-1}
 =r^*(1+t)^{-m}
 +t^{k+1}(r^*)^2(1+t)^{-2m}
 +O(t^{2k+2}).
$$
在这个窗口内，$(1+t)^{-m}=(1+t)^{m+1}$、
$(1+t)^{-2m}=1+t$。置
$$
 T_d=\sum_{l=0}^k e_le_{l+d},\qquad
 Q_d=[t^{d-1}](1+t)(r^*)^2.
$$
第一项在 $t^{k+d}$ 处的系数是
$$
 \sum_{l=0}^ke_l\binom{m+1}{l+d}=T_d+T_{d-1}.
$$

反射 $l\mapsto m-d-l$ 将区间 $[0,k]$ 送到
$[k+1-d,m-d]$。两个区间之并为完整的 $[0,m-d]$，
重叠为 $[k+1-d,k]$。因此，先用完整 Vandermonde 和，再补该重叠：
$$
 2T_d=\binom{2m}{m-d}
       +\sum_{l=k+1-d}^{k}e_le_{l+d}.
$$
因为 $2m=p-1$，
$$
 \binom{2m}{m-d}+\binom{2m}{m-d+1}=0
 \quad\hbox{in }\mathbf F_p.
$$
两个重叠和合起来正是 $Q_d$，故
$$
 T_d+T_{d-1}=Q_d/2,\qquad
 [t^{k+d}]q^{-1}=\frac32Q_d.
\tag{5}
$$
现在
$$
 \frac{e_{k-1}}{\beta}=\frac{k}{k+2}=-\frac35,\qquad
 \frac{e_{k-2}}{\beta}
 =\frac{k(k-1)}{(k+2)(k+3)}=\frac7{15}.
$$
逐项代入 (5)：
$$
 \boxed{\ [t^{k+2}]q^{-1}=-\frac3{10}\beta^2,\qquad
 [t^{k+3}]q^{-1}=\frac7{50}\beta^2.\ }
\tag{6}
$$
因此原来的 $19:48$ 系数在反序对象上给
$$
 \boxed{\quad
 [t^{k+3}](1+19t/48)q^{-1}
 =\frac{17}{800}\beta^2\ne0.
 \quad}
\tag{7}
$$
这里 $p>37$ 排除了 $2,5,17$。证明没有将 $q$ 与 $q^{-1}$ 的同阶系数认同。

## 3. 反序确来自原二挠平移，但须运输 primitive

令 $T_2=(0,0)$。其真实群平移为
$$
 \tau_{T_2}(x,y)=(x^{-1},-y/x^2),\qquad
 \tau_{T_2}^*\omega=\omega.
\tag{8}
$$
因此 $t=x^{-2}$ 确变成 $t^{-1}$。

置 $R(t)=r^*(t)/\beta$。由 (1) 的系数比直接得到
$$
 4t(1+t)R'(t)+(1+3t)R(t)=1,\qquad R(0)=1.
\tag{9}
$$
在同一曲线函数域内定义两个真正有理函数
$$
 P_O=yR(x^2),\qquad
 P_T=-\frac{y}{x^2}R(x^{-2}).
\tag{10}
$$
$P_O$ 仅在 $O$ 有一个 $p$ 阶极，$P_T$ 仅在 $T_2$ 有一个 $p$ 阶极。二者均在另一点为零，且 (8) 准确交换 $P_O,P_T$。

取原点的 $v=x^{-1/2}$，选择 $y=-v^{-3}Y$、
$Y^2=1+v^4$、$Y(0)=1$，使 $\omega=dv/Y$。
式 (10) 给 $P_T=vYR(v^4)$。直接使用 (9)：
$$
 \frac{dP_T}{\omega}
 =(1+3v^4)R(v^4)+4v^4(1+v^4)R'(v^4)=1.
$$
由平移同样有
$$
 dP_O=dP_T=\omega.
\tag{11}
$$
但这不表示两者只差一个常数。由 (2) 直接算得
$$
 \boxed{\qquad P_T-P_O=-\frac1\beta(y/x)^p.\qquad}
\tag{12}
$$
这是真正的非零 $p$ 次幂补项。

若 $D_E=d/dz$ 是 $\omega$ 对偶导子，R1761 的
$D_E^{p-1}x=-\beta$ 及原点主部也给
$$
 P_O=-\beta^{-1}D_E^{p-2}x,\qquad
 P_T=-\beta^{-1}D_E^{p-2}(1/x).
\tag{13}
$$
因此 (12) 等价于
$D_E^{p-2}(x^{-1}-x)=(y/x)^p$；这并不是把两个不同展开中心的积分常数任意设成相同。

## 4. 原 canonical log 为什么不变成裸反序读数

保留 R1756、R1761 的原整 canonical-log 窗口和同一规范
$\zeta'=-x$。二挠加法式给
$$
 \zeta_T(z):=\zeta(z+T_2)-\zeta(T_2)
             =\zeta(z)+y/x.
\tag{14}
$$
此处右边用原形式展开解释；在 $O$ 附近
$$
 \zeta_T(z)=-z^3/3+O(z^7).
$$
将 (12) 代入 R1761 已支付的
$\beta z=\zeta^p-D_E^{p-2}x$，得到同一有限整窗口内的准确式
$$
 \boxed{\quad \beta z=\beta P_T+\zeta_T^p.\quad}
\tag{15}
$$
特别，原点附近的真正 canonical log 在次数 $<3p$ 的窗口中满足
$$
 z=P_T+O(z^{3p}).
\tag{16}
$$
本篇所涉及的 $G_{p+5},G_{p+9}$ 都落在这个范围。式 (15) 是已付形式窗口中的恒等式；没有声称特征零 $z,\zeta$ 是全曲线有理函数。

在 $T_2$ 附近，应把积分零点放在 $T_2$，并使用在该点正则、在另一点 $O$ 有极的 $P_O$。由 $\tau_{T_2}^*\omega=\omega$ 和零点归一，移到 $T_2$ 后再拉回 $O$ 的 canonical formal integral 仍是原来的 integral。因此其 $<3p$ 窗口拉回后仍由 $P_T$ 表示。

另一方面，(1)、(10) 给
$$
 \boxed{\qquad q(t)=-x^{-(m+1)}\,\frac{P_O}{P_T}.\qquad}
\tag{17}
$$
式 (8) 确把这个有理函数送到 $q^{-1}$。但是在 $O$ 直接读取
$q^{-1}$ 时，式 (17) 的分子、分母所含 $p$ 阶极也已交换。
若把此时的裸反序系数当作原 canonical-log 行，就省去了 (12) 的
非零 $p$ 次幂补项以及改变展开中心所需的 primitive 交换。
所以 (7) 不是 (4) 的另一个合法同值表达。

## 5. 原 Robert/除法函数的完整平移与投影

以下直接使用 R1071 的原函数，避免把它与倒数规范混用：
$$
 \psi_c(z)=\frac{\sigma(cz)}{\sigma(z)^{c^2}},
 \qquad
 \operatorname{div}\psi_c=[c]^*(O)-c^2(O).
$$
$c$ 为原奇数 regularizer，$(c,6p)=1$。原实际整数指数满足
$$
 \sum_h n_h=0,\qquad
 n_h\equiv m^{-1}\chi(h)^{-1}\pmod p,\qquad
 \kappa_\chi=c^2-\chi(c^2)\in\mathbf F_p^\times.
$$
保持同一个 full-$p$ Cartan/Weil 标记，定义
$$
 M=\prod_{v/\pm}\psi_c(P_v)^{-n_{[Nv]}},\quad
 M_T=\prod_{v/\pm}\psi_c(P_v+T_2)^{-n_{[Nv]}},\quad
 X_\chi=\prod_{v/\pm}x(P_v)^{-n_{[Nv]}}.
\tag{18}
$$
这些式子在带所需二挠标记的真实曲线上使用。常数的全部指数之和为零。

因 $cT_2=T_2$，比较除子和 $O$ 主部给
$$
 \left(\frac{\psi_c(P+T_2)}{\psi_c(P)}\right)^2
 =\psi_c(T_2)^2\frac{x(cP)}{x(P)^{c^2}}.
\tag{19}
$$
对 (19) 作 (18) 的完整加权乘积；共同常数准确消去。
重标 $v\mapsto cv$ 给 $\chi(c^2)$，原整数 lifts 的差仅乘
实际函数的 $p$ 次幂。故在真实 Kummer 商中
$$
 \boxed{\qquad 2([M_T]-[M])=-\kappa_\chi[X_\chi].\qquad}
\tag{20}
$$
原 local leading-log 读取也保这个式子：须按 R1071 §3 对完整下降产品替换权，不逐个替换有极的因子。

令 $\phi_0:E\to E_0$ 是核 $T_2$ 的归一二商、
$\phi_0^*\omega_0=\omega$。除子及原点首项给
$$
 \psi_c^{E_0}(\phi_0P)
 =\frac{\psi_c(P)\psi_c(P+T_2)}{\psi_c(T_2)}.
$$
所以原加权产品满足 $M_0=MM_T$。结合 (20)：
$$
 [M_0]=2[M]-\frac{\kappa_\chi}{2}[X_\chi].
\tag{21}
$$
这里完整保留了目标 Weil 根 $\zeta_p^2$；这正与
R1245、R1250 的归一二商/去平滑公式一致。

## 6. 在原 Gaussian 两条低角色上，真实平移没有新增单位条件

按 R1245 §2 的共同物理框，把原 Gaussian raw coarse 多项式记为
$\mathcal P(Z)$。横向 Gaussian 二商在原坐标为 $Z\mapsto-Z$。
目标 Weil 系数乘 $2^R$，故 raw 读取为
$$
 \mathcal P_0(Z)=2^R\mathcal P(-Z),\qquad \chi=\omega^R.
\tag{22}
$$
此式包括参考常数：CM 中心处二商与真实 $[1+i]$ 同构，
原 norm 标记重标 $v\mapsto(1+i)v$ 给
$\chi(N(1+i))=2^R$；augmentation 消去同构的共同首项。
变形的 centered 部分则是 R1245 已逐相位支付的式子。没有独立重标 source、Weil root 或 $\beta_0$。

在 $R=p-3$ 的角色，$\mathcal P(Z)=A+BZ$ 且
$2^R=1/4$。式 (20)–(22) 给
$$
 \operatorname{phys}_N[X_\chi]
 =\frac{7A+9BZ}{2\kappa_\chi}.
\tag{23}
$$
在 $R=p-5$ 的角色，$\mathcal P(Z)=A+BZ+CZ^2$ 且
$2^R=1/16$，相应为
$$
 \operatorname{phys}_N[X_\chi]
 =\frac{31A+33BZ+31CZ^2}{8\kappa_\chi}.
\tag{24}
$$
这些是相同原曲线、相同原角色和真实二商的 raw 行，不需要除以可能为零的 Bernoulli/circular-unit 系数。

因此，当原 CM 常数与全部相应低槽同时为零、使这两条原多项式恒零时，(23)、(24) 也自动恒零。它们没有强迫 (7) 这个裸反序系数为零。一般完整二挠标记层还有 R1250 的真实标准角色，但原单层标签及其普通 norm 不自动提供该层中额外的全局约束。

## 7. 此次尝试实际付清的范围

已付清的是：

1. 原 $19:48$ 反序行的明确单位 $17\beta^2/800$；
2. 反序确为同一 $T_2$ 平移对 (17) 的作用；
3. 原形式积分须同时交换 $P_O,P_T$，并保留
   $-(y/x)^p/\beta$；
4. 原 $\psi_c$、整数 norm 指数、$\kappa_\chi$、目标 Weil 根和
   Gaussian 二商的完整投影式 (20)–(24)。

没有证明原 $D$ 为单位，没有从 $B(e,e)\ne0$ 推出
$B(Tu,e)\ne0$，也没有把另一层标准角色的单位强行赋给原单层。
继续原指定行须提供额外的实际来源，不能再次仅用 $q(1/t)=q^{-1}(t)$。

来源：
[R1071](../results/R1071-original-p-local-cuspidal-label-polynomials.md)
§§1–7、11–15；
[R1245](../results/R1245-original-Gaussian-complete-two-isogeny-trace-and-split-node.md)
§§1–4；
[R1250](../results/R1250-original-unsmoothed-two-torsion-cross-ratio-and-standard-cusp-module.md)
§§1–4；
[R1756](../results/R1756-original-Gaussian-canonical-carry-and-three-cuspidal-Hurwitz-slots.md)；
[R1761](../results/R1761-original-Gaussian-rational-Cartier-Kronecker-moments-and-second-CM-constant.md)。
