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

## 6. 原 B、F 的整 Prym 配对、同一 ν 的 Miller 数及局部有限读取

使用前两稿的原 X,E=E0,A,B,F，几何域 H=H34；固定大于固定坏集的分裂 p，m=p，L=H(E[p])。保原 Artin 标号，每个单项在 H 上；外系数经模所选素位后可按剩余系数域作张量，不能自动视为整数幂。本篇统一 theta 对易子和 Cartier 对偶的约定为下述图核恒等式及平移函数比值，因而不需从抽象同源默猜一个符号。

### 6.1. 只用自身诱导极化的读法

写 q:Y→X 为所选 A 的真实循环盖，σ 是固定生成元，λ=1−σ，P 为连通 Prym，i:P→J_Y。D=ker q* 是 J_X[p] 中的一线，D^⊥ 的正交用 J_X 的主极化 Weil 配对。q_*q*=[p] 的对偶分解给
\[
 H_0=\{x\in J_X[p]:q^*x\in P\}=D^\perp .
\]
具体地写 \(q_* = n\circ \mathrm{pr}\)，\(n:J_Y/P\to J_X\) 为次数 p 的同源，\(C=\mathrm{pr}\circ q^*\)，有 \(nC=[p]\)。Cartier 对偶将 \(\ker\hat n=D\)（利用 q_* 与 q* 及两主极化互为对偶）与 \(\ker C\subset J_X[p]\) 的 Weil 正交识别：用 [p] 的完美同源配对，x 与所有从 \(\ker\hat n\) 来的点相配为一，恰好 Cx=0。由 \(J_Y^\sigma=q^*J_X\) 得 \(K_0=P[\lambda]=q^*H_0=H_0/D\)。

令 \(\mathcal L=i^*\Theta_Y\)。P 的极化正交补是 q*J_X，故 \(\ker\varphi_\mathcal L=P\cap q^*J_X=K_0\)，可写 \(\varphi_\mathcal L=h\lambda\)，\(h:P\xrightarrow{\sim}P^\vee\)。以主极化统一 Rosati，\(\lambda^\dagger=1-\sigma^{-1}=-\sigma^{-1}\lambda\)，得到 \(\hat h=-h\sigma\)。加法同源 \(J_X\times P\to J_Y\) 拉回主极化的两对角块是 \(p\Theta_X,\mathcal L\)，交叉块为零。其核为 \((x,-q^*x),\ x\in H_0\)，在拉回线丛上拥有自然提升，故 theta 对易子在此图核上恒等于 1。于是
\[
 e^{\mathcal L}(q^*x,q^*y)=e_p^{J_X}(x,y)^{-1}\qquad(x,y\in H_0).
\]
取真实同符号标量角，令 \(D_B=B^*([T_B]-[O]),~D_F=F^*([T_F]-[O])\)。D_B 的几何各向同性已由 R 的非平凡平方角色证明；D_F 同理，亦可用 \(F_*A^*=0\)。所以 \(x_B=-q^*D_B,y_F=q^*D_F\) 在 \(K_0(L)\)。选 \(e_B\in P[p](\bar L)\) 满足 \(\lambda e_B=x_B\)，如前稿的群环计算。对 \(g\in G_L\)，定义
\[
 w_{A,B,F}(g)=e^{\mathcal L}((g-1)e_B,y_F)\in\mu_p .
\]
这是同态：y_F 和 µp 固定，且差总在 K_0；换 lift 的差 k∈K_0 后，新增的对易子为 \(g(e^{\mathcal L}(k,y_F))/e^{\mathcal L}(k,y_F)=1\)。前稿有限域式 \(q^*v=-(\Phi-1)e_B\) 结合图核等式给 \(w_{A,B,F}(\Phi)=e_p^E(F_*v,T_F)\)。

### 6.2. 全部 \(G_L\) 上的原 AJ 标量

取三份原 [p] Kummer 拉回，第一份经原循环盖的坐标成为 \(\alpha\in H^1(X,\mathbb F_p)\)，另两份以与上式一致的 Weil 次序成为 \(b,\tau\in H^1(X,\mu_p)\)。在 L 上所有这些坐标均固定。对 L 的任一好有限位（删 p），其有限剩余域上前稿 Bleher–Chinburg 定理和 θ 公式给
\[
 w_{A,B,F}(\Phi)=\operatorname{Tr}_{X/k}(\alpha\smile b\smile\tau)(\Phi).
\]
这里三角直接取原三个标量，故无需假设存在一个反 CM 有理同源。标准 Miller 标量代表 b：其除子 pD_B，原点 Laurent 首项归一；拉回到 cusp 的首项尺度是 p 次幂，保持 Kummer 刚化。τ 对原 \([Ne]\) 的检测由 Gysin 和 Weil 配对给右侧上节的 \(e_p(F_*v,T_F)\)。两个表达都是 \(G_L\to\mu_p\) 的连续同态，好位外不分歧；Chebotarev 给它们在全部 \(G_L\) 相等。

这个三杯是原 R859 最高 AJ 的真正 Künneth 坐标。确实在 \(E^3\) 上先取同序三个原 [p] Kummer 标量的杯 Ξ，再计算 \(\operatorname{Tr}_{E^3/L}(\operatorname{cl} Z\smile\Xi)\)。源次数 \(4+3=7\)，proper trace 后为1；原 \(\Pi H^3(2)\) 的 CM 格与 \((T_pE)^{\otimes3}(-1)\) 按原主极化一致。Hochschild–Serre 中 \(\operatorname{cl} Z\) 几何为零，基次数1的 edge 恰是 AJ，Ξ 的几何类是三个 [p] cover 在 \(H^1\otimes E[p]\) 中的恒等张量的所选分量；更高的基次数不能进入最终 \(H^1(L)\)。由此该 trace 为相同坐标的 contraction。另一方面逐个 \(\Phi_{\rho*}[X]\) 用投影公式给上述原三杯。\(\pi_1^{\otimes3}\) 保此三角（每份在 O 刚化），三个同符号角使 R 特征乘积为一。按 R859 原许可的轴次序及外 Artin 系数取和；若改变三轴排序，次数各一，须同时保 Koszul 符号。

### 6.3. 实际几何 Miller 值

令 \(Q_F\in P^\vee[\hat\lambda](L)\) 为 Cartier 对偶中代表 \(k\mapsto e^{\mathcal L}(k,y_F)\) 的唯一点。将同源 Weil 配对定义为 \(g_F(z+k)/g_F(z)\)，便完全固定其方向；在对应的极化对偶约定中 \(Q_F=\hat h(y_F)\)。取 L 上代表该点的除子 \(\mathcal D\)，避开 0 与 x_B。L-有理线丛由 Poincaré 丛和有理原点给出，除子可用线丛的有理平凡化及对有限个点的移动取得。取 L 上的函数
\[
 \operatorname{div}(f_F)=p\mathcal D,\quad
 \operatorname{div}(g_F)=\lambda^*\mathcal D,\quad f_F(0)=g_F(0)=1.
\]
主性分别来自 pQ_F=0、\(\hat\lambda Q_F=0\)；0 的归一消除所有常数。两者的除子比较严格给 \(f_F\circ\lambda=g_F^p\)。于是
\[
 C_{A,B,F,p}=f_F(x_B)\in L^\times/L^{\times p},\qquad
 g_F(e_B)^p=f_F(x_B),\qquad
 g(g_F(e_B))/g_F(e_B)=w_{A,B,F}(g).
\]
换除子所得类不变（相应函数乘一项在 x_B 与 0 的有理值商的 p 次幂）。这是实际几何函数值；多个外系数的原行取其 Kummer 标量线性组合，严格落在 \((L^\times/L^{\times p})\otimes\kappa_\lambda\)。原 Galois 角色 \(V_j=\eta_j^{-1}\chi^3/\varepsilon\) 的这份 Kummer 数在 \(G=\operatorname{Gal}(L/K)\) 下的特征恰是
\[
 \delta=\varepsilon/V_j=\eta_j\chi^{-1}\bar\chi^2 .
\]
这是 R806/R1009 原 \(\nu_j\) 的模 p 特征。原因是 Kummer 的系数是 µp，作用 ε；源特征为 \(V_j\) 的平移变成标量后，Kummer 数取商 \(\varepsilon/V_j\)。

### 6.4. 系数 p 的地方只须固定数目的实际测试

设 \(F_v=H_v\)，删掉固定坏集后为未分歧扩张，\(k_v=\mathbb F_{p^f}\)，\(f\le[H:K]\)。令 \(L_v=F_0(\mu_p)\)，其中 \(F_0/F_v\) 是真 étale CM 线所给的未分歧扩张，次数 \(n\mid p-1\)。这个等式来自整 CM 分裂：Tate 两线为 \(\varepsilon/u\)、u，其中 u 是 étale 未分歧角色。故 \(\Delta=\operatorname{Gal}(L_v/F_0)\simeq\mathbb F_p^\times\)，\(\lambda_c=\zeta_p-1\) 是均匀化子。

局部 reciprocity 取算术 Frobenius 规范。取 \(U_i=1+\lambda_c^i\mathcal O_{L_v}\)；在 \(U_i/U_{i+1}=k_0\) 上 \(\Delta\) 作用为 \(\bar\varepsilon^i\)。\(U_{p+1}\subset L_v^{\times p}\) 由 log 除以 p 后赋值至少2、exp 收敛得出；p 次幂若属于 U_1，取根即属 U_1，二项式给其实际上属于 U_p。因此 \(2\le i\le p-2\) 的相关单位格无额外 p 次幂核。valuation 商为平凡 Δ 特征，\(U_p/U_{p+1}\) 只可能为 \(\bar\varepsilon\)。由 \(p\nmid|\Delta|\)，正线 \(V_+\) 的局部 Galois 平移（惯性 \(\bar\varepsilon^2\)）只由 \(U_2/U_3\) 读取，负线（惯性 \(\bar\varepsilon^{-1}\)）只由 \(U_{p-2}/U_{p-1}\) 读取。反向，原数 C 的 Kummer 单位特征为 \(\bar\varepsilon^{-1}\) 或 \(\bar\varepsilon^2\)，故其非平凡残余单位仅在与上述 Artin 读取对偶的另一格。因 \([L_v:F_v]\) 素于 p，此 restriction 不丢任何非零残余局部类。

更明确地，在特殊纤维 étale 线上取本原 \(T_0\in E[p](k_0)\)，定义
\[
 \operatorname{div}(G_{T_0})=p([T_0]-[O]),\qquad
 d\log G_{T_0}=h_0\,\bar\omega_E .
\]
该 dlog 正则，且非零：若零，完善常数域上的函数为 p 次幂，迫 \([T_0]-[O]\) 主，矛盾。\(h_{aT_0}=a h_{T_0}\)，因相关除子差是一个主除子的 p 倍。若 \(\Phi T_0=uT_0\)（\(\Phi\) 为 \(p^f\) 次算术 Frobenius），则 \(h_0^{p^f}=u h_0\)。取 \(F_0/F_v\) 的生成元提升使其固定 µp。在正线上它作用为 \(u^{-3}\)，负线上为 \(u^3\)。剩余域 \(k_0/k_v\) 上该循环作用的这两个特征子空间准确是 \(h_0^{-3}k_v\)、\(h_0^3 k_v\)。循环群阶 \(n\mid p-1\) 且特征在 \(\mathbb F_p\)，故其余特征被所选行杀。于是取任意 \(\mathbb F_p\)-基 \(b_1,\ldots,b_f\) 的 k_v，正线局部原 AJ 非零当且仅当以下 f 个原数中至少一个非零：
\[
 w_Z\!\left(\operatorname{rec}_{L_v}(1+[h_0^{-3} b_i]\lambda_c^2)\right).
\]
方括号可取 Teichmüller 提升。负线以 \(h_0^3 b_i,\lambda_c^{p-2}\) 代替。当地类已取全原 Artin 行。每个输入还可在 \(L_v^\times/L_v^{\times p}\) 中施所测试的 Δ 幂等投影，目标标量不变。

与临界尾的关系亦确定。扩大未分歧域固定所有 R 和 A(R)，再在最大驯扩张上看野惯性 W。由 \(gQ_R-Q_R\in E[\varpi]\)，全部真实尾下降平移域的群嵌入同一 \(\bar\varepsilon\) 特征的若干份。原最高局部 AJ 所切的野平移群是 \(\bar\varepsilon^2\oplus\bar\varepsilon^{-1}\) 的子群；对 p>3，与前者没有共同不可约商。两群均小学阿贝尔 p 群，故两平移域在最大驯扩张上线性不交。可令一个检出真正局部原行的野元素固定全部临界 Q_R。特别单从尾的几何平移或 p-rank 无从计算上述真实矩阵元。

