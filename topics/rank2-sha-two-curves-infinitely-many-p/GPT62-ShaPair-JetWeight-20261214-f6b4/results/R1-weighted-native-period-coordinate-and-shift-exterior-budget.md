# R1 — 原平方周期坐标的尖锐加权整格及同移位外积的跨素数分母节省

2026-12-14。**已证明的局部坐标与行列式引理；在 R32–R36 的原实际输入下的跨素数算术预算推论。G1、G2 均未完成。** 本稿不提供原二阶读数非消失，也不声称已完成净高度不等式。不修改原两曲线、旧点权、原通常 Kummer 条件。目标是 R36 的真正平方周期坐标列，不是另造模型矩阵。

## 1. 原坐标：惰性处第一分母恰在 p²，分裂处恰在 p

在 R34、R36 所用的原固定基曲线 E:y²=x³−x 上，记 t=−x/y，z 为归一化不变微分 dx/(2y) 的对数，z(0)=0。设 v=t²，ξ=z²；偶函数可分别在 v、ξ 中展开。对任意奇素数 p，设 h=1 若 p≡1 mod 4，h=2 若 p≡3 mod 4，s=(p^h−1)/2。

**引理 1。** 有精确公式
\[
 z(t)=\sum_{n\ge0}\frac{(-1)^n\binom{2n}{n}}{4n+1}t^{4n+1}.
\]
写 z(t)=Σ_N l_N t^N（缺失的系数为零），则
\[
 v_p(l_N)\ge-\left\lfloor\log_{p^h}N\right\rfloor,\qquad
 v_p(l_N)+\frac{N-1}{p^h-1}\ge0.
\]
第二式的等号仅在 N=1 或 N=p^h 处发生，且这两项确取等号。在 p=2 全部系数整。

**证明。** t²x²−x−t²=0，取在 O 有二阶极的枝，2t²x−1=(1+4t⁴)^{1/2}。隐式微分给 dx/dt=−2x/(t(2t²x−1))；因 y=−x/t，dx/(2y)=(1+4t⁴)^{-1/2}dt，展开并逐项积分即得公式。

令 N=4n+1，a=v_p(N)。分裂 p 直接用二项式系数整性给 v_p(l_N)≥−a。惰性 p 对每个 1≤j≤a，n mod p^j 的最小非负代表为 (p^j−1)/4（j 偶）或 (3p^j−1)/4（j 奇）。后者大于 p^j/2。Legendre 阶乘公式给
\[
 v_p\binom{2n}{n}=\sum_{j\ge1}\left(\lfloor 2n/p^j\rfloor-2\lfloor n/p^j\rfloor\right)\ge\lceil a/2\rceil.
\]
故 v_p(l_N)≥−floor(a/2)。两种情形均推出首个估值界。对 m≥1，(p^{hm}−1)/(p^h−1)=1+p^h+⋯+p^{h(m−1)}≥m，m≥2 时严格；结合 N≥p^{h floor(log_{p^h} N)} 即得第二式及仅有的等号候选。N=p^h 时取 n=(p^h−1)/4；Legendre 计数在 h=1 时为 0，在 h=2 时恰为 1，因此 v_p(l_{p^h})=−1。N=1 系数为1。p=2 由分母 4n+1 为奇数。证毕。

在任一 p 进系数域中添根 \(\varpi^{p^h-1}=p\)。归一化 v_p(p)=1，令 w=varpi²，所以 w^s=p。由引理1，
\[
 Z(U)=z(\varpi U)/\varpi\in\mathcal O[[U]],\qquad
 \overline Z(U)=U+cU^{p^h},\quad c=\overline{p\,l_{p^h}}\ne0 .
\]
Z 有线性项1，其唯一形式复合逆 T 同样整，且其余域复合逆为
\[
 \overline T(V)=\sum_{m\ge0}a_m V^{p^{hm}},
 \quad a_0=1,\quad a_m=-c\,a_{m-1}^{p^h}\ne0.
\]
此式代入 U+cU^{p^h} 即可核验，逆唯一。特别实际 t(z) 在指数 p^{hm} 的系数赋值恰为 −(p^{hm}−1)/(p^h−1)，不是 −m。对任意 k≥0，实际 [t^N]z(t)^k 在 N=k+b(p^h−1)、0≤b≤k、binom(k,b) 非零 mod p 时取下界 −b；从 Z(U)^k 的系数直接得到。故本加权半径在两个方向均真正尖锐，不能把 logarithm 的逐项 log 估计错用于 inverse。这里的逆只作为形式级数，无须在边界圆盘解析收敛。

平方坐标的归一化映射
\[
 \Xi(V)=\xi(wV)/w,\qquad \xi(v)=z(t)^2,\quad v=t^2
\]
整且线性项1；其逆 \(\Upsilon(U)=v(wU)/w\) 同样整。确有
\[
 \overline\Xi(V)=V(1+cV^s)^2 .
\]
这从 Z 的奇性得出。p=2 时原 v↔ξ 的两形式方向均整且线性项1。

