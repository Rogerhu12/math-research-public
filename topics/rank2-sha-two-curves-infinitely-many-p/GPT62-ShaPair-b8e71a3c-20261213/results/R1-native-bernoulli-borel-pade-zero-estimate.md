# R1：原 Bernoulli 双塔在 native 多项式列上的有效 Borel–Padé 零估计

2026-12-13。**已证明的中间结果**（本会局部编号；同行最新先权尚待核对）。接 7700f21d 的固定 Bernoulli 乘子及其 R1 的定性线性独立。本篇给出统一、近线性的截断阶数上界，并且直接允许原 native 参数 \(u=1/x\)，不把 invariant 参数多项式列冒作整列。不证明正净算术预算或 G1/G2。

## 1. 命题与精确输入

沿用 93e06dda R33 的真实两行 \(f_d(z)=D_E\log R_d\)，\(d=137,219\)，在共同 \(E=\mathbf C/\Lambda\) 上偶、原点正则且零常数。写 \(\xi=z^2\)，以下 \(f_d(\xi)\) 指降下来的亚纯函数。各行非空简单极，极的原 z 在 E 上有精确奇 annihilator \((d)\)。这是 R33 “The two fixed meromorphic rows”的实际极性质，保留旧符号及合并后的非零留数。

置
\[
 w_k=B_{2k}/(2k),\quad F_{h,d}(\xi)=\sum_{k\ge1}w_k^h[\xi^k]f_d\,\xi^k.
\]
固定 \(r\ge1\)。令 \(u=u(\xi)\) 是固定收敛严格可逆参数代换（尤其原 \(u=1/x\)，或 \(u=\xi\)）。令各 \(P_0,P_{h,d}\in\mathbf C[U]\) 次数不超过 L，系数不全零，形式组合
\[
 T=P_0(u(\xi))+\sum_{h=1}^r\sum_d P_{h,d}(u(\xi))F_{h,d}(\xi).
\]
则存在仅依赖固定两行、u、r 的常数 C，使
\[
 \boxed{\operatorname{ord}_\xi T\ \le C(L+1)(\log(L+2))^r.}\tag{1}
\]
阶数指首非零次数；零级数约定无穷。证明同时排除零级数。由于 u 严格可逆，阶数在 u 中相同。因此 \(u^a,u^aF_{h,d}\) 的真实 native greedy coefficient matrix 在 \(J=O_r((L+1)(\log(L+2))^r)\) 截断已经满列秩；r=4 时为 \(O((L+1)\log^4(L+2))\)。不声称线性无对数，也不声称这些行列式模任何 p 非零。

## 2. 各层 Borel 变换及可分离的真实极

对任意形式级数定义
\[
 \mathcal B_j H=\sum_{k\ge1}\frac{[\xi^k]H}{((2k-1)!)^j}\xi^k .
\]
常数项不参与。对 \(1\le h\le j\) 写 \(G_{h,d}^{(j)}=\mathcal B_j F_{h,d}\)。固定源的系数指数有界；Euler 偶 zeta 公式给
\[
 w_k=(-1)^{k+1}\frac{2(2k-1)!\zeta(2k)}{(2\pi)^{2k}} .
\]
于是 \(h<j\) 的 G 是整函数；\(h=j\) 时令 \(\alpha_j=(-1)^j/(2\pi)^{2j}\)，有精确亚纯表示
\[
 G_{j,d}^{(j)}(\xi)=(-2)^j\sum_{n\ge1}\tau_j(n) f_d(\alpha_j\xi/n^2),\tag{2}
\]
其中 \(\tau_j(n)\) 是 n 的有序 j 因子分解数。此式在原点由 \(\sum_n\tau_j(n)n^{-2k}=\zeta(2k)^j\) 得到；任一固定紧集上的尾由 \(f_d(0)=0\) 及 \(\sum_n\tau_j(n)/n^2<\infty\) 正规收敛，有限首项之外无极，故全平面亚纯，全部极至多简单，极集局部有限。

