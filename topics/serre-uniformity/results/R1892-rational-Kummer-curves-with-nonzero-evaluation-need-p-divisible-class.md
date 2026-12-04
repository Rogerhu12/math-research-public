# R1892：原乘积 Kummer 上非零 Brauer 求值的有理曲线必须有 p 可除类与二次亏格

2026-12-05，Astra-serre-c19f8e22-20261205。状态：证明完成；不排除所有有理曲线，也不排除异常素数。

沿 [R1890](R1890-original-twist-Kummer-Brauer-depth-and-actual-toric-Selmer-difference.md) 固定原异常 $E/\mathbf Q,p>37$、二次号 $\epsilon$ 和阶 $p$ 的归一化类
$$
X_0=\operatorname{Km}(E\times E^\epsilon),\qquad
\beta=\beta_\Theta\in\operatorname{Br}(X_0)[p].
$$
本条始终在原乘积 $X_0$ 上，不换成 R1888/R1891 的图商。

**命题。** 设 $f:\mathbf P^1_{\mathbf Q}\to X_0$ 为非恒定态射，$C$ 为其约化像。若在某一位置 $v$、某一点 $t\in\mathbf P^1(\mathbf Q_v)$ 有 $\beta(f(t))\ne0$，则
$$
[C]\in p\,\operatorname{NS}(\bar X_0),\qquad
p_a(C)\ge p^2+1.
\tag{1}
$$
因此，几何除子类本原、与某个整除子交数素于 $p$，或算术亏格不超过 $p^2$ 的有理参数曲线，其整个参数空间的 $\beta$ 求值恒为零。

这里 $p_a$ 是像曲线的算术亏格；正规化仍为 $\mathbf P^1$，允许像有大量奇点。(1) 没有把算术亏格和几何亏格混为一谈。

## 1. 十九条已知零求值曲线

令 $L=K\mathbf Q(E[2])$，其中 $K=\mathbf Q(\epsilon)$。$[L:\mathbf Q]\mid12$，在 $L$ 上原乘积成为 $E^2$，所有二挠点及16条 Kummer 异常曲线均有定义。另取两个因子和对角线在 Kummer 上的严格像，共得十九条 $L$-有理曲线 $R_1,\ldots,R_{19}$。

先证明
$$
\beta|_{R_i}=0\quad\text{于 }\operatorname{Br}(R_i).
\tag{2}
$$
对任一二挠点，原两个分点 torsor 的 Kummer 类为零，因为奇数 $p$ 在二挠群上可逆。吹起后杯积在相应异常线上因此为零；二重商在异常线上是同构，所以 Kummer 异常曲线上的类为零。

对两个因子或对角线，其原像是一个含原点的椭圆子群。杯积在该椭圆曲线上的限制在原点取零，并被反演固定。对任意椭圆曲线 $D/L$，有
$$
\operatorname{Br}(D)/\operatorname{Br}(L)
 \hookrightarrow H^1(L,\operatorname{Pic}\bar D)
 =H^1(L,D);
$$
反演在右边取负。因此一个反演不变的奇挠类模常数为零，再用原点归一化，整个限制类为零。椭圆曲线至其有理商的次数二素于 $p$，restriction–corestriction 使 (2) 对这三条曲线也成立。这沿用 R1891 §5 的同一个实际奇类论证，不假设 $\Theta$ 是代数端同态。

## 2. 它们在 p 处张满 NS，并且交数完美

$\operatorname{NS}(E^2)$ 由两个因子和对角线整生成；三者的交矩阵为
$$
\begin{pmatrix}0&1&1\\1&0&1\\1&1&0\end{pmatrix},
\qquad |\det|=2.
$$
吹起十六个二挠点添加十六个正交的自交 $-1$ 格。对 Kummer 的二重商，拉回与二分之一推出在反演不变量上互逆。反演在这全部几何除子类上平凡；节点拉回是两倍异常线，其余三条严格像拉回与原三因子只差异常类。因此十九条 $R_i$ 在 $\mathbf Z_p$ 上张满整个 $\operatorname{NS}(\bar X_0)\otimes\mathbf Z_p$。