### 6.5. 全局虚拟单位及剩余的理想类

上面原完整 \(\delta=\bar\nu_j\) 合成在每个地方的估值模 p 均为零。好 \(\ell\ne p\) 处原 AJ 无分歧，由 Kummer 给估值在 pZ。对原固定坏集的每个有限 \(\ell\)，先取固定有限扩张使 E 潜在好且 Artin 平凡，再取其一个 \(\ell\) 位的算术 Frobenius 提升 d。两条 Tate 根均为复绝对值 \(\sqrt{Nw}\) 的 Weil 数，\(\chi(d)^{-1}\bar\chi(d)^2\) 的复绝对值为 \(\sqrt{Nw}>1\)。另删有限个 p 使此数减一为 p 单位，则原 \(\delta\) 对该地方分解群非平凡；估值商在分解群下平凡，故所有该行估值模 p 为零。p 上两惯性特征是 \(\bar\varepsilon^{-1},\bar\varepsilon^2\)，亦均非平凡。所有排除均与变化 p 无关。

令 \(\mathcal V_L=\{x\in L^\times:\operatorname{div}(x)\in p\operatorname{Div}(L)\}/L^{\times p}\)。原合成于是落入确切的正合列
\[
 0\to(\mathcal O_L^\times/\mathcal O_L^{\times p})^\delta
 \to\mathcal V_L^\delta\to\mathrm{Cl}(L)[p]^\delta\to0 .
\]
最后一箭把 \((x)=\mathfrak a^p\) 送到 \([\mathfrak a]\)。G 阶与 p 互素；按需先扩标量至原剩余系数域。Dirichlet 对虚二次 K 的有限阿贝尔扩张 L 给单位的有理 G 模恰为正则表示减平凡表示，因为 K 的一个复位在 L 完全分解。非平凡角色逐一在 p 进整数环取 Teichmüller lift 幂等元，p 不整除群阶，每个这样的单位自由部分秩一；µp 仅贡献 cyclotomic 角色。原 \(\delta\ne1,\bar\varepsilon\) 可直接用 p 处的惯性特征核对。因此正合列左项精确一维。此事实没有把原类的 \(\mathrm{Cl}(L)[p]^\delta\) 像证为零，更没有支付原 Robert 单位生成该整线或原 Miller 数本身的跨 p 非零。

## 7. 原负二有限角色的虚拟单位镜像及唯一允许的局部轴

仍取 \(L=H_{34}(E_0[p])\)，\(K=\mathbb Q(\omega)\)，\(p>211\) 分裂，外系数为原选定 \(\kappa=\kappa_\lambda\)。写 \(G=\mathrm{Gal}(L/K)\)，其阶素于 p；c 为真正的复共轭，作用于几何数值并固定外系数。前稿的原完整 Miller 合成 \(C_{j,p}\) 在 \(\mathcal V_L^\delta\) 内，\(\delta=\bar\eta_j\chi^{-1}\bar\chi^2\)；此处 \(\bar\eta_j\) 表示原有限角色的模 p 约化，并非其复共轭。记 \(\epsilon\) 为模 p cyclotomic 角色。原环类角色给 \(\eta_j^c=\eta_j^{-1}\)，两 CM 线给 \(\chi^c=\bar\chi,~\chi\bar\chi=\epsilon\)，从而
\[
                 \delta^c=\epsilon/\delta.
\]
以下的维数均在 κ 上计算，可先扩标量以分裂所需有限角色。两处分裂 p 的 \(\delta|_I\) 分别为 \(\epsilon^{-1},\epsilon^2\)，与 1、ε 均异。

### 7.1. 联合局部化之像精确一维

写 \(h_\delta=\dim_\kappa(\mathrm{Cl}(L)[p]\otimes\kappa)^\delta\)。前稿给 \(\dim\mathcal V_L^\delta=1+h_\delta\)。任一虚拟单位在 \(\ell\ne p\) 处的 Kummer 扩张不分歧，因为当地估值为 p 的倍数且任一单位开 p 次根均不分歧。故在所有 p 地方也不分歧的虚拟单位，依全局 Kummer 与类域论，准确等同
\[
       \operatorname{Hom}(\mathrm{Cl}(L)/p,\mu_p)^\delta .
\]
反向任一处处不分歧 Kummer 类确属虚拟单位，因为在任何有限位，若开 p 次根的扩张不分歧，则整数估值必须被 p 除尽。在 L 的复无穷位没有狭义类群修正。

在 \(w\mid p\) 的不分歧 Kummer 子空间（以局部 Galois 同态至 µp 表示）上，\(I(K_{\mathfrak p})\) 的剩余作用只能是 ε：不分歧 Frobenius 的商受惯性共轭恒等，但目标 µp 变以 ε。因此上述全不分歧 δ 子空间准确是普通局部化
\[
  \mathrm{loc}_p:\mathcal V_L^\delta\longrightarrow
  \left(\bigoplus_{w\mid p} L_w^\times/L_w^{\times p}\otimes\kappa\right)^\delta
\]
的核。由于群阶素于 p，有限类群 \(\mathrm{Cl}(L)/p\) 与 \(\mathrm{Cl}(L)[p]\) 在任一给定角色上的维数相等（用该角色的整 Teichmüller 幂等元及初等因子），故核维数为 \(h_{\epsilon/\delta}=h_{\delta^c}=h_\delta\)。最后一等号来自实际几何 c 在同一个 L 的类群上交换两分量。维数相减得
\[
                 \dim_\kappa\mathrm{im}(\mathrm{loc}_p)=1 .
\]
此结论已除净任意大小的相应 p 类群对**局部**比较的多余维数。

### 7.2. 实际像只支撑一个 K 的 p 位

在 \(K_{\mathfrak p}=\mathbb Q_p\) 上，\(D_w=\operatorname{Gal}(L_w/K_{\mathfrak p})\) 阶素于 p。局部 Kummer 对偶、inflation–restriction 与局部 Euler 特征公式给
\[
 \dim_\kappa(L_w^\times/L_w^{\times p}\otimes\kappa)^\delta=1 .
\]
具体相应于 \(H^1(\mathbb Q_p,\kappa(\epsilon/\delta))\)，其 \(H^0\) 和对偶 \(H^0\) 都由上述不同惯性特征为零，基域次数为1。对镜像 \(\delta^c\) 同样成立。标准 p-Hilbert 配对在这两条线间完美：完整局部 Kummer 配对完美，D_w 等变，目标 µp 的特征 ε，所以两非零特征精确互为对偶。每个 K 的 p 位上方的 δ 坐标由任选一个 w 决定。

取 \(a\in\mathcal V_L^\delta\) 使联合局部化非零。用 Hilbert 符号的对数记法（将目标 \(\mu_p\) 看成加法线，扩外标量至 κ）；全局互反律给所有地方 \(\langle a,a^c\rangle_w\) 之和为零。p 外两 Kummer 类均不分歧，前述配对在那里为零。对于同一 K 位上各 w 的 G 轨道，\(\delta\delta^c=\epsilon\) 及 Hilbert 等变性给所有值**相等**。对几何 c，\(c\) 在 µp 作用为 −1，同时 Hilbert 反对称使交换 \(a,a^c\) 再有一个 −1。于是 \(w\) 和 \(cw\) 处的值也相等。其总个数 \(2[G:D_w]\) 不被 p 整除，所以每一项都为零。因局部两对偶空间各只一维，
\[
               a_w=0\quad\text{或}\quad (a^c)_w=0 .
\]
后一个等价于 \(a_{cw}=0\)，两个条件不能同时成立。联合像已是一维，遂必恰为两坐标轴之一。也就是说，对同一个 p 与 j，所有原角色虚拟单位在同一 K 的 p 位同时局部平凡，在其共轭位产生完整的一维目标。

对于固定的原几何 Z，若其 p-adic AJ 已知位于通常 Bloch–Kato 有限子群，则在其 Tate 指数 −1 的位置原特征零有限局部类为零；惯性非平凡还排除整格的局部 p 挠，故 mod p 也为零。若联合轴选中此负位置，原几何数的两处局部化都必为零；若选中正位置，原数仍须证明在联合核外。原 Robert 数若独立证明属于这同一行，则它和原几何数的局部读数必落在这一条同轴线上。这里仍没有指定哪一侧、原 Robert 数的局部饱和性或原几何数自身非零的证明。

## 8. 原103 Robert系统在原负二行的全域Soulé类与整约化

取 R806 的 \(\nu_j=\eta_j\psi_0^{-1}\bar\psi_0^2\)，其中 \(\mathfrak f=(34\delta_K)\)、\(\delta_K^2=-3\)。\(H=H_{34}\) 是有限角色的核域，\(E_0:y^2=x^3+1\)；\(T_j=\mathcal O(1)\nu_{j,p}^{-1}\) 正是 \(V_j\) 的原整格。\(\mathcal O\) 是固定系数域在指定分裂 p 的整数环，删去固定有限坏集。以下使用 R1067 §100 原选择的规范逆值；不由尚待证明的某个局部对数定义全域类。

设 \(F_n=K(\mathfrak f p^n)\) 为全射线域，\(L_n=H(E_0[p^n])\)。H 包含于 conductor 34 的射线域，\(E_0\) 的完整 Hecke 角色 conductor 除 \(\mathfrak f\)，故 CM reciprocity 给 \(L_n\subset F_n\)。对规范 pair \((\mathbb C/\mathfrak f p^n,1)\) 取
\[
   U_n={}_{(103)}\theta(1)^{-1},\qquad
   u_n=N_{F_n/L_n}U_n .
\]
这是 R1067 §100 同一 Robert 函数、同一辅助理想与同一逆号。\(\mathfrak f p^n\) 含至少两个不同素因子，故 U_n 及 u_n 是全局单位。对 \(n\ge1\)，从 \(p^{n+1}\) 到 \(p^n\) 没有增加新素因子；真 Robert 分布关系对每个已在 conductor 的素理想给无 Euler 因子的下降，合用 p 的两处分裂素得 \(N_{F_{n+1}/F_n}U_{n+1}=U_n\)。塔的传递性逐式给
\[
 N_{L_{n+1}/L_n}u_{n+1}
 =N_{F_{n+1}/L_n}U_{n+1}
 =N_{F_n/L_n}U_n=u_n.
\]
这里没有把 L_n 与 F_n 当成相同的域。\(103-1=102\) 被 \(34\delta_K\) 整除，故原有限环类角色 \(\eta_j((103))=1\)，且 E0 的真实 \(\psi_0((103))=\bar\psi_0((103))=103\)。因此同一行的准确平滑因子为
\[
        b=\mathrm N(103)-\nu_j((103))=103^2-103.
\]
在 \(p>211\) 为单位。这重合于原 E17 线的**平滑数**，没有把两个 Tate 表示相认。

对所有 n 选 \(\nu_{j,p}^{-1}\) 的相容整基 \(t_n\bmod p^n\)。它在 \(G_{L_n}\) 上模 \(p^n\) 平凡，因为 \(\eta_j\) 已在 H 平凡，两份 CM 线均由 \(E_0[p^n]\) 决定。用真实 Kummer 边界定义
\[
 z_{j,n}=b^{-1}\operatorname{cor}_{L_n/K}
               (\partial_{p^n}u_n\otimes t_n)
          \in H^1(K,T_j/p^nT_j).
\]
模 \(p^n\) 降一层时，\(t_{n+1}\) 的像是 \(G_{L_n}\)-固定的 \(t_n\)，遂可把它提出较小 corestriction；Kummer 与上式 norm 相容，得到 \(z_{j,n+1}\bmod p^n=z_{j,n}\)。有限各层不变量满足 Mittag–Leffler，故确得 \(z_j\in H^1(K,T_j)\)；p 外固定好处其类不分歧。此构造本身不支付 Katz 局部插值或选择某个非零 syntomic 标量。

