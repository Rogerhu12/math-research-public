# R1076 原厚循环的算术三杯、循环 Prym 与真实局部读数

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-28。以下是同一原循环的完整有限层等式，主目标的跨素数非零仍未完成。

固定 R859/R880/R883 原几何三映射 $A,B,F:X=X_0(10404)\to E=E_0$；此处 $B$ 总是施 Frobenius **之前**的轴。每条映射在原 cusp 取 $O$。实际 Artin 嵌入、旧副本系数、两端点和 $F$ 均沿原式逐项保留。对任一好惰性 $r$ 令 $k=\mathbb F_{r^2}$、$\phi:(x,y)\mapsto(x^r,y^r)$，有 $\phi^2=[-r]$。取 $m=p^a\mid r+1$，$p>211$。$E[m]$ 与 $\mu_m$ 在 $k$ 上均为常系数。以下表达在 $m=p^{v_p(r+1)}$ 时检测全部 $p$ 初级。它不声称非零条件已对无穷多个 $p$ 成立。

## 1. 原两轴刚化给固定算术三杯

写 $\partial A,\partial B,\partial F\in H^1(X_k,E[m])$ 为三映射拉回的 $[m]$ 覆盖。取 $U=\phi|_{E[m]}$、$D=(A-\phi B)^*[O]$、$D^\circ=D-A^*[O]-rB^*[O]$，$S=\sum_x d_x\operatorname{Tr}_{k(x)/k}F(x)\in E(k)$，其中 $D^\circ=\sum_x d_x[x]$。若 $e_m$ 的方向用标准辛基使 $c_1([O])=dx\smile dy$，则
$$
 \partial_m S=-\operatorname{Tr}_{X/k}\big((e_m)_*(\partial A\smile U\partial B)\smile\partial F\big)\quad\text{于 }H^1(k,E[m]).
$$
确实，$P^-=m_-^*\mathcal O(O)\otimes p_1^*\mathcal O(O)^{-1}\otimes p_2^*\mathcal O(O)^{-1}$（$m_-(x,y)=x-y$）的几何 Chern 类是 $-dx_1\smile dy_2+dy_1\smile dx_2$，即负的上述 Kummer 辛杯。在两条原点轴上二式均为零。有限域的 $m$ 上同调维数一；$H^1(\bar E^2,\mu_m)$ 是两轴 $H^1$ 的直和，因此 Hochschild–Serre 给几何限制核在两轴限制之和中单射，得到算术 Chern 等式。拉回 $(A,\phi B)$，使用 $\phi^*(O)=r(O)$ 和 $\partial(\phi B)=U\partial B$。任一闭点在 $\operatorname{Tr}_{X/k}(c_1D^\circ\smile\partial F)$ 中的项按 Gysin、投影公式恰为 $d_x\operatorname{cor}\partial F(x)$，给所称完整零循环的 Kummer 类。若使用无减轴 $D$，须加回 $\operatorname{Tr}(c_1(A^*(O)+rB^*(O))\smile\partial F)$。$\partial_m$ 在 $E(k)/m$ 上单射；$E(k)=E[r+1]$，取完整 $p$ 幂即检测 $p$ 初级。

## 2. 单一真实循环盖及与 $r$ 无关的次数界

以下取目标 ordinary $p$ 在 $K$ 分裂。在 $E[m]$ 的两个 CM 直和因子中选本原基，将上一式分解。$U$ 反交换 CM，故每个非零行的前两输入选同符号分量，写为 $\alpha\in H^1(X,\mathbb Z/m)$ 和 $[b]\in H^1(X,\mu_m)$；标量单位和原配对符号按所选基保留。$\alpha$ 来自 $A$，对应 $\pi:Y\to X$ 的循环盖，取生成元 $\sigma$ 使 $\alpha(\sigma)=1$。$\deg A=2256$ 与 $p$ 互素，$A_*A^*=[\deg A]$ 保证本原输入在几何源仍为本原，故盖几何连通、度 $m$、属 $g_Y=1+m(g_X-1)$。在 cusp 上它完全分裂。对于来自 $B$ 的角，可取归一的 Miller 函数 $b=g_T\circ B$，$\operatorname{div}(b)=m\mathfrak b$，$\mathfrak b=B^*([T]-[O])$，其极部次数至多 $d_B=2256$。固定 $T$ 对应的 Kummer 角须使用与首节相同的 Weil 配对方向；Miller 函数在 $O$ 的 Laurent 首项取一，故在 cusp 的刚化完整。

