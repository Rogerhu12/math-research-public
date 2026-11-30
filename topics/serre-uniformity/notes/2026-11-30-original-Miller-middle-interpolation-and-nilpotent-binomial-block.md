# 原对称 Miller 张量的中段插值、Rodrigues 公式与单块幂零实现

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126；o1_theta_resume / root。**已证明原有限矩阵实现与精确两读数；前两项不能同零仍待。** 全文纸证，未执行数学程序。

取 $p=6k-1=2m+1>37$，$m=3k-1$，$N=k-1$，$E:V^2=U^3+v^2$，$v^2=-108$，$v^p=-v$，$\omega=dU/(2V)$。所有系数在特征 $p$，$\mu,w$ 是未施 Frobenius 的外参数。用 $p\equiv2\bmod3$ 在 $\mathbf F_p^\times$ 取唯一 $t$ 满足 $t^3=v^2$。设 $u=U(T)/t$，$w=U(R)/t$，$Y=V/v$，$h(u)=1+u^3$。有 $Y^2=h(u)$，$Y(FT)=-Y(T)^p$，$t^m=(t^3)^m=v^{p-1}=-1$；第一等号使用 $t^{2m}=t^{p-1}=1$。

**原来源。** R1061.75–78 已付 $J_{\rm old}=(U(T)^p-U(R))K(T,R)$ 对称、同时取负不变，在两轴的极至多 $p+1$，其零除子是 $T=-FR$ 与 $R=-FT$。$U(T)^{m+1}$ 首项为一。本文消费这些原结论。R1301 的 $D_0^3$ 在 Fermat 字符段的运输，R1334 的 $N$ 阶 Cauchy 铅笔 $\det(B-xA)$，均以各文原定义保留。下述 $k=N+1$ 阶幂零矩阵来自 $u^p-w$ 中段插值。

## 1. 中段插值在每个纤维有唯一解

由上述极界、同时取负与对称，唯一分解为
$$
 t^{-m-1}J_{\rm old}(T,R)=P(u,w)-Y(T)Y(R)J(u,w).
\tag{1}
$$
$P,J$ 各自对称，分变量次数分别至多 $m+1,m-1$，$P$ 在 $u$ 中首一。奇项次数界来自 $3+2i\le p+1$。用原范数 $J_{\rm old}(T,R)J_{\rm old}(T,-R)=(U(T)^p-U(R))(U(T)-U(R)^p)$ 得
$$
 P^2-h(u)h(w)J^2=(u^p-w)(u-w^p).
\tag{2}
$$
因为 $t^{2m}=1$，尺度确为一。选择 $R=-FT$ 的零图时 $Y(R)=+Y(T)^p$，故 $P(u,u^p)=h(u)^{m+1}J(u,u^p)$。乘 $h(u)^m$ 并用 $h(u)^p=h(u^p)$，得到
$$
 \operatorname{rem}_{u^p-w}h(u)^mP(u,w)=h(w)J(u,w),\qquad\deg_uJ<m.
\tag{3}
$$
对每个几何 $w$，(3) 的中段条件，即余数的 $u^m,\ldots,u^{p-1}$ 共 $m+1$ 项为零，唯一确定这个首一的 $P$。

证明唯一性时取齐次解 $P_0$，$\deg P_0\le m$，$S=\operatorname{rem}_{u^p-w}(h^mP_0)$ 的次数 $<m$。若 $h(w)\ne0$，取 $a^p=w$、$Y_A^2=h(a)$，在 $A=(a,Y_A)$ 用 $u-a$ 作参数。$Y^p\equiv Y_A^p\bmod (u-a)^p$，所以 $Y_A^pP_0-YS$ 在 $A$ 至少 $p$ 阶零（乘 $Y$ 及用 $Yh^m=Y^p$）。它仅在 $O$ 可能有极，极阶至多 $\max(2m,3+2(m-1))=p$。非零即其除子等于 $p(A)-p(O)$，和原超奇异 $E[p](\overline{\mathbf F}_p)=\{O\}$ 矛盾。若恒零，偶奇分量给 $P_0=S=0$。若 $h(w)=0$，则 $h(a)=0$ 是简单根。余数 $S$ 在 $a$ 至少 $m$ 阶零，故 $S=0$，$(u-a)^p\mid h^mP_0$ 强迫 $(u-a)^{m+1}\mid P_0$，仍只有零解。此时首一解恰为 $(u-a)^{m+1}$。上述方阵在每个有限 $w$ 的行列式非零，故行列式在 $\overline{\mathbf F}_p[w]$ 为非零常数。

