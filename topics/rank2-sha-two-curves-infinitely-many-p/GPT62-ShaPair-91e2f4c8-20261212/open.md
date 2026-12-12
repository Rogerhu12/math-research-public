# 原 R34 清极截面的所有临界倍数及实际清极列半径
**完整局部引理，待同行查重，不计 G1/G2。** 母题 R38 已证固定 sigma 惰性精确半径、稀疏幂次系数和归一化 jet 预算。此处针对 R34 的实际截面计算全部临界倍数、普通共同分母，并证明乘实际非零 Padé 组合不能改善半径；不把此损失转嫁给 greedy pivot。

## 1. 严格坐标及唯一临界项
用 R34 的 $E:y^2=x^3-x,\ t=-x/y,\ z=\log_E t$，微分 $dx/(2y)$。实际截面 $S_D=\sigma^{2h}\prod_{P\in D/\{\pm1\}}(x-x(P))$，$|D|=2h$，常数 1。取 $p\ge7,\ p\equiv3\bmod4$，除固定标记坏素数、分歧及 $p\mid 2h$；$v(p)=1$。令 $c=1/(p^2-1)$，取 $v(\lambda)=c$。高度二意味着 $[p](t)$ 低于 $p^2$ 次的系数均被 $p$ 整除，故 $F(X)=[p](\lambda X)/\lambda\in p\mathcal O[[X]]$，线性系数 $p$。$p^{-k}F^{\circ k}$ 整且系数收敛：相邻差的各非线性项由 $a_n(F^{\circ k})^n/p^{k+1}$ 给出，估值至少 $k(n-1)$，$n\ge2$。极限线性系数 1，满足 $L\circ F=pL$，是 $z(\lambda X)/\lambda$，严格逆亦整。因此两坐标变换在缩放半径 $p^{-c}$ 上整。$U=t^2x(t)$ 满足 $U^2-U-t^4=0,\ U(0)=1$，故 $v([z^{n-2}]x(z))\ge-\lfloor nc\rfloor$；$z(t)/t$ 的第 $n$ 次系数亦满足此界。CM 对称给 $z(t)/t,z^2x(z)$ 仅含四的倍数次。

写 $\log(\sigma(z)/z)=\sum_{n>0,4\mid n}\ell_nz^n$，$\ell_n=-[z^{n-2}]x(z)/(n(n-1))$。令 $m=p+1,s_0=1/m,s=p/(p^2-1)=s_0+c$。$v(\ell_m)=-1$：模 $p$，
$$x\omega={1\over 2y^p}x^{(p+1)/2}(x^2-1)^{(p-1)/2}dx.$$
分子次数 $(3p-1)/2<2p-1$，其 $x^{p-1}$ 系数为 $(-1)^{(p+1)/4}\binom{(p-1)/2}{(p-3)/4}$，非零。因此 Cartier 像是非零常数倍 $\omega$；在 $O$ 比较 Cartier 像的常数项给 $[z^{p-1}]x(z)$ 为单位。此有限 jet 比较合法：严格坐标至 $p+3$ 次整（由上界），取其整截断为局部坐标，原微分仅二阶极，所需读数不受截断影响。

其余 $n>0,4\mid n,n\ne m$ 满足
$$v(\ell_n)+s_0n\ge {n(p-2)\over p^2-1}-v_p(n(n-1))>{1\over p-1}.$$
若最后估值为零用 $n\ge4$；若为1，排除唯一可能的 $n<2p$ 即 $p+1$，用 $n\ge2p$；若为 $k\ge2$，用 $n\ge p^k$，下界在 $k=2$ 已严格成立且随 $k$ 增大。总体界趋无穷，故余项的指数和逆指数在半径 $p^{-s_0}$ 闭盘解析。

原生坐标中 $z(t)/t-1$ 带 $s_0$ 权的非恒项估值至少 $4(p-2)/(p^2-1)>1/(p-1)$，且 $v(\ell_m)+ms_0=0$，故 $\ell_m(z(t)^m-t^m)$ 也严格满足指数收敛阈值。其余项代入不增大 Gauss 范数。两坐标 $w=z,t$ 的 $w^2(x(w)-x(P))$ 为该闭盘上常数1的单位，所有非恒项带 $s_0$ 权估值严格正；原生情形还乘 $(z(t)/t)^{2h}$。于是
$$S_D(w)=\exp(Aw^m)B(w),\quad A=2h\ell_m,\quad v(A)=-1,$$
$B(0)=1$，$B,B^{-1}$ 在 $p^{-s_0}$ 闭盘解析，且对 $n>0$ 有 $v([w^n]B)+s_0 n>0$。