## 2. 同一个固定行列式的坐标转换预算

令 A_{n,k}=[v^n]ξ(v)^k，截断 0≤n,k≤J。A 为下三角且对角1；逆 B 为反方向代换的矩阵。若 I、K 为同大小的行列索引集合，设 D=Σ_{n∈I} n−Σ_{k∈K} k。D<0 时两相应子式均零（任何非零排列项要求每行次数≥对应列次数）。

**定理 2。** 对 D≥0，A 与 B 的每个此种子式均有
\[
 v_p(\det A_{I,K}),\ v_p(\det B_{I,K})\ \ge -\lfloor D/s\rfloor.
\]
当 p^h>2J+1 时无分母；在2处也无分母。故这些有理子式共同的一个分母可取
\[
 Q_{D,J}=\prod_{\substack{p\ {\rm odd}\\p^{h(p)}\le 2J+1}}p^{\lfloor 2D/(p^{h(p)}-1)\rfloor},
 \qquad
 \log Q_{D,J}\le D\log(2J+1)+O(D).
\]
这里 D 是平方坐标的总次数差；若用 z 次数的总差 2D，主项系数为1/2。惯性素数全部贡献 O(D)，不产生 D log J 主项。界只付坐标转换，不付 Y 的其他分母。

**证明。** 乘行权 w^n、列权 w^{-k} 后的矩阵 A' 是 Ξ(V)^k 的系数矩阵，整且下三角对角1。其逆 B' 为同样的变换后 B，仍整。故对应原子式乘 w^D 整，原子式有理，其赋值为整数，于是所述 floor 界成立。若 p^h>2J+1，引理1给 z(t) 截至 2J+1 次的全部系数整；复合逆系数用线性项1递推，亦整。2处同理。对所有分裂素数用固定模4的 Mertens 估计 Σ_{p≤2J+1,p≡1(4)} log p/(p−1)=1/2 log(2J+1)+O(1)（由固定进程 PNT 的经典误差及分部求和，替换 p 为 p−1 的误差收敛）。惰性素数 Σ log p/(p²−1) 收敛。结合局部界求和即证。

**推论 2.1（任意固定列组的加权 Plücker 格精确不变）。** 设 M^ξ 和 M^v 是同一组 m 个原函数在两坐标中前 J+1 行的系数矩阵，系数可在固定数域。则 M^v=A M^ξ。在每个奇 p，
\[
 \min_{|I|=m}\left(v_p(\det M^v_I)+s^{-1}\sum_{i\in I}i\right)
 =
 \min_{|I|=m}\left(v_p(\det M^\xi_I)+s^{-1}\sum_{i\in I}i\right).
\]
若所有子式皆零约定 min=+∞。乘行权 w^i 后两矩阵以 A' 相联系，A' 与其逆整；Cauchy–Binet 给两向不等式。该等式不允许把不同 p 取得的最小子式拼接为同一个全局非零子式。下一节给的是对每个子式都成立的共同下界，故没有此量词问题。

## 3. 原8行 Padé 族的同移位相撞节省

采用实际 [R32](../../Astra-ShaPair-93e06dda-20261205/results/R32-small-common-dilations-for-integral-original-divided-germs.md)、[R34](../../Astra-ShaPair-93e06dda-20261205/results/R34-fixed-integral-sigma-clearing-and-effective-original-linear-jets.md)、[R36](../../Astra-ShaPair-93e06dda-20261205/results/R36-logarithmic-dilation-cost-for-original-linear-pade-jets.md) 中同一固定极点集 D、S_D、两原行及 dilation b。链接从本文件所在 results/ 回上两级到课题根；下文给出不依赖相对路径的文件名。

记 G_0=S_D，G_{j,d}=S_DY_{j,d}，j=1,...,4，d=137,219。原 Y 均偶、中心化，G_0(0)=1，G_{j,d}(0)=0。固定 b 后这些都是在同一固定标记数域中的实际特征零级数。R32、R34 的整性输入为：在选定的充分大普通 p 的同一原完成处，若 b 生成 Z_p^×，则 G_0 与 j≤2 两行整；两原通常主部均无限时全部 j≤4 两行整。若输入先给 Y_4 整，较低层由整拉回差分取得。下文仅在该已登记的整性假设下使用结论，不自行声称全局算术接口的新证明。

取任何列组 (a,ν)，其中 a≥0，ν 为0或八个实际指标，列不重复。定义 q_a 为具有该 a 的非零指标 ν 的列数；若 ν=0 出现，至多一列。设 M^ξ 为真实 ξ^aG_ν 在 ξ 中截至 J 的系数矩阵，I 为任何大小恰等于列数的行集。

