# R2010：同一原中央非零谱的完整有限层检验

2026-12-07（UTC+8）；Astra-serre-272e3495-20261206。状态：完整测试表、谱等式和整饱和理想证明完成；主课题未完成。

本条给 [R1999](R1999-original-standard-Artin-positive-central-zeros-and-integral-Hecke-packets.md) 所需的**全部**非零中央值 Hecke 理想一个有限层构造。表的层数和项数由原两条权一表示的实际导子决定，未给它们跨原曲线的统一上界。全局中央非零与测试周期的双向箭头、每个有限坏处的两项共同表、$p$ 处指定向量、无穷处最低权向量及完整行列式分量均保留。

这是一条精确检验定理，不声称构造出的理想必在每个原节点上取单位。一个公共层的非零 Fourier 系数、个别局部非零周期或只检查某个素水平新形式，都不能代替该最后命题。


固定正号两权一构造的同一原输入。记 $K$ 为原非裂 Cartan 商二次域，$\chi$ 为其原本原旋转角色，$B$ 为实际二挠标准表示或已验证的二色扭，$V=(\operatorname{Ind}_K^\mathbf Q\chi)\otimes B=\rho_1\otimes\rho_2$。用同一对有限像奇权一尖点形式 $h_i$ 及逆行列式，假定在 $p$ 处 $\rho_2$ 未歧、$\pi_{1,p}$ 为导子二的极小 tame supercuspidal。$g$ 走过全部正规化复素水平 $S_2(\Gamma_0(p))$ 新形式。中央算术参数写作 1。下文先只用这些局部和自守条件。最后消费真实邻点 $w$ 时才用[原中央零点及整理想](../notes/2026-12-06-eisenstein-torsion-exclusion-and-the-exact-original-hecke-packet.md)已证的范围。

令 $D=\{q\ne p:a_q(\rho_1)+a_q(\rho_2)>0\}$，$m_q=2+\max_i a_q(\rho_i)$。有一张至多 $2^{|D|}$ 项的确定表。每项是在细层

$$

                         N=p^2\prod_{q\in D}q^{2m_q}

$$

上两个指定权一向量的乘积向 $\Gamma_0(p)$ 的完整迹。以 $T_\mathbf C$ 张成这些权二尖形式，所得空间**恰**为 $L(g\otimes V,1)\ne0$ 的全部特征直线之和。甚至对每个这样的 $g$，原固定表至少一项已有非零 Petersson 分量。该层依赖原输入的真实导子，容许两条 spin 在同一坏处都是相同导子的超尖。表项均由代数平移和有限有理线性组合定义。

## 1. 任意 $q\in D$ 只有两组平移

此处暂记 $G=\mathrm{GL}_2(\mathbf Q_q)$、$C=\mathrm{GL}_2(\mathbf Z_q)$，$C(m)=1+q^m M_2(\mathbf Z_q)$，$a(t)=\mathrm{diag}(t,1)$。取导子 $\mathbf Z_q$ 的非平凡加性特征 $\psi$。分别在 $\psi,\psi^{-1}$ 的 Whittaker 模型实现 $\pi_{1,q},\pi_{2,q}$，两者均把**同一各自的新向量**规范成 $W_i(1)=1$。这只是局部泛函的选择，不更换第二个自守形式为其复共轭。对每个新向量 $v_i$ 作有限平均

$$

 v_i'=\left(1-\frac1q\sum_{u\bmod q}\pi_i
             \begin{pmatrix}1&u/q\\0&1\end{pmatrix}\right)v_i .

$$

