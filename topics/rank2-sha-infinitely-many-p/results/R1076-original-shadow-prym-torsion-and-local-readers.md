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

## 5. 同一系数素上的原最高 AJ 与真正惰性 shadow 双向检测

取 R859(1)–(6) 的同一个 \(H=H_{34}\)、\(E=E_0:y^2=x^3+1\)、\(\Pi\) 和原完整整倍循环 \(Z=\widetilde{\mathcal Z}\)，包含原 Artin 投影时保其全部有限系数；Galois 固定外部系数。取 E 的 CM 域 \(K=\mathbb Q(\omega)\)。系数素 \(p\) 在 K 分裂，\(\mathcal O\) 为原系数域在任一所选 p 处的整数环。令
\[
 T=\Pi H^3_{\rm et}(E^3_{\bar H},\mathcal O)(2)=T_+\oplus T_-,
 \qquad T_m=T/p^a T,\qquad m=p^a .
\]
两条 CM 线各为自由一维，\(G_H\) 作用由 \(E[p^a]\) 决定。若 Z 已选单侧，则把它纳回同一两线格并保持其余坐标为零；无需先假设 Z 来自实域。

### 5.1. 两枚固定 Frobenius

取真实算术 Frobenius，故在 R859(21) 给出的几何 Frobenius 值上取逆。5 在 K 惰性，\((5)\) 为 \(\mathcal O_{34}\) 中与 conductor 互素的主理想，故在 \(H/K\) **完全分裂**。H 上每个 5 位的剩余域准确为 \(\mathbb F_{25}\)。因 \(E/\mathbb F_5\) 的五次 Frobenius 平方为 \([-5]\)，在 \(H^3(2)\) 上几何 Frobenius 为 \(-5^3/25^2=-1/5\)，故所取算术 \(d_5\in G_H\) 在两条线上**均为 \(-5\)**。没有额外的剩余次数幂。原 Artin 角色通过 \(\operatorname{Gal}(H/K)\)，在 \(G_H\) 平凡；外部固有系数也没有任何 \(d_5\) 因子。

固定 K 上一个 7 位及一个 H 上方位，剩余次数 \(f=[k_7:\mathbb F_7]\) 固定。\(7=\pi\bar\pi\)，取 E 的真 CM 七次 Frobenius 根 \(\pi\)。算术 Frobenius \(d_7\in G_H\) 于两条线的两值（次序依嵌入）是
\[
 b_+=(7^2/\pi^3)^f,\qquad b_-=(7^2/\bar\pi^3)^f.
\]
两值之比不是 1，因为 \((\pi),(\bar\pi)\) 是不同的素理想。对每个分裂 p 选择的 K 嵌入把两值都送进 \(\mathbb Z_p\)（\(p\ne7\)）。可明确排除下述固定有限集合：\(2,3,5,7,17\)，R859 原分母 D 的素因子、固定系数域和固定几何数据的坏素，以及 \(N_{K/\mathbb Q}(7^{3f}(b_+-b_-))\) 的素因子。最后的范数是非零整数。其余分裂 p 上 \(b_+-b_-\) 是单位。

### 5.2. 固定 m 的双向命题

若原 \(a_Z=AJ_p(Z)\) 在 \(H^1(H,T_m)\) 的约化非零，则存在正 Dirichlet 密度的一组**有理素数 r**，在 K 惰性，\(v_p(r+1)=a\)，且至少一个 H 上方位 \(\mathfrak r\) 的原完整 \(\mathscr S_{\mathfrak r}(Z)\) 在 \(E(\mathbb F_{r^2})/p^a\) 的所选系数分量非零。反之，一次这样的非零即迫使所用同一个 \(a_Z\bmod p^a\) 非零。

置 \(L=H(E[p^a])\)。\(L/\mathbb Q\) 正规且 \(\operatorname{Gal}(L/H)\) 阿贝尔，因为 H 包含 K，CM 自同态全部在 K 上。该有限群中 \(d_5\) 中心，其在 \(T_m\) 上的标量减一等于 \(-6\)，为单位。Sah 的 cocycle 恒等式给 \(H^1(\operatorname{Gal}(L/H),T_m)=0\)：若 d 中心，则 \((d-1)a(g)=(g-1)a(d)\)，用 \((d-1)^{-1}\) 得 coboundary。由 inflation–restriction，原非零约化的限制
\[
 z_Z:G_L\longrightarrow T_m
\]
是非零加法同态，且限制消除了所有 coboundary 选择。取一个真复共轭 \(c\in G_{\mathbb Q}\)（特别 \(c^2=1\)），同时取原几何共轭 cZ 的同态 \(z_{cZ}\)。两行 \(z=(z_Z,z_{cZ})\) 在 \(g\in G_H\) 的共轭下同以 \(\rho_m(g)\) 作用。这只用各行分别为 H 上的类。

