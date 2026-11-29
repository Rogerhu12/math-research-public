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

以下取目标 ordinary $p$ 在 $K$ 分裂。在 $E[m]$ 的两个 CM 直和因子中选本原基，将上一式分解。$U$ 反交换 CM，故每个非零行的前两输入选同符号分量，写为 $\alpha\in H^1(X,\mathbb Z/m)$ 和 $[b]\in H^1(X,\mu_m)$；标量单位和原配对符号按所选基保留。$\alpha$ 来自 $A$，对应 $\pi:Y\to X$ 的循环盖，取生成元 $\sigma$ 使 $\alpha(\sigma)=1$。$\deg A=2256$ 与 $p$ 互素，$A_*A^*=[\deg A]$ 保证本原输入在几何源仍为本原，故盖几何连通、度 $m$、属 $g_Y=1+m(g_X-1)$。在 cusp 上它完全分裂。对于来自 $B$ 的角，可取归一的 Miller 函数 $b=g_T\circ B$，$\operatorname{div}(b)=m\mathfrak b$，$\mathfrak b=B^*([T]-[O])$，除子 $\mathfrak b$ 的极部次数至多 $d_B=2256$。固定 $T$ 对应的 Kummer 角须使用与首节相同的 Weil 配对方向；Miller 函数在 $O$ 的 Laurent 首项取一，故在 cusp 的刚化完整。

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

## 4. 原A循环Prym在变化分裂系数素的临界尾

取§§1–3的 X、E_0、A 和几何循环盖，当前仅考虑 m=p。固定分裂好素 p 和 E_0 的一个普通素位。记 \(\varpi\bar\varpi=p\)；选择 E_0 的真正 CM Frobenius 生成元，使 \([\varpi]\) 在所选素位的特殊纤维正是坐标 p 次方。记 \(q:Y\to X\) 为把 \([\varpi]:E_0\to E_0\) 沿 A 拉回所得次数 p 的循环盖。这是全 \([p]\)-覆被中相应一条实际 CM 轴的盖，因为另一因子 \([\bar\varpi]\) 商去共轭核。另一处共轭选择交换两轴。沿用 \(g=g_X\)、\(P=(\ker(q_*:J_Y\to J_X))^0\) 及§3的 deck 生成元 \(\sigma\)。排除 X、E、A 的固定有限个坏素并取 \(p>\deg A\)，可在有限扩张上同时使 X,E 光滑，A 有限，各特征零临界点 R 为分离的截面，A 的切映射在它们的约化外非零，且分歧指数 \(e_R\) 保持。这由把特征零态射和分歧除子延拓到局部化整数环得到。固定 A 的原始几何系数及每条 Artin 嵌入均可以这样处理。

### 4.1. 原曲线参数给精确等式

