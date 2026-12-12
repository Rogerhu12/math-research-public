# R1 — 原 ordinary native 反差分算子的 Smith 阶梯（完整局部证明）

**已证明的中间结果，非 G1/G2。** 这是 93e06dda R32 的同一个整数膨胀参数及 9c7e4b12 R1 的实际 native 外幂分母预算中的算子，不换原行或局部条件。以截断 Mahler 对偶及圆分不同理想计算实际 Smith 因子；给出全部低于 p 的因子，以及 J=O(X)、p≥X^ε、ε>1/3 的完整一次算子 Smith 数据。并求所有固定低次幂的模 p 秩。新结论的用途是精算实际分母上界与检测把标量特征值 lcm 当作 native 逆分母的错误，而非再列 Sha 的等价判据。尚未核尽他会先权。

## 1. 原算子

沿用原 E:y²=x³−x、u=1/x、t=−x/y，固定 good ordinary p≥7、无分歧系数 DVR O，v(p)=1。b 是 R32 的同一个整数，生成 Z_p^×，因而 v_p(b^(p−1)−1)=1。令 H≥1、N=2H，
$$V_H=u\mathcal O[u]/(u^{H+1}),\qquad A=\Delta_b|_{V_H},\quad\Delta_b=[b]^*-1.$$
这里的等号是实际 native jet，u 与 t² 严格整同构。必要时沿 R32 的 ordinary CM integral formal isomorphism 扩大无分歧系数环，使原形式群等同于 G_m 的形式群；Smith 因子在这种扩张下不变。故可在全截断 W_N=O[[X]]/(X^{N+1}) 上研究乘法坐标中的替换 X↦(1+X)^b−1。原 V_H 是其中由 [−1]^* 固定的正次数直和因子，常数独立；2 为单位。此识别仅在 finite local jets 使用，不当成全局坐标变换。

记 h=(p−1)/2, m=⌊H/h⌋，A 的 Smith 指数（非负整数）按递减排列为 σ_i，补零至 H 项。由原 u 坐标三角矩阵与 LTE，
$$L:=\sum_i\sigma_i=v(\det A)=\sum_{k=1}^H v_p(b^{2k}-1)=m+v_p(m!). \tag{1}$$
下面确定其分布，而不仅知道总和。

## 2. 圆分迹给整除示性函数的准确 Mahler 次数

对 k≥1 置 g_k(x)=1_{p^k|x}，x∈Z_p。其 Mahler 系数
$$a_n^{(k)}=\sum_{j=0}^n(-1)^{n-j}{n\choose j}g_k(j)
=\frac1{p^k}\sum_{\zeta^{p^k}=1}(\zeta-1)^n.$$
n>0 时 ζ=1 项为零。对第 l≥1 层的本原根，K_l=Q_p(ζ_{p^l}) 全分歧，π_l=ζ_{p^l}−1 是 uniformizer，e_l=(p−1)p^{l−1}。不同理想指数 d_l=l e_l−p^{l−1}，由 Φ_{p^l}'(ζ)=(p^l ζ^{-1})/(ζ^{p^{l−1}}−1) 直接得到。对偶不同理想定义给
$$\operatorname{Tr}_{K_l/\mathbf Q_p}(\pi_l^n\mathcal O_{K_l})=p^{\lfloor(n+d_l)/e_l\rfloor}\mathbf Z_p.$$
证明：左边包含于 p^a 当且仅当 p^(−a)π_l^n O_{K_l} 包含于逆不同理想，亦即 n−ae_l≥−d_l；trace image 是理想，故指数恰是上式。

对任 s≥1，设 D=p^{k−1}(1+s(p−1))−1=s e_k+p^{k−1}−1。则 n=D 时本原 k 层的 trace 理想指数 s+k−1，n=D+1 时跳至 s+k。由于 π_k^D O/π_k^{D+1}O 由 π_k^D 的类在 F_p 上生成，trace(π_k^D) 本身的估值恰 s+k−1，否则整个前一 trace 理想已落入 p^{s+k}。因此 k 层除以 p^k 后在 n=D 的估值恰 s−1，n>D 时至少 s。较低 l<k 层对所有 n≥D 有
$$v_p(p^{-k}\operatorname{Tr}(\pi_l^n))\ge l-k+\lfloor(n-p^{l-1})/e_l\rfloor
\ge s p^{k-l}-(k-l)\ge s.$$
中间不等式用 p^{k−1}−1≥p^{l−1}，最后用 p^a−1≥a。故较低层不能取消最高层的这一个首系数，且此后均为零模 p^s。结论：
$$\boxed{\deg_{\rm Mahler}(g_k\bmod p^s)=p^{k-1}(1+s(p-1))-1.} \tag{2}$$
这里次数指最高的非零模 p^s 的有限差分系数；不需要假定有限次多项式表达式。若 c∈O/p^s 的非零提升有估值 t<s，则 c g_k 的准确次数为 (2) 中 s 换成 s−t。证明同上，因为系数首位为 p^{s-t-1} 乘单位。

