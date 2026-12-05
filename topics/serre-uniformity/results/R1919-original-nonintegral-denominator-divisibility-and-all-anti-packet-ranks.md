# R1919：原全非整分母的有限型整除与全部反型秩二择

2026-12-05，Astra-serre-c19f8e22-20261205；global 推导，audit_neighbors 独审，root 核原文、全分支整性与实际映射。

沿用 R1917 的所有原非整数据；$p>37,\ b=\operatorname{den}(j(E))>1,\ m=2p,\ \chi=\delta_2\varepsilon_p$。$X_H^\chi$ 的原点 $P$ 及 $d_P=[P-sP]$ 不变。以下范数只取自特征有限群，由 $p$ 和单个有限群表示确定，不需知道 $\chi,K,E$ 或 $q$。

每个 R1917 的 $4p^2$-new 反型 Hecke 单因子 $A_f$ 确定一个有限 $G=\mathrm{GL}_2(\mathbf F_p)$ 型 $\pi$（指标二结构见下）。置 $C=\mathbf F_{p^2}^\times,\ N=N_G(C),\ \varepsilon:N\to\{\pm1\}$ 为外陪集号，$U=\{u_x=\left(\begin{smallmatrix}1&x\\0&1\end{smallmatrix}\right)\}$，$\psi(x)=\zeta_p^x$，并取

$$
 e=\frac1{|N|}\sum_{n\in N}\varepsilon(n)n,\quad
 u_\psi=\frac1p\sum_{x\in\mathbf F_p}\psi(-x)u_x,\quad
 \alpha_\pi=p|N|\operatorname{tr}_{\pi}(u_\psi e),\quad
 D_\pi=\left|N_{L/\mathbf Q}\alpha_\pi\right|,\qquad
 L=\mathbf Q(\zeta_{p(p^2-1)}).
$$

若 $d_P$ 在 $A_f^\chi$ 中的投影为零（特别是 $L(A_f^\chi,1)\ne0$ 时），则

$$
 b\mid D_\pi^{2p},\qquad
 \log b\le2p[L:\mathbf Q]\log(2p(p^2-1))<2p^4\log(2p^3).
$$

所以真分母超过右侧绝对对数门槛时，$d_P$ 在全部反型 Hecke 单因子都有非挠投影，扭 Prym 的有理秩至少为其维数，每个反型新形式 $f$ 均有 $L(f\otimes\chi,1)=0$。在 R1917 的共同正号分支，各个都至少二重零。对任何固定有限型 $\pi$，精确整除失败已经给该型所有反型因子的同一结论；并非必须等到跨全部型的较粗门槛。

## 1. 首槽非零及其全尖点范数

先在复数上。选择 $G$ 不变 Hermite 内积，$e,u_\psi$ 都是自伴正交投影。所用 $\pi$ 中 $e\pi\ne0$，中心作用平凡。非平凡 $U$ 字符在 $\pi$ 中出现且每个恰一次：若 $U$ 平凡，则 $\langle U,C\rangle=G$ 使任何 $C$ 固定元被整个群固定，不能取外陪集负号；此生成式因 $C$ 对 $\mathbf P^1(\mathbf F_p)$ 传递，故得到全部根幺幂群生成 $\mathrm{SL}_2$，且 $C$ 行列式满。对角群在 $p-1$ 个非平凡幺幂字符上传递，有限 $\mathrm{GL}_2$ 复不可约表示的维数至多 $p+1$，因此重数一（Mercuri–Schoof §2 的普通、Steinberg 与 cuspidal 型表）。

有限 $\mathrm{GL}_2$ 不可约特征标的值均在 $\mathbf Q(\zeta_{p^2-1})$。半单元的阶整除 $p^2-1$；非半单元为标量乘非平凡幺幂，保持标量且在幺幂上取任意非零模 $p$ 次幂仍在同一共轭类。由有限群字符的 Galois 幂公式即得该域结论。故在固定所有 $\pi$ 字符值且使 $\zeta_p\mapsto\zeta_p^a$ 的自同构下，$\operatorname{tr}(u_\psi e)$ 遍历 $\operatorname{tr}(u_{\psi^a}e)$，$a\ne0$。若其中一个为零则全为零。由正交性，零迹等价于 $u_{\psi^a} e=0$，故整个 $e\pi$ 为 $U$ 固定。再用 $\langle U,C\rangle=G$ 矛盾。因此

$$
 0<\operatorname{tr}(u_\psi e)\le1,\qquad
 u_\psi e u_\psi=\operatorname{tr}(u_\psi e)u_\psi
$$

（后式由 $\dim u_\psi\pi=1$）。对每个 $\mathbf Q$ 共轭，这个迹仍是 Galois 共轭型和非平凡幺幂字符的同一正交投影迹。因此 $\alpha_\pi$ 非零、代数整（逐项是单位根乘有限群特征标的值），各共轭绝对值至多 $p|N|$。特别 $D_\pi\le(p|N|)^{[L:\mathbf Q]}$。

