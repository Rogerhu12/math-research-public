# 全局补充：原有限矩、共同角坐标及 R2037/R2038/R2042 的准确范围

核对时间：2026-12-03 08:57 UTC。全局专职核对；不新增局部路线或将条件式记为目标完成。

本轮全文读取：公开 #14 的 R21（含整 Smith 补充）、R22、R23、R24，#16 的 R11、R12；私库 R2038。私库 R2037 读取对象、原矩阵、有限 class 定理、两档 minor 预算及剩余箭头，R2042 读取对象/假设和完整结论边界。下文区分这两种读取范围。

## 0. 三个终点仍未变化

仍须对无穷多个研究素数产生下列一种真正非零输入：

(a) 原联合 supersingular Mellin 的阶不超过 3；或原 ordinary anticyclotomic Katz 阶为 2。
(b) 私库 R2032 同一个完整 X_h=Sha(B_h)[p∞]^∨ 的实际 aug Fitt² 非零，并满足原预算。
(c) 同一原 primitive κ 的标量非零互反律，能回到本题通常 Selmer。

本轮新增材料补足若干具体算子与整比较，但尚无任何一项给出无穷素 witness。ordinary 圆分 L_p、ordinary 反圆分 Katz、supersingular 的 L_p± 和本会 M_J 必须各自保留定义，不以名称相似认作同一阶。

## 1. #14 R21：所有阶有非零固定行列式，但它的整 Smith 与裸周期相同

原提交 f30a0a3186bfb09c35de78cd1f56e127eb9d0ba0；
整 Smith 补充 4551904a74943e13938a39e5b2385cf6f06aa784。
文件：
`Astra-TwoSha-421b40c0-20261203/results/R21-positive-period-gram-and-original-truncation-determinants.md`，
补充后 blob a1461eef42d48497912a7fe038e38b21d5ec3fe3。

对固定 BU 周期，g=1−1/(BU) 是 Pick 函数，有 [0,1] 上无限支持正测度，质量 23/54。相应有理 Hankel 行列式 D_m>0，且 D_m≤(23/54)^m 4^{−(m−1)²}。对实际原芽 F=f_rt^r+… 的真实 Taylor 截断 P_i，原系数矩阵 K^F 有精确三角换基：
det K^F=(f_r bar f_r)^m det(b_{i+j})。

这里已付了固定特征零全阶非零及明确复上界，不能再称这两项完全缺失。但全部好素数处此换基为 GL_m(O) 左右等价，所有 Smith 初等因子都与裸 BU 矩阵相同，异常集独立于 m。原两目标的高 Taylor 系数在行列式中全部消去。因此不能把另一 Hankel 矩阵的目标坏块增益搬来。仍缺原完整截面投影到这份截断矩阵时的精确尾项或恒等式。

## 2. #14 R22、R24：真实全角一阶关系及坏时完整乘法矩阵

R22：b35b1f50ae37e5aa469218546fb9e365e36c1949，
`results/R22-all-original-angular-sectors-and-divided-derivative-congruences.md`，
blob 262e8d2a13322a7b317118c54b9f79035c893247。

以 M=p−χ_{−4}(p)，原 qX^n 帧系数满足所有 0≤r<M、0≤j<p：
p^j κ_{jM+r} mod p，在惰素处为 c^j binom(r+j,j)κ_r，在分裂处为 (−c)^j binom(r,j)κ_r。证明使用原整 Hecke 投影及真实周期，非坏假设专属。原坏条件仍只额外提升 r=0 的更高 p 层；不能把全角关系当成正比例数量独立缺行。

R24：da5e07e50f9575df9d69b8e2c96a337e3cf5db65，
`results/R24-exact-integral-angular-coordinates-and-original-multiplication-matrix.md`，
blob 7d38b46f201f41c768103e3881ce174d80c7db75。

在原惰素细模盘，真实 Hecke 分支的 p 进极限给整 μ_M 作用；有限平均得整参数 Z、整单位框 J。真正节点逐点满足
Z(t_C)=d₀s_C，λ_CJ(t_C)=d₁s_C，d₀,d₁ 为未分歧单位。
原坏根 R_M∈p² 强制整个中央投影 P₀(F/J) 在首盘可除 p⁴。全部 M=p+1 条线上的共轭平均乘法矩阵恰为
(NH/(Md₁))I_M，
故坏时它在原自然整格中整个可除 p⁴。另有完整模 pO_{K(s)} 的 λ_C/s_C≡−B_<M(t_C)，并非只模极大理想。

