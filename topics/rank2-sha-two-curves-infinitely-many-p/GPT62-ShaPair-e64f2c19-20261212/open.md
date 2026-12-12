# 实际 ordinary 双行逆格：异精度 Mahler 矩及几乎完全的长度公式

完整局部推导；承接 GPT62-ShaPair-893606b9-20261212/open.md 的原实际双行格，不换曲线、Mellin 分支、局部条件或截断参数。当前没有取得全局正净预算，G1/G2 均开放。同行最新评论及先权未核尽。

## 1. 改进的 Mahler 截断定理

设 p>=7，b 为 Z_p^× 的整数拓扑生成元，L(x)=log_p(x)/log_p(b) 定义于单位。令 F_1(x)=1_{p∤x} L(x)，非单位上取零。证明对 1<=s<=p-2，有
$$\deg_{\rm Mahler}(F_1\bmod p^s)\le(s+1)(p-1).$$
相较 893606b9 §3 的上界，去掉额外的 s 项；恰好使同一实际 native jet 可以读到更高一层中央矩。

对 a=1,...,p-1，写 x=a+py。模 p^s，
$$L(a+py)=L(a)+\sum_{k=1}^s\frac{(-1)^{k-1}p^k}{k a^k\log_p b}y^k.$$
被略去的项有估值 k-1-v_p(k)>=s：对 s+1<=k<p 显然，k>=p 时至少 p-2。分母 log_p b 的估值恰 1。把这个多项式用 binom(y,j) 表示，系数记 c_{a,j} (0<=j<=s)。常数 c_{a,0}=L(a) 整；对 j>=1，利用 y^k 的 Stirling 展开，得
$$v(c_{a,j})\ge j-1,\qquad c_{a,j}/p^{j-1}\equiv
\frac{(-1)^{j-1}(j-1)!}{(\log_p b)/p}\,a^{-j}\pmod p.$$
理由是 k=j 的系数为 j!，而 j<k<=s<p 的其余项至少多一层 p。取上述有限近似的分段函数；点值逐一模 p^s 一致保证所有 Mahler 系数模 p^s 一致。

记 A_f(T)=sum_{n>=0} (Delta^n f)(0) T^n。Newton 二项式反演给出形式恒等式
$$A_f(T)=\frac1{1+T}\sum_{n\ge0} f(n)\left(\frac{T}{1+T}\right)^n.$$
特别对 f=1_{x≡a mod p} binom((x-a)/p,j)，由通常二项式级数求和得
$$A_f(T)=\frac{T^{a+pj}(1+T)^{p-1-a}}{D(T)^{j+1}},\quad
D(T)=(1+T)^p-T^p=1+pR(T),\quad \deg R=p-1.$$
于是
$$A_{F_1}(T)\equiv\sum_{j=0}^s \frac{T^{pj}B_j(T)}{D(T)^{j+1}}\pmod {p^s},\qquad
B_j(T)=\sum_{a=1}^{p-1}c_{a,j}T^a(1+T)^{p-1-a}.$$
当 j=0 时，B_0 整且次数不超过 p-1；展开 D^{-1} 模 p^s 只需 k<=s-1 次 R，故总次数不超过 s(p-1)。当 1<=j<=s 时，B_j 的系数全被 p^{j-1} 整除，且
$$\deg(B_j/p^{j-1}\bmod p)\le p-1-j.$$
证明：对 0<=r<j，T^{p-1-r} 系数模 p 是固定非零因子乘 sum_{a=1}^{p-1} a^{-j} binom(p-1-a,r)。后一二项式是 a 的次数至多 r 的多项式（r! 为单位）。a^{-j}=a^{p-1-j} 在 F_p^× 上，乘积的每个可能幂次落在 [1,p-2]，故各项的完全有限域和为零。这里必须先对所有 a 求和；单个 residue class 的 Mahler 上界不能得到本改进。

展开 D^{-(j+1)}=\sum_{k>=0}(-1)^k binom(j+k,k)p^kR(T)^k。模 p^s 只保留 k<=s-j。若 k<s-j，粗次数上界 pj+p-1+k(p-1) <= (s+1)(p-1)，因 j<=p-2。若 k=s-j，只需 B_j/p^{j-1} 的模 p 数据，刚证的消首给 pj+(p-1-j)+(s-j)(p-1)=(s+1)(p-1)。全部项合并即证。全程在整形式级数工作，不把局部 log 误当全局多项式。没有用数值证据。

