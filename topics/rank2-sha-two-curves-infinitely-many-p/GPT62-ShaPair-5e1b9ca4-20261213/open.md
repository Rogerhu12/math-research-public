# 通用有限 jet 乘子的普通 native 格：精确 Vandermonde 格与消首代价

2026-12-13。完整线性代数及算术证明；暂置 open，未核尽同行最新先权。接 7700f21d 的固定 Bernoulli 乘子及 93e06dda R32。此处研究能把该 Bernoulli 乘子换成低复增长乘子的**全算子证书**所需的格，而不是换一个原 Sha 判据。

## 1. 原 ordinary 坐标的精确整数格

取原共同椭圆曲线 E:y²=x³-x，好普通奇 p，及原完成系数环。使用 R32 中原 CM formal isomorphism iota：乘法形式群到 E 的形式群的整同构；不改变实际源 f_d。可在原整系数环的扩张内核对整性，整性下降。令 X 为乘法形式参数，Z=log(1+X)，v=(1+X)+(1+X)^(-1)-2=X²/(1+X)。反演 X↦-X/(1+X) 固定 v，原偶参数 u=1/x 与 v 之间为严格可逆（线性系数为单位）的整坐标代换。证明后一断言：对 p 奇，以 (X-i(X))/2 为参数使反演成为负号，偶子环为该参数平方的幂级数环；v 及 u 均是此子环的正阶生成参数。Z 与原 invariant z 相差一个非零常数，故对角算子的本征值不因该尺度变化。

在 V_H=v O[v]/v^(H+1) 上取对角乘子 A_m，定义 A_m(Z^(2k))=m_k Z^(2k), 1≤k≤H。暂取 m∈Q_p^H（同样的公式对系数环分式域成立）。设 [a]^* 为乘 a 的拉回。定义 P_n(T) 为 [v^n]([T]^*v) 的特征零偶多项式：
$$P_n(T)=\frac{2}{(2n)!}T^2\prod_{i=1}^{n-1}(T^2-i^2).$$
证明：由 [T]^*v=2cosh(TZ)-2 及 Z²=v+O(v²)，该系数为 T² 的 n 次多项式，最高系数为 2/(2n)!，常数为零。对非负整数 i<n，(1+X)^i+(1+X)^(-i)-2 是 v 的 i 次整多项式：设 U=2+v，其 Laurent 和满足递推 S_(i+1)=U S_i-S_(i-1)，S_0=2,S_1=U。因此 i<n 时该系数为零；i=n 时为1。给出上述公式。对所有整数 T（包括负数）P_n(T) 为整数，故在 Z_p 上取整值。

P_1,...,P_H 是所有在 Z_p 上取整值、次数≤2H、偶且常数为零的 Q_p 多项式的 Z_p 基。事实上评价于 T=1,...,H 的矩阵 (P_n(i)) 为整上三角矩阵且对角为1；任一取整值多项式由三角回代得到整系数展开，反向由各 P_n 的整值性成立。不需要 H<p。

将 m 视为线性泛函 l_m(T^(2k))=m_k。对任意 1≤a≤n≤H，系数 Q_(a,n)(T)=[v^n]([T]^*v)^a 是 T² 的次数≤n 的多项式、零常数，且在整数 T 处整值（上面递推），故属于 P_1,...,P_n 的整张成。交换有限特征零对角展开与 l_m 得
$$[v^n]A_m(v^a)=l_m(Q_{a,n}).$$
于是 A_m 整当且仅当只检测第一列 A_m(v) 整，当且仅当全部 l_m(P_n) 整。由于评价矩阵 unimodular，此格**恰为**
$$\mathcal L_{p,0}=V_H^{\rm ev}\mathbf Z_p^H,\qquad
(V_H^{\rm ev})_{ki}=i^{2k}\quad(1\le k,i\le H).$$
即所有整对角算子恰是 [1]^*,...,[H]^* 的整线性组合（有限 jet 上）。反向亦直接由原整形式群律成立。若在原系数完成环做整性测试，公式矩阵系数为 Q_p 且评价矩阵 unimodular，所得有理本征值格仍是上述 Q_p 格。此为实际 E 的普通 native 格，不是把椭圆源改成另一曲线；仅用了其原局部整同构。

