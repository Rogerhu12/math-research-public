# R1735：原 Siegel–Kato 单位的整 V 子格与第一层 Cartan 退出

日期：2026-12-01。会话：Astra-serre-24b8836b-20261126。

**状态：在 R1733 的同一原曲线范围内，给出 level-p Siegel 单位及全部合法 Kato 平滑值的同一个整子格，证明它的模 p 像准确检测第一层退出，并支付真 full p² 层、根单位、Galois 转置和各有限位整性。第一层退出时该子格就是完整 V 单位格；这并不产生一个在本位非零的新源，也不排除原曲线。更深层不作范数反除 p 或类群消失的断言。**

## 1. 原域、同一 V 格与所要计算的子格

沿 [R1733](R1733-original-Miller-units-first-Cartan-exit-and-full-primary-unit-component.md)，设 E/Q 非 CM、p>37、模 p 像为完整非分裂正规化子，j(E)∈Z，且 E/Q_p 在至多二次扭后好超奇异。取 R1724 的最优整基，n≥1 为同一整正规化子内的最大深度。保持
$$
L=\mathbf Q(E[p]),\quad L_2=\mathbf Q(E[p^2]),\quad
\Gamma=\operatorname{Gal}(L/\mathbf Q)=N_{\rm ns}(\mathbf F_p),
\quad V=W^*\otimes\mathbf F_p(1).
\tag{1735.1}
$$
L 的 p 位唯一；这是原局部模 p 像与完整全局像同阶所得，不是将局部 Cartan 在全部高层同时认成原全局 Cartan。

取 R1733 §6 的实际整提升 $\mathcal V$：在 $\mathbf Z_{p^2}$ 上，Cartan 元 γ 作用为乘 $[\gamma]^2$，反射作用为 $-\sigma$。其迹在 Z_p，中央 aI 作用为 [a]²。以对应中央整幂等元 e_V 定义
$$
\mathcal U=e_V(\mathcal O_L^\times\otimes_{\mathbf Z}\mathbf Z_p).
\tag{1735.2}
$$
p∤|Γ|，故 e_V 确在 Z_p[Γ]。Dirichlet 的 place 表示为
$\operatorname{Ind}_{\langle c_\infty\rangle}^{\Gamma}1-1$；
$\mathcal V^{c_\infty}$ 的秩为一，所以 $\mathcal U$ 的 Z_p 秩为二，约化为绝对不可约的 V。L 不含 μ_{p²}，μ_p 的角色是 det；该一维角色不是 V。因此 (2) 无 p 扭。

令 a=A/p，其中 A∈Z² 的模 p 类非零。Siegel 函数使用 §2 的完整乘积，固定原 full p² 标记后令
$$
u_A=g_{A/p}^{12p}(E)\in L^\times,\qquad
s_A=e_V[u_A].
\tag{1735.3}
$$
方括号以下表示乘法群张量中的加法记号。§3 将证明 s_A 真在 $\mathcal U$，并定义
$$
\mathcal S=\sum_{A\in\mathbf F_p^2-\{0\}}\mathbf Z_p\,s_A
\ \subset\ \mathcal U.
\tag{1735.4}
$$
u_A 只依赖 A mod p，且 u_{-A}=u_A；本篇没有在 g 的十二次幂中提前忘记整指标。

## 2. 十二次幂的真 full p² 域和原 Galois 乘子

写 e(z)=exp(2πiz)、q=exp(2πiτ)，取
$$
g_a(\tau)=
-q^{B_2(a_1)/2}e\!\left(\frac{a_2(a_1-1)}2\right)
(1-e(a_2)q^{a_1})
\prod_{j\ge1}(1-e(a_2)q^{j+a_1})(1-e(-a_2)q^{j-a_1}).
\tag{1735.5}
$$
原整数平移和 SL₂ 公式是
$$
g_{a+b}
=(-1)^{b_1+b_2+b_1b_2}
 e\!\left(\frac{b_2a_1-b_1a_2}{2}\right)g_a,\qquad
g_a|\gamma=\epsilon(\gamma)g_{a\gamma},
\quad \epsilon(\gamma)^{12}=1.
\tag{1735.6}
$$
a 在第二式为行向量。这是 Sutherland–Zywina Lemma 4.1 的原规范。