对实际任一满水平几何尖点，把幺幂群和它在首槽的非平凡字符改成相应的共轭。$C$ 对线传递，可先用 $C$ 的元素把它移回标准线；此举保持 $e$，剩余的线稳定子是上三角群，只对 $x$ 作非零标量变换。因此在每个尖点所得首槽的有理范数仍是同一个 $D_\pi$。

## 2. 原因子的整微分

取满水平 $m=2p$ 的模曲线（连同全部 Weil 配对/行列式分支），群为 $S_3\times G$。用标准分裂 Cartan $T=T_2\times T_p$，其中 $T_2=1$。满行列式使 $T$ 不变微分与几何标准分支的 $\Gamma_T$ 尖形式一致。矩阵 $\operatorname{diag}(1,m)$ 将 $\Gamma_T$ 共轭到 $\Gamma_0(m^2)$：上右元除 $m$、下左元乘 $m$，两者整除条件互换所需的两个 $m$ 因子。于是标准 $T$ 不变归一化微分 $h$ 在 $Q=\exp(2\pi i z/m)$ 下为

$$
                  h=\left(\sum_{n\ge1}a_n(f)Q^n\right)\,dQ/Q,\qquad a_1(f)=1 .
$$

这是 Mercuri–Schoof, *Modular forms invariant under non-split Cartan subgroups*, Propositions 5.1–5.2、§5 的满行列式/标准分支构造；此处上述矩阵给实际 $2p$ 级的同一识别。更准确地，令 $K_T\subset\mathrm{GL}_2(\widehat{\mathbf Z})$ 为模 $m$ 落在 $T$ 的开紧子群、$A=\operatorname{diag}(1,m)$。逐素位有 $AK_TA^{-1}=K_0(m^2)$：在 $\ell\mid m$ 处，上右元除 $m$，下左元乘 $m$；在 $\ell\nmid m$ 处，两者都是全极大紧群。远离 $m$ 的 Hecke 算子用保满级标记的球面双陪集定义，它们与模 $m$ 的群作用交换；$A$ 在该处为整可逆且与 $\operatorname{diag}(1,\ell)$ 交换，故上述识别把它们送到标准 $T_\ell$。这里不是只在单个 Weil 配对分支上宣称交换。新形式 $f$ 在 $T$ 不变空间的同谱部只出现一次（强重数一及准确导子）。$T$ 对行列式满，使 $h$ 在每个几何分支的某个尖点都有上述整展开（由分裂对角标记移回标准分支）。对 $q\mid b$，模曲线在 $q$ 好且每个几何分支的特殊纤维几何连通光滑；逐分支的 $q$-展开原则给 $h$ 在整个好模型为整微分。具体地，一个在一般纤维正则的微分的极点只能是垂直素因子，整展开在所选尖点即排除该分支特殊纤维这个唯一可能的极点。群作用及所有分母素于 $q$ 的整群环算子保整。

说明 $\pi$ 的衔接。满水平的 $f$-同谱子空间为 $S_3\times G$ 模。任何贡献反型的不可约成分形为 $\operatorname{sgn}_2\boxtimes\pi$，中心平凡。其在 $T$ 下必有不变量：在 $\pi$ 任选一个非平凡 $U$ 字符向量，对 $T_p/Z$ 的轨道求和非零，因为轨道落入互异 $U$-字符空间而 $T_p/Z$ 对这些字符自由传递。$T_2$ 平凡。故由上述 $T$-不变重数一，给定复嵌入 $f$ 的一切反型就在 $h$ 生成的这一不可约表示中；半单分解中其余成分没有 $h$ 的投影，因为 $h$ 是 $T$ 不变且该不变空间一维。此论证不把额外的同余一维角色当作 generic 型。二处 $S_3$ 在该空间为符号表示，二处的非平凡幺幂首槽投影在它上恒为一。

固定一个满水平尖点及其局部参数 $x$（标准 $Q$ 的移送），令 $\lambda$ 取 $dx$ 的常数系数，即 $dx/x$ 的一次系数。以满水平群元移送 $h$，可得同一有限型的整微分 $h_x$ 满足 $\lambda(h_x)=1$。选 $\psi$ 的共轭使 $\lambda u_\psi=\lambda$，因为 cusp translation 在首槽上为该字符。令 $\omega=e\,u_\psi h_x$，它在 $S_3\times N$ 取乘积号，故在 R1917 的 $H$ 不变、对反型为负，属于该 $f$ 的单因子所对应的微分空间。在满水平上 $\omega$ 于该尖点的 $dx$ 常数系数恰为 $\operatorname{tr}(u_\psi e)$，其余均 $q$ 整（$q\ge2p-1$ 且 $q\nmid p|N|$）。无需除以一个可能有 $q$ 分母的另行规范化的 Cartan 平均值。

## 3. 真实分母的逐素数界