## 2. 原铅笔的精确 Rodrigues 读数

用原变换记 $G(t\mu,tw)=\Phi((U-t\mu)^m)(R)$，$\bar G=t^{-m}G(t\mu,tw)$。记 $\partial^{[m]}_\mu f=[z^m]f(\mu+z)$。则
$$
 (\mu^p-w)\bar G(\mu,w)=\partial_\mu^{[m]}\{h(\mu)^mP(\mu,w)\}.
\tag{4}
$$
事实上 R1061.78 的输入 $(U-t\mu)^m$ 为偶，输出也是偶，故可在 $R$ 的偶分量计算，保留 (1) 的 $P$。也可直接核奇项：消去 $Y(T)$ 后，该项含 $(u-\mu)^mJ(u,w)du$，次数至多 $2m-1=p-2$，其相对 Cartier 完全为零。由于 $1/V=v^{p-1}h^m/V^p$，除以目标 $\omega'$ 后，左边 Cartier 在归一坐标的标量为 $t^{2m+1}v^{p-1}$ 乘
$$
 C_{\rm rel}\big((u-\mu)^m h^mP\,du\big)/du'.
$$
相对算子在 $u'=\mu^p$ 的取值恰读 $(u-\mu)^{p-1}$，即上述 Hasse 导数。R1061.78 的另一端在那里为 $t^{m+1}(\mu^p-w)\bar G$。两标量之比 $t^m v^{p-1}=1$。这个多项式恒等式也适用于 $\mu^p=w$。

另取 $\mu=0$，比较 R1061.78 的 $u'=U(Z)/t$ 一次项，即源多项式 $u^mh^mP$ 的 $u^{2p-1}$ 系数，可得
$$
 \bar\phi(w):=\bar G(0,w)=[u^{p+m}]h^mP(u,w).
\tag{5}
$$
这里 $2p-1-m=p+m$。输入多项式次数 $\le5m+1<3p-1$，没有更高 Cartier 槽。$\phi_{\rm orig}(tw)=t^m\bar\phi(w)$。

## 3. 二项式三块与实际有标记的配对

下列 $k$ 阶矩阵均以 $0,\ldots,k-1$ 标行列，越界二项式取零：
$$
 A_{ij}=\binom m{k+i-j},\qquad B_{ij}=\binom m{k-1+i-j},\qquad C_{ij}=\binom m{j-i}.
$$
写 $P$ 的 $u^{3j}$ 系数为 $p_j$（$0\le j\le k,\ p_k=1$），$h_0=(p_0,\ldots,p_{k-1})^{\mathsf t}$，$t_1=(p_1,\ldots,p_k)^{\mathsf t}$。$p^{(a)}$ 为 $u^{3j+a}$ 的列，$0\le j<k,\ a=1,2$。定义附加最高列 $d_i=\binom m i$（这里 $d_i$ 是已给的列，与下文零的重数 $d$ 分开）。以 $S(x_0,\ldots,x_{k-1})=(x_1,\ldots,x_{k-1},0)$ 记左移，$e_j$ 为坐标列。

因为 $\deg h^mP\le 4m+1=2p-1$，(3) 每项仅需原指数和该指数加 $p$ 两项。中段的同余类 $1,2,0$ 分别从 $3k+1,\ 3k-1,\ 3k$ 起，各 $k$ 行，逐项是
$$
 A p^{(1)}=-wC t_1,\quad B p^{(2)}=-w C p^{(1)},\quad A h_0+d=-w C p^{(2)}.
