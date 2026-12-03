# 固定乘积 Kummer 曲面的 Brauer 群与原通常 Tate–Shafarevich 群

**已证明。** 写 $a=137$、$b=219$、$E_d:y^2=x^3-d^2x$、$A=E_a\times E_b$，并记 $X=\operatorname{Kum}(A)$。令 $G=G_{\mathbf Q}$。则
$$
 \operatorname{Br}(\bar X)^G=(\mathbf Z/2)^2,\qquad
 \#(\operatorname{Br}(X)/\operatorname{Br}_0(X))\le16,\qquad
 4(\operatorname{Br}(X)/\operatorname{Br}_0(X))=0 .
$$
记 $B(A)$ 为 $\operatorname{Br}(A)/\operatorname{Br}_0(A)$ 在所有 $\operatorname{Br}(A_{\mathbf Q_v})/\operatorname{Br}_0(A_{\mathbf Q_v})$ 中像为零的子群，$\{\mathrm{odd}\}$ 为奇阶子群。两个坐标投影给出
$$
 B(A)\{\mathrm{odd}\}\simeq
  (\Sha(E_a/\mathbf Q)\oplus\Sha(E_b/\mathbf Q))\{\mathrm{odd}\}.
$$
这些类全部在 $\operatorname{Br}_1(A)/\operatorname{Br}_0(A)$，且 $[-1]^*$ 在其上为 $-1$。因此对固定 Kummer 曲面的计算没有给出两个原通常群的奇素数上界。

## 几何和代数 Brauer 群

对任意素数 $p$ 和任意 $m\ge1$，选 $q\in\{3,73,137\}$ 且 $q\ne p$。曲线 $E_1$ 在 $q$ 好约化，故其 $p^m$ 挠表示在 $q$ 不分歧。两曲线为它的二次扭曲，其扭曲特征之积在 $q$ 分歧。因而某个 $q$ 惯性元在 $E_a[p^m]$ 与 $E_b[p^m]$ 上作用为相反的标量 $\pm1$，在
$\operatorname{Hom}(E_a[p^m],E_b[p^m])$ 及每个 $G$-稳定商上为 $-1$。
Skorobogatov–Zarhin 的命题 1.3、3.3 给出
$$
 \operatorname{Br}(\bar X)[p^m]\simeq
 \operatorname{Hom}(E_a[p^m],E_b[p^m])/
         \big(\operatorname{Hom}(\bar E_a,\bar E_b)/p^m\big).
$$
每个 $G$-不变元被 2 杀。两曲线的全部 2 挠点有理，所以模 2 的 Hom 是四维平凡模。几何同态格为自由秩二的 $\mathbf Z[i]$ 模；其模 2 映射单射，因为杀掉 $E_a[2]$ 的同态经 $[2]$ 因子化。故几何 Brauer 群的 2 挠恰为二维，且全为 $G$-不变元。这证明第一式，也给出相同的 $\operatorname{Br}(\bar A)^G$。

记 $\chi$ 为 $\mathbf Q(\sqrt{ab})$ 的二次特征，$\eta$ 为 $\mathbf Q(i)$ 的二次特征。取通常扭曲同构 $\phi:E_a\to E_b$，则 $\phi^\sigma=\chi(\sigma)\phi$。几何同态格在基 $\phi,\phi[i]$ 上是 $\mathbf Z(\chi)\oplus\mathbf Z(\chi\eta)$。两个特征均非平凡。对任意非平凡二次特征 $\epsilon$，从 $\ker\epsilon$ 到 $\mathbf Z$ 的连续同态为零，所以膨胀限制给
$$H^1(\mathbf Q,\mathbf Z(\epsilon))=H^1(C_2,\mathbf Z(-))=\mathbf Z/2.$$
Skorobogatov–Zarhin 命题 1.4(i) 的正合列中，$\operatorname{Pic}\bar X\to\operatorname{Hom}(\bar E_a,\bar E_b)$ 的核为置换格，故其 $H^1=0$。于是 $H^1(\mathbf Q,\operatorname{Pic}\bar X)$ 嵌入 $(\mathbf Z/2)^2$。Hochschild–Serre 将 $\operatorname{Br}_1(X)/\operatorname{Br}_0(X)$ 嵌入前群，超越商嵌入上面计算的 $\operatorname{Br}(\bar X)^G$。这给出所报的阶与指数界。

## 乘积上的原通常群

$\operatorname{NS}(\bar A)$ 按两个纤维类和几何同态格分裂。限制到两坐标轴给出两个整度数；剩余部分由椭圆曲线的标准极化与 Poincaré 丛识别为几何同态格。这些操作均与 $G$ 等变。由上面的特征计算，$\operatorname{NS}(\bar A)^G$ 由两个定义在 $\mathbf Q$ 上的纤维类生成，且 $H^1(\mathbf Q,\operatorname{NS}\bar A)=(\mathbf Z/2)^2$。因此 Picard 长正合列中的边界
$$\operatorname{NS}(\bar A)^G\longrightarrow H^1(\mathbf Q,\operatorname{Pic}^0\bar A)$$
为零，而 $H^1(\mathbf Q,\operatorname{Pic}^0\bar A)\to H^1(\mathbf Q,\operatorname{Pic}\bar A)$ 在奇部为同构。这一步不需消去 $H^2(\mathbf Q,\operatorname{NS}\bar A)$。

零点给 $\operatorname{Br}(\mathbf Q)\to\operatorname{Br}(A)$ 一个收缩，对 $H^3(\mathbf Q,\mathbf G_m)\to H^3(A,\mathbf G_m)$ 同样如此。Hochschild–Serre 因此给出 $\operatorname{Br}_1(A)/\operatorname{Br}_0(A)\simeq H^1(\mathbf Q,\operatorname{Pic}\bar A)$。几何部分已排除奇阶超越商。同一计算在带零点的椭圆曲线上给
$\operatorname{Br}(E_d)/\operatorname{Br}_0(E_d)\simeq H^1(\mathbf Q,E_d)$，且此同构与局部化相容。故两坐标投影的拉回给出
$$
(\operatorname{Br}(A)/\operatorname{Br}_0(A))\{\mathrm{odd}\}\simeq
\big(H^1(\mathbf Q,E_a)\oplus H^1(\mathbf Q,E_b)\big)\{\mathrm{odd}\}.
$$
将 Brauer 类归一到原点取零。若两拉回之和局部常值，限制到两条经原点的坐标轴，各分量在同一地方都局部常值。反向由拉回直接得到。对所有地方同时应用便得到所述 $B(A)$ 与通常 $\Sha$ 的同构。$[-1]^*$ 在 $\operatorname{Pic}^0\bar A$ 上为 $-1$，故其在这一奇部上的作用也是 $-1$。□

文献：A. N. Skorobogatov、Y. G. Zarhin，*The Brauer group of Kummer surfaces and torsion of elliptic curves*, J. reine angew. Math. 666 (2012), 115–140，命题 1.3、1.4(i)、3.3。[作者全文](https://www.ma.imperial.ac.uk/~anskor/kummer.PDF)