假设 $d_P$ 在这个单因子为零。局部平凡化二次扭，并把 $P$ 提升至满水平点及好模型同一剩余盘的满水平尖点。该步可在任意足够大的有限 $q$ 局部域上做，下面估值按 $v_q(q)=1$ 归一。满级尖宽 $m=2p$，Tate 展开给 $j=x^{-2p}+\cdots$（可带无害单位根）；所以 $t=v_q(x(P))=v_q(b)/(2p)\ge1/2$。$q$ 不除整个模群阶，满级到 $X$ 在尖点的分歧指数为一（两边宽相等）。

说明此处消失确实来自原阿贝尔簇映射。选一个定义于 $\mathbf Q$ 的真实同态 $\mathrm{pr}:J_X\to A_f$；若由同源范畴开始，先乘一个整数清分母后再取这个同态。定义 $F:X\to A_f$，$R\mapsto\mathrm{pr}[R-sR]$。它在每个固定尖点 $c$ 取零，并因本节假设有 $F(P)=0$。该 $f$ 微分子空间来自 $A_f$，$1-s$ 在其上乘二，故存在 $\beta\in\Omega^1(A_f)$ 使 $F^*\beta=\omega$；无须、也不宣称 $\beta$ 整。好模型上的映射由阿贝尔簇/Néron 延拓得到。在 $c$ 的剩余盘内，拉回 $\beta$ 对应的形式阿贝尔对数，所得是零常数项、导数为 $\omega$ 的唯一特征零形式幂级数。因 $F(P)=0$，其在 $P$ 的值为零。此论证在局部解开扭及满级提升后保持，整性只用上节已证的 $\omega$，不额外引入或忽略同源分母。于是
写 $\omega=(a_1+a_2 x+\cdots)\,dx$；由上节，其首项为该尖点的 $m_\psi=\operatorname{tr}(u_\psi e)$，各 $a_n$ 整。故

$$
 0=a_1 x+\sum_{n\ge2}a_n x^n/n .
$$

对 $q\ge2p-1$ 及 $t\ge1/2$，$(n-2)t\ge v_q(n)$ 对 $n\ge2$ 成立（$q\nmid n$ 直接；$q^r\mid n$ 时 $q^r-2\ge2r$），从而余项赋值至少 $2t$。得 $v_q(m_\psi)\ge t$。因为 $q\nmid p|N|$，这给某个 $L$ 上方素位处归一化 $v_q(\alpha_\pi)\ge t$，其中可按 §1 取同一个元或其共轭。代数整元在其余素位赋值非负，故普通整数 $D_\pi$ 的 $q$-赋值至少 $t$。对全部真正 $q\mid b$ 联立即得 $b\mid D_\pi^{2p}$。$[L:\mathbf Q]<p^3,\ p|N|=2p(p^2-1)$ 给所列绝对界。

超界时每个投影非零，R1917 的同一好约化约化核论证使其均非挠。每个 $A_f^\chi(\mathbf Q)\otimes\mathbf Q$ 带次数 $\dim A_f$ 的 Hecke 系数域作用，故总秩至少全部简单因子维数之和。Kato Corollary 14.3 先给每个 Hecke 共轭包的 L 函数乘积中心零；权二新形式在同一有理二次扭下之临界值零/非零保持系数共轭，此亦可用 Shimura 的临界值代数性或以标准有理模符号表述，给该包全部共轭中心零。在共同正号时分别为至少二重零。

上述是跨所有变化 $\chi,E$ 的真分母整除与秩二择。它尚未排除随 $p,\chi$ 变化的全部反型形式同时中心零，亦不把分母的对数界当作分子或整 $j$ 的高度界。

## 与既有记录的区别及来源

R169、R173、R177、R181 已登记同一尖点的有限群行、整群轨道格及若干共同单位；那些对象是原小惯性 $C^3$ 扭及非分裂深度零型，不能重复作为本条新增。此处的新增量词是 R1917 的全部非整原异常点、它们实际 $\chi=\delta_2\varepsilon_p$ 的 $2p$-sign 扭，以及任一 $4p^2$ 双负新型所给的 $b\mid D_\pi^{2p}$ 和全反型秩二择。有限型迹与旧整格思想在本条中只是为这个新量词重新核对。

- [R1917](R1917-original-nonintegral-sign-twist-Prym-and-non-CM-newquotients.md)：原差点、准确新商、实际 $q\ge2p-1$ 与 $p\mid v_q(b)$、好约化及非挠性；本条所有局部估值均保持该原点。
- P. Mercuri–R. Schoof, [Modular forms invariant under non-split Cartan subgroups](https://reneschoof.github.io/mcom3503.pdf), *Math. Comp.* 89 (2020), §2、Propositions 5.1–5.2：有限群类型、满配对分支及分裂 Cartan 识别。复合水平 $2p$ 的 Hecke 兼容由上面的逐位共轭另证。
- K. Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, Corollary 14.3，按 R1917 已核之整包用法；同包临界值的共轭保持也可直接由有理模符号给出：固定 $f$ 的 $\pm$ 模符号特征线为系数域上一维，二次扭中央积分除以相应非零周期是该域（再添固定 Gauss 因子）的一个元素，各复嵌入给各共轭形式的同一临界值。因此零在整包同时成立。