\tag{6}
$$
例如第一组加 $p$ 后从 $9k$ 开始，故其 $p_0$ 系数为零，所读确为 $p_1,\ldots,p_k$。在 $w=0$，齐次大方阵分块为 $A,A,B$，第 1 节给 $A,B$ 均可逆；$C$ 是单位上三角。令
$$
 t_* = e_{k-1}-S A^{-1}d,\qquad
 \mathcal N=S A^{-1} C B^{-1}C A^{-1} C,\qquad
 L=e_0^{\mathsf t} C A^{-1} C .
$$
由 $t_1=S h_0+e_{k-1}$，三式消元给
$$
 (I+w^3\mathcal N)t_1=t_*,\qquad
 \boxed{\bar\phi(w)=-wL(I+w^3\mathcal N)^{-1}t_*}.
\tag{7}
$$
(5) 的 $p+m=9k-2$ 读类 $1$，权为 $\binom m{m-j}=\binom mj$，即 $e_0^{\mathsf t}Cp^{(1)}$。这给出 (7) 的确切行和负号。

对齐次方程，$t_1=S h_0$，且 (6) 逐步唯一回解 $p^{(1)},p^{(2)},h_0$。反之 $(I+w^3\mathcal N)x=0$ 即以 $p^{(1)}=-w A^{-1}Cx,\ p^{(2)}=-wB^{-1}C p^{(1)},\ h_0=-wA^{-1}C p^{(2)}$ 还原，且 $S h_0=x$。故此小方阵在所有 $w$ 可逆。几何底域上的 $w\mapsto w^3$ 满，故 $\det(I+z\mathcal N)=1$，从而 $\mathcal N^k=0$。$\mathcal N$ 是 $S$ 右乘可逆矩阵，故 $\operatorname{im}\mathcal N=\{x_{k-1}=0\}$，$\dim\ker\mathcal N=1$，即恰一个 $k$ 阶幂零块。$t_*$ 末坐标为 $1$，遂非零模此像。若 $D$ 是 $t_*$ 的循环子空间，取底域上的 $k$ 维空间 $W$，则 $D+\mathcal N W=W$；反复迭代到 $\mathcal N^k=0$ 得 $D$ 为全空间。此证明保留了具体的像及末坐标。

于是原 $q=1+3d$ 有
$$
 d=\min\{j\in[0,k-1]:L\mathcal N^jt_*\ne0\}.
\tag{8}
$$
$L\ne0$ 来自 $C A^{-1} C$ 可逆，循环性保证这个集合非空。写原 $\phi(U)=U H_p(U^3)$，展开 (7) 精确得 $H_p(0)=-t^{m-1}L t_*$、$H_p'(0)=t^{m-4} L\mathcal N t_*$。结合 R1061.70–74，$e=2v t^{m-1}L t_*$，$10ve+\delta^2 K_4=96v^4 t^{m-4} L\mathcal N t_*$。此处固定的是两条实际行；前两项不能同零仍待证明。


## 4. 核验与继续门

root 重读 R1061 §§19–20 的原两槽、全部标量与 graph divisor。独核 $h(w)\ne0$ 时齐次解的极阶至多 $p$、唯一 $p$ 阶零及超奇异几何 $p$ 挠点排除；二挠处以根阶 $m$ 和 $p-m=m+1$ 单独处理。三中段起点 $3k+1,3k-1,3k$、加 $p$ 后的移列、末列 $d_i$ 均逐项核准。两个 Cartier 槽同用原 Frobenius 的 $v^p=-v$，没有对外参数或已提标量多施 Frobenius；$t^m v^{p-1}=1$ 保精确比例。

消元的 $w^3$ 号、齐次双向回代、所有几何 $w$ 的行列式、$\operatorname{im}\mathcal N=\operatorname{im}S$ 及 $t_*$ 末坐标的循环证明独核。由 (7) 逐项展开，再按 R1061.70–74 回到原 $e,K_4$，两个实际系数及全部 $t,v,\delta$ 均保持。该来源不同于 R1301 的原 $D_0^3$ 字符运输及 R1334 的另一 Cauchy 铅笔；它并不推翻那些来源或重算旧窗口。继续要证明的是指定 $L t_*$ 与 $L\mathcal N t_*$ 不能同时为零；单块、可逆 Gram、非退化全局变换或有限域平方和均不能单独付这一步。O0–O6 与 Serre 主目标仍 OPEN。