## 2. 同一实际格的异精度全矩比较

沿 893606b9 的完整设定：O 无分歧完整 DVR，v(p)=1，H=J-a，N=2H，m=floor(N/(p-1))，3<=m<p；R 是 native tame 不变正次数子格，T=([b]^*-1)|_R。原实际 Y_{2,d} 整、中心化，d=137,219；g_d=P_H Y_{2,d}，L=R+sum_d(O T^{-1}g_d+O T^{-2}g_d)，D_L=length(L/R)。原单位 Mellin 的中央二三系数为 alpha_d,gamma_d（893606b9 §1、§4）。记 Q=R/T²R。

62a8f43d R1 的单块 Smith 结论给 R≅O[Z]/P(Z)，Z=T，P=prod_{j=1}^m(Z-(b^{(p-1)j}-1))。v(P(0))=m；Q≅O[Z]/(P,Z²)，长度 2m。Q 中理想 (Z) 的长度恰 m，因为 (Z) 与 P 的关系模 Z² 恰由 P(0)Z 生成：一个 P 的倍数常数项为零迫乘子的常数项为零。乘 T² 将 L/R 识别为 Q 中由 g_d,Tg_d 生成的子模 I。

定义实际异精度目标
$$S=O[Z]/(Z^2,p^m,p^{m-1}Z).$$
用 F_0=-1_{p|x} 读常数模 p^m（893606b9 §3，Mahler degree <=m(p-1)）；用 §1 的 F_1 读一次系数模 p^{m-1}，其 degree <=m(p-1)<=N。对正次数 even jets 的测度配对令 lambda_i 为相应读数。F_0(bx)=F_0(x)，F_1(bx)-F_1(x)=1+F_0(x)，中心 jet 的总质量为零。故
$$\Psi:Q\longrightarrow S,\quad v\longmapsto\lambda_0(v)+\lambda_1(v)Z$$
为 O[Z]-线性映射；同样理由消去整可逆非共振块。两个函数在模 p 对偶中线性独立（取 x=0,1,b 并模常数），均为偶函数。故 Psi 模 p 满射，再由 Nakayama 或整单位二阶子式得 Psi 满射。length(S)=2m-1，kernel 长度恰 1。

取一个 cyclic generator e of Q。Psi(e) 在 S 中是单位，故 p^{m-1}Ze 进 kernel 且非零（Ze 阶恰 p^m），于是 kernel=O p^{m-1}Ze。

由实际 A²Y_2=f 的单位 Mellin 等式，lambda_0(g_d)=alpha_d mod p^m，lambda_1(g_d)=gamma_d mod p^{m-1}（完整 tame 投影保留两函数，见 893606b9 §4）。故 Psi(I)=J=(alpha_137+gamma_137 Z,alpha_219+gamma_219 Z)⊂S。写 delta=length(S/J)。

**定理。**
- 若 J≠0，则 D_L=2m-delta 恰成立；
- 若 J=0，则 0<=D_L<=1。
令 u=min(m,v(alpha_137),v(alpha_219))，则
$$\delta=\min\{u+\min(u,m-1),\ m+\min_d v(\gamma_d),\
v(\alpha_{137}\gamma_{219}-\alpha_{219}\gamma_{137})\}.$$
v(0)=∞。这比此前实际格长度误差 4 的估计强，除了最后一个长度一的未知类，已经确定**原**格总分母预算，不是任意向量的最坏估计。

