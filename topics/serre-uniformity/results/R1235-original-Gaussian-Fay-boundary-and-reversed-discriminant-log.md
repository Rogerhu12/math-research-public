# R1235：原 Gaussian Fay 高边界是有限判别式 logarithm 的反序原函数

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

**已证明。** 令 $p>37$，$p\equiv3\pmod4$，$m=(p-1)/2$。对 [R1231 (FC.1)–(FC.3)](R1231-original-Gaussian-mixed-Fay-regularization-and-finite-carry.md) 的同一个核、整提升、两个实际 gauge $\eta,\eta'$ 与 $B,\ell,\widehat B,I,S_{\rm reg}$，置 $Z=\eta^2,Z'=\eta'^2$ 于剩余域。存在由原 Gaussian 判别式有限流明确给出的多项式 $b\in Z\mathbf F_p[Z]$，使得
$$
\widehat B\equiv b(Z)-b(Z'),\qquad
 S_{\rm reg}-I\equiv4\bigl((Z^{m+1}-b(Z))-(Z'^{m+1}-b(Z'))\bigr)\pmod p.
\tag{DL.1}
$$
这里 $b$ 次数恰为 $m$，最高系数为 $-a_{\rm G}/6$。这次读取包含 [R1228 (FB.5)](R1228-original-Gaussian-complete-Fay-high-boundary.md) 的整个低指数卷积；它也给同一 $B_{\rm lo}$ 单独的表达式。原实际共同纤维仍须由整个 good-mask 判定。

## 1. 准对角上的权二初项和原极

在原短模型 $y^2=x^3+ax+b_{\rm E}$ 上，沿用 R1116 (1116.39)、(1116.41)–(1116.43) 的 $K_w=e^{wTU}\sigma(T+U)/(\sigma(T)\sigma(U))$ 与原 Ramanujan 导子
$$
\Theta=(4wa+6b_{\rm E})\partial_a+(6wb_{\rm E}-4a^2/3)\partial_{b_{\rm E}}+(w^2+a/3)\partial_w.
$$
令 $F_n=[T^{n+1}U^n]K_w$。沿原核的唯一负层 $T^{-1}+U^{-1}$，有 $F_{-1}=1$。$U^0$ 列的标准核是 $\zeta(T)=T^{-1}+O(T^3)$，乘 gauge 后该列是 $\zeta(T)+wT$，故 $F_0=w$。准确有 $\partial_wF_n=F_{n-1}$，包括 $n=0$。这正是与 R1116 §9.1 的 $v\ge4$ 行不同的首项。

对 $n\ge0$ 在原热式 (1116.41) 中取 $[T^{n+1}U^n]$，在特征零得到
$$
(n+1)(n+2)F_{n+1}
=\partial F_n+(2+2n)wF_n+(a/3-w^2)\partial_wF_n=\Theta F_n.
$$
这里 $\partial=6b_{\rm E}\partial_a-4a^2\partial_{b_{\rm E}}/3$，最后一步用 $F_n$ 的权 $2+2n$。于是若 $|_0$ 表示限制到 $(a,b_{\rm E},w)=(a_{\rm G},0,0)$，则
$$
[T^{n+1}U^n]K=\frac{(\Theta^n w)|_0}{n!(n+1)!}.
\tag{DL.2}
$$