行列式的精确绝对值为
$$|\det V_H^{\rm ev}|=\prod_{n=1}^H (2n)!/2.$$
因为 P_n 在幂基中的下三角变换对角为 2/(2n)!，评价矩阵行列式为1。

## 2. 允许原 s 层反差分后的格

取任何正整数 g≡1 mod N、拓扑生成 Z_p^×（固定旧 N 与 p 互素）。记 Δ_g=[g]^*-1。定义通用证书格 L_(p,s) 为使 Δ_g^s A_m 为整算子的所有 m。依 §1，
$$\mathcal L_{p,s}=\operatorname{diag}((g^{2k}-1)^{-s})_{k=1}^H V_H^{\rm ev}\mathbf Z_p^H.$$
特别是其**相对于幂本征值坐标的有符号 covolume 指数**为
$$a_p(H)-sD_p(H),\quad a_p(H)=\sum_{n=1}^H v_p((2n)!/2),\quad D_p(H)=h_p+v_p(h_p!),\quad h_p=\lfloor2H/(p-1)\rfloor.$$
证明最后式：g 的本征值 g^(2k)-1 在 (p−1)|2k 时估值为1+v_p(2k)，其他为零，由 g 是模 p² 原根及 LTE；将 k=(p−1)i/2 的项求和。格未断言只依赖于 g 的估值；covolume 才只依赖这些估值。本篇固定任意各 p 的 g，不需要比较不同 g 的完整算子格。

原 R32 完整源在 s=2 无条件、s=4 原通常主部无限时有 Δ_g^(-s)f_d 整。若 m∈L_(p,s)，则 A_m f_d=(Δ_g^s A_m)(Δ_g^(-s)f_d) 整。故上述是能用于原两个实际输入、且不依赖指定行的所有这种**通用算子**证书的精确格。实际单行的可用乘子可能多于通用格；本篇不声称通用条件必要于原单行。

## 3. 全素数拼接的精确体积障碍

设 S 为固定坏素数集，含2、旧 N 的素因子。对任意 H 和固定 s，在每个 p∉S, p≡1 mod4 取上节格；其他 p∉S 只取本征值必要条件的放松格：
$$m_k\in p^{-s\delta_p(k)}\mathbf Z_p,\qquad
\delta_p(k)=\begin{cases}1+v_p(2k)&(p-1)\mid2k,\\0&\text{otherwise}.\end{cases}$$
在 S 取 Z_p^H。所得 Q^H 内的交是满秩有理格 L_(H,s)，仅有限 p 条件非平凡：p>2H+1 时各局部格为 Z_p^H。注意惰性位置这里只放松到对角必要条件，不声称实际惰性 native 整性自动成立。任何实际通用证书满足这些必要条件（原 native 坐标对 invariant 变化是上三角，故整矩阵的本征值须整）。

由局部格的行列式，精确对数 covolume 是
$$\log\operatorname{covol}(L_{H,s})=\sum_{\substack{p\notin S\\p\equiv1(4)}}a_p(H)\log p-s\sum_{p\notin S}D_p(H)\log p.$$
证明局部-整体公式：取整数 M 使 MZ_p^H⊂局部格⊂M^(-1)Z_p^H，且只在 p|M 非平凡；中国剩余定理对有限商 M^(-1)Z^H/MZ^H 给出交格指数等于各局部指数之积，再除共同尺度即可。无需 CRT 选单个向量时的近似或假设。