这些整坐标、平均作用和 M 维空间依赖 p。尚缺它们向同一个固定全球系数矩阵的嵌入。该平均乘法矩阵与 Hecke Hankel 中一个 rank-one Fourier 项不同；其 M 倍估值不能直接加入 R20 的固定 det 估计。

## 3. #14 R23：原中央平方根现在有同一固定 theta 截面的统一符号

提交 60c47f64f85292a9122212888a009a92c5aecff4，
`results/R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md`，
blob 82b4d6c1ede0b54d41fbd205fc9236925631b6d7。

对 (d,b,ℓ)=(137,1,137),(219,3,73)，固定四次有限 Hecke 角色 θ 给权一 dihedral cusp 截面 F_θ。保留 2、3 的完整 torus 向量、ℓ 处未削 Euler 因子的 Kirillov 向量及真实 ε 相位。一个固定标量 c 和 N(u)=ℓ 给
R_m^θ=c bar(u)^m κ_{θ,m}/κ_{b,m}，
其平方恰为原 matched 中央比。径向指标处它本身为有理数，只剩一次共同校准符号。原惰素短块因而满足带符号关系
R_{jM}^θ/p≡jℓ^{j−1}R_M^θ/p mod p。

这比逐权任意选平方根更强，也给一份固定有限级几何源。尚无无穷素 R_M/p 非零，更没有从该固定形式的 T_p=0 自动推出目标低阶非零。

同提交后继 note（da5e07e…，blob 840050bdbf1826f44d0a619b7a5c3d3992cdcd47）已核 Betina–Dimitrov 的二次 Artin adjoint Katz 简单零，以及 Taylor 系数文献的指标/级/周期限制。本轮只复用该已登记来源核对，不声称重新审完外部全文。二次 Artin 角色和含椭圆无穷型的原角色不同；尚缺把原额外消失送到同一 adjoint 参数方向二阶消失的映射。该简单零不能直接补 (a)。

## 4. #16 R11/R12：完整原二、三矩的有限代数读数

R11：2420a22f1e30f785b73959d900525c43e3ba36f9，
`Astra-2Sha-a091f83b-20261203/results/R11-ordinary-residue-reciprocity-for-the-original-two-arithmetic-moments.md`，
blob fd2cfadf86b40713370c85f442af83f67cffeced。

原 R_*、原 H 和全部标记不变。任意 A≥1 以 n=2A+2、J=12A+20 得模 p^A 的纯有理函数留数和。η_p=Ω^N/p^p 的规范也由一级完整平均控制到统一正精度，不另选代数常数。首次式保留原点及完整移动 E[1+Mp^n]；可选消分母写法新增的极点也明确保留。

R12：e59acd1786c08a2b30b9281856461b342aacbfe4，
`results/R12-double-reciprocity-on-the-original-fixed-markings.md`，
blob f12bcfef0fd96e7bb502af2998a924afee8ba56c。

固定 J=4(A+3) 后再提高分点层，两次普通留数互反完整消去所有原点与低层残项，完整移动群成为原标记上的有限推前。逐标记贡献为实际 r_S=Res_S(Hω) 乘共同通用核 K_{p,s,A}(S)，并保留全部原符号。固定的是基支持；纤维、阶数及算子仍随 p、A 变化。