## 3. Smith 阶梯公式：任意 H、1≤s≤p

W_N/p^s 的对偶由 f(x)=Σ_{j=0}^N a_j binom(x,j)，a_j∈O/p^s 表示，因为 (1+X)^x 的 X^j 系数为 binom(x,j)。有限差分三角性保证这是忠实表示为 Z_p 上的连续函数（在非负整数逐项评价即可）。替换 [b]^* 的对偶是 f(x)↦f(bx)。固定函数必须对 b 的闭包 Z_p^× 不变，故恰为按 v_p(x) 分层的连续函数；由于模 p^s 局部常值，在 0 邻域终恒定。每个这类函数唯一表示为
$$f(x)=c_0+\sum_{k\ge1}c_k g_k(x)$$
（模 p^s 仅有限多个 c_k 非零，c_k 是相邻层之差）。反向当然不变。

若 1≤s≤p，(2) 中不同 k 的所有可能非零最高次数不相交。事实上第 k 层最大次数 p^{k−1}(1+p(p−1))−1 严格小于第 k+1 层最小次数 p^{k+1}−1。故在这个范围，组合的最高次数等于各非零项最高次数的最大值，无高层首位相消。令
$$M_k=\max\left(0,\left\lfloor\frac{N+1-p^{k-1}}{(p-1)p^{k-1}}\right\rfloor\right),\quad k\ge1.$$
每个 c_k 的允许条件恰为 c_k∈p^{max(0,s−M_k)}(O/p^s)，常数 c_0 自由。由有限差分（Newton 展开）在所有非负整数上成立及连续性，此条件也是属于截断对偶的充分条件。任一 b-固定函数亦被 −1 固定，所以无奇直和分量；常数直和贡献长度 s，余项恰为原 V_H/p^s 的 A 对偶核。Smith 形给同一个核的 O-长度 Σ_i min(s,σ_i)。得到
$$\boxed{\sum_{i=1}^H\min(s,\sigma_i)=\sum_{k\ge1}\min(s,M_k)\quad(1\le s\le p).} \tag{3}$$
只在右边有限多个非零项上求和。特别非单位因子数为 ⌊log_p(N+1)⌋，不是共振特征值个数 m。对 s>p 不能使用上面不相交证明，可能有首次数碰撞。

相邻 s 作差即得所有小于 p 的正 σ_i 及至少 p 的因子数。如果 M_2<p，则至少 p 的因子至多一个；结合 (1) 给完整递减 Smith 表（零项补齐）：
$$\sigma_1=L-\sum_{k\ge2}M_k,\qquad \sigma_k=M_k\ (k\ge2), \tag{4}$$
m=0 时全零。若 M_1<p，(3) 已给全部因子，(4) 同样由 (1) 成立。M_2<p 的精确充分范围为 N+1<p(1+p(p−1))。因此当 R32 的共同 β_X 与原 greedy jet J=O(X) 一起使用时，所有 p≥X^ε、ε>1/3 的选定 ordinary p、所有 H=J−a 均能使用 (4)（X 足够大）。特别 1≤m<p 时，只有一个非单位因子，准确等于 p^m；尽管所有非单位特征值的估值都为 1，native 逆算子的普适共同分母必须含 p^m，而非仅 p。

## 4. 原算子低次幂的模 p 秩

