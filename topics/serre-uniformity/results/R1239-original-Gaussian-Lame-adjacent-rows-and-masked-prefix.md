# R1239：原 Gaussian Lamé 双向邻行、中央重叠与全 mask 的半段收缩

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

**已证明。** 令 $p>37$，$p\equiv3\bmod4$，$m=(p-1)/2$。对原 Gaussian 核的全部内部相邻系数，有一个在每个 $3\le s\le p-2$ 都可逆的 $2\times2$ Lamé 方程，其行列式为 $s^2(s-1)^2+4$。实际两点差的全部这些行还可用单向求和与中央对称重叠消元，只保留下半段的严格低层 forcing。结果给出一个由 $G_{p-3}(Z-Z')$ 固定的非零端值、原 principal 差的单项读取，以及完整 actual mask 下 $I$ 的明确加权式。此端值是否与所有指定部分和条件相抵触，仍属未解决问题。

## 1. 同一 sigma 的两向 Lamé 方程

在原提升上的短模型 $y^2=x^3+a_{\rm G}x$，保持原 $x(t)=\wp(t)$、$\zeta(t)=\sigma'(t)/\sigma(t)$ 及同一标记。令
$$
 K_w(T,U)=e^{wTU}\frac{\sigma(T+U)}{\sigma(T)\sigma(U)},\qquad \zeta_w(T)=\zeta(T)+wT.
$$
在特征零有
$$
 \left((\partial_U-\zeta_w(T))^2-x(T)-2x(U)\right)K_w(T,U)=0.
\tag{LA.1}
$$
为核定规范，$K_w e^{-\zeta_w(T)U}=K_0 e^{-\zeta(T)U}$ 的 $U$-对数导数为 $h=\zeta(T+U)-\zeta(T)-\zeta(U)$。Weierstrass 加法给 $h^2=x(T+U)+x(T)+x(U)$：$h$ 是标准立方加法中的弦斜率，可取 $h=(x'(T)-x'(U))/(2(x(T)-x(U)))$，平方后得到该式。又 $\partial_Uh=-x(T+U)+x(U)$，故 $\partial_Uh+h^2=x(T)+2x(U)$。这给 (LA.1) 及交换 $T,U$ 的另一条；gauge 的符号与一阶项均未改变。

写
$$
 \bar\zeta_w(T)=\zeta_w(T)-T^{-1},\quad
 \bar x(U)=x(U)-U^{-2},\quad C_{2,w}(T)=\zeta_w(T)^2-x(T).
$$
它们的最低次数依次至少为 $1,2,0$，在 $w=0$ 时第一、三者分别至少为 $3,2$。对 $3\le s\le p-2$ 定义原 forcing
$$
 L_s(w)=[T^{p-s}U^{s-2}]
 \left(2\bar\zeta_w(T)\partial_UK_w+(2\bar x(U)-C_{2,w}(T))K_w\right),
\quad c_s(w)=[T^{p-s}U^s]K_w.
\tag{LA.2}
$$
$2\le s\le p-2$ 的 $c_s(w)$ 都是原内部列。展开 (LA.1) 后精确有
$$
 A_s c_s(w)-2(s-1)c_{s-1}(w)=L_s(w),\qquad A_s=(s-2)(s+1).
\tag{LA.3}
$$
其中 $s(s-1)c_s$ 来自二阶导数，$-2c_s$ 来自 $-2U^{-2}$，另一同层项只来自 $-2T^{-1}\partial_U$。$C_{2,w}$ 中的 $T^{-2}$ 已严格相消，没有第三条同层输入。

(LA.2) 中的每个核层总次数至多 $p-2$，且在 $w=0$ 时至多 $p-4$。在所示范围内，$p-s\ge2,s-2\ge1$，核的任何可分母主部均不能参与此 forcing：$\partial_U(T^{-1})=0$、$\partial_U(U^{-1})$ 的 $U$ 指数为 $-2$，其余两项乘 $T^{-1}$ 或 $U^{-1}$ 亦被未改变的另一坐标或所需正次幂排除。各所用单变量系数的输入也整：$\bar\zeta_w$ 的 $T$ 指数至多 $p-3$；$C_{2,w}$ 中 $\zeta_w^2$ 的 $T^{-1}$ 只把所需 $\zeta_w$ 指数增加一，最大 $p-2$，此时 Gaussian 可能出现的 Hurwitz 权仍不超过 $p-3$（$G_{p-1}=0$）。$\bar x$ 的输入权亦在同一安全范围；核在总次数 $\le p-2$ 只需权 $\le p-1$，$G_{p-1}=0$，gauge 阶乘均小于 $p$。因此 (LA.2) 可在特征零相消后逐项约化。

## 2. 一般 $p\equiv3\bmod4$ 的单位行列式

核的对称性给 $c_s(w)=c_{p-s}(w)$。在 (LA.3) 依次用 $s$ 与 $q=p+1-s$；$q$ 仍遍历 $3,\ldots,p-2$，端点 $s=3,p-2$ 互换。在余域得到
$$
 \begin{pmatrix} A_s&-2(s-1)\\2s&A_s\end{pmatrix}
 \binom{c_s(w)}{c_{s-1}(w)}=\binom{L_s(w)}{L_q(w)},
 \qquad D_s=A_s^2+4s(s-1)=(s(s-1))^2+4.
\tag{LA.4}
$$
若 $D_s=0$，则 $(s(s-1)/2)^2=-1$，与 $p\equiv3\bmod4$ 矛盾。因此所有内部相邻列均有相同的可逆读法
$$
 \binom{c_s(w)}{c_{s-1}(w)}=\frac1{D_s}
 \begin{pmatrix} A_s&2(s-1)\\-2s&A_s\end{pmatrix}
 \binom{L_s(w)}{L_q(w)}.
\tag{LA.5}
$$
未除以任何 Euler 或 Bernoulli 数。对原 $w=\eta,\eta'$ 相减，记 $\lambda_s=L_s(\eta)-L_s(\eta')$。Gaussian 未加 gauge 核的层仅有 $-1\bmod4$，故总 $p$ 层只读偶次 gauge，$c_s(\eta)-c_s(\eta')$ 即 R1179 (CD.15)–(CD.16) 的实际 $d_s$。由 (LA.3) $\lambda_s$ 亦为偶 gauge 多项式的差，而不需要两个 fine 参数同属 $\mathbf F_p$。

## 3. 用中央重叠消去全部上半 forcing

置
$$
 t_s=\frac{(s+1)!}{6\,2^{s-2}(s-1)}\quad(2\le s\le p-2),\qquad
 v_s=\frac{t_s}{A_s}\quad(3\le s\le p-2).
$$
所列量均为单位，且 $t_2=1$，$2(s-1)t_s/A_s=t_{s-1}$。因此 (LA.3) 的实际差满足
$$
 t_sd_s-t_{s-1}d_{s-1}=v_s\lambda_s.
\tag{LA.6}
$$
在 $r=m+1$，对称性使 $d_r=d_{r-1}=d_m$，(LA.3) 左边仅剩 $(A_r-2(r-1))d_m=r(r-3)d_m$。$r=1/2\bmod p$，所以
$$
 d_m=-\frac45\lambda_{m+1}.
\tag{LA.7}
$$
这是同一 principal 差的严格低层线性表达；它也与 R1237 的低 Fay 二次表达给出等式 $U_m(\eta)-U_m(\eta')=-4\kappa_p\lambda_{m+1}/5$。

从 (LA.7) 向左求和，不用任何 $q>m+1$ 的 forcing，得到
$$
 \boxed{\quad t_s d_s=-\frac45t_m\lambda_{m+1}
                  -\sum_{j=s+1}^{m}v_j\lambda_j,
                   \qquad 2\le s\le m.\quad}
\tag{LA.8}
$$
其中 $s=m$ 取空和。特别原 $U^2$ 列的 centered 差只来自二次 gauge 乘 $K$ 的 $U^0$ 列 $\zeta(T)$，给 $d_2=-G_{p-3}(Z-Z')/2$，$Z=\eta^2,Z'=\eta'^2$。故
$$
 \boxed{\quad \frac45t_m\lambda_{m+1}+\sum_{j=3}^{m}v_j\lambda_j
        =\frac{G_{p-3}}2(Z-Z').\quad}
\tag{LA.9}
$$
$G_{p-3}$ 的单位性沿 R1127/R1154 的原 Gaussian 反射。在同一 coarse component 的非对角实际点对上，右边非零；这是一条全下半段 forcing 的单位组合。

## 4. 完整 good-mask 的部分和约束及 $I$ 的准确权重

一般 $s$ 的右端记为 $-H_s$，即
$$
 H_s=\frac45t_m\lambda_{m+1}+\sum_{j=s+1}^{m}v_j\lambda_j.
$$
由 $d_s=-H_s/t_s$，两个实际点的全部 good 行相等时，R1179 (CD.15)–(CD.16) 给
$$
 \mathfrak c_s H_s=0\quad(3\le s<m,\ s\text{ 奇}),\qquad
 (1-B_{p+1-2s}^{p-1})\mathfrak c_s H_s=0\quad(2\le s<m,\ s\text{ 偶}).
\tag{LA.10}
$$
偶 $s$ 处用 $\mathfrak c_s=\mathfrak c_{p-s}$ 转置回原低偶角色 $R=s$。这些是实际观察的无反除后果；若 $\mathfrak c_s=0$，不可倒推出实际行不存在或 $H_s=0$。$H_2=G_{p-3}(Z-Z')/2$ 已由 (LA.9) 准确保持。若两个实际可观测列 $i<j$ 在同一纤维上确给 $d_i=d_j=0$，则二者间 $\sum_{r=i+1}^jv_r\lambda_r=0$；无观测的中间列不因而逐个为零。

为运输 R1231 的 $I$，按真实缺席与出现因子定义
$$
 \alpha_s=\begin{cases}
  0,&3\le s<m,\ s\ \mathrm{odd},\\
  B_{p+1-2s}^{p-1}\mathfrak c_s,&2\le s<m,\ s\ \mathrm{even},\\
  \mathfrak c_m,&s=m.
 \end{cases}
$$
全对称配对得 $I=2\sum_{s=2}^{m}\mathfrak c_sd_s=2\sum_{s=2}^{m}\alpha_sd_s$，后一式只用于上述 actual 共纤维条件。将 (LA.8) 代入并交换两个有限和，有
$$
 \boxed{\quad I=-2\sum_{j=3}^{m}v_j\lambda_j\sum_{s=2}^{j-1}\frac{\alpha_s}{t_s}
 -\frac85 t_m\lambda_{m+1}\sum_{s=2}^{m}\frac{\alpha_s}{t_s}.\quad}
\tag{LA.11}
$$
所有上半 forcing 已消去，principal 常数只在中央末项的权重中出现，低偶 Bernoulli 例外仍逐项保留。式 (LA.9) 给出的非零端值尚未与 (LA.10) 矛盾；(LA.11) 和 R1235 的 $S_{\rm reg}-I$ 均不把 $I$ 或 $S_{\rm reg}$ 设零。原两 twist、CM 同源/norm 标记及分裂节点 $Z,Z'=S/2\pm\sqrt d$ 均按 R1135 §§10–11 运输。

来源为 [R1116](R1116-original-Gaussian-forced-tangents-and-Kronecker-band.md)、[R1127](R1127-original-Gaussian-irregular-complement-and-affine-cuspidal-label.md)、[R1135](R1135-original-Gaussian-low-row-fiber-constraint.md)、[R1154](R1154-original-Gaussian-first-profile-and-joint-finite-Gauss-moments.md)、[R1179 §§14–15](R1179-original-Gaussian-CM-norm-and-middle-Tate-moments.md)、[R1231](R1231-original-Gaussian-mixed-Fay-regularization-and-finite-carry.md)、[R1235](R1235-original-Gaussian-Fay-boundary-and-reversed-discriminant-log.md) 与 [R1237](R1237-original-mixed-Fay-radial-projection-and-principal-difference.md)。本篇为纸面推导，没有数学程序执行。

root由同一Weierstrass加法直接核Lamé号和两个同层主部，逐式核余项次数/分母、转置端点、行列式、t_s递推与中央−5/4；下半求和、d2端值及mask权的换序均准确，未使用Euler/Bernoulli反除。无数学执行。
