# 原函数的第一次积分在三个小分母中心的取值

沿用 R1139 的固定曲线 $E:y^2=x^3+17$，$K=\mathbf Q(\omega)$，$\omega^2+\omega+1=0$，$\varpi=dx/(2y)$。在那里构造的两个坐标单位 $U_0,U_1\in K(E)^\times$ 和一个有理单位 $U\in\mathbf Q(E)^\times$ 都在原点 $O$ 取值一，并满足
$$
 M g\varpi=d\log U_0+\omega\,d\log U_1.
$$
这里 $g$ 是原始 CM 除点迹的固定有理原函数，$M\in\mathbf Q^\times$ 是固定标架因子。以下证明这次积分的三个真实中心值以及对应分裂素数处的整指数芽。

## 三类中心

令 $V$ 为 $U_0,U_1,U$ 中任意一个。其除子系数是 R1139 中 $v_b\in\mu_6$ 的一个整数坐标或其有理迹。$v_{-b}=-v_b$ 且 $v_b+v_{\omega b}+v_{\omega^2 b}=0$。比较除子后在 $O$ 归一化即得
$$
 V(-Z)=V(Z)^{-1},\qquad \prod_{j=0}^2 V([\omega^j]Z)=1.
$$
这三个单位的零极点只在本原 $\mathfrak f$-除点上，其 $17$-主分量非零。在以下各点都可直接求非零有限值。

* 对 $P\in E[2]\setminus\{O\}$，反号公式给出 $V(P)\in\{1,-1\}$。三点是 $y=0,\ x^3=-17$，在 $K$ 上共轭，因为 $17$ 在 $K$ 中素且 $x^3+17$ 在其上 Eisenstein。三个符号都属 $K$，故相同。$[\omega]$ 循环置换三点，乘积一迫使每个值都是一。
* 对 $P\in E[1-\omega]\setminus\{O\}$，有 $P=(0,\pm\sqrt{17})$ 且 $[\omega]P=P$。乘积公式给出 $V(P)^3=1$，故 $V(P)\in K$。$\operatorname{Gal}(K(\sqrt{17})/K)$ 的非平凡元素交换这两点并固定 $V(P)$。反号公式再给出 $V(P)^2=1$，故值也为一。

连同 $O$，这三类点在 Weber 商上分别是 $z=0,\infty,1$，其中 $z=17/(x^3+17)$。

## 固定复原函数与分裂处的整指数芽

在 $O$ 取零值分支，令
$$
 A(Z)=M\int_O^Z g\varpi=\log U_0(Z)+\omega\log U_1(Z).
$$
沿避开旧极点的路径走到上述任一点时，右侧两个对数的值分别在 $2\pi i\mathbf Z$ 中。所以 $A$ 的值在 $2\pi i\,\mathbf Z[\omega]$ 中。绕一个旧点的小圈给出 $2\pi i\,v_b$ 的周期，因为 $\operatorname{Res}_{P_b}(Mg\varpi)=v_b$。所有六次单位值都出现，因而这些小圈生成 $2\pi i\,\mathbf Z[\omega]$。对每个中心分别在路径中添上适当的小圈，可使同一个 $A$ 延拓到该中心时取值零。在加法参数 $w=\int\varpi$ 下，算子 $w\,d/dw$ 的零常数项逆作用于 $w g(w)$ 正是 $\int_0^w g(s)\,ds$。

取充分大的好分裂素数 $p$ 和嵌入 $K\hookrightarrow\mathbf Q_p$。在每个上述中心进入包含该点的有限局部扩域，在光滑整模型上取整参数 $\tau$。中心和旧零极除子在去掉固定有限个素数后不相交，两个归一函数有 $U_j\in 1+\tau\,\mathcal O[[\tau]]$。由于 $\omega\in\mathbf Z_p$，二项式系数 $\binom{\omega}{n}$ 对每个 $n$ 都在 $\mathbf Z_p$。因此
$$
 \mathcal V(\tau)=U_0(\tau)\sum_{n\ge0}\binom{\omega}{n}\bigl(U_1(\tau)-1\bigr)^n
 \in 1+\tau\,\mathcal O[[\tau]],\qquad d\log\mathcal V=Mg\varpi .
$$
这是同一固定微分在各个中心归一为一的实际指数芽。在 $O$，$g$ 在 $z=0$ 处为一阶零，因 $z$ 在 $O$ 的阶为六，$\mathcal V-1$ 在特征零的阶恰为七。由 CLS 的原权七公式也可直接检验首项非零。以上只给出第一次积分；第二次 Euler 积分的中心常数以及原始第四位的非消失仍待确定。

来源：Coates、Liang、Sujatha，*Tate Safarevich groups of elliptic curves with complex multiplication*（2009 年预印本，定理 2.3、式 (23)、(24)），[原文](https://arxiv.org/abs/0901.3832)。本题 [R1137](../results/R1137-four-torsion-centers-carry-the-same-original-cls-value.md) 与 [R1139](../results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md) 给出 $g$、固定单位与留数标架。