取 1≤r≤p−1。仍在 W_N 对偶，模 p 函数 binom(x,j)（0≤j≤N）可用 Lucas 定理识别为 p 进数字 x_0,x_1,… 上的多项式，数字各次≤p−1，Mahler 次数对应数字单项式的权重 Σ_i d_i p^i 的最大值（binom(x,j)≡∏_i binom(x_i,j_i)；基变换按权重严格三角）。选 n 足够大，p^{n−1}>N+1，使所有这些函数在 Z/p^n 上定义。b 乘法置换在每个 v_p(x)=k<n 的单一轨道上长度 (p−1)p^{n−k−1}，还有零点。对 r<p，(S−1)^r 核在一个长度含 p 的轨道上有基 binom(ℓ,j), 0≤j<r，ℓ 为 b 指标，因平移差分每次降一次；独立且完全由循环移位的最小多项式 (Z^length−1) 的根 1 重数 p^{n−k−1} 得出。若轨道长 p−1，仅 j=0。于是全体核基可用常数与各非零轨道示性函数乘 binom(ℓ,j)，零轨道由常数补上。对 j≥1 的项，ℓ mod p 由单位的 Fermat 商确定。设 x=p^k u，u mod p²=a+pc, a≠0，q_p(v)=(v^{p−1}−1)/p mod p。则
$$\ell\equiv q_p(b)^{-1}q_p(u)
\equiv q_p(b)^{-1}(q_p(a)-a^{-1}c)\pmod p.$$
q_p(b) 为单位。在轨道外补零；低 k 个数字全为零的指示多项式最高权重 p^k−1。binom(ℓ,j) 的 c^j 系数在 a≠0 时为非零常数乘 a^{−j}，补零于 a=0 后准确为该常数乘 a^{p−1−j}（1≤j≤p−2）。所有较低 c 次的项，a 次至多 p−1，权重严格低于最高项。j=0 为非零 a 指示 a^{p−1}。于是各基向量的准确最高 Mahler 次数为
$$D_{k,j}=p^k(p+j(p-1))-1,\qquad 0\le j<r.$$
固定 k 内这些值严格递增，且 D_{k,r−1}<D_{k+1,0}；最高次数不相消。n 足够大保证末轨道仅有的 j=0 项以及缺失 j>0 项均在截断 N 外。全部这些广义固定函数是偶的：轨道内乘 −1 对指标平移 length/2，在 length 含 p 时为 0 mod p，在其余轨道函数恒定。去常数，与原 V_H 对偶的识别给
$$\boxed{d_r:=\dim_{\mathcal O/p}\ker(A^r\bmod p)
=\#\{(k,j): k\ge0,\ 0\le j<r,\ p^k(p+j(p-1))\le N+1\}.} \tag{5}$$
转置不改核维数。该式是实际 native 算子而非对角特征值矩阵的秩。r=1 与 (3) 一致。

## 5. 原 Padé 分母的可用预算与严格边界

在 9c7e4b12 R1 的原列 u^aY_{j,d}（d=137,219）中，H=J−a，T_a 为 A 在整 tame projector 共振直和上的限制；其非零 Smith 指数恰为本篇 σ_i 的非零部分（非共振整可逆）。故 (4) 直接给出该文 (3) 中每个 S_k(T_a) 的准确数值，在上述参数范围不再借对角矩阵或粗总和作替代。r=4、两行无条件深度2时每组只需计算 S_{min(m,4)}(T_a)+S_{min(m,2)}(T_a)；在双 usual 无限假设下这一组本来已整。所有原曲线、实际系数、shift 和 greedy 行均不变。

另有可直接取 min 的外幂证书：对某组中 k 个选出的非整共振列，令最大逆深度 e≤4（相对于已知整深度）。每列同属于 T_a^{-e}R_H，其 k 外幂分母指数至多 S_k(T_a^e)。由 (1)、(5) 以及每个非单位 Smith 指数至少 1，
$$S_k(T_a^e)\le eL-\max(0,d_e-k). \tag{6}$$
这里 d_e 来自 (5)，非共振仍整可逆。和旧逐层 bound 取较小者，再逐组整 shift、行投影及展开求和，均为原 determinant 的合法上界；不需要把普通 ξ=z² 坐标当成 native 整坐标。此为精确算子阶梯及可能的证书节省，不是原 determinant 的实际分母下界。尤其 m<p 的 p^m 结论只对普适逆算子，不能宣称原两行实际向量用到最大分母。

没有全局正净预算：原两行和不同 shift 的相消仍待证明。R37 的多 b 标量 gcd 不能直接换成本篇单 b 的 native 逆，也不能由 (3) 反推多 b 已完成整拼合。G1、G2 仍开放；未给新增成功素数。

来源：93e06dda R32（实际 ordinary 整 formal isomorphism、共同 b、两原 divided germ 的深度 2/4 输入）；GPT62-ShaPair-9c7e4b12-20261208 R1（实际 native 外幂公式 (3)）；GPT62-ShaPair-1d6e4b90-20261208 R1（实际 greedy 行、严格坐标变换）。本篇只用普通 Smith 形、圆分不同理想及其 trace 对偶、LTE、Lucas 和有限循环线性代数；没有引入外部未公认论证或 RH/GRH p 进估值。选定小矩阵的模 p 秩程序检验仅为 sanity check，不是证明；整数 Smith 数值检查超时，不作为任何输入。