置 h_A=g_{A/p}^{12}。其 q 首项和系数分别为
$$
q^{\,6A_1^2/p^2-6A_1/p+1},\qquad
\zeta_{p^2}^{\,6A_2(A_1-p)}
\prod(\,1-\zeta_p^{\pm A_2}q^{\,j\pm A_1/p}\,)^{12}.
\tag{1735.7}
$$
更换 A mod p 的整代表时，按 (6) 整个 h_A 乘一个 μ_p 常数；这可同时改变所有展开系数。重排乘积时只有有限个因子须移到前段，展开仍满足：全部系数在 Q(ζ_{p²})，全部指数在 p^{-2}Z。若 γ∈Γ(p²)，则 aγ−a∈pZ²；(6) 的十二次平移因子为一。因此 h_A 在真 F_{p²} 中，且
$$
h_A^p=u_A\in F_p,\qquad
h_A(E)\in L_2,\quad h_A(E)^p=u_A(E).
\tag{1735.8}
$$
这里的特化是原 (E,P₂,Q₂) 的 full-level 点。各 Siegel 函数在上半平面无零极，所以特化非零且有限。E 非 CM 排除了 j=0,1728 的额外自同构；全标记的模函数值属于原完整挠点域，并未换成某个形式上同剩余像的曲线。

为对齐原表示的列向量矩阵，严格采用 Sutherland–Zywina Proposition 2.2 的**左** Galois 作用：
$$
\theta_N(g)f=f|\gamma^t\quad(g\in{\rm SL}_2(\mathbf Z/N)),\qquad
\theta_N(\operatorname{diag}(1,d))f=\sigma_d(f),\quad
\sigma_d(\zeta_N)=\zeta_N^d.
\tag{1735.9}
$$
故原列 v=A^t 被 g 送至 gv。SL₂ 情形在 (6) 中必须转置；对 diag(1,d)，(7) 的完整系数直接送 a₂ 到 da₂，给出同一结论。两个部分生成 GL₂，故这已付包含行列式的完整作用。

取 τ∈G_L，并在原基写
$$
\rho_{E,p^2}(\tau)=1+pB_\tau,\qquad B_\tau\in M_2(\mathbf F_p).
$$
由 (6)、(9)，
$$
\frac{\tau(h_A(E))}{h_A(E)}
=\zeta_p^{\,6\det(A,A B_\tau^t)}
=\zeta_p^{\,6\det(v,B_\tau v)}.
\tag{1735.10}
$$
不同 B 的整提升只改变 p 整指数。标量 B 的行严格为零。显式地，若 v=(a,b)^t，则
$$
\det(v,Bv)=B_{21}a^2+(B_{22}-B_{11})ab-B_{12}b^2.
\tag{1735.11}
$$
不能将右作用中的 AB 原样放入实际左 Galois 约定。

## 3. 所有非 p 位的整性及真正的单位投影

Bilu–Parent Proposition 4.2(i) 对同一乘积给出：
u_A 与 $(1-\zeta_p)^{12p}u_A^{-1}$ 均在 Z[j] 上整。
j(E)∈Z 后，对 L 的任何 q∤p 位同时特化这两个整式，得到
$$
v_q(u_A)=0.
\tag{1735.12}
$$
这包含 q=2,3 及原曲线的全部潜好坏位；不需要在这些位选择新的 Weierstrass 模型。因而所有 u_A 都在原 L 的实际 p-S-unit 群中。

p 位只有一个，其 divisor 模块为平凡 Γ 模。e_V 杀这个模块，于是
$$
e_V(\mathcal O_L[1/p]^\times\otimes\mathbf Z_p)
=e_V(\mathcal O_L^\times\otimes\mathbf Z_p)=\mathcal U.
\tag{1735.13}
$$
这里由 S-unit 的赋值正合列及 Z_p 平坦性取 e_V，不是假设每个 u_A 自己在 p 位为单位。故 (3)–(4) 真在原单位格内。根单位的 V 分量为零，§2 的整指标相位也不会改变这个整子格。

若希望用真正有限乘积代表模 p 的投影，可沿 R1733 用中央 aI、a²≠1 及 b(a²−1)≡1 mod p，把所需 S-unit 改为 $(\sigma_a u/u)^b$；唯一 p 位的估值严格相消。这不改变其指定 V 模 p 类。

## 4. 第一层退出给出完整的模 p 像