F. Bleher、T. Chinburg, *Cup products on curves over finite fields*, arXiv:2101.00329v2 (2024), Theorem 1.1(i)–(ii)，印页2，[原文](https://arxiv.org/pdf/2101.00329)。该定理给 $c\in k(Y)^\times$、$e\in\operatorname{Div}(Y)$ 使
$$N(c)=b,\qquad \operatorname{div}(c)=\pi^*\mathfrak b+(1-\sigma)e,\qquad
 \alpha\smile[b]=[N e]\quad\text{于 }\operatorname{Pic}(X)/m.$$
这里 $m$ 为奇数，原定理的 $(m/2)[\mathfrak b]$ 校正在该商中为零。对来自 $F$ 的任一标量 $\tau$，全部三级值为 $\tau([Ne])$。可从 $e$ 减去整数倍 $\pi^*(\mathrm{cusp})$ 使其次数在 $[g_Y,g_Y+m-1]$，再用 Riemann–Roch 加 $\operatorname{div}(v)$ 使其有效；同时换 $c\mapsto cv/\sigma v$。两真实方程保持，$[Ne]\bmod m$ 不变，并有 $\deg(e)\le m g_X$、$\deg\operatorname{pole}(c)\le m(d_B+g_X)$。这些是真实有限域 RR 问题的统一次数界。

## 3. 用射影 Prym 的有限挠点替代整个 norm 方程

共同三阶 $R$ 在 $A,B$ 的同符号 $H^1$ 上给同一非平凡根，故两几何角的杯被非平凡平方根标量所乘；$R$ 在几何 $H^2(X,\mu_m)$ 恒等，$p>3$，几何杯为零。因此上式 $\deg(e)\equiv0\pmod m$，从未限制有效性的原解减去整数倍 $\pi^*(\mathrm{cusp})$，可取 $e\in J_Y(k)$ 表示其类。

令 $D_B=[\mathfrak b]\in J_X[m]$，$P=\ker(N:J_Y\to J_X)^0$（约化连通 Prym）。在目前的有限域特征 $r\nmid m$，$P=\operatorname{im}(1-\sigma)$，可由 $N\pi^*=[m]$ 及有理群代数两个正交幂等元看出。$1-\sigma$ 在 $P$ 上为同源。原方程给 $(1-\sigma)e=-\pi^*D_B$，故可在几何 $P$ 中选 $e_*$ 满足同一方程。实际有 $e_*\in P[m]$：置 $H=\sum_{i=0}^{m-1}i\sigma^i$，则 $(1-\sigma)H=N_G-m$，$N_G=\sum\sigma^i$ 在 $P$ 上为零。$\pi^*D_B$ 被 $\sigma$ 固定且被 $m$ 杀，故 $H\pi^*D_B=\binom m2\pi^*D_B=0$，给 $m e_*=0$。

几何上 $J_Y^\sigma=\pi^*J_X$：不变的线丛下降的惟一线性化障碍落在 $H^2(C_m,\bar k^\times)=\bar k^\times/(\bar k^\times)^m=0$；自由盖上的线性化线丛下降，零次迫下降亦零次。于是存在 $x\in J_X(\bar k)$ 使 $e=e_*+\pi^*x$，$Ne=mx$。写 $\Phi$ 为 $r^2$ 算术 Frobenius，则
$$ v=(\Phi-1)x\in J_X[m],\qquad \pi^*v=-(\Phi-1)e_*.$$
$F_*v$ 是 $F_*(Ne)$ 的原 Kummer Frobenius 坐标。$\ker\pi^*$ 是此循环盖的单一 $m$ 挠线（平凡线丛的不同 deck 线性化就是字符），并落在 $A^*E[m]$。原 $F$ 的 weight-two 形式是 $10404$-new，$A$ 经 $2601$ 的 $q_0$ 或 $q_2$-old，故 $F_*A^*=0$。这可先在特征零经不同 Hecke 新旧因子和极化正交证明，再取好约化。故由方程求出的任意 $v$ 都给同一个 $F_*v$。若改 $e_*$，差 $w\in P[m]$ 被 $\sigma$ 固定，写 $w=\pi^*y$；$Nw=0$ 给 $my=0$，故对应读数只差 $F_*(\Phi-1)y=(\Phi-1)F_*y=0$（$E[m]\subset E(k)$）。原范数常数及未标 degree 的选择没有进入最终裸式。

各几何 $m$-挠点及覆盖对于固定 $m$ 可先在数域上选定，排除包含 $m$ 的有限坏集后，光滑良好约化、层上的 $m$-挠点、$N$ 及 $\pi^*$ 均相容。在原 Artin/tame 系数中逐项合成 $-F_*v$ 给整组 shadow。原有限证明所需的是无穷不同 $p$ 的实际 Galois 平移非零；仅凭覆盖几何连通、$e_*$ 存在或某一固定系数素的 Frobenius 检测不能得到它。