取 \(x\in G_L\) 使第一行非零，选择第一行一个非零的 CM 符号。可取 \(b_{\rm opp}\in\mathbb Z_p\) 为 \(d_7\) 在相反符号的特征值；取整数 \(B\equiv b_{\rm opp}\pmod {p^a}\)。令 \(h_0=d_7x d_7^{-1}x^{-B}\)，则
\[
 z(h_0)=(\rho_m(d_7)-b_{\rm opp})z(x).
\]
两行都只含同一个所选符号，第一行仍非零。再取 \(h=[d_5,h_0]\)，则 \(z(h)=-6z(h_0)\)。并且 \(h\) 为实际 Galois commutator，其**整个** cyclotomic 角色为 1。由循环类的 Galois 自然性，在 \(G_L\) 上严格有 \(z_Z(chc)=c\,z_{cZ}(h)\)。c 交换两条 CM 线但固定外部系数，所以
\[
 w=z_Z((ch)^2)=c\,z_{cZ}(h)+z_Z(h)\ne0.
\]
此式不要求 \(cZ=\pm Z\)。

在所选 p 的分解群考虑惯性。H 在 p 不分歧，故该惯性子群包含于 \(G_H\)。\(T_pE\) 的两条整 CM 直和线上惯性作用分别为 \(\chi_{\rm cyc}\) 和 1：普通 étale 商不分歧、整 CM 分裂给两直和，再用 Weil determinant 判定连通线。因此在 \(\mathbb Q_p\) 的惯性中选 \(u\) 使 \(\chi_{\rm cyc}(u)\equiv1+p^a\pmod {p^{a+1}}\)，则 u 在 H 和 \(E[p^a]\) **两条线**上均为恒等，所以 \(u\in G_L\)。对 \(j=0,1\) 取 \(t_j=c h^j u\)。在 \(G_L\) 内 z 为同态，故
\[
 z_Z(t_j^2)=z_Z((cu)^2)+j w .
\]
二者不可能同时为零。取非零的 j；\(t_j\) 在 K 的限制为非平凡，在 H 的限制恰是 c，而
\[
 \chi_{\rm cyc}(t_j)\equiv-1-p^a\pmod {p^{a+1}} .
\]

将 L、\(\mu_{p^{a+1}}\) 与两行限制同态的有限核所定扩张的 \(\mathbb Q\)-正规闭包合成。对这个真正的有限 Galois 商中 \(t_j\) 的共轭类用 Chebotarev。所得惰性有理 r 有正密度，去除固定坏位仍然如此。可选正规闭包上的位使算术 Frobenius 恰为 \(t_j\) 的像；在其下 H 位，剩余域正是 \(\mathbb F_{r^2}\)，算术 Frobenius 是 \(t_j^2\) 的像。其在 \(T_m\) 恒等，原类在此位的 Frobenius 坐标是前述非零 \(z_Z(t_j^2)\)，且上述 cyclotomic 同余准确给 \(v_p(r+1)=a\)。R859(16)–(19) 的真实整收缩同构连同 Kummer 顺序保持 mod \(p^a\)，从而读取同一个完整 \(\mathscr S_{\mathfrak r}(Z)\)。反向立即由该相容和 restriction 给出。

### 5.3. 每个 p 的精确量词

因有限各层 \(H^0(H,T_m)\) 满足 Mittag–Leffler，整连续上同调类若在每个 \(H^1(H,T_m)\) 约化皆零即为零。R859(20) 又保证整 \(H^1(H,T)\) 无挠。因此对以上每个 p，原有理 \(AJ_p(Z)\ne0\) 当且仅当有正密度的惰性有理 r 满足 \(p\mid r+1\) 并在某一 H 位给原非零 p 初级 shadow。r 的集合可依 p 而变。命题没有给出满足左侧的无穷不同 p，也没有把这份原循环的非零等同于 usual-full-Sha 的 Robert 条件。