用固定 ζ_p 识别 Kummer 类，(10) 是精确等式
$$
\kappa(u_A)(\tau)=6\det(v,B_\tau v)
\quad\text{于 }H^1(L,\mu_p).
\tag{1735.14}
$$
当 v 分别取 (1,0)、(0,1)、(1,1)，(11) 生成 $M_2/\mathbf F_p I$ 的全部对偶。该生成对 Γ 等变：共轭对 B 的作用与 Weil 配对的 det 扭同时保留。其 anti-Cartan 部分正是
$W^*\otimes\det=V$。

设
$$
\mathfrak K=
\{B_\tau:\tau\in G_L\}\subset M_2(\mathbf F_p).
$$
若 n=1，R1724、R1733 的实际首退出在 G_L 上非零，且因 W 不可约而满 W。因此 (14) 的 V 像为完整二维 V。若 n≥2，原全局表示 mod p² 落在同一 N₂ 中，故 $\mathfrak K$ 在 Cartan 代数内；其 V 对偶为零。得到
$$
\dim_{\mathbf F_p}\kappa(\mathcal S)=
\begin{cases}
2,&n=1,\\
0,&n\ge2.
\end{cases}
\tag{1735.15}
$$
这里 $\kappa(\mathcal S)$ 指 $\mathcal S$ 在 $L^\times/L^{\times p}$ 的像，不把 $\mathcal S/p\mathcal S$ 与该像混同。

单位/p→L×/L×p 单射；$\mathcal U/p\mathcal U$ 恰为二维。因此
$$
n=1\ \Longrightarrow\ \mathcal S=\mathcal U,\qquad
n\ge2\ \Longrightarrow\ \mathcal S\subset p\mathcal U.
\tag{1735.16}
$$
第一式由模 p 满像和有限生成 Z_p 模的 Nakayama 得到，故是**整子格相等**，不只两个 Kummer 类线性无关。第二式没有反除一次 p，也未认任何更高根仍在 congruence 挠点域中。

还有一个实际整指数限制。Γ 稳定 $\mathcal S$。由于 $\mathcal U/p\mathcal U$ 绝对不可约，Fp[Γ] 在其上的像是 M₂(Fp)；对整像取 Nakayama，Zp[Γ] 在 $\mathcal U$ 上的像是 M₂(Zp)。故任何非零 Γ 稳定子格必为
$$
\mathcal S=p^a\mathcal U\quad(a\ge0),\qquad
[\mathcal U:\mathcal S]=p^{2a}.
\tag{1735.17}
$$
证明可直接取 $\mathcal S$ 中最小 p 赋值的坐标，再用全部整矩阵单位生成 $p^a\mathcal U$。若 $\mathcal S=0$，不定义有限指数。由 (16)，n=1 时 a=0；n≥2 时若 $\mathcal S\ne0$，则 a≥1。本篇未证明 a=n−1，也未证明 n≥2 时 $\mathcal S\ne0$。

## 5. 全部合法 Kato 平滑值给出同一个整子格

对所有整数 c>1、(c,6p)=1，取 Kato 原平滑 Siegel 单位
${}_c g_{A/p}$，记其原 E 特化为 v_{c,A}∈L×。采用 Kato 的有理乘法群记号，
$$
{}_c g_a=c^2 g_a-g_{ca},
$$
从而与本篇完整乘积的关系在去根单位后精确为
$$
12p[v_{c,A}]=c^2[u_A]-[u_{cA}].
\tag{1735.18}
$$
可直接在解析乘积中核；也见 Lei–Loeffler–Zerbes Definition 2.2.1 对 Kato §1.4 的同规范陈述。此处先写完整 12p，不在模 p 中删除它。

由 (12)、(18)，对每个 q∤p 有 $12p\,v_q(v_{c,A})=0$，故 v_{c,A} 也是原 p-S-unit。定义
$$
\mathcal K=\sum_{c>1,\ (c,6p)=1}\ \sum_A
\mathbf Z_p\,e_V[v_{c,A}]\subset\mathcal U.
\tag{1735.19}
$$
实际中央元 σ_c=[c]I 把 u_A 送到 u_{cA}，并在 $\mathcal V$ 上作用为 [c]²。将 (18) 投入无扭整格 $\mathcal U$，先保完整等式、再除 p，得到
$$
12\,e_V[v_{c,A}]
=\frac{c^2-[c]^2}{p}\,s_A.
\tag{1735.20}
$$
分子在 pZp，因为 [c]≡c mod p；所以系数确为整元。这逐项给 $\mathcal K\subset\mathcal S$。

