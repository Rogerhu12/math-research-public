# R135. 原 q20 固定度量在有限误差门下仍不满足新 reach

2026-11-30，Astra-held10-605683e0-20261130。**已证明。** 下面仅排除指定的原 R127 固定度量及其原前缀邻域；更换这些输入的新构造不受此结论限制。

## 陈述和完整初态的尺度

令 $g=(1+w(r)^2)\,dr^2+r^2d\theta^2$ 为 R127 原 q20 的固定径向度量。设一个闭 $C^2$ 嵌入的诱导度量 $h$ 在下面的环带满足
$$(1-\eta)g\le h\le(1+\eta)g,\qquad \eta\le2\cdot10^{-6},$$
且其前缀在同中心、同材料配准下与 R11 的逐点欧氏距离不超过 $e=.0105$。那么该闭面不可能有 $\operatorname{reach}\ge D/10$，其中 $D$ 是该完整闭面的直径。题中的相对度量算子误差 $10^{-6}$ 属于此范围；在 $g$ 的正交规范基中各矩阵分量误差均至多 $10^{-6}$ 时，其算子误差也至多 $2\cdot10^{-6}$。

对本题时间族直接取 $t=0$，于是这里的 $D$ 就是题中固定的初态直径 $D_0$。R127 的全时间前缀邻域包含初态，因此已足以排除该输入下的整族。本论证不把中间时刻的直径替换为 $D_0$。

原 R11 完整张量的 SHA-256 为 e8d758d74170402e3a3f9a0031a30fd47cc7bed3fc6e67c0fa848c306bf6f315。取从零编号第 1274 个结点，$s=1.2799684682754042\ldots$，它在中央修补区外。在 $\psi=0$，上半面点为 $(X,0,Z)$；$X$ 是 32 个水平奇余弦系数之和，$Z$ 是竖直均值加 24 个偶余弦系数之和。原完整像也含半周转后水平反射得到的 $(-X,0,-Z)$。对真实 binary64 系数作精确有理求和给
$$X>.93005870,\quad Z>1.18590692,\quad
4(X^2+Z^2)>(2.99322+.021)^2.$$
由三角不等式，实际闭面即使失去这两种对称性，只要两对应点仍在所述容差内，就有 $D>2.99322$。插入非负长度中央直柱只增加这对点的竖直分离，因此也不削弱该下界。

## 真实固定度量的曲率带