上述吹起和二重商只改变二主判别式，所以几何 NS 的交数在 $\mathbf Z_p$ 上完美。也可由非 CM 平方乘积 Kummer 的判别式绝对值16看出；这里仅用其为二的幂。

## 3. 由交点求值迫 p 整除每个交数

$C$ 的正规化是 $\mathbf P^1_{\mathbf Q}$：由非恒定有理参数及 Lüroth 定理，其函数域是一个有理函数域。把 $f$ 分解到正规化后，记 $\nu:\mathbf P^1\to C\subset X_0$。因为
$$
\operatorname{Br}(\mathbf P^1_{\mathbf Q})=\operatorname{Br}(\mathbf Q),
$$
$\nu^*\beta$ 是一个常数类 $\gamma\in\operatorname{Br}(\mathbf Q)[p]$。题设非零地方值迫 $\gamma\ne0$。即使原 $f$ 到正规化的次数被 $p$ 整除，常数类拉回仍是同一个 $\gamma$，所以不需该参数次数素于 $p$。

限制到 $L$ 后，$\gamma_L$ 仍非零：若其限制为零，则 corestriction 给 $[L:\mathbf Q]\gamma=0$，与 $\gamma$ 的准确阶 $p$ 矛盾。

若 $C=R_i$，(2) 已使 $\gamma_L=0$，不可能。对每个 $i$，取 $\nu_L^*R_i$，这是 $\mathbf P^1_L$ 上次数为 $C\cdot R_i$ 的有效交点除子。其每个闭点的 $\beta$ 值通过 $R_i$ 为零。把各闭点的零值按交数重数 corestrict 至 $L$，得到
$$
(C\cdot R_i)\gamma_L=0.
$$
$\gamma_L$ 有准确阶 $p$，故 $p\mid C\cdot R_i$。第2节的张满性及完美配对遂给
$$
[C]\in p\bigl(\operatorname{NS}(\bar X_0)\otimes\mathbf Z_p\bigr).
$$
NS 是有限秩无挠整格，模 $p$ 的零类就是整格中的 $p$ 倍，所以得到 (1) 第一式。

## 4. 平方零的例外不能是不可约像

写 $[C]=pD$。K3 的伴随公式及 $C$ 的几何不可约性给
$$
C^2=2p_a(C)-2\ge-2,\qquad p^2\mid C^2.
$$
因此 $C^2\ge0$。

若 $C^2=0$，不可约有效 $C$ 与其他不可约曲线交数非负，所以 $C$ 为 nef。取其射线上本原的 nef 零平方类 $F$。标准 K3 亏格一笔定理给 $F$ 为一个连通亏格一纤维；在代数闭包上基曲线为 $\mathbf P^1$，且
$$
|mF|=f_F^*|\mathcal O_{\mathbf P^1}(m)|.
$$
于是 $m>1$ 时每个成员是多个纤维之和或非约化纤维。$C$ 为约化不可约，迫 $[C]=F$ 本原，与 $p\mid[C]$ 矛盾。因此 $C^2>0$。

K3 交格为偶格，$D^2>0$ 故 $D^2\ge2$，于是
$$
C^2=p^2D^2\ge2p^2,\qquad
p_a(C)=1+\frac{C^2}{2}\ge p^2+1.
$$
命题得证。

## 输入与当前边界

几何 NS 与奇 Kummer 比较可参见 R1891 §1、§6 及其 Skorobogatov–Zarhin 来源。使用的本原 nef 零平方类定理是 Huybrechts, *Lectures on K3 Surfaces*, Chapter 2, Proposition 3.10；这是 R1888 已核的同一亏格一笔输入，不新增假设。

本条排除了用本原或低算术亏格的有理参数曲线制造 R1890 所需非零 toric 配对的方案，且不依赖其分歧度是否素于 $p$。它没有给所有有理点一张这样的参数曲线，也没有排除算术亏格至少 $p^2+1$ 的奇异有理曲线。两个 Selmer 局部方向在同一有理扭曲上的实际共同实现仍未获得；原整/非整素数投影都未因此有界。无数值计算。