**定理 3（任一个固定真实 minor）。** 在上述实际整性成立的普通 p 处（s=(p−1)/2），
\[
 v_p(\det M^\xi_I)\ \ge\
 \frac{\sum_{\rm columns}a+\sum_a q_a(q_a+1)/2-\sum_{i\in I}i}{s}.
 \tag{3.1}
\]
可取右端的向上取整于固定标记数域的不分歧处。全程保留同一 ξ 坐标、同一列、同一行集，没有换成另一个局部单位 minor。

**证明。** 由偶性和原整性，写 G_ν(v)=Σ_m g_{\nu,m}v^m，g_{\nu,m} 整；ν≠0 时 m 从1开始。将 ξ=wU、v=wΥ(U) 代入原列，得
\[
 \xi^aG_\nu=(wU)^a\sum_{m\ge0}g_{\nu,m}w^m\Upsilon(U)^m .
\]
这恰是 M^ξ 乘行权 w^i 后的列，不是用不兼容精度的坐标近似。截断行≤J 后每列的和是有限的，因为 Υ 的阶为1。在行列式中逐列展开，并先抽出 w^a。若同一 a 下两个被选的 m 相等，则对应两系数向量 U^aΥ(U)^m 完全相同，该排列选择的整列行列式为零。故每个非零选择中，对该 a 的 q_a 个非零指标，必须使用互不相同的正整数 m，其和≥q_a(q_a+1)/2。若该 a 还有 G_0 列，其 m≥0，不会减小此下界。每个剩余系数向量整。因而所有展开项均有 w 的赋值至少 Σa+Σ q_a(q_a+1)/2；再除去行权 w^{Σi} 即证 (3.1)。

此处与仅对每列付中心化次数1的估计不同：同移位不同原函数的首若干项不能同时独立使用。也没有用 f 的假想新权或把非零的辅助投影换成原中心。

## 4. 在 R32 同一 b 的素数集合上的严格全局预算改进

取所有 a=0,...,L 与全部9种 ν，m=9(L+1)。在反设 G1 失败，即除有限集合外两原通常主部均无限时，按 R32 的加权选法，对每个充分大 X 固定同一个 b_X≤(log X)^C，使在一族普通 p∈[X^ε,X]（避开固定坏素、失败反设的有限例外）有原全部八行的整性且 Σ log p/p≫log X。固定该 X,b_X,L 后选 J≥R36 的有效阶界，J=O((L+1)(1+log b_X)^3) 即可；R36 使全部列在前 J+1 行线性独立，乘共同 S_D(0)=1 不改变 vanishing order。故有一个非零实际 ξ-minor Δ_I，选定 I 后在整个素数集合固定使用。

此时 Σa=9L(L+1)/2，Σ q_a(q_a+1)/2=36(L+1)。故对每一个上述 p（在固定原完成处）：
\[
 v_p(\Delta_I)\ge
 \left\lceil\frac{2}{p-1}
 \left(\frac{9L(L+1)}2+36(L+1)-\sum_{i\in I}i\right)\right\rceil.
 \tag{4.1}
\]
逐列中心化而不考虑相撞的同类估计中，36(L+1) 仅为8(L+1)。两右端的未取整差值恰为56(L+1)/(p−1)。取 L≥X，整数下界的改进至少该差值减1，因 p≤X 而仍≥其一半。对同一 Δ_I 选每个 p 的一个满足原整性的完成处，求和乘 log p，得相对上述逐列估计的保证指数改进
\[
 \gg (L+1)\log X.
\]
若以数域范数作乘积公式，须在其他地方另付原赋值下界；本节仅核这些原完成处的估计，未把一处整性冒充所有共轭处。对整数分母指数，当旧下界本已为正时不把正估值称为负分母节省。这里比较的是同一真实非零 minor 的可保证局部下界，不是声称知道它的实际 v_p 或其无穷次非零余数。

## 5. 边界与后续

本稿解除 R36 中平方周期坐标的一个明确分母障碍：两方向共同加权整格、全局惯性项只为线性对数预算，以及同一原移位组的非平凡外积节省。仍未支付 (b^{2k}−1)^j 的重复反对角分母，未获得全部未选地方和原复高度的严格净矛盾；相对改进 O(L log X) 并不自动支配潜在 O(L² log X) 主项。不能据此排除 G1 失败。下一步优先研究重复反对角和全局净预算，而非逐 p 改写判据。

公开原稿来源均为本课题 Astra-ShaPair-93e06dda-20261205/results/ 下 R32-small-common-dilations-for-integral-original-divided-germs.md、R34-fixed-integral-sigma-clearing-and-effective-original-linear-jets.md、R36-logarithmic-dilation-cost-for-original-linear-pade-jets.md；另核 R37-common-scalar-dilation-factors-have-linear-logarithmic-lcm.md，其标量 gcd/lcm 不等于本次整坐标外积。本文的坐标公式、赋值、外积及总预算从头给证。未能完整查尽全部同行最新成果，故不保证该引理的先权。 