现在只取 n=1，记 \(L=L_1,G=\operatorname{Gal}(L/K),\delta=\bar\nu_j\)。\(|G|\) 素于 p。限制核心限制给
\[
 \operatorname{res}_{L/K}(z_{j,1})
   = b^{-1}\sum_{g\in G}\partial_p(gu_1)\otimes\delta(g)^{-1}t_1
   = \frac{|G|}{b}\,\partial_p(e_\delta u_1)\otimes t_1,	\quad
 e_\delta=|G|^{-1}\sum_{g\in G}\delta(g)^{-1}g .
\]
必要时以上单位作原剩余系数域张量，乘法写按 Kummer 模记号理解。该公式连同正常数的 p-可逆性，说明其精确局部非零等价于**这个指定原 Robert 单位**的 \(\delta\)-投影局部非零。它与§6的原几何 \(C_{j,p}\) 处在同一 \(\mathcal V_L^\delta\)，故两者联合 p 局部化严格落在§7反射定理的同一单轴。原 \(C_{j,p}\) 仍可为虚拟单位；不能由该同轴断言两者均非零、具有固定的非零比例，或取代原 E17 的 \(\varepsilon_{17}\) 与 \(T_{E17}^{-1}(1)\) 整行。

### 8.1. 复共轭和 Hilbert 符号的复核

为免把几何作用与 p-adic 系数共轭混淆，先固定一份 \(\kappa\supset\mathbb F_p\) 和一份模 p 几何单位群，再把 \(a=\sum_i [u_i]\otimes b_i\) 送往 \(a^c=\sum_i[cu_i]\otimes b_i\)。在**同一** κ 中有 \(g(a^c)=\delta(c^{-1}gc)a^c\)，因为 \(c^2=1\)。\(\eta_j\) 为原 anticyclotomic 环类角色，所以该系数是 \(\delta^c(g)=(\epsilon/\delta)(g)\)，没有对任一系数 \(b_i\) 或 \(\eta_j\) 的取值再施 κ 的自同构。取一个原始 \(\zeta_p\in L\)，写 \((x,y)_w=\zeta_p^{H_w(x,y)}\)，最后才将 \(H_w\) 对 \(b_i\) 作 κ 双线性延拓。局部 Hilbert 自然性给
\[
 H_{cw}(cx,cy)=-H_w(x,y)
\]
因为几何 \(c\zeta_p=\zeta_p^{-1}\)；Hilbert 的交替性给 \(H_{cw}(a^c,a)=-H_{cw}(a,a^c)\)。两式取 \(x=a,y=a^c\) 即得 \(H_{cw}(a,a^c)=H_w(a,a^c)\)。对 \(g\in G\)，左侧的几何系数为 \(\delta(g)\delta^c(g)=\epsilon(g)\)，右侧的目标 µp 也恰乘 \(\epsilon(g)\)，故同一 G 轨道内各 w 值一样。固定坏 ℓ 上则由前稿对每个 ℓ 先取一个固定潜在良好域的 Frobenius、除去其非单位有限集合使 \(\delta|_{D_\ell}\ne1\)，证明几何合成的估值模 p 为零；Robert 数本身为全局单位。该检查对原全部有限标签逐项可作固定有限并集。

## 9. 原负二虚拟单位的单轴位置与剩余 Selmer 奇偶

保持 §§6–8 的 H、L、δ、κ，并排固定系数域判别式，故 p 也是所用整系数局部环的均匀化子。以原 \(V_j=\eta_j^{-1}\chi^3\epsilon^{-1}\) 的 Tate 指数2的 K 位称正位，另一指数 −1 的 K 位称负位。写 \(h_\delta=\dim_\kappa(\mathrm{Cl}(L)[p]\otimes\kappa)^\delta\)。则
\[
       \mathrm{im}(\mathrm{loc}_p)\text{ 是正轴}
                   \quad\Longleftrightarrow\quad h_\delta\equiv0\pmod2 .
\]
这个结果识别原轴的位置；它对 h_δ 的跨 p 分布没有断言。

**原新形式和原格。** R806 的 \(\Theta_j=\eta_j^{-1}\psi_0^3\) 给权四 primitive CM 新形式 \(g_j\)，level 10404，已付中心 root number −1。与 conductor 互素的有理主理想 (n) 上 \(\eta_j((n))=1\)，因为环类互反中 n 是原 order 的元素；\(\psi_0((n))=\chi_K(n)n\) 来自原有理 E0 的 trivial nebentypus。因此 theta 新形式的 nebentypus 为 \(\chi_K\chi_K^3=1\)。原中心自对偶表示是 \(\mathbb V=\mathrm{Ind}_{G_K}^{G_{\mathbb Q}} V_j\)，选择系数域使两条 CM 线分裂，等于 \(V_p(g_j)(2)\)。其有序诱导格 \(\mathbb T=\mathrm{Ind}_{G_K}^{G_{\mathbb Q}}T_j\) 在 \(G_K\) 上行列式为 \(V_jV_j^c=\epsilon\)，在真 c 上是 −1，故行列式在全部 \(G_{\mathbb Q}\) 为 ε。整外积给值于 \(\mathcal O(1)\) 的完美交替配对。K 在 p 分裂，对应一个 p 位的两条剩余惯性为 \(\bar\epsilon^2,\bar\epsilon^{-1}\)，相异；c 交换两条诱导线，故 \(\bar{\mathbb T}\) 绝对不可约。特别全域有理和剩余 \(H^0\) 都为零。系数域从新形式的本征值域作有限标量扩张不改变被计算的维数。