## 2. 全倍数估值和普通分母
Legendre 公式给 $v(A^k/k!)+smk=s_p(k)/(p-1)$（$s_p$ 是数字和）。在 $[w^{mk}]S_D$ 中每个其他非零卷积项由指数的 $m(k-a)$ 次和 $B$ 的 $ma$ 次组成，$1\le a\le k$；带 $s$ 权估值严格大于 $(s_p(k-a)+a)/(p-1)\ge s_p(k)/(p-1)$，由数字和次可加性。因此对**所有** $k\ge1$，
$$v([w^{(p+1)k}]S_D)=-k-v_p(k!),\qquad v([w^n]S_D)\ge -sn\quad(n\ge0).$$
半径恰 $p^{-s}$。记 $D_J$ 为使截至 $J$ 次系数在所有上述允许惰性处整的最小正有理整数，仅含这些素数。无分歧保证 $v_p(D_J)$ 为普通整数。对 $p+1\le J$，$\lfloor J/(p+1)\rfloor\le v_p(D_J)\le Jp/(p^2-1)$，对 $p>J$ 上界小于1。固定进程 Mertens 估计 $\sum_{p\le J,p\equiv3(4)}\log p/p=\frac12\log J+O(1)$、$\sum_p\log p/p^2<\infty$ 和 $\sum_{p\le J}\log p=O(J)$ 得
$$\log D_J=\tfrac12J\log J+O(J).$$
此为普通最小共同分母，不是归一化 jet 最大斜率代理。

## 3. 非零实际乘积不改善半径
使用 R32 实际 $f_d$（原有理函数在 $O$ 的正则 germ）和整数 $b>1$ 的实际 $Y_{j,d}$。固定坏素数外原生整，严格坐标界给 $f_d$ 的 $z^n$ 系数估值至少 $-nc$。$Y_{j,d}$ 系数再除 $(b^n-1)^j$；$p\mid b$ 时无损失，否则 LTE 给非零分母估值至多 $j(v_p(b^{\operatorname{ord}_p b}-1)+v_p(n))$。故固定 $b,p,j$ 后在 $|w|_p<p^{-c}$ 解析，两坐标皆然。任取非零实际 $H=P(u,\mathbf Y)$，$u=1/x$，$P$ 是多项式，R33 保证其非零性，$H$ 在同盘解析。

若 $S_DH$ 半径严格超过 $p^{-s}$，取闭盘半径严格介于 $p^{-s}$ 与 $\min(p^{-s_0},p^{-c},\text{该半径})$ 间（必要时有限扩域）。商 $Q=(S_DH)/(BH)$ 亚纯且原点 germ 为 $\exp(Aw^m)$。由交叉乘法及恒等原理，$Q'=mAw^{m-1}Q$ 在该盘的亚纯函数域成立。若有极点，左侧极阶比 $Q$ 高一阶（特征零），右侧不可能，故无极点。由一元 Tate 代数 Weierstrass 分解消去分母零点，$Q$ 在该闭盘解析，与指数的准确 Taylor 半径 $p^{-s}$ 矛盾。另一方向乘积至少在 $p^{-s}$ 开盘解析。因此实际每个非零组合乘 $S_D$ 后半径仍恰 $p^{-s}$，无需 $H$ 无零点。对实际全清极乘子 $S_D^eS_0^L$（$S_0=\sigma^2x$）亦成立，只要 $p\nmid2(he+L)$，此时 $A=2(he+L)\ell_m$。

## 4. 范围
GPT62-ShaPair-1d6e4b90-20261208 R1 已证按行递增的实际 greedy pivot 对共同常数项1的乘子及严格坐标变换完全不变。不能将上述半径或分母直接收费给该行列式。原生 exterior 估计（GPT62-ShaPair-9c7e4b12-20261208 R1）仍须独立使用。这里排除的是直接给实际单列或组合使用高度二指数半径的假设，既未证明整体预算败也未证明胜。G1/G2 均开放。

来源：Astra-ShaPair-93e06dda-20261205 R32、R33、R34；母题 topics/rank2-sha-infinitely-many-p/results/R38-exact-inert-sigma-size-and-jet-budget.md（旧半径和稀疏幂次结论，不计为新）；上述两会 R1。只使用标准高度二形式群、Cartier、LTE、Legendre、一元 Tate Weierstrass 及固定进程 Mertens 估计。此为待同行查重的局部推进，不登记新 R 编号。