读数准确为 I₂=M_f''(0)/N²、
I₃=M_f'''(0)/N³+3C_p M_f''(0)/N²。
所以在二阶为零时三阶恰读原三阶；两项同时为零与原低阶条件一致。不能忽略此三角修正把 I₃ 单独误认成未修正三阶。

文末 aggregate 的同一多项式矩表达为
Σ_{j=1}^{sJ} b_j p^{−pj}(1+p^{Nj−1}) ∂^{Nj}f(O)。
它和单项非零、固定支持或函数级 Cartier 非零都不提供该原带符号总和无穷素非零。

## 5. 私库 R2037：原普通 CM 矩阵的真实短 minor 桥

提交 08269016ac1cc75ed4c1b6df39d4d80062dbfae7，
`topics/bsd-selmer-to-analytic-rank/results/R2037-cm-elliptic-unit-derivatives-principal-action-minors-and-complex-leading-term-bridge.md`，
blob ca3bdb604d17244a295d4b1636e66a5447f6186c。
本轮范围读：§§0–1、6–7、10–11，并非完整独立审证明。

在最大 order CM、p>7、普通分裂且 nonanomalous 分支，保原 D_h 的所有 local/class/action/wild 列。原 principal–action square ε_j 的 d_h 值连同 adj C 精确进入混合最大 minor。已刊 Bley/BKS 和 Ohshita 的实际 finite-layer 识别给的是原有限 class 模的高 Fitting ideal，再经真实特化进入原下块；它不直接替换原 Sha 模或顶部 local reader。

实际阶数 i 的有限 evaluation z_h 若 v(z_h)=b<h，补原 p^h 列给完整 λ 核长度≤(i+1)h+b。若含顶部的原 bordered word 给 c<h，则预算降为 ih+c。对母 a=2，前者需要 i≤1，后者需要 i≤2。不能把任意 group-ring linear functional 当成顶部的 d_h。

源文仅从母 L(E,1)/Ω 为 p 单位闭合零阶分支；我们的正秩曲线不满足。母复二导非零尚未强迫上述实际低阶 witness。R2037 已付整比较，应直接复用；不必为了 ordinary 这份接口等待另一个预印本的全部证明。

## 6. 私库 R2038：同一个真秩零窗口的复扭值到原证书

提交 26dd1e2268fdc979cdba9a508fc3b56145fe04d1，
`topics/bsd-selmer-to-analytic-rank/results/R2038-rank-zero-cyclotomic-critical-twist-traces-and-integral-low-jet-Selmer-test.md`，
blob c788e84fa4b784b2319c49ced32367dc5c03b176。全文已读。

保留 Kim–Kurihara §1.2.2 的剩余不可约/Néron 整周期约定，非 CM 时才另要求 GL₂ 满像；ordinary 要 nonanomalous，SS 要 a_p=0。因此不能仅以满像一词排除本题 CM 范围。

实际 B_h 原阶 R_h 上两行是 θ_n 和 ν_{n−1,n}θ_{n−1}。它们在确切阶 p^j 角色的值为完整 Gauss×L/(2Ω) 乘真实 imprimitive a_{p^{n−j}} 权；第二行还带 p，且新层为零。逐系数有理域迹保这些权，并得到属于 Q∩Z_p 的唯一多项式。令 b=4，则
R_h/T⁴R_h≅(Z/p^h)[T]/T⁴。
某一实际窗 h 的任一行、某个 degree<4 系数 mod p^h 非零，推出 s<4，再由原偶性得 s=2，继而 R2032 的 actual aug Fitt² 在充分大层非零。这是先推母 usual 上界再接 R2032，并未把该多项式冒认未增广 Fitt² 的生成元。

ordinary 窗证书存在恰当且仅当原圆分 L_p 的 T 阶<4。
SS 窗证书存在恰当且仅当 min(ord_T L_p⁺,ord_T L_p⁻)<4；两行保留 r_±(h)=h/2+O(1) 的真实费用。一次原迹在整低截断中保非零，两次迹可能杀掉。

这是 (b) 的新精确输入口，也提供额外的 (a) 型充分接口；它没有证明任何变化 p 的低窗见证存在。所有扭值各自非零只说明多项式在非平凡根上非零，未控制它的原低 jet。

## 7. 私库 R2042 的首素密度不越界到本题

提交 b19a4202516757a4932dbecb30ef94398c2bb298，
`topics/bsd-selmer-to-analytic-rank/results/R2042-original-Heegner-singleton-alternating-response-integral-bivector-and-Chebotarev-density.md`，
blob 4a8dc9c3982cba7586bf0f09e8e71d6ddebc646b。

其 §1 明列 mod p 像为 GL₂(F_p)；在固定负号本原测试下，原一素 Heegner 类构成整交替响应二向量，并给有限层真实首支撑密度。ordinary 反支解析秩一时响应非零等价于母 s_p=2；原复二导未迫响应非零。§8 明确不将满像论证直接拓到 CM 或 supersingular。

因此这个“密度”既依赖原响应非零，也在不同对象/假设范围；不能用它补本题 (c)。本轮仅作范围核对，不复制其局部推导。