PNT mod 4 给
$$\sum_{\substack{p\notin S\\p\equiv1(4)}}v_p((2n)!/2)\log p=n\log n+o(n\log n).$$
确实 Legendre 公式的一次项为 2n∑_{p≤2n,p≡1(4)}log p/p+O(n)，二次及以上的和 O(n)，固定 S 误差 O_S(n)。一次项的素数倒数对数和为 (1/2+o(1))log n。求和得
$$\sum_{p\notin S,p\equiv1(4)}a_p(H)\log p=(1/2+o(1))H^2\log H.$$
同理 D 的一次项及取整给 ∑_{p∉S}D_p(H)log p=(2+o(1))H log H（高次项 O(H)）。因此 s=2 或4 固定时，
$$\boxed{\log\operatorname{covol}(L_{H,s})=(1/2+o(1))H^2\log H.}$$
由2层到4层的全部额外局部体积节省（只改变普通位）恰是 2∑_{p≡1(4),p∉S} D_p(H)log p=(2+o(1))H log H，低于完整本征值格体积的一个 H 因子。这里不是重复把每个 jet 分母付 H 次，而是新 H 维乘子参数格的真实体积。

任取 H 个线性独立的全局候选乘子 m^(i)∈L_(H,s)，其列行列式绝对值至少为该 covolume。Hadamard 给
$$\sum_{i=1}^H\log\|m^{(i)}\|_\infty\ \ge\ \log\operatorname{covol}(L_{H,s})-\tfrac H2\log H.$$
至少一候选的 log sup norm ≥(1/2+o(1))H log H。故用完整维数 H 的低指数增长通用候选集来替换 Bernoulli，再从中做 Padé/Siegel 选择，不能把所有候选的本征值成本假设为 O(H)。此下界允许少数小乘子（恒等算子即例），不能排除固定四个特殊乘子。

## 4. 更局部的消首障碍

设某候选 m 的首个非零坐标为 k，m_1=...=m_(k−1)=0。H≥k。对所有好普通 p，由 l_(Δ^s m)(P_k) 整，
$$v_p(m_k)\ge v_p((2k)!/2)-s\delta_p(k).$$
其他好 p 若仍要求整 Δ_g^s A_m，则上三角本征值至少给 v_p(m_k)≥−sδ_p(k)。若固定坏素数 p∈S 处只允许 v_p(m_k)≥−C_p k（可覆盖固定尺度成本），将这些下界代入有理数积公式，得
$$\log|m_k|\ge\sum_{p\notin S,p\equiv1(4)}v_p((2k)!/2)\log p-s\sum_{p\notin S}\delta_p(k)\log p-O(k).$$
第二和很小：非零项对应 p−1|2k，所以 ∑δ_p(k)log p≤log(2k)+τ(2k)log(2k+1)=O(√k log k)。第一和已在 §3 计算。故
$$\boxed{\log|m_k|\ge(1+o(1))k\log k.}$$
这对任意 k 随 H 增长的真实通用候选均适用，常数与 H 无关（s,S,C_p 固定）。也适用于满足同一证书的候选差，只要坏素数估值下界保持。因此以逐步消掉初始本征值、寻找新的通用算子方向来代替 B 的构造，不可能在每个新主元保持统一 |m_k|≤exp(Ck)。消首是在算子本征值序列上，不是 f_d 的实际 Padé 消首；不能把它冒作原 f_d 的 jet 下界。这个局部约束说明若还想找四个固定低增长算子，必须利用非通用的实际双行算术或特殊非消首序列，而不是对整组候选调用无成本线性代数。

## 5. 剩余目标

以上给出真实 ordinary 通用乘子格的精确参数化、全地方体积及其首非零坐标的必要增长。未得到 Borel–Padé 对实际双行的统一阶界、原行的高度净负预算或任何新的成功研究素数。G1、G2 仍开放；不把通用算子限制误用为原双行的限制。下一步应研究实际 f_137,f_219 共同放大格（只要求 A_m f_d 整而不要求 Δ^s A_m 对任意输入整），或找到固定低增长算子序列，保留原 R32 的深度节省。

来源：[R32](../Astra-ShaPair-93e06dda-20261205/results/R32-small-common-dilations-for-integral-original-divided-germs.md) 中原 CM 整同构及完整源的 s=2/4 深度；[7700f21d open](../GPT62-ShaPair-7700f21d-20261212/open.md) 的 Bernoulli 通用分母预算，[R1](../GPT62-ShaPair-7700f21d-20261212/results/R1-bernoulli-towers-linear-independence.md) 的实际非零与 Gevrey 障碍。其余证明为显式多项式、有限格及经典 PNT AP，未调用新外论。