**使用的主定理及整误差。** J. Nekovář, *Some consequences of a formula of Mazur and Rubin for arithmetic local constants*, Algebra & Number Theory **7** (2013), 1101–1120, [原刊单篇](https://msp.org/ant/2013/7-5/ant-v7-n5-p03-s.pdf)。Theorem B 对 trivial-character even-weight normalized newform、\(p\ne2\)，且半权 r>1 时 residual irreducible，给 \(\dim H_f^1(\mathbb Q,\mathbb V)\equiv\operatorname{ord}_{s=2}L(g_j,s)\equiv1\pmod2\)。同文 (1.1.1) 将 \(H_f^1(\mathbb Q,\mathbb V/\mathbb T)[p]\) 与 propagated residual Selmer 的差显式写成全域 \(H^0\)；(1.1.3) 借 Flach 的非退化反对称 Cassels–Tate 配对及 Bloch–Kato Prop.3.8 给
\[
 \dim H_f^1(\mathbb Q,\mathbb V)-\dim H^0(\mathbb Q,\mathbb V)
 \equiv\dim H_f^1(\mathbb Q,\bar{\mathbb T})-
                  \dim H^0(\mathbb Q,\bar{\mathbb T})\pmod2 .
\]
因而剩余 Selmer 维数同样是奇数。这一步计入有限 p 部；没有以有理结论直接替代剩余维数。

**逐地方 propagated 条件。** 用 Shapiro 及两份位的直和把所用 Selmer 改写成 K 上的单线。对此单线记 V,T,\(\bar T\)。Nekovář 的公式 (1.1.2) 在调用自对偶之前已对任一局部线及其传播给出
\[
 \dim_\kappa H^1_f(K_v,\bar T)=
 \dim_\kappa H^0(K_v,\bar T)+
 \dim H^1_f(K_v,V)-\dim H^0(K_v,V).
\]

* 正、负 p 位的有理与剩余 \(H^0\) 均为零；剩余 Tate 对偶的惯性分别是 \(\bar\epsilon^{-1},\bar\epsilon^2\)，也非平凡。局部 Euler 特征得两处 \(\dim H^1(K_v,\bar T)=1\)。对晶体 V，Bloch–Kato 本地维数为 \(\dim D_{\mathrm{dR}}(V)/\mathrm{Fil}^0+\dim H^0(V)\)，在两处分别为 1、0；以上公式使 propagated 残余条件正位是**全部**、负位是**零**。
* 好 \(\ell\ne p\) 处 T 不分歧。因 \(I_v\) 在 T 上恒等，\(H^1(I_v,T)\hookrightarrow H^1(I_v,V)\)，故传播到 \(\bar T\) 的条件包含于不分歧子群；(1.1.2) 给其维数恰为 \(\dim H^0(K_v,\bar T)\)，等于完整剩余不分歧子群的维数。此处允许无穷多个好 \(\ell\) 令剩余 \(H^0\ne0\)，并未将这些有限域 Kummer 值清零。
* 固定有限坏集每一 \(\ell\) 先在固定有限 M/K 使有限 Artin 平凡并获潜好；删 \(p\mid[M:K]\)。固定该 M 位的一枚算术 Frobenius；其在 V 和 \(\epsilon/V\) 的两个值都是复绝对值 \(\sqrt{Nw}>1\) 的代数数。再排二者减一的分子范数的固定素因子，得残余 \(H^0,H^2\) 均零，由 \(\ell\ne p\) 的局部 Euler 特征得 \(H^1(M_w,\bar T)=0\)，经素于 p 次数核心限制 K 位同样为零。

**返回原虚拟单位。** \([L:K]\) 素于 p，\(\bar T=\kappa(\epsilon/\delta)\)，所以
\[
 H^1(K,\bar T)\simeq ((L^\times/L^{\times p})\otimes\kappa)^\delta
\]
经真实 Kummer 扭平凡化（严格说两边相差所选已固定的一维基）。p 外不分歧条件即对应估值为 p 倍；坏位上当地 δ 分量本为空。p 处的估值在 δ 行自动为零，因为估值商惯性平凡而 δ 在两处非平凡。因此前述 propagated Selmer 正是 \(\mathcal V_L^\delta\) 内负位局部化为零的子空间。§7 给联合像单轴，联合核维 h_δ。于是
\[
  \dim_\kappa H_f^1(\mathbb Q,\bar{\mathbb T})
        =h_\delta+\mathbf1_{\{\text{联合像为正轴}\}},
\]
与已证奇数比较即得定理。它仍未指定原几何或原 Robert 数在非零轴上必定为生成元。

## 10. 同一原 103–ν_j 第一层的精确单位指数

沿用 §§7–9。令 \(L=H_{34}(E_0[p])\)、\(G=\operatorname{Gal}(L/K)\)、\(\delta=\bar\nu_j\)，\(\tilde\delta\) 为同一个有限 G 角色的 Teichmüller 提升。\(\mathcal O\) 为包含相应特征值的未分歧 p-adic 整数环。以下结论只涉及第一层及其由原系统得到的模 p Soulé 类，未将 \(\tilde\delta\) 冒充真 p-adic 无限角色 \(\nu_{j,p}\)。

对 \(u_1=N_{K(34\delta_K p)/L}({}_{103}\theta(1)^{-1})\) 和普通全单位 \(U_L=\mathcal O\otimes\mathcal O_L^\times\)，有整格等式
\[
 \mathcal O e_{\tilde\delta}u_1
 =\operatorname{Fitt}_{\mathcal O}^0
 \big((\mathcal O\otimes\mathrm{Cl}(L))^{\tilde\delta}\big)
       U_L^{\tilde\delta}.
\]
特别§8 构造的原始第一层 \(z_{j,1}\) 满足
\[
 \operatorname{loc}_{\mathfrak p_+}z_{j,1}\ne0
 \quad\Longleftrightarrow\quad z_{j,1}\ne0
 \quad\Longleftrightarrow\quad \mathrm{Cl}(L)[p]^\delta=0.
\]

### 10.1. 实际有限特征、ray modulus 与支持

H 的 conductor 为34；\(E_0\) 的 Hecke conductor 为 \(2\delta_K\)，所以 L 的 conductor 除 \(34\delta_Kp\)。R806 已付原 \(\nu_j\) 在 \(2,\delta_K,17\) 的实际有限惯性及 conductor \(34\delta_K\)。对删除的固定小素外，模 p 约化在这些有限根单位上单射，未改其 conductor 指数。p 上两个惯性特征 \(\epsilon^{-1},\epsilon^2\) 均非平凡且 tame，故 \(\tilde\delta\) 作为有限 Hecke 角色的 conductor 恰是 \(34\delta_K p\)。它由 L 定义，故 L 的 conductor 就等于此数。设 \(S=\{\infty,2,\delta_K,17,\mathfrak p,\bar{\mathfrak p}\}\)，\(T=\{(5)\}\)，其中 (5) 是 K 中的单一惰性素理想，范数25。上述每个有限 \(v\in S\) 的分解群上 \(\tilde\delta\) 非平凡。选择 T 处的算术 Frobenius；\(\nu_j((5))=-5\)、\(\epsilon((5))=25\)，故 \(\tilde\delta(\mathrm{Fr}_{(5)})\not\equiv25\pmod p\)。

因此 S 有限地方的自由除子模群不含 \(\tilde\delta\)；T 位的剩余乘法群的 p-部分也没有该分量，因为其分解群 Frobenius 在剩余 p-根单位上的作用是25。取 δ 分量后，\((S,T)\)-单位就是普通单位，\((S,T)\)-类群的 p-部分就是普通类群的该分量。T 模条件杀全部 p 次单位根：一个 prime-to-p 剩余特征处对1的约化在 p 幂根单位上无非平凡核。无穷位在 L 完全分解，\(X_{L,S}^{\tilde\delta}\) 有由一个选定上方位投影给出的整基；\(\delta\ne1\) 消去次数商。因 \(|G|\) 是 p 单位，选用投影基或标准正则表示基只差单位。

### 10.2. eTNC 的一维整行列式

D. Bullach、M. Hofer, *The equivariant Tamagawa number conjecture for abelian extensions of imaginary quadratic fields*, [原刊全文](https://ems.press/content/serial-article-files/28566?nt=1)，Theorem B(a) / 5.8(a) 对虚二次体及任意有限阿贝尔 L/K、任意在 K 分裂的 p 证明 \(h^0(\mathrm{Spec}\,L)\) 的 \(\mathbb Z_p[G]\)-eTNC。该定理在本处没有对类数或 p 不整除 L 中根单位个数的附加条件。按其 §3.2、(3.2) 的 finite-level 修正 Weil–étale 复形，有 \(H^0=U_{L,S,T}\) 及 \(0\to A_{L,S,T}\to H^1\to X_{L,S}\to0\)；(3.7) 给等秩自由二项呈示。取上述 \(\tilde\delta\) 的整幂等分量。

eTNC 的整 zeta 元生成该复形的整行列式；在唯一无穷位的有理基上用 Dirichlet regulator 识别其像，就是原刊 §2 的秩一 Rubin–Stark 元 \(\epsilon^\infty_{L/K,S,T}\) 的该分量。这两者用同一去 S 和 T 平滑的复 L-leading term 定义。为核方向，可将该自由二项复形写成各 \([\mathcal O\xrightarrow{d_i}\mathcal O]\)（\(d_i\ne0\)）和秩一零块的直和；平凡化在每个非零块把源基的行列式乘 \(d_i\)，不是 \(d_i^{-1}\)。于是
\[
 \mathcal O e_{\tilde\delta}\epsilon^\infty_{L/K,S,T}
  =\Big(\prod_i d_i\Big) U_L^{\tilde\delta},\qquad
 H^1_{\rm tors}=\bigoplus_i\mathcal O/(d_i)
       =(\mathcal O\otimes\mathrm{Cl}(L))^{\tilde\delta}.
\]
最后一项是整格理想等式，不依赖选定每个基的单位。

### 10.3. 精确识别为原 Robert 103，而非整个椭圆单位群

Bullach–Hofer Example 2.3(c) 用 Robert 规范函数 \(\psi(1;\mathfrak m,\mathfrak a^{-1}\mathfrak m)\) 的域范数，乘以 \(\delta_T/\delta_{\{\mathfrak a\}}\)。同一算术 Frobenius 下，
\[
 \delta_{\{\mathfrak a\}}=1-N\mathfrak a\,\mathrm{Fr}_{\mathfrak a}^{-1}
 =-\mathrm{Fr}_{\mathfrak a}^{-1}(N\mathfrak a-\mathrm{Fr}_{\mathfrak a}).
\]
前因子在整群环可逆。这里取 \(T=\{\mathfrak a\}=\{(5)\}\)，两者的比恰为一。另取 \(\mathfrak f_0=(17)\)，\(\mathcal O_K^\times\) 在其剩余群中单射。

比较两个规范函数时固定同一复嵌入及标准标记 \(1\pmod{\mathfrak m}\)。Johnson-Leung–Kings §3.2、Def. 3.2、Prop. 3.3 的证明指出，Kato 的 \({}_{\mathfrak a}\theta\) 是 de Shalit II.2 的 \(\Theta(z;L,\mathfrak a)\) 的十二次根，其定义的 Kummer 元取逆。Bley–Hofer §2.1 指出，Example 2.3(c) 所取的 Robert \(\psi\) 是同一 \(\Theta\) 的十二次根。两函数之比至多是常数 \(\mu_{12}\)。其域范数仍在 \(\mu_{12}\)，对任意 \(p>3,n\ge1\) 均映零于 \(p^n\)-Kummer 群。因而 \(\psi\) 与原 \(\theta^{-1}\) 的差在加法 Kummer 记号中至多是一个固定负号。若以 de Shalit 的十二次方为原始单位，则常数是固定的 \(-1/12\)。[Johnson-Leung–Kings §3.2，作者稿 pp. 13–15](https://arxiv.org/pdf/0804.2828)；[Bley–Hofer §2.1](https://www.math.lmu.de/~bley/ImagSolRank2.pdf)。

设 \(\mathfrak m=34\delta_Kp\)。因为 \((17)\mid\mathfrak m\)，射线核 \(\operatorname{Gal}(K(17\mathfrak m)/K(\mathfrak m))\) 以 \(1+u,\ u\in\mathfrak m/17\mathfrak m\) 无重枚举。每个代表在 \(17\mathfrak m\) 的全部素因子处都是单位。两层同余于1的根单位都只有1。CM 互反在 \(\mathbb C/(17\mathfrak m)\) 给全部标记 \(1+u\)，逆 Artin 约定只是置换这个集合。乘积恰遍历 \(\mathbb C/(17\mathfrak m)\to\mathbb C/\mathfrak m\) 在1上方的整条纤维。该同源经源的同位伸缩识别为原 \([17]\)，其 Kato 范数恰为下层规范函数。也可直接使用 Johnson-Leung–Kings Prop. 3.3(2) 的 \(\mathfrak q\mid\mathfrak m\) 分支。于是 \(\operatorname{Norm}_{K(17\mathfrak m)/K(\mathfrak m)}\psi_{17\mathfrak m,\mathfrak a}\) 与 \(\psi_{\mathfrak m,\mathfrak a}\) 在全部 \(p^n\)-Kummer 中相等。该范数给一次下层值，其后到 \(L\) 只是范数传递性。

因为 (103) 在 K 分裂，**不**把 (103) 说成 Example 2.3(c) 要的一个素理想。用两个真实规范函数的交换式回到它。对 \(a=103,b=5\)，\((b^2-[b]^*)\operatorname{div}({}_a\theta)=(a^2-[a]^*)\operatorname{div}({}_b\theta)\)；这来自 \([b]^*[O]=\sum_{P\in E[b]}[P]\) 和 \(a,b\) 互素。相应比为常数；对整数 2、3 的互素 norm 分布给常数 \(C^{2^2-1}=C^{3^2-1}=1\)，故 C=1。应用于原 primitive 标记及其所有共轭并取到 L 的 norm，得实际交换
\[
 (25-\sigma_{(5)})u_{103}=(103^2-\sigma_{(103)})u_{5}
\]
（单位群用加法记，\(u_a\) 各取规范逆）。CM reciprocity 把乘标记5、103读成相同方向的算术 Frobenius。对使用的整 Teichmüller 分量，两个算子的约化分别为 \(25-(-5)=30\) 与 \(103^2-103\)，均为 p 单位。故 \(e_{\tilde\delta}u_{103}\) 与指定 rank-one Rubin–Stark 元严格生成同一 \(\mathcal O\)-格。这也说明此处没有从所有 elliptic units 的总指数推断某个未证生成元。

整格为 rank1，故模 p 的 \(e_\delta u_1\) 非零当且仅当上面的 Fitting 理想为单位，即 \(h_\delta=0\)。若 \(h_\delta=0\)，§§7、9 的 joint localization 没有核且所选轴为正轴；若 \(h_\delta>0\)，原单位在全域便是 p 倍。结合 §8 的真标量 \(|G|/b\) 给所陈两个等价。此式专属原 103–负二第一层，不把有限特征的复/局部对数当真 \((2,-1)\) 的跨 p 非零值。

## 11. 原负二曲线的整对数格与固定theta截面的首层判据

固定 R804、R806 的三个 \(j\in\{4,10,16\}\) 之一及同一 \(\mathfrak p\) 普通射线。沿用原 \(\mathcal O,e_j,\xi_{\rm LT},\xi_{\rm cyc},\sqrt{17},\Omega_{p,0},d_j\) 及 \(T_j=\mathcal O(1)\widehat\nu_j^{-1}\)，避开§§8–10列出的固定有限素数。这里 \(\mathcal O\) 未分歧，故以 \(p\) 为一致化元。原 5 和 103 单位在完整 Iwasawa 塔的交换式经同一角色特殊化后，两个算子在 \(\mathcal O\) 上分别成为 \(25-\nu_j((5))=30\) 与 \(103^2-\nu_j((103))=103^2-103\)。在两边同时采用 \(\theta^{-1}\) 规范、除相应算子后，两条整 Soulé 类相等。换用原相同 Robert 十二次方、Artin 或 Kato 负号约定只引入§10逐项说明的单位。于是§8的 \(z_{j,1}\) 就检测 R804 的指定类在其原格的模 \(p\) 像。

### 11.1. 同一局部de Rham标架的整格

在 \(K_{\mathfrak p}=\mathbb Q_p\)，有 \(T_j=\mathcal O(2)\otimes U\)，其中 \(U\) 是秩一未分歧整格，算术 Frobenius 特征值 \(u=-\bar\pi_0^{-3}\)，晶体 Frobenius 特征值 \(q=p^{-2}u^{-1}\)。两个惯性特征 \(\epsilon^2,\epsilon^{-1}\) 使模 \(p\) 的 \(H^0\) 以及对偶 \(H^0\) 均零。因此 \(H^1(T_j)\) 是无挠秩一，模 \(p\) 约化正是全部 \(H^1(T_j/p)\)；有理 Bloch–Kato 有限局部条件等于全部 \(H^1(V_j)\)。

具体取任一整扩张 \(0\to T_j\to E\to\mathcal O\to0\)。扭 \((-2)\) 后在协变 \(D_{\rm cris}\) 的过滤指标为 \([0,2]\)。每一有理扩张为晶体；对这种区间长度 \(2\le p-2\) 的晶体表示的每一稳定格，Fontaine–Laffaille 在未分歧基域给强可除格，并且模 \(p\) 的函子全忠实、在短区间保持正合。在 Breuil 的反变叙述可先取对偶再用协变 \(D_{\rm cris}\)。有限未分歧系数扩张只须把原格的 \(\mathcal O\)-作用一并输送。[Breuil，*Une remarque sur les représentations locales p-adiques et les congruences entre formes modulaires de Hilbert*，Proposition 3](https://smf.emath.fr/system/files/2017-08/smf_bull_127_459-472.pdf)。

在这个格中，底项的权零基 \(\beta\) 满足 \(\varphi\beta=u^{-1}\beta\)；商的权二基有唯一 \(\mathrm{Fil}^2\) 提升 \(x\)。过滤严格正合给存在，底项的 \(\mathrm{Fil}^2=0\) 给唯一性。于是
\[
 \varphi(x)=p^2(x+b\beta),\qquad b\in\mathcal O.
\]
所有 \(b\) 都给强可除格，因 \(\varphi(\beta)\) 与 \(\varphi(x)/p^2\) 生成。固定两端后，各 \(b\) 给不同扩张，约化扩张为零当且仅当 \(\bar b=0\)。在原 \(D_{\rm cris}(E)\) 扭回，以 \(x',\beta'\) 表示相应基。现 \(\mathrm{Fil}^0\) 提升为 \(x'\)，\(\varphi(x')=x'+b\beta'\)，\(\varphi(\beta')=q\beta'\)。唯一 \(\varphi=1\) 提升为 \(x'+b(1-q)^{-1}\beta'\)。两提升的差给 Bloch–Kato 对数到 \(D_{\rm dR}(V_j)/\mathrm{Fil}^0\) 的值，交换差的方向至多改变其号。

R804(16) 给 \(t_{\rm cyc}^2d_j=\sqrt{17}\Omega_{p,0}^{-3}\otimes v_j\)。右侧在未分歧周期格中系数为单位，兼有对应 \(U\) 的实际 Galois 变换律。任何两个这样的未分歧单位基之比是 \(\mathcal O^\times\)，故 \(\beta'\) 与 \(d_j\) 只差单位。因 \(v_p(q)=-2\)，得到等式
\[
 \log_{\rm BK}H^1(K_{\mathfrak p},T_j)
 =(1-q)^{-1}\mathcal O\,d_j=p^2\mathcal O\,d_j.
\]
结合 R804(23) 的实际平方与 \(p^2\) Euler 因子，在前述原好素处，
\[
 \operatorname{loc}_{\mathfrak p}z_{j,1}\ne0
 \quad\Longleftrightarrow\quad I_{j,-2,p}\in\mathcal O_{\mathbf C_p}^{\times}.
\]

### 11.2. 固定代数截面的逐项模p量

R806(23)–(24) 规范化 \(D_{j,1}=\sigma^{34}P_j(x^3)\) 及 \(\nu_{D_{j,1}}=\theta^4\nu_{D_{j,17}}\)。这些系数及有界测度在原固定好素处整。对所有 \(x\in\mathbb Z_p^\times\)，\(x^{-2}\equiv x^{p-3}\bmod p\)，对 \(x\in p\mathbb Z_p\)，后一个正权函数模 \(p\) 为零。故在同一剩余系数扩张里直接有
\[
 I_{j,-2,p}\equiv
 \theta^{-4}\Omega_{p,0}^{\,p-3}(p-3)!
 [z^{p-3}]D_{j,1}(z)\pmod p .
\]
原测度变量没有改变；\(\theta,\Omega_{p,0},(p-3)!\) 都是单位。设 \(L=H_{34}(E_0[p])\)、\(\delta_j=\bar\nu_j\)。结合§10真实103单位指数得到
\[
 \mathrm{Cl}(L)[p]^{\delta_j}=0
 \quad\Longleftrightarrow\quad
 [z^{p-3}]D_{j,1}(z)\not\equiv0\bmod p .
\]
三条 \(j\) 分别成立。这涉及原 \(I_{j,-2,p}\) 的单位性；原 R806(41) 三项的线性和值和外部仍需不同的关系。

### 12.12. 原负二 \(p-3\) 系数在真实 Verschiebung 核上的公式

取原普通射线、\(\mathfrak p\mid p\)，\(p=6n+1\)，\(\pi=\psi_0(\mathfrak p)\) 且 \(\pi\bar\pi=p\)。在原 \(E_0:y^2=x^3+1\) 上令 \(t=1/\sqrt{x}\) 并取 \(y=-t^{-3}\sqrt{1+t^6}\) 的无穷支。对原 \(\omega_E=dx/(2y)\) 及 \(z=\int_O^P\omega_E\)，
\[
 z'(t)=(1+t^6)^{-1/2},\qquad z(t)=t+O(t^7).
\]
因此 \(x(z)=\wp(z)=z^{-2}+O(z^4)\)，\(y(z)=\wp'(z)/2=-z^{-3}+O(z^3)\)，与首项 \(+z\) 的标准奇 sigma 完全配对。若同时换另一无穷参数支就必须一并把 \(z\) 换号。原 \(D_{j,1}=\sigma(z)^{34}P_j(x(z)^3)\)，写 \(P_j(X)=\sum_{a=0}^{5}c_{ja}X^a\)，R806 已付首阶恰4。只删去先前规定的有限坏素。

### 12.1. 整个复乘法公式

对原 equianharmonic 周期格 \(\Lambda\)，准周期 \(\eta(\ell)\) 在 \(\Lambda\otimes\mathbb R\) 上为实线性；\(\omega\Lambda=\Lambda\) 与 \(\zeta(\omega z)=\omega^{-1}\zeta(z)\) 说明其复线性部分为零，故 \(\eta(\ell)=c\bar\ell\)。在标准 sigma 变换律中，\(\sigma(\bar\pi z)/\sigma(z)^p\) 的所有指数项因此相消。其余符号也相消。具体而言，标准符号为 \(\epsilon(\ell)=+1\) 若 \(\ell\in2\Lambda\)，否则为 \(-1\)；\(\bar\pi\) 在 \(\Lambda/2\Lambda\) 上可逆，\(p\) 奇，故 \(\epsilon(\bar\pi\ell)=\epsilon(\ell)^p\)。因此商为椭圆函数。其除子为 \([\bar\pi]^*[O]-p[O]\)，在 \(O\) 的首项为 \(\bar\pi z^{1-p}\)。

令 \(H=E_0[\bar\pi]\)，定义首一多项式
\[
 h(x)=\prod_{T\in(H-\{O\})/\{\pm1\}}(x-x_T).
\]
其除子与上商相同，\(h(\wp(z))=z^{1-p}(1+O(z^2))\)，故复上严格有
\[
 \sigma(\bar\pi z)=\bar\pi\,h(x(z))\,\sigma(z)^p.
\]
每个非零 H 点在所选 p 位的好模型中属有限 étale 核，在特殊纤维仍非零且互异。因而这些 \(x_T\) 全整，\(h\) 整约化恰为真实 Verschiebung 的核多项式。\(\mu_6\) 保持 H；对 \(x_T\) 的 \(\mu_3\) 作用没有非零固定点，因为 \(x_T=0\) 时 T 是三挠，\(p>3\)。故 \(h\in\mathcal O[x^3]\)，其 \(x\)-次数为 \(3n\)。给定 \(y\) 符号后，未再选取任何 theta 根单位。

### 12.2. 单个核多项式确定两个反向多项式

令 \(x_V(x)=x([\bar\pi]P)\)，为 \(x=x(P)\) 的有理函数。它在 \(H-\{O\}\) 每个点有二阶极，在 \(O\) 首项是 \(\bar\pi^{-2}x\)。于是 \(h^2x_V\) 为整模型上的多项式，次数 \(p\)，且 \(\bar\pi^2h^2x_V\) 首一。整性也从 Vélu 的逐点加法公式、核有限 étale、\(\bar\pi\) 是单位得到。其余各点无极。它与 \(x\) 有相同 \(\mu_3\) 特征，所以每个单项式的 \(x\) 次数同余1模3。令 \(U=t^6\)，并在模 \(\mathfrak p\) 的剩余域中置
\[
 H_p(U)=t^{p-1} h(t^{-2}),\qquad
 W_p(U)=\bar\pi^2 t^{2p} h(t^{-2})^2 x_V(t^{-2}).
\]
二者的常数项均为1，次数分别为 \(n,\le 2n\)。原数 \(x_V(P(t))=\bar\pi^{-2}t^{-2}W_p(U)H_p(U)^{-2}\)。

还可只用一个真实 \(h\)。对第一节复恒等式取两次不变导数 \(\partial_z=2y\partial_x\)，以 \((\log\sigma)''=-x\) 得 \(\bar\pi^2x_V=px-(\log h)''\)。在特殊纤维，分子满足
\[
 \bar\pi^2 h(x)^2 x_V(x)
 =4(x^3+1)\big(h'(x)^2-h(x)h''(x)\big)-6x^2h(x)h'(x).
\]
右边的 \(x^p\) 系数为 \(-2\deg h=1\bmod p\)，核对了 \(W_p(0)=1\) 及符号。

### 12.3. 真实 \(p-3\) 原导数

令
\[
 L(U)=\sum_{6k+1<p}\frac{\binom{-1/2}{k}}{6k+1}U^k.
\]
真实 \(z(t)\) 在次数 \(<p\) 的截断是 \(tL(t^6)\)。为改变剩余参数，使用
\[
 [z^{p-3}]D_{j,1}
 =\bar\pi^{3-p}\operatorname{Res}_{t=0}
    D_{j,1}(\bar\pi z(t))z(t)^{\,2-p}z'(t)\,dt .
\]
下面两个含 \(p\) 次幂的换元只需相对次数 \(\le p-7\)；这是初阶4与 \(z(t)^2\) 共同留下的精确上界。\(z(t)/t\) 在此范围整，\(\sigma(z(t))/t\) 亦整，常数均为1。后一整性可直接从 \(\wp(z)=t^{-2}\) 与 \((\log\sigma)''=-\wp\) 得到：先反转 \(z(t)\) 到所需精度，再由 \((\log(\sigma(z)/z))''=z^{-2}-\wp(z)\) 逐项积分两次，指数化后给 \(\sigma(z)/z\)。在相对次数 \(\le p-7\) 中所除的正整数和阶乘均小于 \(p\)，\(\wp(z)\) 的展开只需反转 \(z(t)\) 到次数 \(<p\)。故在所需截断中可将两单位的 \(p\) 次幂均换成1。没有将整条形式 \(z(t)\) 或复 sigma 声称为在该位分母任意有界。

代入整复恒等式和 \(x_V\)，得
\[
 \boxed{\quad
 [z^{p-3}]D_{j,1}\equiv
 \bar\pi^{36}\sum_{a=0}^{5}c_{ja}\bar\pi^{-6a}
 [U^{\,n-6+a}]\,H_p(U)^{34-6a}W_p(U)^{3a}
 L(U)^2(1+U)^{-1/2}\pmod{\mathfrak p}. \ }
\]
负次数系数约为零。具体而言，sigma 项贡献
\(\bar\pi^{34}t^{34}H_p^{34}\)，\(x_V^{3a}\) 贡献
\(\bar\pi^{-6a}t^{-6a}W_p^{3a}H_p^{-6a}\)。随后 \([t^{p-1}]\) 读 \(t^{36-6a}L^2 z'(t)\)。外系数在约化前是 \(\bar\pi^{37-p}\)，因为 \(\bar\pi\) 的剩余在 \(K_{\mathfrak p}\) 的素域 \(\mathbb F_p^\times\)，在约化中等于 \(\bar\pi^{36}\)；即使 \(c_{ja}\) 在更大剩余域也保持这次约化。

### 12.4. 两个原三挠点的全局留数

设 \(G(x)=h(x)^{34}P_j(x_V(x)^3)\)。其为 \(x^3\) 的多项式；确切表达为 \(\sum c_{ja}h^{34-6a}(h^2x_V)^{3a}\)，所以最高 \(x\)-次数至多 \(17(p-1)+15=17p-2\)。写 \(G(x)=\mathcal G(x^3)\)。取上式同一剩余域内的有理微分
\[
 \eta=-\bar\pi^{36}(y/x^{18})^p\,G(x)\,x^{-1}L(x^{-3})^2\,\omega_E.
\]
在 \(O\)，\(-y^p/x^p=t^{-p}(1+t^6)^{p/2}\)，其余新增幂从 \(t^{6p}\) 开始，故 \(\operatorname{Res}_O\eta=[z^{p-3}]D_{j,1}\bmod p\)。仅余可能极点是 \((0,\pm1)\)，\(y^{p-1}=(1+x^3)^{(p-1)/2}\) 使两点的留数相同。底 \(x\)-线的微分为
\[
 -\tfrac12\bar\pi^{36} (1+x^3)^{3n}G(x)L(x^{-3})^2 x^{-18p-1}\,dx.
\]
其在0的两份留数加上 \(O\) 留数等于零，因此
\[
 [z^{p-3}]D_{j,1}\equiv
 \bar\pi^{36}[X^{6p}](1+X)^{3n}\mathcal G(X)L(X^{-1})^2
 \pmod{\mathfrak p}.
\]
两种表述使用同一有限域核与原 \(P_j\)。两三挠点贡献相等只消去了这两个点之间的抵消。每个点处是完整高阶留数，其中各单项仍可抵消，尚未从此式得到无穷非零。

### 13.13. 原负二矩在每个 \(p^r\) 层的真实 CM 除法点 Fourier 表达

固定§12的原普通射线、\(E_0,\mathfrak p,\pi,\bar\pi,t,z(t),D_{j,1}\)。本文保 \(\mathbb Q_p\)-非零这个较弱目标。即使在第一层三个原系数均被 \(p\) 整除，以下逐层判据仍然适用。

### 13.1. 原规范 \(\sigma\) 的全阶普通整性

置 \(S(t)=\sigma(z(t))/t\)，首项1。令 \(f(t)\) 为 \([\bar\pi]\) 在该 \(t\) 中的正式群参数。此 \(t\) 与原光滑模型的 \(-x/y\) 互换整参数，因为 \(-x/y=t/\sqrt{1+t^6}\) 且线性系数1。故 \(f(t)\in t\,\mathcal O_{K_{\mathfrak p}}[[t]]\)，首项 \(\bar\pi t\)。§12关于全部 quasi-period 符号的复恒等式给
\[
 S(f(t))=\frac{\bar\pi t}{f(t)}\,t^{p-1}h(t^{-2})S(t)^p.
\]
需要的核 \(h\) 在这里取特征零整提升，来自全部真实 étale \(\bar\pi\) 分割点。右侧两显式因子都是整幂级数、常数项1。若已证 \(S\) 的前 \(k-1\) 项整，在 \(t^k\) 方程把未知 \(s_k\) 的两端系数收集，得 \((\bar\pi^k-p)s_k\) 为整。其括号模 \(p\) 非零。归纳得 \(S\in1+t\mathcal O_{K_{\mathfrak p}}[[t]]\)。因此对任意严格开单位圆盘上的正式点，\(S(t(P))\) 收敛且属于 \(1+\mathfrak m\)。这个步骤全用原复 Taylor 系数、原射线普通端和同一 Lubin–Tate 刚性化。

### 13.2. 单个 \(p^r\) 层的各个真实代数值

给定 \(r\ge1\)，取
\[
 \alpha=1+2\pi^r,\quad d=N_{K/\mathbb Q}\alpha.
\]
则 \(\alpha\equiv1\bmod2\)，\(d\) 奇。它在所选 \(\mathfrak p\) 为单位，\(d-1\equiv2\bar\pi^r\not\equiv0\bmod\mathfrak p\)。其全部 \(\alpha\)-分割点在该位都为 étale 核；这只需 \(\alpha\) 的主微分是单位，即使 \(\bar{\mathfrak p}\mid\alpha\) 也成立。定义
\[
 h_\alpha(x)=\prod_{T\in(E_0[\alpha]-\{0\})/\{\pm1\}}(x-x_T).
\]
它的次数为 \((d-1)/2\)，首一且在所选位整。由 \(\eta(\ell)=c\bar\ell\)、\(\alpha\) 在 \(\Lambda/2\Lambda\) 可逆以及首项，可逐字对 \(\alpha\) 应用§12的证明，给
\[
 \sigma(\alpha z)=\alpha h_\alpha(x(z))\sigma(z)^d .
\]
先将两边拉回 \(t\) 原正式幂级数，再用第一节得到的整收敛。因此在每个 \(P\in E_0[\pi^r]-\{0\}\) 的正式盘内成立。此处 \([\alpha]P=P\)，对非零 \(t=t(P)\) 约去一个 \(t S(t)\)，准确得到
\[
 \boxed{\
 S(t(P))^{d-1}=
       [\alpha t(P)^{d-1}h_\alpha(x(P))]^{-1}.\
 }
\]
右端在 \(P\) 的有限局部域中是 \(1+\mathfrak m\) 的代数数，因为 \(x=t^{-2}\)、\(h_\alpha\) 首一且整、\(\alpha\equiv1\bmod\mathfrak p\)。\(d-1\) 是单位，故在 \(1+\mathfrak m\) 中有唯一指定 Hensel 根，即原 \(S(t(P))\)。各 \(x(P),t(P)\) 都是代数数，其中 \(t\) 的平方根按原 \(y\) 负支唯一确定。该有限选择没有改变原 \(\sigma\) 的 Tate 基或选取自由的标量。

### 13.3. 原 Amice 测度的逐层 Fourier 反演

采用 R804、R806 的原普通固定 Tate 基和周期 \(\Omega_{p,0}\)。它们给正式同构 \(\widehat{\mathbb G}_m\to\widehat E_0\)，恒等点处的复合对数为 \(\Omega_{p,0}\log(1+T)\)。记 \(P_\xi\) 为 \(T=\xi-1\) 的像，\(\xi\in\mu_{p^r}\)；这是原 \(\pi^r\) 核的同一个标记，不能自行更换 \(k\mapsto ck\)。对 \(\xi=1\) 置 \(A_j(1)=0\)，对其余 \(\xi\) 置
\[
 A_j(\xi)=t(P_\xi)^{34}S(t(P_\xi))^{34}
                 P_j(x(P_\xi)^3).
\]
由同一 Amice 变换与原代数 theta 公式的正式复合相等，以及第一节收敛和原形式同构的整性，此数就是 \(\int_{\mathbb Z_p}\xi^x\,d\nu_{D_{j,1}}(x)\)。尽管 \(\log(\xi)=0\)，这里用的是原复合幂级数在圆盘内的收敛值，无须也不能先在另一个复合展开中把 \(\log(\xi)\) 单独代零。每个 \(A_j(\xi)\) 按第二节给出的真实有限域中的代数数与指定局部根确定。

有限角色正交现在给确切等式
\[
 w_{j,r}(k)=\nu_{D_{j,1}}(k+p^r\mathbb Z_p)
  =\frac1{p^r}\sum_{\xi^{p^r}=1}\xi^{-k}A_j(\xi).
\]
虽有 \(p^{-r}\)，左端的原有界整测度给 \(w_{j,r}(k)\) 整。以 \(1\le k<p^r\) 的真整数代表，作
\[
 J_{j,r}=\theta^{-4}\!\!
 \sum_{\substack{1\le k<p^r\\ p\nmid k}}
      k^{-2}w_{j,r}(k).
\]
若 \(x\equiv k\bmod p^r,\ p\nmid k\)，则 \(x^{-2}-k^{-2}\in p^r\mathbb Z_p\)。用 R806(24) 的 \(\theta^4\) 同一变量测度因子，逐完整陪集积分得到
\[
 v_p(I_{j,-2,p}-J_{j,r})\ge r,\qquad
 I_{j,-2,p}\ne0\quad\Longleftrightarrow\quad
       \exists r\ge1\ \ v_p(J_{j,r})<r .
\]
在§11的 \(h_{\delta_j}>0\) 情形，第一层会在模 \(p\) 消失；本式仍保所有更深层，且每一层只读原代数 CM 分割点。它尚未给出能保证 \(v_p(J_{j,r})<r\) 的层数，也未给无穷多个不同 \(p\) 的非零结论。

### 14.14. 原负二矩为零时双变量 Katz 增广的二阶整除和邻近非自对偶经典值

固定 R804、R806 的原普通射线和一个 j∈{4,10,16}。记 ψ=ψ₀，ν=ηⱼψ⁻¹ψ̄²，ννᶜ=N，原分支为 𝒦=𝒦^{prim}_{34δ}。采用原算术互反；带帽的 avatar 在公式中按此读。本文固定的是原负二值，在特定外部线性组合上的应用另需 R806(41) 与外部 W 的原接口。

### 14.1. 原两方向的一阶导数

E. de Shalit, *Iwasawa Theory of Elliptic Curves with Complex Multiplication* (1987), II.6.4(9),(10)，其证明(13)–(15)，及 II.6.5(17),(18)，pp.93–95。取 ε=ν⁻¹，则书中对偶为 (εᶜ)⁻¹N⁻¹，故原角色变量 χ 的对偶为 ιχ=N(χᶜ)⁻¹。模数正是 34δ，对每个整除它的素位真正分歧。书中 II.6.4 的证明在相容分解 G_full=G×H、G≃Z_p² 上固定 ε_H，并明确 W_padic 只依赖 ε_H；(9)的其余因子 ε(σ_{−1}) 是所选局部 −1 的 Artin 元，阶至多2。R806(36),(37)已在真实 ηⱼ、原 2/3/17 标记给出 W_padic=−i∏_{v∤p∞}W_v=−1，ε(σ_{−1})=−1。因此 de Shalit 的同一规范在这个完整同驯分支的乘子是 +1。原 p 不整除固定驯射线阶和 2，H 的整个角色在这里固定。同一普通 CM 周期基的变化只以可逆解析因子改写函数；以下消失阶对这种改写不变。

在 ν 处平移，F(ξ)=𝒦(νξ)。此作用在 ξ 上恰为 ξ↦(ξᶜ)⁻¹。对 pro-p 群选 c 的正负本征整基 γ_c,γ_a（2 可逆），置 1+T_c=ξ(γ_c)，1+T_a=ξ(γ_a)。则 ι(1+T_c)=(1+T_c)⁻¹，ι(T_a)=T_a。用严格整变量 S=((1+T_c)−(1+T_c)⁻¹)/2，此时 ι(S,T_a)=(−S,T_a)。同一 de Shalit 规范的 F 在 S 中为偶；即使写作 U·F、U 为可逆解析因子，F(0,0)=0 时 S 的一阶系数仍为零。

R806(33) 的精确来源给 𝒦(ν)=34²cⱼθ⁹Ω_p I_{j,−2,p}²。若原 I=0，则 F(0,0)=0。反循环轴上的原投影恰为 R811 §3 的 C(T)=ℒ_v(φ)（R811(8) 的互反转换），T 可能作可逆变换 T↦(1+T)⁻¹−1，周期基可能乘解析单位。R811(22),(23)使用原 34δ 的 C 和具有其真实导子的伴随 A，给
   B(T)²=u(T) C(T) A(T),  A(0)≠0,  u∈𝔽[[T]]ˣ.
因此 B(0)=0，ord₀ C≥2；无需 A(0) 是整单位。由两个整基本征方向得 dF(0,0)=0。把原整 Katz 测度用 ν 平移依然整（ν 的 p-adic avatar 取整单位），故
   F ∈ (T_c,T_a)² 𝒪̂^{ur}[[T_c,T_a]].
在有理完成环中证明的导数为零是真的系数为零，此处无反演 p 的整除损失。由此单个同驯 ξ 在两生成元取值与1模 pʳ 相等时，v_p(𝒦(νξ))≥2r。原典另见 F. Castella, *Tamagawa number conjecture for CM modular forms and Rankin–Selberg convolutions*, Thm.2.2.1、Prop.2.3.1，https://arxiv.org/html/2407.11891v3 。此结论只以原 I=0 为假设。

### 14.2. 真正同驯且绝对收敛的相邻权

普通 p≡1 mod 3，p>3，故 6|p−1。对 r≥1 令 u=(p−1)p^{r−1}，A=2u−1，B=2−u，χ_r=ηⱼψᴬψ̄ᴮ，故 χ_r/ν=(ψ²/ψ̄)ᵘ。两个固定普通 CM avatar 的值在 Z_pˣ；u 杀尽其 Teich 部分且 (1+pZ_p)ᵘ⊂1+pʳZ_p。原 ηⱼ 在完整射线均相同，且 away-p 的 ψ 的有限惯性值在 μ₆，6|u；故 2/3/17 的原导子和有限分歧均保留。这保证同一完整驯分支、两个 pro-p 方向均模 pʳ 接近。

在原算术互反下 Castella Thm.2.2.1 给出两个普通因子 1−χ_r(𝔭)/p、1−χ_r(𝔭̄)⁻¹。因为 v_p(χ_r(𝔭))=A，v_p(χ_r(𝔭̄))=B，两个因子均为单位。其复数因子为 Γ(A)、固定 CM 周期及 (√|D_K|/(2π))ᴮ、L(χ_r⁻¹,0)。对每个与导子互素的 𝔟，|χ_r(𝔟)⁻¹|=N𝔟^{−(1+u)/2}。所有复嵌入上的原 Euler 积绝对收敛且不零，且由 ζ_K((1+u)/2)−1 的界，L(χ_r⁻¹,0)→1。每个 χ_r 的真实 Katz 值因而非零；若其中任何一个 v_p(𝒦(χ_r))<2r，就足以推出 I≠0，第一层是否为 p 单位无关。

### 14.3. Gamma 在同时跨 p、跨 r 比较中的成本

在采用两指数同时按 u 作整数移动的族内，写 A=−1+a u、B=2+b u。插值 A>0、B≤0 要求 a≥1、b≤−1。用复 Euler 积的直接绝对收敛要求 A+B>2，故 a+b≥1，于是 a≥2；最小 a=2 强迫 b=−1。前段所取 Γ 自变量在此类恰为最小。Legendre 给
   v_p(Γ(2u−1))=v_p((2u−2)!)=2p^{r−1}−r.
例如其余数位和为 r(p−1)−2。即便把 Γ 从插值值完全除去，从双变量二阶整除得到的剩余下界也仅有 3r−2p^{r−1}，在 p>3、r≥2 时为负。此式只估计除去 Γ 后的量，并未假设复周期归一的代数 L 值本身为 p 单位。在复端，固定周期及 2π 的对数贡献 O(u)，真实 L→1；保留 Γ 的复插值绝对值有对数 2u log u+O(u)。所以这组双重整除和复非零仍缺一个同时控制分母和复增长的新输入。逐层真实代数 CM 分割点的 J_{j,r} 可检验较弱的有理非零，见§13。

### 15.15. 原各层 Fourier 输入的去根、所有复嵌入的界及固定整分母

取 E₀:y²=x³+1，K=Q(√−3)，j∈{4,10,16}，固定 θ 截面 Dⱼ(z)=σ(z)³⁴Pⱼ(x(z)³)，deg Pⱼ≤5，O 处阶至少4。对 R804、R806 的普通 p>3、所选 𝔭=(π)，r≥1，取真实 P∈E₀[πʳ]。在所选 p-adic 形式盘记 s(P)=t(P)S(t(P))，S(t)=σ(z(t))/t。§13已由 V 的真 σ 恒等式证明 S∈1+t𝒪[[t]]。以下给 Aⱼ(P)=s(P)³⁴Pⱼ(x(P)³) 的全球代数表达，Aⱼ(O)=0。

### 15.1. 固定的代数群表示与有理函数

Tr(πʳ𝒪_K)=Z。确实，对任何有理素数 ℓ，若全迹包含于 ℓZ，因为 πʳ𝒪_K 是理想，迹对偶给 πʳ𝒪_K⊂ℓ𝔇⁻¹。对 ℓ≠3,p，右理想在每个 ℓ 处赋值为1，左理想为0。对 ℓ=3，右理想在 δ 处赋值2−1=1，左边为0。对 ℓ=p，右理想在 𝔭̄ 赋值1，左边为0。故没有这样的 ℓ。取 b∈πʳ𝒪_K，Tr b=1；q=N b>0。令 α₊=1+2b、α₋=1−2b，d₊=1+2+4q，d₋=1−2+4q。它们为奇范数，在形式 𝔭 处可逆，并且 [α₊]P=[α₋]P=P。

对每个这类 α，h_α(x)=∏_{U∈(E₀[α]∖{0})/{±}}(x−x(U))∈K[x] 首一；核稳定于 G_K。原 σ(αz)=αh_α(x(z))σ(z)^{Nα}，由相同 η(ℓ)=cℓ̄、α mod 2=1 及首项固定。形式复合后代入 P≠O，得 s(P)^{d_±−1}=(α_± h_{α_±}(x(P)))⁻¹。q(d₊−1)−(q+1)(d₋−1)=2，故
   R_r(P)=s(P)²=(α₋h_{α₋}(x(P)))^{q+1}/(α₊h_{α₊}(x(P)))^q ∈K(x(P)).
两分母因 P∉kerα_± 而非零。此法同时给出该函数于任一 𝔭 处的原分支，并表明其在有限集合 E[πʳ]∖{0} 上与 b 无关。若换层，重叠点上的值也相同。于是 Aⱼ(P)=R_r(P)¹⁷Pⱼ(x(P)³) 完全在原截面系数域与真分割域的合成中。

### 15.2. 所有复共轭的一致界

在任一复嵌入下取 P 的椭圆对数 z，置 N(z)=|σ(z)|exp(−c|z|²/2)。这里 c 为实数，由 η(ℓ)=cℓ̄ 和共轭对称性（或 Legendre 周期关系）可见。σ 的准周期公式给 N(z+ℓ)=N(z)。又 N(αz)=|αh_α(x(z))|N(z)^d。若 αP=P，左端即 N(z)，故 |αh_α(x(P))|=N(z)^{1−d}。代入有理函数 R_r 得 |R_r(P)|=N(z)²。若嵌入交换 π 与 π̄，同样作用在共轭的 α_± 及共轭格上，公式仍成立。因此
   |Aⱼ(P)|=N(z)³⁴ |Pⱼ(x(z)³)|.
右边是固定紧复椭圆上的连续函数：O 处 N(z)=O(|z|)，x(z)=O(|z|⁻²)，总阶至少 34−6·5=4。三个截面及全部固定系数嵌入仅有限多个，故存在固定 M，使对所有 p,r,P 及其复嵌入均 |Aⱼ(P)|≤M。

### 15.3. 有限处的整性

对任意 α≡1 mod 2、α≡1 mod πʳ、d=Nα>1，已在选定 𝔭 处证 s(P)^{d−1}=1/(αh_α(x(P)))。两边平方并用第一节，因此得到全球代数数恒等式 R_r(P)^{d−1}=(αh_α(x(P)))⁻²，可在任何有限处逐个选用 α。

先取残特征 ℓ∤6p 的处。用普通整数 α=1+2ℓpʳ，它满足上段两同余且为 ℓ 单位。E₀ 在该位有良好约化，原短模型光滑。ker[α] 是有限 étale，其所有非零点约化为非零且互异，因此所有 x(U) 整。P 为素于 ℓ 的 p 幂阶点，约化非零，[α]P=P，故其约化不能等于任一核点的正负（否则 [α]P 的约化会为零）。代入各因子 x(P)−x(U) 均为单位。故 αh_α(x(P)) 为单位，R_r(P) 为单位，且 x(P) 整。这个证明逐位更换 α，避免从某一个庞大核多项式的系数分母猜竖支撑。

若 v|p，取整数 α=1+2pʳ。E₀ 仍良好约化，α 是单位，非零核的 x 坐标仍整。在 v|𝔭̄ 时 [πʳ] 在该模型 étale，故 P 的约化非零，同前给 R_r(P) 单位、x(P) 整。在 v|𝔭 时所有 E[πʳ] 属形式盘，v(x(P))<0。每项 x(P)−x(U) 赋值 v(x(P))，因而 v(R_r(P))=−v(x(P))>0。于是
   v(R_r(P)¹⁷ x(P)^{3a})=(3a−17)v(x(P))≥0,  0≤a≤5.
对 P=O 已另行定义0。

在残特征 2 或3 的固定坏处，j(E₀)=0 故 E₀ 潜在良好约化。取与 p,r 无关的一次有限扩域，在该处取整光滑广义 Weierstrass 模型，令原 x=u²x′+w，其中 u≠0,w 固定。取相同整数 α=1+2ℓpʳ。延拓到良好模型后，ker[α] 全部 étale，P 也是素于 ℓ 的非零点，且 [α]P=P。故 x′(P), x′(U) 皆整；约化不同于 ±U 仍给 x′(P)−x′(U) 是单位。在余特征2也可用广义 Weierstrass 模型的 Kummer 映射 x′；同一有限 x′ 纤维的几何点仍只有 Q 与 −Q。因而在这一扩域中
   v(αh_α(x(P)))=(d−1)v(u),   v(R_r(P))=−2v(u),
   v(x(P))≥min(2v(u),v(w)).
同一界下传到原代数数赋值（统一以 v(ℓ)=1），与 p,r 无关。截面 Pⱼ 的固定代数系数仅有固定有限分母。综合所有位，存在一个固定正整数 D，使得 D Aⱼ(P) 在每个 p,r、每个 P 处都是全局代数整数。结合第二节，其全部复嵌入绝对值≤DM。

### 15.4. 原有限 Fourier 读数仍有的分母

n=pʳ，使用原 Lubin–Tate Tate 基的 P_ξ。w_r(k)=n⁻¹∑_{ξⁿ=1}ξ⁻ᵏ Aⱼ(P_ξ)。上节说明 D n w_r(k) 全局整，且在目标 𝔭 处 w_r(k) 由原整测度本已整。三角不等式给 |w_r(k)|≤M；复 Fourier 的 Parseval 等式进一步给 ∑_{k mod n}|w_r(k)|²=n⁻¹∑|Aⱼ(P_ξ)|²≤M²。J_r 的 k⁻² 权有总实绝对值≤ζ(2)，同样给一致复界；目前尚需控制其跨层分母。用模 n 的整代表代 k⁻² 会保持目标位 n 精度，却可能将权的复绝对值提高到 n 的量级。以上结果未认定某个 J_r 模 pʳ 非零。

### 16.16. 原负二各层 Fourier：互补 CM 同源的固定次数 theta 与两个 p 位

沿§15固定 m=34，n=pʳ，a=πʳ，b=π̄ʳ，H=E[a]，H′=E[b]，p>m+1，排除固定系数域的分歧及原截面系数的固定分母。H 和 H′ 为互补循环群，各阶 n。固定 R806 的原 Lubin–Tate 标记 P_ξ∈H、ξ∈μₙ；绝不任意重选单位倍。对任意复全纯 theta 截面 D(z)=σ(z)^m f(x(z),y(z))，其中 f 极点只在 O 阶≤m，记其约化度量截面 θ_D(z)=exp(−mc|z|²/2)D(z)。这里 η(ℓ)=cℓ̄，且 c Im(ℓ̄₁ℓ₂)∈πZ 由 Legendre 关系。在有理系数截面上，有限集 H 的 A_D(P) 采用§15的真实代数函数 s(P)^m f(P)。在 O 的值为 D(0)。

### 16.1. 恢复全复相位

对 P∈H 唯取 w∈H 满足 bw=P，写 w=ℓ/a。以 z=bℓ/a 作 P 的复代表，则 |z|²=|ℓ|²。§15的 B∈a𝒪_K、Tr B=1 和 α_±=1±2B 给 (α_±−1)z=±2Bz∈2Λ。一次 σ 的奇半周期符号为1，约化一次截面平移的相位是 exp(±c(B̄−B)|z|²)=exp(±c(B̄−B)|ℓ|²)=1，因为 Bℓ 和 ℓ 同为周期。将§15同一 Bezout 指数作用于未取模的复准周期式，给 s(P)²=exp(−c|z|²)σ(z)²。因而 A_D(P)=θ_D(bw)，对 w 的周期代表无关。a,b 交换时同理。本段将先前的绝对值等式提升到原相位。

### 16.2. 精确 Fourier 交换

对度 N=mn 的约化 theta 写
   (T_v θ)(z)=exp(−Nc(v̄z−vz̄)/2) θ(z+v).
它仍是约化全纯截面，当 Nv∈Λ 时保持原准周期。定义配对
   B_N(h,u)=exp(Nc(h̄u−hū)).
故 T_h T_u=B_N(h,u) T_u T_h。若 h,h′∈H，以 ℓ/a、ℓ′/a 提升，则组合 T_h T_h′ 相对 T_{h+h′} 的相位为 exp(i m c Im(ℓ̄ℓ′))=1，因 m 偶。换任一提升的相位同样为1；在 H′ 完全相同。在 E[n] 中标准 Weil 交替配对完美，H、H′ 为互补的极大各向同性群，B_N 为该配对的 m 次幂（若交换取向则为其逆），故在 H×H′ 完美。

记 V_m 为真固定度m截面空间，内积用上述度量与复椭圆上的概率 Haar 测度；U_d θ(z)=θ(dz)，d=a,b。两者是由满射的 Haar 保持性给出的等距嵌入 V_m→V_N。U_b θ 是全 H′ 的固定向量，U_a θ 是全 H 的固定向量，直接代入 T_v 即得。反之 H 固定子空间恰为 U_a V_m：若T_h θ=θ，则 θ(z/a) 按 z→z+ℓ 的准周期恰为度m的同一相位，且保持约化全纯。定义
   Π_χ=n⁻¹∑_{h∈H}χ(h)⁻¹T_h,       Φ_ab=U_a†U_b.
这些是 H 各特征的正交投影，U_a Φ_ab=Π₁ U_b。取 χ_k(h)=ξᵏ，其中 bh=P_ξ；由完美性唯取 u_k∈H′ 使 B_N(h,u_k)=χ_k(h) 对所有 h 成立。于是 T_{u_k}Π₁ U_b θ=Π_{χ_k}U_b θ。令 Q_k=a u_k，且 u_k=k u_1，Q_k=k Q_1。将原投影在 z=0 求值，应用第一节两次，得到
   w_{D,r}(k)=n⁻¹∑_ξ ξ⁻ᵏ A_D(P_ξ)=A_{Φ_ab D}(Q_k).
对于初始复截面，后一种 A 先由§15的全纯代数基和真实 R_r(Q) 线性组合定义，不须预设 Φ 的系数代数。这个公式也适用于 k=0，Q_0=O。

由于 H′ 平移为等距，所有投影的范数相等，n 个平方范数之和恰为 ||D||²。故 ||Φ_ab D||²=||D||²/n。固定有限维 V_m 的 sup 范数由其 L² 范数控制，得 |w_{D,r}(k)|≤C_D/√n，同时对原固定 D 的所有复共轭成立。又 Φ_ba=Φ_ab†，极化得到精确恒等式 Φ_ba Φ_ab=Id/n。全步骤没有去掉 Weil 平移的相位。

### 16.3. 有理性和原 Galois 标记

在 K 上用 σ^m 乘以 1,x^i,yx^i 的真极阶≤m基，极阶为 0,2,3,…,m。对基的每个 D，所有原 w(k) 代数；所有 A 的基于 Q_k 的求值代数。n>m 个相异点上的求值是单射，因非零度 m 的全纯截面总零阶 m。因此由第二节的线性系统，Φ_ab 的矩阵代数。若 g∈G_K，在 E[a] 的标量为 λ(g)，在 E[b] 为 λ̄(g)，在 μₙ 的标量为 λ(g)λ̄(g)（Weil 配对）。故原 Fourier 换标严格是
   g(w_{D,r}(k))=w_{gD,r}(λ̄(g) k),    g(Q_k)=Q_{λ̄(g) k}.
两边对齐，配合求值单射，说明 Φ_ab 在上述基上的矩阵属于 K。对不固定 K 的 g，a,b 互换，gD 同取共轭；原标记传至共轭 µₙ→E[b]。第二节的复绝对值估计同样对该交换成立。特别地，w_{D_j,r}(k) 在原系数域与 K(E[b]) 的合成内。

### 16.4. 两个 p 位的真实系数格

在 𝔭 处，对上述整基的 D，S(t)^m t^m f(x(t),y(t)) 整，故与原 Tate 基复合是整 Amice 测度；每个 w(k) 皆整。对输出在 E[b] 的 n 个点求值。它们约化仍 n 个相异的点，因为 [b] étale，且 O 以外的 R_r(Q) 是单位（§15逐位选 α 的证明）。若 Φ_ab D 的整基坐标有分母，以最低赋值把它放缩成 primitive 整截面；该截面在 n 个相异约化点同时为零，故为零，矛盾。因此 Φ_ab 整。这里用的是光滑短模型上同一极阶基的约化，0,2,…,m 互异确保约化后仍线性无关，且 m>0 时基的维数 m 正确。

若输入 D primitive，原形式盘 t 序列的首个模 p 非零阶 h≤m，因为非零模 p 度m截面在 O 阶至多 m。若 D 的任意低阶 t 项模 p 为零，同样适用于 z 序列，因 t/z 是单位且 p>m+1 排除 m 阶以内正式群对数的分母。单位 Ω_{p,0}、h! 和 [zʰ]D 给出原正矩 ∫xʰdν_D 是单位。模 p 它也等于 ∑_k kʰ w(k)（h=0 时权全为1），故某个 w(k) 为单位。因此整矩阵 Φ_ab 的约化是单射，故在 𝔭 属 GL_m(𝒪)。换 a,b 在 𝔭̄ 得 Φ_ba∈GL_m(𝒪_{𝔭̄})，结合 Φ_ba Φ_ab=Id/n 知 n Φ_ab∈GL_m(𝒪_{𝔭̄})。结论对固定不分歧系数扩域仍成立。

对 D_j 的角型4，Φ_ab 保持它：同时旋转 z→υz（υ∈μ₆）与两拉回交换，且将 Π₁ 的全 H 求和仅作置换。令 D′=n Φ_ab D_j，其在 𝔭̄ 属 primitive 整截面。记 h=ord_O(D′ mod 𝔭̄)，则 h∈{4,10,16,22,28,34}。对 unit k，Q_k 是 primitive b-分割点，在 𝔭̄ 的形式盘有 v(t(Q_k))=1/φ(n)。整个 t 序列整，h 以下的系数因不分歧而赋值至少1，h 阶系数是单位。由 h/φ(n)<1 知其为唯一最低项，因此
   v_{𝔭̄}(w_{j,r}(k))=−r+h/φ(n),         (k,p)=1.
这里 h 可依赖 j,p,r 及系数嵌入。另一方面，𝔭 处所有 w 整；在那里原单位正四矩说明至少一个 unit k 上 w 是单位。以上 p 位上下界均在原规范内。

### 16.5. 整个指定负二和的共轭位补偿

取原有理权 a(k)=k⁻²，或取任意在 𝔭 和 𝔭̄ 均与 k⁻² 模 pʳ 相等的权，1≤k<n、p∤k。记 W=∑ a(k) w_{j,r}(k)。取 υ∈μ₆ 的生成元，在 𝔭̄ 令 c 是 υ 模 b 的普通整数代表。Q_{ck}=[υ]Q_k；在这处原 t 及 σ 的角型给 w(ck)=υ⁴ w(k)，可作真代数等式理解。又 a(ck mod n)≡υ⁻²a(k) mod pʳ。因此重排后的 W 与 υ² W 的差有赋值至少 r+min v_{𝔭̄}w = h/φ(n)。因为 1−υ² 是单位，v_{𝔭̄}W≥h/φ(n)>0。该补偿属于整个单位和；单个陪集仍有上节精确负赋值。若用整数权，固定 D 以外所有 ℓ≠p 的整性来自§15，故 D W 为全局代数整数。若原 I=0，则同一带固定 θ⁻⁴ 因子的整权近似在 𝔭 处赋值至少 r。当前仍需能利用这些估值且有足够复增长的整权，或直接找某层 v_{𝔭}W<r。

### 17.17. 去掉共轭 CM 分母后原 Fourier 同源算子构成固定有限集合

固定原 E₀、m=34，p>m+1 各普通素数，a=π、b=π̄，n=pʳ。写 Φ_r=Φ_{aʳ,bʳ}，H_{p,r}=bʳΦ_r。§16的原 Fourier 求值、全部磁平移标记与固定代数极阶基均保留。

### 17.1. 两个整格的一致量词

约化复截面记 θ(z)=exp(−mc|z|²/2)σ(z)^m f(x,y)，f∈H⁰(E,𝒪(mO))。对整个 K-线性极阶基 1,x,x²,… 与 y,xy,…（极阶 0,2,3,…,m 各取一项），§16已逐基证明 Φ_r 定义于 K。在 𝔭 的良好模型上，用该基的 𝒪_{𝔭}-格 L。对每个整格元素 D，其原 Amice 测度整，故整 n 个 Fourier 值 w(k)。输出截面 Y=Φ_r D 的 n 个 E[bʳ] 求值正是这些 w(k)，包含 O 处的常数。n 个点约化互异，非零点所用的 R(Q) 在此处均为单位。若 Y 有分母，在其最低坐标赋值处归一成 primitive 整截面，则该非零约化截面在 n>m 个点全为零，矛盾。因此 Φ_r(L)⊂L。

更强地，对每个非零剩余向量 d∈L/𝔭L，任选整提升 D；原截面 mod 𝔭 非零，在 O 的首非零阶 h 至多 m。所用不变微分的 z 与 t 互换至 h 阶在 p>m+1 时整，首系数1；故 Ω_{p,0}^h h![zʰ]D 为单位。此真正矩 mod p 等于 ∑_{k mod n} kʰ w(k)（h=0 时 k⁰=1），所以至少一个真实 w(k) 是单位。如果 Φ_r d=0，所有 w(k) 都应在极大理想里，矛盾。这对每个 d≠0 都成立，故 Φ_r mod 𝔭 为单射；矩阵方阵，于是 Φ_r∈GL(L)。交换角色后 Φ_{bʳ,aʳ}∈GL(L_{𝔭̄})，而 Φ_{bʳ,aʳ}Φ_r=Id/n。因此 nΦ_r∈GL(L_{𝔭̄})。在 𝔭，bʳ是单位；在 𝔭̄，bʳ/n=a^{-r}是单位。故 H_{p,r} 同时在两个 p 位整可逆。上证保留所有整提升和每个剩余向量，未用某一个原特征截面的单个单位值代表整个整格。

### 17.2. 固定其余分母与全部复绝对值

对 ℓ∤6p，原固定极阶基 D 的所有 A_D(P) 在每个 ℓ 位整。证明与真实 D_j 的§15相同：m 阶极点已被 R^{m/2} 补偿，非零 p 幂点在好位约化非零，R(P) 单位（逐位取 α=1+2ℓpʳ）。因 ℓ∤n，所有 w(k) 整。非零 Q_k 在互补 étale 群的 n−1>m 个相异约化点，R(Q_k) 仍是单位。故用上节最小赋值及最多 m 个零的论证，Φ_r 的每个基坐标在这个 ℓ 位整。

对 ℓ=2,3，固定一个与 p,r 无关的潜在好扩域和同一广义 Weierstrass 模型 x=u²x′+w、y=u³y′+s x′+t。基上每个固定 f 在新坐标上仅有固定分母，且对任何非零 p 幂点 v(R(P))=−2v(u)，来自§15逐位素于 ℓ 的真实 α-核。故所有 A_D(P) 有固定共同分母，O 处是固定首项；同样适用于 w(k)。在目标模型把 f_Y 的极阶坐标改用 1,x′^i,y′x′^i；此坐标与原坐标基的变换矩阵及逆固定。对每一非零 Q_k，f_Y(Q_k)=w(k)/R(Q_k)^{m/2} 有同一固定分母。清掉这一固定数，此时 n−1>m 个互异好模型约化点上的求值均整。若坐标仍有分母，取原最低赋值会得到非零约化截面在超过 m 个点同时为零，又矛盾。下传并改回固定原基，得到 Φ_r 在 2,3 的固定分母界。bʳ 是代数整数，于这些位为单位。

因此有与 p,r 无关的整数 D₀，使 D₀H_{p,r}∈M_m(𝒪_K)。复端严格 Hilbert 范数是 ||Φ_r v||=||v||/√n，|bʳ|=√n，故 H_{p,r} 为等距变换。K 两个复嵌入的绝对值一致（逐矩阵元亦然），在固定基上所有矩阵元均被同一常数界定。固定分母的 𝒪_K 在 C 为格，故不同 p,r 的 H_{p,r} 属于同一个真正有限的矩阵集合。

### 17.3. 精确各次幂与规范线丛

以 U_d^{(m)} 表示由 V_m 到 V_{mN(d)} 的同一约化 theta 拉回，(U_d θ)(z)=θ(dz)。这是原选择的规范：偶数 m 消去全部 σ 半周期奇号；线丛的原刚性化用 θ(z) 的乘子 exp(mc(ℓ̄z−ℓ z̄)/2) 及 O 处 trivialization 固定。因 |d|²=N(d)，复合 U_{d₁}^{(mN(d₂))}U_{d₂}^{(m)}=U_{d₁d₂}^{(m)} 原样成立。Φ_r 是 V_m→V_{mpʳ}→V_m，依次用 U_{bʳ}^{(m)} 与 (U_{aʳ}^{(m)})†。后者等于在度 mpʳ 上用规范磁平移投影 Π₁ 再以 U_{aʳ}^{(m)} 降回 V_m。特别地，把 Π₁ 在 z/aʳ 求值并令 h=ℓ/aʳ，可得始终在固定 V_m 上作用的精确公式，ρ=b/a：
   (Φ_r θ)(z)=p⁻ʳ ∑_{ℓ∈Λ/aʳΛ} exp(−mc(ℓ̄z−ℓ z̄)/2) θ(ρʳ(z+ℓ)).
每项对 ℓ 的改变依赖的附加相位为 exp(i m c Im(ℓ̄₁ℓ₂))=1（ℓ₁,ℓ₂ 都为周期，m 偶）；也可直接由§16 T_h 的良定义得到。途中未把两个无刚性化同构的截面空间仅按比例辨认。

在 Φ_rΦ_s 中，第二层的 Λ/aˢΛ 代表取 bʳh，h 遍历一套代表；b 在 a 处可逆。最终 theta 的参数是 ρ^{r+s}(z+ℓ+aʳ h)。两层指数中含 z 的系数恰为 overline{ℓ+aʳh}，只多出因子 exp(−imc Im(overline{aʳh}ℓ))=1。ℓ+aʳh 恰遍历 Λ/a^{r+s}Λ，两个正规化平均的乘积是 p^{−r−s}。故 Φ_rΦ_s=Φ_{r+s} 精确成立，进而 H_{p,r}=H_{p,1}ʳ。由第二节的固定有限集合及可逆性，存在固定正整数 R，独立于 p，使每个 H_{p,1}ᴿ=Id（例如取所有实际有限阶的公倍数）。因此 r 为 R 的任意正倍数时，原标记及原截面严格满足
   w_{D,r}(k)=b⁻ʳ A_D(Q_k).
特别地，在 𝔭̄ 的 primitive 负赋值公式中原 D_j 的首系数 [z⁴]=1，故 h=4。这个固定回返独立于 p；对整权及原 Y-unit 负二和的非零还需进一步论证。

§18起续于[原负二全局迹与外分母](R1076-original-negative-two-global-traces-and-denominators.md)，保持同一R1076。