反向只需一个合法、同曲线的平滑整数
$$
c=1+6p.
$$
此时 [c]=1，$(c^2-1)/p=12+36p$，于是
$$
e_V[v_{1+6p,A}]=(1+3p)s_A.
\tag{1735.21}
$$
系数是 Zp 单位，故 $\mathcal S\subset\mathcal K$。因此
$$
\boxed{\ \mathcal K=\mathcal S\ }.
\tag{1735.22}
$$
这是全部合法平滑值的双包含，不是只比较一种辅助 c 的模 p span。任何原点归一所带的根单位在 e_V 下为零；没有删除一个未定的 p 位标量。

更具体地，$q_p(c)=(c^{p-1}-1)/p$，$[c]\equiv c^p\pmod{p^2}$，所以
$$
e_V[v_{c,A}]
\equiv-\frac{c^2q_p(c)}6\,s_A\pmod{p\mathcal U}.
\tag{1735.23}
$$
某个固定 c 的 Fermat 商为零时，其平滑行可以全零；这不代表 $\mathcal S$ 的指数改变。取 (21) 保证不发生这种辅助平滑消失。

## 6. 同一首退出扩张与本位范围

当 n=1，(14) 的 V 分量与 R1733 四条 Miller 配对取 anti-Cartan 后具有同一核：都在原 $\mathfrak K$ 上读 $\operatorname{pr}_W B$，且都扫满其对偶。因此由它们产生的原 L 上 Kummer p² 扩张相同，正是 R1724 首退出扩张与 L 的合成。

原 p 处局部表示在所有层共轭于一个整非分裂正规化子；只在所用层将其与原基比较。对 G_{L_{\mathfrak p}} 的元素，矩阵 mod p 为 1，故任何 $1+p$ 换基不改变其 B mod p；该 B 落在原剩余 Cartan 代数，(14) 的 V 分量严格为零。这也可直接引用 R1733 的实际局部 coboundary 限制。结合 (16)、(22)，n=1 时
$$
\mathcal U/p\mathcal U
\longrightarrow L_{\mathfrak p}^{\times}/L_{\mathfrak p}^{\times p}
\quad\text{为零}.
\tag{1735.24}
$$
n≥2 时 $\mathcal S\subset p\mathcal U$ 已使其全局模 p 类为零；本篇不由此推出 $\mathcal U/p\mathcal U$ 的本位映射为零。

(24) 与全局首退出所给类群商相容。它不是该类群商不存在的证明，也不能把 (20) 先约化再反除 p 得到一个“新”本位单位。若要从更高层、平移 theta 或其它全局单位取得独立非零输入，须支付其原域、整指数和本位读数；本篇没有把这些替换源包含在 (22) 中。

## 7. 已核来源与范围

1. A. V. Sutherland–D. Zywina，*Modular curves of prime-power level with infinitely many rational points*，[作者全文](https://davidzywina.github.io/papers/genus0.pdf)，§2.4 Proposition 2.2、Remark 2.3、Proposition 2.6，及 §4.1 Lemma 4.1。本篇亲读完整乘积与原左右作用，显式支付了 (7)–(11) 的 full p² 域和转置。
2. Y. Bilu–P. Parent，*Runge's Method and Modular Curves*，[作者全文](https://arxiv.org/pdf/0907.3306)，§4.1 Proposition 4.1、§4.2 Proposition 4.2(i)。这里只用全非 p 整性，不用该文 Runge 条件作为本篇曲线的额外假设。
3. K. Kato，*p-adic Hodge theory and values of zeta functions of modular forms*，Astérisque 295 (2004)，§1.4；同平滑恒等可直接核于 A. Lei–D. Loeffler–S. L. Zerbes，*Euler systems for Rankin–Selberg convolutions of modular forms*，[作者全文](https://antoniolei.com/wp-content/uploads/2014/09/eulersystem-submitted.pdf)，§2.2 Definition 2.2.1。
4. [R1724](R1724-original-first-integral-Cartan-exit-and-projective-class-group.md) 与 [R1733](R1733-original-Miller-units-first-Cartan-exit-and-full-primary-unit-component.md)：同一 n、原实际 W 满商、唯一 p 位、整 $\mathcal V$ 及单位秩。新结论为 (16)–(17)、(20)–(23) 的整子格与平滑指数比较。未重复登记 universal Δ 范数，未将固定 CM 椭圆单位类数公式移到此变化曲线。