对每个 d 取源 f_d 的一个最近极 \(\eta_d\)（xi 坐标），令 \(\lambda_{j,d}=\eta_d/\alpha_j\)。在此处 (2) 的 n=1 项有真实非零留数，本行 n>1 项因最近极选择而正则。另一行在此也正则：若某 n 项有极，则 \(\eta_d=n^2\eta'\)，其中 \(\eta'\) 是另一原行的极；在 z 平面取平方根得到 \(z=\pm n z'\)，故其 E 上奇 annihilator 整除另一行的 d'。这与原点 z 的精确奇 annihilator (d) 矛盾，因为 gcd(137,219)=1。这里不需要全部缩放极互不相交，只需要每一行的这一枚实际可分离极。

在 \(x=\log(\xi/\lambda_{j,d})\) 的固定小邻域，\(G_{j,d}^{(j)}(\lambda_{j,d}e^x)=R/x+g(x)\)，其中 \(R\ne0\)，g 解析。其他所有 \(G_{h,d'}^{(j)}\)（h≤j 且 (h,d')≠(j,d)）在这里解析。

## 3. 乘以收敛 native 系数后的 Borel 延拓：一致估计

设 \(A(\xi)=P(u(\xi))=\sum_{a\ge0}p_a\xi^a\)，P 次数≤L。用 M 表示 P 的系数最大绝对值。固定小圆盘上 u 解析且有界，Cauchy 给
\[
 |p_a|\le M\exp(C(L+1))S^{-a}\quad(a\ge0),\tag{3}
\]
S>0 固定。以下估计允许无限 Taylor 移位，而不是把 P(u) 截成 degree L 的 xi 多项式。

令 \(D=\xi\partial_\xi\)，在零常数的解析 germ 上定义逆算子 \( (2D+t)^{-1}\)，正整数 k 的本征值为 \(1/(2k+t)\)，t≥0。直接比较系数（使用 \( (2(k+a)-1)!/(2k-1)!=\prod_{t=0}^{2a-1}(2k+t)\)）得
\[
 \mathcal B_j(A F_{h,d})=\sum_{a\ge0}p_a\xi^a I_{j,a}G_{h,d}^{(j)},\qquad
 I_{j,a}=\prod_{t=0}^{2a-1}(2D+t)^{-j}.\tag{4}
\]
a=0 是恒等算子。此式先在原点附近成立，由绝对收敛和有限系数比较。现在给出在远离 0 和 G 极的**任意固定有限路径族**上解析延拓与统一上界，特别适用于到两枚选定极的邻域及绕极的两圈。

对 a≥1，m=2ja，将 t=0,...,2a-1 各重复 j 次并按不降序列为 t_1,...,t_m。令 \(g_i=\prod_{\ell\le i}(2D+t_\ell)^{-1}G\)，g_0=G。在原点附近选固定小非零基点 \(\xi_0\)，G 在那里绝对收敛且零常数。因为 \(2+t_\ell\ge\ell/j\)，故
\[
 |g_i(\xi_0)|\le C_G j^i/i!\quad(0\le i\le m).
\]
在沿路径延拓的 log 坐标 x 中，\(g_i'=-t_i g_i/2+g_{i-1}/2\)。这给出沿任意路径的解析延拓。若 x 路径总长≤B，则反复 variation of constants（有序单纯形积分）给出
\[
 |g_m(x)|\le e^{aB}\left(\sum_{i=1}^m|g_i(\xi_0)|\frac{(B/2)^{m-i}}{(m-i)!}
             +\sup_{\rm path}|G|\frac{(B/2)^m}{m!}\right)
 \le C e^{aB}\frac{(j+B/2)^m}{m!}.\tag{5}
\]
解释指数：任一有序积分中的指数因子为若干相邻路径段上的 \(-t_\ell\Delta x/2\)，每个 t_\ell/2≤a，且各段总长≤B，故整乘积≤e^{aB}，而不是 e^{O(a²)}。积分次数 m-i 的绝对体积≤B^{m-i}/(m-i)!。最后的不等式是二项式公式。常数可统一于有限个 G 和路径的紧管状邻域。

由 (3)、(5)，以及沿固定路径 \(|\xi|^a\le C^a\)，(4) 在这些邻域正常收敛，且其绝对值≤M exp(C'(L+1))，因为 \(\sum_{a\ge1} C_1^a/(2ja)!\) 收敛。原点小圆盘上同样由级数绝对收敛得此界。对 \(P_0(u)\)，Borel 后是整函数（忽略常数），在任何固定紧集的界同为 M exp(C(L+1))，直接用 (3) 与阶乘分母。

因此对
\[
 T_{\le j}=P_0(u)+\sum_{h\le j,d}P_{h,d}(u)F_{h,d},\qquad V_j=\mathcal B_j T_{\le j},
\]
只要全部 P 的系数≤1，V_j 在原点固定圆盘、上述固定路径及邻域上都满足
\[
 |V_j|\le \exp(C(L+1)).\tag{6}
\]
这一上界直接适用 native u，不需要清去无限移位，也没有把 divergent F 当亚纯函数。

## 4. 极处 monodromy 精确恢复 native 系数

固定 j,d 与 §2 的独有极 lambda；以下 x=log(xi/lambda) 且 x=0 对应极。取固定小半径 δ，圆周及内部除 x=0 外无其他 G 极。选择一条从基点到圆周的固定路径，再沿圆周转两圈。设 \(S_{j,d}\) 为 V_j 在这两圈及连接邻域的 supremum；下证
\[
 \|P_{j,d}\|_\infty\le \exp(C(L+1)\log(L+2)) S_{j,d},\tag{7}
\]
其中左侧是多项式系数最大绝对值。只使用该极实际的 R。

对 a≥1，§3 的常系数级联的输入到最终输出的核为
\[
 K_{j,a}(x)=\frac{2^{-m}x^{m-1}}{(m-1)!}
 \int_{\Delta_{m-1}}\exp\left(-\frac{x}{2}\sum_{\ell=1}^m t_\ell s_\ell\right)d\mu(s),
 \qquad m=2ja,\tag{8}
\]
其中 \(\Delta_{m-1}=\{s_\ell\ge0,\sum s_\ell=1\}\)，\(\mu\) 是总质量1的均匀单纯形测度。此为 m 个 \(e^{-t_\ell x/2}/2\) 的卷积，代入有序积分变量即得，故为整函数且首项 \(2^{-m}x^{m-1}/(m-1)!\)。变分公式中的初值部分是整函数；输入的 R/x 部分绕正向小圈一次后，最终解的差是
\[
 \oint K_{j,a}(x-y)\frac{R}{y}\,dy=2\pi iR K_{j,a}(x).
\]
解析输入没有 monodromy。在同一 x 比较两条延拓支路，(4) 的 a=0 项无 monodromy，其他 G 在该邻域解析亦无 monodromy。因此 V_j 的真实支路差 M(x) 满足
\[
 \frac{M(x)}{2\pi i R}=\sum_{a\ge1}p_a\lambda^a e^{ax}K_{j,a}(x),\tag{9}
\]
p_a 为 \(P_{j,d}(u(\xi))\) 的 Taylor 系数。§3 的正规收敛允许逐项取支路差；(8) 和 (3) 也直接说明右侧在 x=0 解析（实际上整），并且圆周上 \(|M|\le2S_{j,d}\)。

恢复 p_0：在切开的局部圆盘中，a≥1 的每个 I_{j,a}G 的奇部恰为 \(R K_{j,a}(x)\log x\) 加解析函数。确实局部卷积可写成 \(R K(x)\int dy/y+R\int (K(x-y)-K(x))dy/y\)，第二项因差消掉 y=0 的极而解析；解析输入和初值贡献亦解析。其他 G 没有此奇部。逐项正规化后，乘 x 的级数在整个小盘内正规收敛：在圆周由 (3)、(5)、(8) 的阶乘界，分别扣去单项 log 部分后仍有可和上界；由最大模原理向内延伸。故 \(V_j(\lambda e^x)-M(x)\log x/(2\pi i)\) 单值亚纯，且只有可能的简单极，留数为 \(Rp_0\)。log 分支在选定的圆周上一圈有界；Cauchy 留数估计给 \(|p_0|\le C S_{j,d}\)。这是用全支路值恢复 a=0，不是假设对数项的圆周积分为零。

对 a≥1，令 \(m_a=2ja\)，\(y_a=p_a\lambda^a2^{-m_a}/(m_a-1)!\)。在 (9) 中用归一化基
\[
 \phi_a(x)=x^{m_a-1}\int_{\Delta_{m_a-1}}
       \exp\left(x\left(a-\tfrac12\sum t_\ell s_\ell\right)\right)d\mu .
\]
其首系数为1，后移 h 次系数绝对值≤\(a^h/h!\)，因括号实数在 [0,a]。取 (9) 的 \(k_a=m_a-1\) 次系数，a=1,...,L，得到严格下三角系统
\[
 y_a+\sum_{b<a}b_{ab}y_b=e_a,\quad
 |b_{ab}|\le(L+1)^{k_a-k_b},\quad
 |e_a|\le C S_{j,d}\delta^{-k_a}.
\]
任何 a>L 的移位在这些系数中自动消失，故这里不截去原 P(u) 的无穷尾。设 \(K_0\ge \max(2,L+1,\delta^{-1})\)。递推 \(K_0^{-k_a}|y_a|\le C S_{j,d}+\sum_{b<a}K_0^{-k_b}|y_b|\) 给 \(|y_a|\le C2^{a-1}K_0^{k_a}S_{j,d}\)。恢复 \(p_a=y_a\lambda^{-a}2^{m_a}(m_a-1)!\) 后
\[
 \max_{0\le a\le L}|p_a|\le \exp(C(L+1)\log(L+2)) S_{j,d}.
\]
最后用固定解析逆坐标 \(\xi=\xi(U)\)。P 的 0..L 次系数只依赖 \(\sum_{a\le L}p_a \xi(U)^a\) 的同阶截断；在固定小 U 圆盘应用 Cauchy 估计，该变换范数≤exp(C(L+1))。合并即 (7)。因此对于真实 native 系数，单极/monodromy 联合读取是定量单射，不仅是定性渐近。

## 5. 从高阶消首传播小量：同时控制各 Borel 层

归一化所有多项式的系数最大值为1。令 \(J=\operatorname{ord}_\xi T\)（可能无穷），
\[
 \epsilon_j=\max_{h>j,d}\|P_{h,d}\|_\infty,\quad \epsilon_r=0.
\]
任意整数 \(L+1\le N\le J\)，T 的 0..N-1 次系数全零。T_{\le j} 在这些次数恰为较高层之负；由 (3) 及 \(|[\xi^k]F_{h,d}|\le \exp(C(k+1)\log(k+2))\)（固定 h≤r），逐有限卷积得
\[
 |[\xi^k]V_j|\le\epsilon_j
      \exp(C(L+1)+C N\log(N+2)),\qquad 1\le k<N.
\]
Borel 分母≥1，不增加此上界；V_j 无常数。取固定原点圆盘的两个嵌套半径，内半径可取≤1。由 (6)、Cauchy 估计及几何级数尾，内盘上
\[
 |V_j|\le \exp(C(L+1))\left(e^{-cN}
                   +\epsilon_j\exp(C N\log(N+2))\right).\tag{10}
\]
常数统一 j≤r。接着把此小量传播至 §4 的固定路径和两圈的全部支路。具体做法：选有限重叠圆盘链，圆盘及扩大的同心圆盘均避开 G 极和 0（初盘已在原点小圆盘内），相邻中心距离≤小半径。在每一步由 Hadamard 三圆定理，将小盘上界 η、扩盘上界 M_0=exp(C(L+1)) 传到包含下一小盘的中盘，上界为 \(M_0^{1-\theta_0}\eta^{\theta_0}\)，其中 \(\theta_0>0\) 只由固定半径比例决定。对各路径及两圈取有限链的并，所有延拓按路径保留支路，不混同。重复得某个固定 \(\theta\in(0,1]\) 使
\[
 S_{j,d}\le \exp(C'(L+1))
  \left(e^{-cN}+\epsilon_j e^{C N\log(N+2)}\right)^\theta.
\]
若右侧初始小量大于 M_0，直接用 (6) 亦满足。将 (7) 代入并用 \((a+b)^\theta\le a^\theta+b^\theta\)，得同时适用于两行的定量递推（重命名常数）：
\[
 \max_d\|P_{j,d}\|_\infty
 \le \exp(C(L+1)\log(L+2))
       \left(e^{-cN}+\epsilon_j^\theta e^{C N\log(N+2)}\right).
 \tag{11}
\]
这是有较高层阶乘放大的真实误差界；不能把 \(\epsilon_j\) 直接当零，也不能用一次最高层 Borel 控全部低层。

## 6. 参数闭合

记 \(A_L=(L+1)\log(L+2)\)。固定足够小 a>0，例如 a<c/4；固定 \(\kappa>0\) 小于 \(\theta a/(8C)\)，且≤1/8。若 J 大到
\[
 J\ge C_0(L+1)(\log(L+2))^r,
\]
选整数 \(N_r=\lfloor C_0(L+1)(\log(L+2))^r\rfloor\le J\)，逐次取 \(N_j=\lfloor\kappa N_{j+1}/\log(N_{j+1}+2)\rfloor\)。对充分大的 C_0（仅固定输入），所有 \(N_j\ge C_1 A_L\)，其中 C_1 可预先取任意固定大常数。理由：固定 r,C_0 时随 L→∞，\(N_j\sim C_0\kappa^{r-j}(L+1)(\log(L+2))^j\)；也可直接用单调的 \(x/\log(x+2)\) 对大 L 的统一上下界。选择 C_0 使最低层系数大于 C_1；有限剩余 L 逐个增大 C_0 即可（N_j 随 N_r 增大趋无穷，单调）。并且 \(N_j\log(N_j+2)\le\kappa N_{j+1}\)，\(N_j\le N_{j+1}/4\)。

由 (11) 顶层 \(\epsilon_r=0\) 得 \(\max_d\|P_{r,d}\|_\infty\le e^{-a N_r}\)（C_1 取足够大）。下降归纳：若所有高层系数≤\(e^{-a N_{j+1}}\)，(11) 的第一项≤e^{-2aN_j}；第二项的指数至多
\[
 C A_L-\theta a N_{j+1}+C\kappa N_{j+1}
 \le-\tfrac12\theta aN_{j+1}.
\]
为确保其≤e^{-2aN_j}，再将 κ 取≤θ/8；选择 C_1 大使两项之和≤e^{-aN_j}。因此每一层系数≤e^{-aN_1}<1。最后 T 的前 L+1 个系数零，故 \(P_0(u)\) 的前 L+1 个系数是全部 F 层之负；(3) 与固定阶乘增长给界 \(e^{-aN_1}\exp(C' A_L)\)。如 §4，逆坐标的截断系数变换代价≤exp(C'(L+1))，故 \(P_0\) 的全部系数也<1（增大 C_1）。与归一化矛盾。J 无穷时同样可任选上述有限 N，故亦排除。证毕。

## 7. 原课题的使用范围与剩余算术缺口

直接在原 u 坐标的线性多项式列得到满秩，且 J 随 L 的上述增长可用于 7700f21d open §5 的原 native 外幂分母预算（该文已经处理 u^a 移位）。这比只在 xi 多项式列证明零估计多保留了真正整坐标。它也给出有限 greedy 搜索的先验停止界，而非只保证某个未知 J 存在。

然而最高 j=4 层的 Borel 逆归一化仍有 \(((2k-1)!)^4\) 复成本；不能把 Borel 平面上的 exp(O(L)) 解析上界直接转为原 native minor 的低 Weil 高度。由 (1) 和此前分母控制只能得到有限界，**尚未得到积公式所需严格负净预算**。需要针对真实 greedy minor 的精细 arch 大小、实际原双行乘子格或新的非消失机制。未证明无穷不同研究 p，也未证明固定一曲线余有限 p 的通常主部为零。

来源：[93e06dda R33](../../Astra-ShaPair-93e06dda-20261205/results/R33-algebraic-independence-of-the-two-original-difference-towers.md) 的真实原极；[7700f21d R1](../../GPT62-ShaPair-7700f21d-20261212/results/R1-bernoulli-towers-linear-independence.md) 的同一 B 与原 native 非零问题；[7700f21d open](../../GPT62-ShaPair-7700f21d-20261212/open.md) 的算术分母证书。本文不从旧反差分塔的 meromorphic 零估计推 Borel 塔的零估计，不调用未公认外部结果或任何 Lean 定理。