在 E_0 的原点取 \(t=-x/y\)。在 \(\mathbf Z_p[[t]]\) 中写 \(f_E(t)=[\varpi]^*t\)，则 \(f_E'(0)=\varpi\)、\(f_E(t)\bmod p=t^p\)。这里用到 E_0 定义于 \(\mathbf Z_p\)，CM 嵌入 \(\mathcal O_K\hookrightarrow\mathbf Z_p\)；须先在此环内做坐标，再扩标量。置 \(f(s)=\varpi s+s^p\)。存在严格整幂级数 \(h\in s+s^2\mathbf Z_p[[s]]\) 满足 \(f_E(h(s))=h(f(s))\)：逐阶选 h 的系数，改变第 n 项系数的线性因子为 \(\varpi-\varpi^n\)，其 p 赋值为一。已选截断产生的差在模 p 后为 \(\bar h(s)^p-\bar h(s^p)=0\)，故下一项能且只能在 \(\mathbf Z_p\) 求出。令 \(s_E=h^{-1}(t)\)。这是源靶共同参数，并严格将原 CM 态射变成 f。

取临界截面 R，允许再作有限扩张选 \(Q_R\) 满足 \([\varpi]Q_R=A(R)\)。用群差在 Q_R 处取坐标 \(s=s_E(Q-Q_R)\)，于是 \([\varpi](Q-Q_R)=A(P_X)-A(R)\) 对形式群严格成立。在 X 的光滑截面 R 取参数 w。由于分歧指数在泛纤维为 e 且约化稳定，
\[
 s_E(A(P_X)-A(R))=w^e c(w),\qquad c(w)\in \mathcal O[[w]]^\times .
\]
次数小于 e 的系数在特征零即为零，首项在整数环为单位。开残数域后取 \(c(0)^{1/e}\)，因 \(p\nmid e\)，Hensel 逐阶给 \(c(w)^{1/e}\in\mathcal O[[w]]^\times\)。令 \(u=w c(w)^{1/e}\)，得到正式且解析收敛的**原方程**
\[
 \varpi s+s^p=u^e .
\]
这同时说明翻译 Q_R 使原等式保持的原因。

选 \(\beta^{p-1}=-\varpi,\ \gamma_R^e=\beta^p\)。在 \(s=\beta S,\ u=\gamma_R U\) 的闭子盘，等式精确变为 \(S^p-S=U^e\)。相应整仿射模型特殊纤维是光滑几何整 Artin–Schreier 曲线。其光滑紧化 \(C_R\) 只有无穷远分歧，唯一跳为 e：右端在无穷远有与 p 互素的单极阶 e，故 AS 不可分解，局部扩张的 different 指数为 \((p-1)(e+1)\)。Riemann–Hurwitz 给 \(g(C_R)=(p-1)(e-1)/2\)。Deuring–Shafarevich 对此单全分歧点给 \(f(C_R)-1=p(0-1)+(p-1)=-1\)，即 p-rank 零。

### 4.2. 特殊纤维的全部正亏格及紧型分解

可在几何剩余域上证明。上述闭子盘仿射模型的整特殊纤维一般点给整曲线 Y 函数域的一条除子赋值，剩余函数域为 \(\bar k(C_R)\)。等价地，取此好约化 affinoid 的 Gauss 点；原曲线上的有理函数在这一点给同一剩余函数域，这也是曲线半稳定模型与二类解析点的对应。不同 R 的赋值位于不交的原始剩余盘。若 e>1 则此剩余函数域具正亏格。这样的赋值在正则半稳定模型上不能只以闭点为中心：曲面正则模型上的闭点逐次吹起的例外素除子在几何剩余域上均有理；解消模型之间的双有理映射后即得矛盾。

中央分量亦直接给出。X 和 E 的光滑模型上沿 A 拉回 \([\varpi]\)。由于 \(\bar A\) 可分，特殊纤维一般点的剩余域为 \(L=\bar k(X)\bar k(E)^{1/p}=\bar k(X)^{1/p}\)：来自 E 的一个可分参数在 \(\bar k(X)\) 中不是 p 次方，而 \([\bar k(X)^{1/p}:\bar k(X)]=p\)。该一般点已经正则（有限平坦模型的特殊纤维于此泛约化，极大理想由基的均匀化子生成）。所给正亏格 g 的分量对于上述临界盘全异，它映到 X 的特殊纤维为相对 Frobenius。

泛纤维上 q 连通、无分歧且次数 p，故 \(g(Y)=1+p(g-1)\)。另一方面 \(\sum_R(e_R-1)=2g-2\) 源于 \(A:X\to E\) 的 RH。于是
\[
 g+\sum_R g(C_R)=g+(p-1)(g-1)=g(Y).
\]
在几何半稳定模型中，泛属等于分量属之和加对偶图第一 Betti 数。故图为树，其余分量均有理，Y 的 Jacobian 潜在好约化，几何特殊纤维的带主极化 abelian variety 为 \(J_{X^{1/p}}\times\prod_RJ(C_R)\)。P 作为泛纤维同源因子也潜在好约化（例如用一个 \(\ell\ne p\) 的无分歧判据）。以上只须有树和正亏格成分，无须指定连接它们的整模型。

### 4.3. 两个次数的独立计算

这一段的泛纤维论证适用于任意特征零几何连通无分歧循环盖，次数 \(m\)，把 p 换为 m。\(\ker q^*\) 等于 deck 群的线性字符，阶 m。事实上平凡化后的线丛给 \(C_m\)-线性化的平凡线丛，反向由自由下降得到。由于范数与拉回对偶，分解 \(q_*:J_Y\to J_Y/P\to J_X\) 中最后一个同源的次数就是 m（对偶后前者闭嵌入，最后一个的对偶是唯一的同源部分）。再由 \(q_*q^*=[m]\)，得到 \(J_X\xrightarrow{q^*}J_Y\to J_Y/P\) 的次数 \(m^{2g}/m=m^{2g-1}\)。加法同源 \(J_X\times P\to J_Y\) 的核等同于这最后一个复合的核，映射 \(x\mapsto(x,-q^*x)\)。故其次数为 \(m^{2g-1}\)。

回到 m=p。紧型特殊纤维上的范数在中央分量为相对 Frobenius 对 Jacobian 的推前，在尾分量全为零（各尾映往 X 的 R）。这一计算也可由各分量上两光滑点之差的推前读出；在共同半稳定模型上先延拓到 X 的映射即可，例外有理分量不影响 Jacobian。极化对偶使 \(q^*\) 在中央因子为 Verschiebung，在尾上为零。两者在 g 维 Jacobian 上的次数均为 \(p^g\)。特殊纤维上 \(P_k\to J_{X^{1/p}}\) 的像被该 Frobenius 杀，而 \(P_k\) 几何约化连通，故此像为零。加法同源因此在特殊纤维为块对角。同源在好约化 abelian schemes 间延拓为同次数的同源，所以剩余一块给
\[
   P_k\longrightarrow \prod_R J(C_R),\qquad
   \deg=p^{2g-1}/p^g=p^{g-1}.
\]
特别 P 具有潜在 p-rank 零。此次数保留了整 p-格的可能缺损。

### 4.4. 尾上确能看到的 Kummer 平移

在固定 R、形式参数和 \(\beta,\gamma_R\) 且剩余域作用平凡的子群上，若改变 Q_R，差为 \([\varpi]\)-核点。其 s_E 参数为 0 或 \(\beta\zeta\)，其中 \(\zeta^{p-1}=1\)。根据原形式群加法线性首项，缩放 \(s/\beta\) 后所有二次及以上项在特殊纤维消失。因此尾的几何作用为 \(S\mapsto S+c_R,\ U\mapsto U\)，其中 \(c_R\in\mathbf F_p\) 是 \(gQ_R-Q_R\) 的真实 \(\varpi\)-Kummer 坐标（采用反变坐标作用时取负）。这是固定临界值 A(R) 的局部 Kummer 角色，且说明原 A 的临界值得以何种形式进入尾；\(B,F\) 尚须经§3的原 \(e_*\) 平移和推前进入。p-rank 零只使几何特殊纤维的 p-阶点退化到原点，不能从中读出所需非零。