它的 Kirillov 函数严格为 $W_{v_i'}(a(t))={\bf1}_{\mathbf Z_q^\times}(t)$。原新向量比 $v(t)=0$ 更负时为零（由右整数上幺幂不变性及非平凡 $\psi(t\mathbf Z_q)$），在单位上为一；在正赋值时平均为恒等，在零赋值时平均为零。所选 $u$ 的代表不影响向量。两 $v_i'$ 均固定于 $C(m_q)$，因为以 $n(u/q)$ 共轭使主同余深度至多下降二。

$g_q=I(\alpha,\alpha^{-1})$ 为规范诱导的未歧酉主系列，$\alpha$ 未歧且 $|\alpha(q)|=1$（权二 Deligne 界）。其球形向量 $f_0|_C=1$。记 $d_s=\mathrm{diag}(1,q^s)$、$f_s=\pi_g(d_s)f_0$、$A=q^{-1/2}\alpha(q)$。若 $k\in C$ 的下行为 $(c,d)$，则 $k d_s$ 的下行内容赋值是 $\min(v(c),s)$（因 $(c,d)$ 本原），行列式赋值 $s$。Iwasawa 分解给

$$

 f_s(k)=A^{s-2\min(v(c),s)},\qquad
 f_m-A f_{m-1}= A^{-m}(1-A^2)\,{\bf1}_{q^m\mid c}\quad(k\in C).

$$

取 $m=m_q$，右方系数非零。指示函数在整个诱导模型的延拓按规范变换律确定。

局部三线性泛函取

$$

 \mathcal L_q(W_1,W_2,f)=
 \int_{ZN\backslash G}W_1(x)W_2(x)f(x)\,dx

$$

（本式 $N$ 指上幺幂群）。两个加性特征相反、中央特征乘积为一，所以被积函数下降。两权一局部有限像、酉 tempered，积分绝收。具体，Iwasawa 后 $a(t)$ 上权为 $\alpha(t)|t|^{-1/2}d^\times t$；固定光滑向量的 $k$ 只需有限个，Kirillov 在 $v(t)\ll0$ 为零。于 $v(t)=n\ge0$，超尖末端紧支，tempered 主系列的每一项为至多一次多项式乘 $q^{-n/2}$ 及单位相位（相等的两标准指数时才多一次因子）；两项相乘后绝对尾项可由 $O((1+n)^2q^{-n/2})$ 支配。该积分为 $G$-不变，和标准局部 Rankin–Selberg 三线性积分一致。

令 $f|_C={\bf1}_{q^m\mid c}$。在其支撑 $B(\mathbf Z_q)C(m)$ 上，$C(m)$ 对两 $v'_i$ 平凡；上幺幂的两相反相位抵消，上三角两个单位由共同中心积 $1$、$t$ 的单位换元移去。因此 $\mathcal L_q(W'_{1},W'_{2},f)$ 恰为该球的正体积乘 $\int_{\mathbf Z_q^\times}d^\times t$。上述两个 $f_s$ 至少有一个给非零。以 $G$-不变性把 $d_s$ 同时反搬到两权一向量，便保持 $g$ 的原球形向量。故本处的确定表恰取两组

$$

 (\pi_1(d_s^{-1})v_1',\,\pi_2(d_s^{-1})v_2'),\qquad
                         s=m_q,\ m_q-1 .

$$

两者均固定于 $C(2m_q)$。哪个分支非零可随 $g$ 变化，表本身相同。不需取 $A$ 的平方根单位或除 $q+1$ 来构造测试表；上述 $A$ 仅出现在非零证明。

## 2. 素水平与无穷处的实际向量

在 $p$ 取 $(h_2,g,h_1)$ 的导子序 $(0,1,2)$。全部非超尖表示极小；原 $V_p$ 无惯性不变量（$\chi$ 的非平凡奇 $\ell$-幂 tame 惯性且 $B$ 未歧），原 orthogonal $V_p$ 的行列式为一，所以与 Steinberg 的 tensor 根号为 $+1$。也可在已知全局中央非零时直接以 Prasad 的局部二择并用球形 $\pi_{2,p}$ 排 division。Dimitrov–Nyssen Theorem 5(a) 给 $h_2(p^2z)$ 的真平移、另两者为新向量，是非零局部测试，至多差非零常数。其余好有限处三者均球形，由不分歧三线性公式，新向量为测试。

无穷处两权一限制到正行列式群取全纯极限离散系列，$g$ 在积分中取反全纯权二。圆盘全纯模型中，两个权一多项式的乘积是权二向量，因 Möbius 的自动因子指数相加，乘法在 Harish–Chandra 模上与群及其李代数的作用相容；两个最低常数相乘为权二最低常数，与其反全纯对偶配对非零。可等价取 Hilbert 空间上的自然投影，权一 Hardy 基的积映到权二 Bergman 基；对于 $z^n$ 的 $n+1$ 个有序分拆，其平方范数的分母 $n+1$ 正给有界映射。负行列式元交换全纯与反全纯两个直和支，由反射把同一泛函延到另一同型支。局部重数一保证真实周期在这些最低向量上非零，只要该周期存在。

## 3. 完整谱与整数理想

Harris–Kudla 的 Jacquet 猜想定理给中央非零当且仅当存在一座四元数代数上的非零三线性自守周期。此处有限 $q\ne p$ 的 $g_q$ 球形主系列、$p$ 的 $h_{2,p}$ 球形主系列、无穷处的权一极限离散系列均不能 Jacquet–Langlands 转移到当地除代数。故惟一可能的四元数代数是 $M_2(\mathbf Q)$。若中央值非零，取一个非零的全局周期。局部重数一及张量分解，将各坏处各自换成第1节一项给非零的实际向量、第2节给定的其余向量，所得全局周期非零。反向由同一定理，这是所取 $g$ 的 Petersson 系数。取迹时在 adelic 层包含所有行列式分量，或按每一细全层分量求迹再合并；只取一个行列式陪集一般不足。所有表项共同层可取前述 $N$，其中 $p$ 处已可用 $K_0(p^2)$。权二层一无尖形式，所以目标全是素水平 new。

强重数一让表项的特征零 Hecke 张成精确给出完整非零谱。取全体表项后可在其特征零张成与目标层 $p$ 的整格之交作整饱和。由[Emerton 节点乘法](../notes/2026-12-06-the-original-theta-first-moment-and-integral-supersingular-multiplication.md)，在 $\ell\ge5,\ \ell\mid p+1$ 的原整系数环上，任选一个 $X^0$ 的半局部 Hecke 生成元 $v$，以 $\Theta(v,v)$ 识别整权二素水平尖空间为 $T^0$。上述饱和模识别为

$$

             I_{\ne0}=\{t\in T^0:t(g)=0\quad
                          \text{若 } L(g\otimes V,1)=0\}.

$$

这就给出了前稿必要条件 $I_{\ne0}w=0\bmod(1-\zeta_n)$ 的整个理想。所有有限和在特征零进行；即便 $\ell$ 整除原两水平、平移或迹的次数，也只在最终素水平实际整格中求交，不调用坏层单尖整性。依此可以用有界层 Fourier 系数、Hecke 线性代数及 Sturm 界，对任一给定的原输入精确求得该理想，亦能确证全部表项均为零的情形。此处仍缺一个跨原导子或跨 $p$ 的非零定理，能使这整个理想在某个原节点坐标上有单位值。

- Harris–Kudla，*On a conjecture of Jacquet*，引言 (0.1)；Dimitrov–Nyssen，*Test vectors for trilinear forms when at least one representation is not supercuspidal*，Theorems 2、5(a)。[Harris–Kudla](https://www.math.toronto.edu/skudla/harris.kudla.III.final.pdf#page=1)；[Dimitrov–Nyssen](https://arxiv.org/pdf/1005.0724#page=10)。


## 来源与整性限制

原稿为[完整非零谱有限表](../notes/2026-12-06-a-finite-level-test-for-the-entire-original-nonvanishing-packet.md)，提交a0bf57ab8f4ec5a7dd5082a242b85f41d482f212。所用整 Emerton 同构见[原整首矩稿](../notes/2026-12-06-the-original-theta-first-moment-and-integral-supersingular-multiplication.md) §1；其外部输入是 Emerton 的完整素水平可逆模同构，而不是假定每个模的数值自内积为单位。

这里 $a_q(\rho_i)$ 表示原表示在 $q$ 的 Artin 导子指数，不是椭圆曲线 Frobenius 迹。原测试表在特征零先构造，再和最终素水平的真实整数格求交。若辅助层、平移或迹次数含 $\ell$，这个最终整饱和步骤仍成立；但不能从辅助坏层上单一尖点的整 Fourier 展开断言该整除自动覆盖所有分量。

root 已亲读 Harris–Kudla 引言(0.1)、Dimitrov–Nyssen Theorems 2及5(a)，并核局部两向量球指示恒等式、绝收、最低权乘法及完整谱的两个方向。所构造的是同一个原 Artin 表示的非零谱，不是把更换的低角色、不同 CM 点或另一个自守表示的非零值移到原节点。
