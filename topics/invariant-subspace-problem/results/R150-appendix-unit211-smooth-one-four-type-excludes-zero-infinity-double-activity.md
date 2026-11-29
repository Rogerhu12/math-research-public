# unit211 的光滑 (1,4) 型：双活动参数不能为 0 或无穷远

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。
日期：2026-11-29（UTC）。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明；没有数学执行。** 在当前原 U-atlas 的真实支撑 $2A+B+C+Z$ 上，若活动十个二次乘积秩为九，且唯一二次曲面光滑、真实五次像曲线的类型为 $(1,4)$（允许交换两个 ruling），则
$$
\boxed{A\notin\{0,\infty\}.}
$$
这里不要求 $A$ 是投影分歧点，因此这不是已刊的 $A$ 分歧整支排除的改写。结论只针对上述几何类型；不声称任意非平坦增厚中已构造一个新的普通单位，也不排其它 quadric 类型的 $A=0,\infty$。

## 1. 真实四坐标与准确原始来源

沿用
[R150 原 U-atlas](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，完整 blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21，的同一活动空间
$$
E_g=\operatorname{span}\{v(A),v'(A),v(B),v(C)\}.
$$
固定 $K$ 非退化，活动四线性系是
$$
W=\{K(e,v(s)):e\in E_g\}\subset H^0(\mathbb P^1,\mathcal O(5)).
\tag{1}
$$
当前原图已付无基点、非退化以及到真实次数五像曲线的双有理性，准确来源为
[全部左核与有限零点支撑](R150-appendix-unit211-global-bidegree-nine-six-and-all-kernel-finite-zero-support.md)，blob ac97bf50bfa4477633098ea31c2e4bbc44620897。

特别，以下两式始终是 (1) 中真实且线性独立的两个元素：
$$
k_A(s)=K(v(A),v(s)),\qquad
\dot k_A(s)=K(v'(A),v(s)).
\tag{2}
$$
独立性来自原 value/jet 两列独立及 $K$ 可逆，和投影是否在 $A$ 分歧没有关系。无穷远时 $v'(A)$ 指原局部参数导数。

原始两式的最大公因子分类已经刊于
[真实 value/first-jet 的三次公因子仅在零与无穷远](R150-appendix-physical-tangent-cubic-gcd-only-zero-and-infinity.md)，完整 blob 0be375984428982354531efb1a5f1c3abac6592b。下节把这里需要的两式和 gcd 完整写出，故不需要重算该分类。

## 2. A=0、∞ 的公因子准确为三次

用齐次参数 $[X:Y]$，原曲线列为
$$
v(X,Y)=(Y^5,XY^4,X^2Y^3,X^3Y^2,X^4Y,X^5)^{\mathsf T}.
$$
当 $A=0$，取局部参数 $X/Y$。固定原核逐行给
$$
k_0=X^4(5Y-X),
$$
$$
\dot k_0=X^3(-32Y^2+5XY-X^2).
\tag{3}
$$
两个二次余因子
$$
X(5Y-X),\qquad -32Y^2+5XY-X^2
$$
互素：第一式的两个根 $X=0$ 和 $X=5Y$ 上，第二式分别为 $-32Y^2$ 和 $-32Y^2$，均非零。故
$$
\gcd(k_0,\dot k_0)=X^3.
\tag{4}
$$

当 $A=\infty$，使用局部列
$$
h^5v(1/h)=(h^5,h^4,h^3,h^2,h,1)^{\mathsf T}.
$$
因此原 value/jet polars 为
$$
k_\infty=-Y^4(X+Y),\qquad
\dot k_\infty=5Y^3(X^2+XY+Y^2).
\tag{5}
$$
$Y(X+Y)$ 与 $X^2+XY+Y^2$ 互素：在 $Y=0$ 及 $X=-Y$ 处，第二式分别为 $X^2$ 和 $Y^2$。所以
$$
\gcd(k_\infty,\dot k_\infty)=Y^3.
\tag{6}
$$
这两项 gcd 都是整个射影直线上的精确三次公因子，不是仅数仿射根，也没有遗漏无穷远根。

## 3. (1,4) 型的任意两独立超平面截面没有三次 gcd

设真实五次曲线位于一个光滑二次曲面 $Q\simeq\mathbb P^1\times\mathbb P^1$，类型为 $(1,4)$。其算术亏格为零；原积分曲线的正规化是 $\mathbb P^1$，故该曲线本身光滑。两个 ruling 在正规化上的次数为一和四。

因此适当改变四个超平面坐标后，(1) 的整个四维空间准确写为
$$
W=\langle Xg_0,Yg_0,Xg_1,Yg_1\rangle,
\tag{7}
$$
其中 $g_0,g_1$ 为线性独立、没有共同根的两个齐次四次式。式 (7) 直接来自 Segre 的四个原双次数 $(1,1)$ 截面；它不扩大原四维线性系。

取任意两个独立元素
$$
F=l_0g_0+l_1g_1,\qquad
G=m_0g_0+m_1g_1,
\tag{8}
$$
其中 $l_i,m_i$ 均为一次齐次式。令
$$
\Delta=l_0m_1-l_1m_0.
$$

若 $\Delta\ne0$，则
$$
m_1F-l_1G=\Delta g_0,\qquad
-m_0F+l_0G=\Delta g_1.
\tag{9}
$$
在 $\mathbb C[X,Y]$ 这个 UFD 中，$g_0,g_1$ 互素，所以 $F,G$ 的任何公因子都整除 $\Delta$。因 $\Delta$ 是二次式，
$$
\deg\gcd(F,G)\le2.
\tag{10}
$$

若 $\Delta=0$，将第一行 $(l_0,l_1)$ 的最大公因子提出，写成 $f(p_0,p_1)$，其中 $p_0,p_1$ 为互素齐次式。第二行与第一行在分式域上成比例；由 $p_0,p_1$ 互素，第二行必为 $h(p_0,p_1)$，仍是普通多项式行。

原行的所有项次数为一，所以只有两个可能：

- 若 $p_0,p_1$ 的公共次数为一，则 $f,h$ 都是常数，故 $F,G$ 成比例，和已设独立矛盾。
- 若该次数为零，则 $(p_0,p_1)$ 是非零常数行，$f,h$ 是独立的一次式。置
  $G_4=p_0g_0+p_1g_1$，它为非零四次式。此时
  $F=fG_4,G=hG_4$，而 $f,h$ 互素，于是
  $$
  \deg\gcd(F,G)=4.
  \tag{11}
  $$

零项或某个 $l_i,m_i$ 恒零也包含在这项 UFD 分解中。因此得到完整结论：
$$
\boxed{
F,G\in W\text{ 独立}
\ \Longrightarrow\
\deg\gcd(F,G)\le2\quad\text{或}\quad\deg\gcd(F,G)=4.
}
\tag{12}
$$
精确三次 gcd 不可能。

## 4. 回到原双活动点

将 (12) 用于原真实两式 (2)。它们在 $A=0$ 或 $\infty$ 独立，且由 (4)、(6) 具有精确三次 gcd，直接矛盾。

因此在当前原物理图中，
$$
\boxed{
C_4\text{ 位于光滑 quadric 且型为 }(1,4)
\quad\Longrightarrow\quad A\ne0,\infty.
}
\tag{13}
$$
这个结论没有施加 $q'(A)\parallel q(A)$，所以也覆盖该类型中 $A$ 浸入的原来未排位置。原完整 $P/N$ 与均值仍保留；本证明只用了它们已经支付的真实无基点五次图及该图中的原 value/jet 线性系，没有构造自由 Gram 替代。

(13) 是准确的几何类型排除。它不把两种几何型之间的非平坦特化自动当成相对束分解，也不宣称已为所有增厚参数环构造型 $(1,4)$ 的普通单位。其它几何型和全部尚未排除的原临界分支继续保留。

没有执行数学程序，没有重新运行既刊 gcd 分类、二十列、常数域或任何冻结尾。
