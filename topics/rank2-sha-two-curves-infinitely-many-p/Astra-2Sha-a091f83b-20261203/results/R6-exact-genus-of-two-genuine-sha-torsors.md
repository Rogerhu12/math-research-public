# 两个通常 Tate–Shafarevich 挠子的乘积上光滑除子的最小亏格

**已证明。** 设 $a=137$、$b=219$、$E_d:y^2=x^3-d^2x$。任取 $\xi_i\in\Sha(E_i/\mathbf Q)$，令其精确阶为 $n_i\ge3$，$i=a,b$。以 $T_i$ 表示相应的光滑射影属一挠子，置 $T=T_a\times T_b$。在 $T$ 上，定义在 $\mathbf Q$ 上且同时支配两因子的光滑几何整 Cartier 除子，其最小亏格恰为
$$
                              1+n_a n_b.
$$
若一条光滑射影几何整曲线 $Y/\mathbf Q$ 仅给出两个非常值态射 $f_i:Y\to T_i$，则仍有
$$
 n_a\mid \deg f_b,\qquad n_b\mid \deg f_a,\qquad
 \operatorname{lcm}(n_a,n_b)\mid(2g(Y)-2),\qquad g(Y)\ge2.
$$
特别是当两阶相等且均为奇数 $n$ 时，任意这样的 $Y$ 均有 $g(Y)\ge n+1$。光滑嵌入除子的二次下界依赖于嵌入条件。

## 光滑嵌入与可达性

设 $A=E_a\times E_b$。有 $\operatorname{Hom}_{\mathbf Q}(E_a,E_b)=0$。例如在 $q=137$ 处，$E_b$ 好约化，而 $E_a$ 的奇素数 $p\ne137$ 的 Tate 表示是一个不分歧表示乘以分歧二次特征。因此惯性群含有在两条表示上作用为相反标量的元素，排除了非零有理同态，也排除反向同态。

选择几何原点后有 $\bar T\simeq\bar A$，改变原点只作用平移，在 Néron–Severi 群上平凡。乘积的 Néron–Severi 群分解为两个纤维类与几何同态格，上述无有理同态给 $\operatorname{NS}(\bar T)^G=\mathbf Z^2$，其中 $G=G_{\mathbf Q}$。对题设除子 $D$，令 $r_i$ 为 $\mathcal O(D)$ 在与 $\bar T_i$ 平行的几何纤维上的度数。由于混合的 Néron–Severi 分量为零，存在唯一的一对同构类 $L_i\in\operatorname{Pic}^{r_i}(\bar T_i)$ 满足
$$\mathcal O(D)_{\bar{\mathbf Q}}\simeq L_a\boxtimes L_b.$$
具体地，除去具有所给纤维度数的两拉回线丛后，剩余丛属于
$\operatorname{Pic}^0\bar T=\operatorname{Pic}^0\bar T_a\times\operatorname{Pic}^0\bar T_b$。外积在同构类上单射，可限制到两个几何纤维检验。
外积与 $G$ 作用相容，唯一性遂使各 $[L_i]$ 分别为 $G$-不变元。$\operatorname{Pic}^{r_i}(T_i)$ 作为 $E_i$-挠子的类为 $r_i\xi_i$，故 $n_i\mid r_i$。两投影均非常值给 $r_i>0$，故 $r_i\ge n_i$。由于 $K_T$ 平凡且 $D^2=2r_a r_b$，伴随公式给 $g(D)=1+r_a r_b$。

反之 $\operatorname{Pic}^{n_i}(T_i)(\mathbf Q)$ 非空。其有理类的线丛下降障碍属于 $\operatorname{Br}(\mathbf Q)$；每个地方有 $T_i(\mathbf Q_v)\ne\varnothing$，故每个局部障碍均为零。Brauer–Hasse–Noether 单射给出真正定义在 $\mathbf Q$ 上的度 $n_i$ 线丛。它们在几何属一曲线上很充足，因 $n_i\ge3$。它们的外积很充足，Bertini 定理及 $\mathbf Q$ 为无限域给出线性系的光滑几何整有理成员。两个纤维交数均为正，因此该成员同时支配两因子，并达到所报下界。

## 一般共同覆盖

考虑
$$ f_{a*}f_b^*:\operatorname{Pic}^1(T_b)\longrightarrow\operatorname{Pic}^{\deg f_b}(T_a). $$
这些是 Picard 簇之间在 $\mathbf Q$ 上定义的拉回和范数。其在连通群上的同态 $E_b\to E_a$ 为零，因此几何上为常值。像点在 $\mathbf Q$ 上有理，故 $n_a\mid\deg f_b$。交换指标得另一整除。推前 $Y$ 的典范线丛，给出各 $T_i$ 上度 $2g(Y)-2$ 的有理类。非恒定映射排除亏格零；若亏格一，两个范数映射会使 $\operatorname{Jac}(Y)$ 同时同源于这两个互不同源的有理椭圆曲线，也不可能。□

若在某个 $p$ 两条原通常主部都含有非零可除部分，则对每个 $p^m\ge3$，均存在两阶同为 $p^m$ 的这类处处局部可解挠子，其乘积内上述最小光滑除子亏格恰为 $1+p^{2m}$。这个结论不提供任何独立的亏格上界，尚不能排除两主部同时为正可除余秩。