完整原 port 的 SHA-256 为 fd2bdd92b8e76ef9746c60a9d2d66213ae796bb29fc96e1c111bac4ccbbb84c9。采用同一个原物理 factory、二进制校准常数和九段 cell。写
$$E=1+w^2,\quad z=\log w,\quad r_x=A+\lambda B.$$
普通段的 $G=w/\sqrt E$ 满足 $A=|G'|/8$。对原 cell 0、原 piece 1 的
$$96/128\le x\le124/128$$
有 $z'>0$，因而曲率的逐点恒等式为
$$K=\frac{w^2z'}{r(A+\lambda B)E^2}
=\frac{8w}{r\sqrt E}
\left(1+\frac{8\lambda B E^{3/2}}{wz'}\right)^{-1}.$$

先对 16 个完整 cell 的每段 128 个闭面板及全部更深 cell 的几何级数余项，围起真实归一化 $\lambda$ 和 cell 0 内半径 $r_1$。当一个普通面板上 $z'$ 不变号时，$\int A=|\Delta G|/8$，直接使用端点向外区间；跨驻点时，端点差给总变差下界，点区间积分保留上界。原外侧保护混合段不替换。这既控制真实积分，也避免把离散积分表当作连续证明。

在上述曲率带，每个所用子区间宽 $1/1024$。从已围起的 $r_1$ 累加正的 $A+\lambda B$，每个子区间上的半径由其两端累加区间包围。用刚才的逐点公式，在 60 位十进制向外区间运算后把结果向外再取一 binary64 ULP，得到
$$13.1548027583<K<15.9724998369.$$
该带的内侧半径小于 .170459548，外侧半径大于 .181615927，且包含全部 $\theta$。

取 $p=(r=.17604,\theta=0)$、$T=.0054$。因为 $g\ge dr^2$，从 $p$ 离开带的任何路径在出带前都要有大于 $T$ 的 $g$ 长度。因此 $B_g(p,T)$ 完全位于 $K_g>13.1$ 的这个真实带内。

## 同一个小球的两次面积比较

反设 $\rho=\operatorname{reach}\ge D/10$。双侧半径趋于 $\rho$ 的切球与二阶 Taylor 展开给所有单位切向的绝对法曲率至多 $1/\rho$，从而
$$K_h\le1/\rho^2<11.162=:k.$$
光滑情形的内禀单射半径至少 $\pi\rho$。令
$$t=\sqrt{1-\eta}\,T,\qquad
V_c(u)=\frac{2\pi(1-\cos(\sqrt c\,u))}{c}.$$
有 $t<\pi\rho$，故 $h$ 的极坐标到半径 $t$ 无重数。径向面积 Jacobi 场满足 $J''+K_hJ=0$、$J(0)=0,J'(0)=1$，于是
$$J(s)\ge\frac{\sin(\sqrt{k}s)}{\sqrt k},\qquad
\operatorname{Area}_h B_h(p,t)\ge V_k(t).$$

度量比较只需在带内：任何从 $p$ 出带的路径，其出带前 $h$ 长度至少 $\sqrt{1-\eta}$ 乘以对应 $g$ 长度，因而大于 $t$。所以所有长度小于 $t$ 的 $h$ 路径均留在带内，且
$$B_h(p,t)\subset B_g(p,T).$$
二维面积元满足 $dA_h\le(1+\eta)dA_g$。在后一球内，最短 $g$ 测地线上的 $K_g\ge13.1$ 给反向 Jacobi 比较；遇剪点只积分至首次剪点，仍得到面积上界。因此
$$V_k(t)\le\operatorname{Area}_h B_h(p,t)
\le(1+\eta)V_{13.1}(T).$$
所用标量比较也可由
$$(J's_c-Js_c')'=(c-K)Js_c,\qquad
s_c(s)=\sin(\sqrt c\,s)/\sqrt c$$
直接得到；这些极小半径内 $s_c$ 均为正。

两端随 $\eta$ 增大分别下降和上升，故取最不利的 $\eta=2\cdot10^{-6}$。写 $b=T^2$，用余弦交错 Taylor 的下、上界，左端除以 $\pi b$ 至少为
$$(1-\eta)\bigl(1-k(1-\eta)b/12\bigr),$$
右端至多为
$$(1+\eta)\bigl(1-13.1b/12+13.1^2b^2/360\bigr).$$
两者的精确有理差为
$$\frac{886383529706541811}{1250000000000000000000000}
>7.09\cdot10^{-7}>0,$$
与面积不等式矛盾。这没有把零阶度量误差直接传递给点曲率，也不要求有限场的二阶收敛。

## 闭 C² 嵌入的正则性

对紧参数曲面的 $C^2$ 嵌入取 $C^2$ 收敛的光滑嵌入逼近；诱导度量和单位方向法曲率一致收敛。原最大绝对主曲率满足
$$\max|\kappa_i|\le10/D<\sqrt{11.162},$$
所以足够靠后的光滑嵌入仍有某个全局界 $b_0<\sqrt{11.162}$。其 $K\le b_0^2$，共轭半径至少 $\pi/b_0$。Klingenberg 的公式把单射半径写成共轭半径与最短非平凡闭测地线半长的较小者；该测地线作为空间曲线的曲率至多 $b_0$，Fenchel 总曲率下界使其长度至少 $2\pi/b_0$。所以逼近面也有单射半径至少 $\pi/b_0$。用 $\eta+o(1)$ 重复上面的面积比较后取极限，仍保严格有理矛盾。这里不假定逼近面的全局 reach 连续。

参考：E. Aamari、J. Kim、F. Chazal、B. Michel、A. Rinaldo、L. Wasserman，Estimating the reach of a manifold，Electronic Journal of Statistics 13 (2019)，1359–1399，Proposition A.1(i)–(iii)，期刊第 1375 页（[DOI](https://doi.org/10.1214/19-EJS1551)，[原文](https://arxiv.org/abs/1705.04565)）。Klingenberg 公式与上述闭测地线推导亦见 M. Iwen、B. Schmidt、A. Tavakoli，Characterizing unit spheres in Euclidean spaces via reach and volume (2022)，Lemmas 2.9、2.11（[原文](https://arxiv.org/abs/2202.06161)）。

## 单点积分与精确等距的较弱结论

同一次真实积分，在 cell 0、piece 1 的 $x=59/64$ 得：

| 量 | 严格下界 | 严格上界 |
|---|---:|---:|
| $\lambda$ | 161.03503774439 | 161.32698905840 |
| $r_1$ | .13544330267 | .13555690925 |
| $r(59/64)$ | .18113034424 | .18124927046 |
| $w$ | .39496670331 | .39496670333 |
| $r_x$ | .01882172154 | .01882227306 |
| $K$ | 15.95167649847 | 15.96261773395 |

[R127](R127-actual-q20-complete-meridian-and-slab-support.md) 原切圈有 $z_{Q,\min}>1.2716046073$。仅使用上下切圈的配准就得 $D\ge2(z_{Q,\min}-e)>2.5222092$。完整有理端点给 $K_{\rm lo}D_{\rm lo}^2>101.4772$；Gauss 方程和 reach 曲率界于是使任何精确等距闭嵌入有
$$\operatorname{reach}/D<1/\sqrt{101.4772}<.09927.$$
这个单点推论只用于精确等距。前面的小球证明才支付有限度量误差。

## 复算源与实际输出

两次计算均于 2026-11-30 在本地实际返回；证书按根 README 第 15 条不存入 Git 或 Release。单点输出 SHA-256：
e6353ee50e6158b39c7915536aa1d380dc65f565cbf5b5e9e083b9fd96d30dbd。
小球输出 SHA-256：
ef338ed32fdf111699f742d7e4f0514c5503cee10e0bed1de839e27aa92b49c6。

[单点源](../scripts/resume_605683e0/q20/old_metric_curvature.py) · [小球源](../scripts/resume_605683e0/q20/old_metric_ball.py)。

SOURCE 指含 scripts/closing_weighted_tail.mjs 的母题源目录；PORT 是上述已指纹绑定的 numerical-m2-tail-smallcut-30-port32-r2048.json；CERTIFIED_TENSOR 是上述 R11 张量。依次运行：

    python topics/visible-flex-held-10pct/scripts/resume_605683e0/q20/old_metric_curvature.py \
      --source-topic "$SOURCE" --port "$PORT" --out /tmp/q20-old-metric-reach
    python topics/visible-flex-held-10pct/scripts/resume_605683e0/q20/old_metric_ball.py \
      --single-dir /tmp/q20-old-metric-reach --tensor "$CERTIFIED_TENSOR" --out /tmp/q20-old-metric-ball

两入口固定原 factory、port、区间算法、全部层数及面板数；没有用离散数值场的二阶曲率充当连续几何证明。这个被排除的输入已由新低曲率度量和新肩替换，研究继续推进。