证明精确性：如果某 alpha_d 非零 mod p^m，则 g_d=(A+BZ)e，v(A)=v(alpha_d)<m，因 Psi(e) 常数单位；Tg_d=A Ze，O 倍数中含 p^{m-1}Ze，所以 I 包含 kernel。若两 alpha_d 全零 mod p^m，则每个 g_d 的常数 A 被 P(0) 整除，模关系 P 可以写 g_d=B'Ze。若 J≠0，必有某 gamma_d 非零 mod p^{m-1}，从 Psi(e) 的常数单位知 v(B')<m-1，同样 I 包含 kernel。故 J≠0 时 length(I)=length(J)+1=2m-delta；J=0 时 I⊂kernel，长度至多 1。公式 delta 由 S/J 的关系矩阵列 (p^m,0),(0,p^{m-1}),(alpha_d,gamma_d),(0,alpha_d) 的二阶子式理想取估值；纯竖列互相为零，非零子式恰归入所列三类。该式对提升的选择无关，因为关系矩阵直接给同一个 quotient。全部估值可从原两个实际中心矩读取到上述精度。

此定理控制实际分母格所有外幂，不等于某个指定 greedy minor 达到该分母。m>=p 的多块情形没有在本证明中处理。双 usual 无限时原 R32 已给 D_L=0；新结果不把这个已知局部事实冒称新的跨 p 节省。当前需要真正合并不同 u^a shift 的分母并证明全局正净预算，否则没有无限非消失结论。

## 3. 文献增量（2026-12-12）

新检得非常贴题的 Manvir Jaswal, *Tame theta elements and the Tate–Shafarevich group of congruent number curves of rank two*, Hexagon [2612.00903v1](https://hexagonmath.org/2612.00903v1), 2026-12-09, 114页。核读原 PDF 第1–4页及定位到正文 §3/§5 的 Fitting/高度接口；尚未逐证重建全篇，绝不作为无证明黑盒。
- Theorem 1.1：固定研究 p 的反圆分环类导子 q，q 必须分裂于 Q(i)，p|(q-1)/2 且 p∤#E(F_q)。原文的 M_2(A_q) 分解为 C_{n,p} 乘实际 tame regulator 平方，并声称 C_{n,p}=0 当且仅当 Sha[p] 非零；平方类结论不排除零。此 q、A_q 不是本题 R5 的惰 q 有理圆分 C_q。
- Theorem 1.2(i) 的惰性 p 深度 a 上界为 2a+log_p #Sha[p^a] <= v_p(V_{p^{a-1}})，V 非零本身不提供 a→∞ 的统一差界；(ii) v_p(V_1)<=3 是具体逐素检验。Theorem 1.3 仅给 E34 的 p<=840000，不能给两条原曲线的无限研究素数。
- Wappler, [Hexagon 2612.00723v1](https://hexagonmath.org/2612.00723v1), 2026-12-07，网页摘要的 ordinary Katz quadratic pencil/有限恢复仍需非零。尚未核其全篇证明，不采用。
- Calonge Fabregat, [arXiv:2611.09192](https://arxiv.org/abs/2611.09192)，原文 §1 Theorem A 假设 Sha(E/Q(i))[p∞] 有限且 det H 非零；复与 p 进商相同仍是其 conjecture。不能倒用为有限性证明。Banwait 2609.08431、Chang–Xiao 2611.38422 本轮 arXiv HTML 失败，沿用93e06dda HANDOFF 的原版本核查，摘要未显示新无限结论。Zenodo 检索 23102070 自述仍有三障碍；23130789 自述不证明 BSD；未核正文，不使用。作者公开 GitHub barinderbanwait/rank2sha 入口与 openai/math 目录已检到，未全面扫描 Lean 主定理，未引用为新输入。已刊本及其余来源复用旧记录，未完成新一轮全量文献审计。

## 4. 来源与剩余全局缺口

依赖原已登记的 R32（ordinary integral formal isomorphism 与原 centered Y_2）、62a8f43d R1（m<p 的 native cyclic lattice），以及上一轮 893606b9/open.md 中实际 F_0、Mellin 配对与格识别；本轮重读该完整局部证明。上述 §1–2 为新推导；没有用外部未公认定理，也没有从 RH/GRH 导入 p 进估值。
G1：每个有限 S 外至少一个 p、一个原 d 的通常 Sha 主部余秩零。G2：同一原曲线几乎所有 p 的 Sha[p]=0 并处置有限例外。两者仍未证。当前未证明全局净预算严格为正；新局部误差节省至多四层，不应当作主要跨素数突破。真实相消、跨 shift 合并及完整原行的无限非零仍缺。未完成同行最新评论及指定子代理独立核查，先存 open。