在 $B=[T^{p+1}U^p](\cosh(\eta TU)-\cosh(\eta'TU))K$ 中，偶指数 $h=p+1$ 恰乘 $U^{-1}$，给 $\ell=(\eta^{p+1}-\eta'^{p+1})/(p+1)!$。$h>p+1$ 不贡献。其余仅 $h=2,4,\ldots,p-1$，分别给 $n=p-h$，故 $1\le n\le p-2$。先在特征零减去 $\ell$，再由 (DL.2) 得整量的准确和
$$
\widehat B=\sum_{\substack{2\le h\le p-1\\h\;\mathrm{even}}}
 \frac{\eta^h-\eta'^h}{h!}
 \frac{(\Theta^{p-h}w)|_0}{(p-h)!(p-h+1)!}.
\tag{DL.3}
$$
每个阶乘的指标均小于 $p$；$\Theta$ 在 $p$ 处整。这直接证明该和整，并且完整保留原 sigma 指数的所有低乘积。只有原极项使用 $h=p+1$，没有把整提升的 $\eta^{p+1}$ 先换成 $\eta^2$。

令 $w_0(u)$ 为原初值的有限 Taylor 流，系数为 $(\Theta^nw)|_0/n!$，只读 $n<p$。由 Wilson，偶 $h$ 满足 $(p-h+1)!(h-2)!=-1\bmod p$。定义
$$
\Phi(X)=\sum_{k=1}^m\frac{X^{2k}}{2k(2k-1)}.
$$
故 (DL.3) 给
$$
\boxed{\quad \widehat B=-[u^p]w_0(u)\{\Phi(\eta u)-\Phi(\eta'u)\}\pmod p.\quad}
\tag{DL.4}
$$
这里把 $w_0$ 作为次数小于 $p$ 的代表多项式作普通系数乘法；因 $\Phi$ 从二次开始，本式只读 $w_0$ 至 $u^{p-2}$。另有 $\Phi''=(1-X^{p-1})/(1-X^2)$，其中右端是有限几何和。

## 2. 同一判别式有限 logarithm 全部取代低卷积

令 $(a_0(u),b_0(u),w_0(u))$ 为同一原有限解，定义
$$
D_0(u)=\frac{4a_0(u)^3+27b_0(u)^2}{4a_{\rm G}^3}\in\mathbf F_p[u]/(u^p).
$$
$D_0(0)=1$。$a_0$ 偶而 $b_0,w_0$ 奇，所以 $D_0-1$ 从 $u^2$ 开始。直接对判别式用 $\Theta$，$6b_{\rm E}$ 与 $-4a^2/3$ 的交叉项抵消，得到 $\Theta(4a^3+27b_{\rm E}^2)=12w(4a^3+27b_{\rm E}^2)$。Taylor 只需 $p-1$ 阶，故
$$
D_0'=12w_0D_0\pmod{u^{p-1}}.
$$
定义 $L(x)=\sum_{r=1}^m L_rx^r$ 为唯一的次数至多 $m$ 的多项式，使
$$
L(u^2)=\sum_{j=1}^{m}\frac{(-1)^{j-1}}{j}(D_0(u)-1)^j\pmod{u^p}.
\tag{DL.5}
$$
所有分母为单位，$(D_0-1)^{m+1}$ 的阶至少 $p+1$。逐项求导至 $u^{p-2}$ 给 $(L(u^2))'=12w_0\bmod u^{p-1}$。特别 $1\le k\le m$ 时
$$
 [u^{p-2k}]w_0=\frac{p+1-2k}{12}L_{m+1-k}.
\tag{DL.6}
$$
(DL.4) 的每个 $Z^k$ 系数因而是 $L_{m+1-k}/(24k)$：此处用 $p+1-2k=-(2k-1)\bmod p$ 消去已证单位 $2k-1$。所以
$$
\boxed{\quad b(Z)=\frac1{24}\sum_{k=1}^{m}\frac{L_{m+1-k}}{k}Z^k,
\qquad b'(Z)=\frac1{24}Z^mL(1/Z),\qquad b(0)=0 .\quad}
\tag{DL.7}
$$
$L$ 无常数，故右侧导数为次数至多 $m-1$ 的多项式。在次数至多 $m<p$ 的范围内常数与导数唯一决定 $b$。原初值给 $[u]w_0=a_{\rm G}/3$，因此 $L_1=2a_{\rm G}$，$b_m=2a_{\rm G}/(24m)=-a_{\rm G}/6\ne0$。在 R1161 (1161.12)–(1161.13) 的固定 Legendre 坐标中，$D_0=\mathcal E_4^3-\mathcal E_6^2=(1-w^2)f^{12}$ 且 $\xi=\vartheta^2u/2=P/(a_\nu f)$；初值与分母 $4a_{\rm G}^3$ 正好消去同权齐次因子。故 (DL.5) 亦使用同一个 $P,V$，保 R1154 (1154.76) 的最高 forcing。

## 3. 原两个边界、实际两根及全部 mask

将 (DL.4)–(DL.7) 与 R1228 (FB.5) 比较，给原低核边界的准确公式
$$
 B_{\rm lo}=b(Z)-b(Z')-2\beta\sum_{\substack{3\le s\le p-2\\s\;\mathrm{odd}}}
 \frac{d_s}{s(s^2-1)}+\frac{a_{\rm G}(Z-Z')}{12\beta^2}\pmod p.
\tag{DL.8}
$$
这包括 principal $s=m$；$d_s$ 与 $\beta=-\delta$ 均是原定义。R1231 (FC.10) 的实际整化 $S_{\rm reg}=S+4\ell$ 仍给 (DL.1)，因为 $\eta^{p+1}=Z^{m+1}$；这个恒等式不需要两 fine gauge 属于 $\mathbf F_p$。

按 R1135 §§10–11 的原同源、标记和两种 twist 运输，$Z,Z'\in\mathbf F_p$。若 $Z\ne Z'$，则 $Z^{m+1}=Z'^{m+1}$ 当且仅当 $Z'=-Z$。事实上单个零根不能与非零根有相同范数；两根非零时 $Z^{m+1}=\chi(Z)Z$，其中 $\chi$ 为二次角色。等式迫两角色异号且 $Z'=-Z$，反之 $\chi(-1)=-1$。在实际分裂节点 $Z,Z'=S/2\pm\sqrt d$ 这恰为 $S=0$。即使 $S\ne0$，范数差单项的非零也不能代替 (DL.1) 整个右端的非零。

R1179 (CD.15) 的高 forced 行、(CD.16) 的低偶出现因子 $1-B_{p+1-2R}^{p-1}$ 以及 principal 差的缺席均原样保留；此处没有对 $I=\sum\mathfrak c_sd_s$ 或 $S_{\rm reg}$ 添设消失条件。actual good 的联合纤维排除及全局 Serre 目标尚未支付。

来源为 [R1116 §9](R1116-original-Gaussian-forced-tangents-and-Kronecker-band.md)、[R1154 §15](R1154-original-Gaussian-first-profile-and-joint-finite-Gauss-moments.md)、[R1161 §5](R1161-original-Gaussian-all-row-Bol-Legendre-transport.md)、[R1179 §§14–15](R1179-original-Gaussian-CM-norm-and-middle-Tate-moments.md)、[R1228](R1228-original-Gaussian-complete-Fay-high-boundary.md)、[R1231](R1231-original-Gaussian-mixed-Fay-regularization-and-finite-carry.md) 及 [R1135 (1135.35)–(1135.40)](R1135-original-Gaussian-low-row-fiber-constraint.md)。本篇全为纸面推导，没有数学程序执行。

root对照原R1116.41–43与R1161.12–13核v=2的F−1/F0、阶乘递推、Wilson负号、有限log合法精度、b导数及Legendre判别式比例；所有pole/低卷积/实际两twist均保，未赋I或Sreg零。纸面无数学程序。
