# R1778　整 $j$ 的两张原自扭迹在分裂素上多保一倍同余层，并给无 $g_D$ 例外的平方 Sturm 窗

2026-12-01。沿 R1769，$A=A_D$ 是 $\mathbf Q$ 上的 Gaussian 或六角 CM 参考，$K=\mathbf Q(i)$ 或 $\mathbf Q(\sqrt{-3})$，$D$ 采用那里平方自由或无立方的规范，$R=\operatorname{rad}|D|$。取在 $K$ 惰的素数 $p>37$。设 $F/\mathbf Q$ 的 $j$ 整，并已给出原全局标记的某一相容整层
$$                 F[p^n]\simeq A[p^n],\qquad n\ge1. $$
本篇**允许 $p\mid Dg_D$**。令 $\epsilon=\epsilon_K$，$N=N(A)$，$\mathcal B(N)=\lfloor N\prod_{\ell\mid N}(1+1/\ell)/6\rfloor$。若 $F$ 非 CM，则
$$
             p^{2n}\le4\sqrt{\mathcal B(N)}.                           \tag{1}
$$
实际比较的三个有理权二新型均在原水平 $N$。新输入是同一有理标记在 $G_K$ 上的 **Cartan 投影到模 $p^{2n}$ 恒等**，即使其反 Cartan 分量已在第 $n+1$ 层退出也成立。因此整 $j$ 非 CM 候选即使落在原未排的 $p\mid g_D$ 中，仍须
$$
       R^2\prod_{\ell\mid 6R}(1+1/\ell)\gg p^{4n}.                    \tag{2}
$$
例如 $D=\pm p^rD_0$, $r=1$（Gaussian）或 $r=1,2$（六角），$p\nmid D_0$ 时，$\operatorname{rad}|D_0|$ 固定便排除充分大的 $p$；对任何固定 $\eta>0$，$\operatorname{rad}|D_0|\le p^{1-\eta}$ 亦如此。R24、R326 与 R1771–72 的全 $G_{\mathbf Q}$ 迹窗只用 $p^n$（后一组高层还需 $p\nmid g_D$）；这里平方来自相同曲线及其规定二次扭的同时比较。

## 1　共用一个方形零理想

把指定模 $p^n$ 标记任意提升为两自由 $\mathbf Z_p$ 格的基识别。令 $O=\mathcal O_{K_p}$，在 $T_pA$ 上以一维 $O$ 模表示实际 CM 作用，$C=O/p^nO$ 为线性乘法，$W=\{z\mapsto b\bar z:b\in C\}$ 为反线性补。因 $p$ 惰且奇，$\operatorname{End}_{\mathbf Z/p^n}(A[p^n])=C\oplus W$。这两个整直和项在 $G_{\mathbf Q}$ 共轭下稳定，$G_K$ 在 $C$ 上平凡。模 $p^{2n}$ 写
$$
 c(g)=\frac{\rho_F(g)\rho_A(g)^{-1}-1}{p^n}\bmod p^n.
$$
它是加法的一余循环，因为 $p^n$ 的平方已经为零。改变基提升只加上边界。因 $G_K$ 在 $C$ 上平凡，$c_C=\operatorname{pr}_Cc|_{G_K}$ 是**逐元素**且不依赖基提升的连续同态 $G_K\to C$。

每个 $\ell\ne p$，两条曲线由整 $j$ 均潜在好，惯性在联合 $p$ 进表示上的像是有限 $p'$ 群。这包括 $2,3$，可从好扩域上的特殊椭圆自同构群的阶只含 $2,3$ 看出。因而各 $K$ 位惯性到 $C$ 这个加法 $p$ 群的像为零。余下须付 $p$ 位：同模 $p^n$ 本身不蕴含其 Cartan 同余延至 $2n$。

## 2　在原特征素数的有限 Honda 图线证成完整 $2n$ 窗

在 $p\nmid D$ 时，R1765 §5 的低分歧有限平坦下降给 $F$ 真好超奇异，且其 $T_p$ 与 $A$ 的原局部格整同构。同一个已给的模 $p^n$ 标记可延拓，因为局部剩余绝对不可约给 $\operatorname{End}_{G_{\mathbf Q_p}} A[p^n]=\mathbf Z/p^n$（逐次减标量）。故 $c_C|_{G_{K_p}}=0$。

在 $p\mid D$ 时只用 R1771 §4、R1772 §4 的**当地**论证，那里先由已给模 $p$ 标记得到与 $A$ 相同的驯下降、相同超奇异性；其中不使用 $g_D$ 或类群。实际驯缺陷 $t$ 为 $4,6,3$。在 $K'=\mathbf Q_{p^2}(\pi_t)$、$\pi_t^t=-p$（许可同一固定未歧单位），真实 Honda 零截面 $\mathcal E_0$ 局部整认同 $A$ 的 CM Tate 模：同轴的两 CM 有限扭差值在 $\mu_4$ 或 $\mu_6$，其模 $p$ 已恒等，反轴配准则要求阶 $p+1$ 的好辅助比值为此小阶。取 R1743 的原标架，设 $R'=\mathcal O_{K'}$、$t_0=\pi_t^{1-t}$、$M=W(\mathbf F_{p^2})e_1\oplus W(\mathbf F_{p^2})e_2$，$Fe_1=e_2,Fe_2=-p e_1,V=-F$（半线性）。由给定层及 R1743 的当地正规化子判据，$\nu\ge n$，故 $\beta\in p^nR'$。$\nu=\infty$ 亦允许。$\mathcal E_\beta[p^{2n}]$ 的实际 Honda 对为
$$ M_{2n}=M/p^{2n}M,\qquad
 L_\beta=(R'/p^{2n}R')(e_1+\beta t_0e_2)
       \subset(R'e_1\oplus R't_0e_2)/p^{2n}.                          \tag{3}
$$
图线给出的模 $p^n$ 标记与下降相容；将其和已给的局部标记对齐，所差为可整提升的标量。这里使用有限 Honda 的真实截断、核余核与泛纤维正合性，见 [Conrad，Theorems 3.6、4.3 及 Lemma 4.12](https://math.stanford.edu/~conrad/papers/gpscheme.pdf)。

为免只把 R1750 的剩余切向结论外推到更高整环，直接做以下 Baer 计算。记 $\mathscr E_\beta$ 为以真实乘 $p^n$ 图给出的 $A[p^n]$ 自扩张类。给 $\beta,\beta'\in p^nR'/p^{2n}$，三重和 $\mathscr E_\beta+\mathscr E_{\beta'}-\mathscr E_0$ 在模上取三个向量 $v,v',v_0\in M_{2n}$ 有同一模 $p^n$ 余类的子模，然后把其核 $(p^nM_{2n})^3$ 沿 $(a,b,c)\mapsto a+b-c$ 推出。商以 $v+v'-v_0$ 识别为 $M_{2n}$；若此和为零，先取模 $p^n$ 即得共同余类为零，余核关系恰如所写。图线的第一坐标 $u,u',u_0$ 同余模 $p^n$，所以
$$
 \beta u+\beta'u'=(\beta+\beta')(u+u'-u_0)\pmod {p^{2n}R'}.
$$
第一坐标取遍 $R'/p^{2n}$，$F,V$ 与模识别相容。这给出真正的 $\mathscr E_{\beta+\beta'}=\mathscr E_\beta+\mathscr E_{\beta'}-\mathscr E_0$，不是把两份乘 $p^n$ 等于恒等的扩张类直接相加。差 $\mathscr E_\beta-\mathscr E_0$ 的乘 $p^n$ 映射为零；两端为自由 $\mathbf Z/p^n$ 模，因此比较泛纤维扩张就给上述 $[c_\beta]\in H^1(G_{K'},\operatorname{End}(A[p^n]))$，并有 $[c_{-\beta}]=-[c_\beta]$。

取 $\sigma(a)=-a$ 的未歧单位 $a$。原 CM 自同构 $\mathrm{diag}(a,-a)$ 在 (3) 中交换 $\beta$ 和 $-\beta$；在两端标记上的作用是同一个 $J$，故 $[c_{-\beta}]=\operatorname{Ad}(J)[c_\beta]$。$\operatorname{Ad}(J)$ 在 $C$ 为 $+1$，在 $W$ 为 $-1$，在整个 $\mathbf Z/p^n$ 上成立。于是 $2\operatorname{pr}_C[c_\beta]=0$，所以这个投影为零。其在 $G_{K'}$ 上无非零 $C$ 值上边界，故 $\operatorname{pr}_C c|_{G_{K'}}=0$ 是逐元素等式。$[K':K_p]\mid t$ 素于 $p$，故原同态 $c_C|_{G_{K_p}}$ 也为零。

## 3　从原 $K$ 的类数一回到两张实际新型

$c_C$ 在 $K$ 的所有有限位未歧，$K$ 全虚，且 $h(K)=1$，故原全球 $c_C=0$。对每个好素 $\ell\ne p$，
$$
 \begin{aligned}
  \epsilon(\ell)=1&:\quad a_\ell(F)\equiv a_\ell(A)\pmod{p^{2n}},\\
  \epsilon(\ell)=-1&:\quad a_\ell(A)=0,\qquad
                          a_\ell(F)^2\equiv0\pmod{p^{2n}}.             \tag{4}
 \end{aligned}
$$
首行因 $\rho_A(\mathrm{Fr}_\ell)$ 是 $C$ 中乘法，误差 $p^n c(\mathrm{Fr}_\ell)\rho_A(\mathrm{Fr}_\ell)$ 的矩阵是反线性的，反线性算子在奇的未歧二次整环上迹为零。次行只用原模 $p^n$ 标记及 CM 惰迹零。若 $p$ 本身好，则两端从好超奇异性有精确 $a_p=0$，不能在 $p$ 假用未歧 Frobenius；若 $p$ 坏，均加性。

令 $F^\epsilon$ 为同一条 $F$ 的有理二次扭。$A^\epsilon$ 与 $A$ 由纯虚 CM 元给有理同源，Gaussian 可取 $[i]$，六角可取 $[\sqrt{-3}]$，次数均素于 $p$。故 $F^\epsilon[p]\simeq A[p]$，也有整 $j$，与 $F,A$ 有相同的实际导子 $N$。明确地，在异于 $p$ 处联合有限 $p'$ 惯性经剩余约化忠实，不变格维数及各高分歧群的 Swan 项相同；在 $p$ 若好则都好，若原扭坏则都同驯加性、导子指数二。所有坏位都加性，三条曲线的 $a_\ell$ 均为零。分歧于 $K$ 的有理素也确在坏位：$A$ 的 CM 自同态定义域为 $K$，该处惯性中有交换二轴者，对辅助 Tate 模不平凡。

令 $f_A,f_F,f_{F^\epsilon}$ 为三条曲线的归一化权二新型，并置
$$                         h=(f_F+f_{F^\epsilon})/2 .
$$
在跨 $K$ 的惰素，两个扭在奇数指数的系数相反、在偶数指数相同。其偶槽是 $a_\ell(F)^2$ 的整系数多项式（系数也含 $\ell$）；在分裂素一切 Euler 槽由 (4) 首行处理。注意 $h$ 本身一般不乘法：对一个复合正指标 $m$，若有某个加性素因子，则三系数都为零。否则 $\epsilon(m)=-1$ 时，$h_m=0=(f_A)_m$。若 $\epsilon(m)=1$ 且有惰素以奇数重数出现，则这样的**不同惰素至少两个**，每个相应奇槽含一因子 $a_\ell(F)\in p^n\mathbf Z$，所以 $p^{2n}\mid h_m$、$(f_A)_m=0$。若都为偶重数，则上一段与好处分解给两系数模 $p^{2n}$ 同余。特别 $h$ 与 $f_A$ 的全部有理整数系数均模 $p^{2n}$ 同余（好指标 $h_m$ 实际为零或 $(f_F)_m$）。

还需精确控制使它们在特征零相异的首指标。若对每个分裂 $\ell\le B:=\mathcal B(N)$ 都有 $a_\ell(F)=a_\ell(A)$，对每个惰 $\ell^2\le B$ 都有 $a_\ell(F)=0$，则 $m\le B$ 的上述最后一种和 $\epsilon(m)=-1$ 的系数均相同。对于有两个不同惰素奇重且 $m\le B$，其中较小的 $\ell$ 满足 $\ell^2\le m\le B$，其奇槽也已是零。因此所有前 $B$ 槽特征零相等。Sturm 的权二界给 $h=f_A$。但 $F$ 非 CM，$F$ 与 $F^\epsilon$ 的新型均异于 $f_A$；互异归一化新型在此共同水平上线性无关（若两个非 CM 新型偶然相等，该等式同样不可能）。所以一定有分裂 $\ell\le B$ 见到非零的 (4) 首行，或惰 $\ell^2\le B$ 见到 $a_\ell(F)\ne0$。相应整数分别被 $p^{2n}$ 整除、绝对值至多 $4\sqrt\ell$ 或 $4\ell$，即得 (1)。[Sturm，Theorem 1，印 p.276](https://page-one.springer.com/pdf/preview/10.1007/BFb0072985)；此处只用特征零消失阶界。

R1769 §1 给 $N=|\Delta_K|N\mathfrak f_D\ll R^2$，其素因数均整除 $6R$。这给 (2)。若 $p\mid D$，写 $R=pR_0$。对任意 $\varepsilon>0$，初等地 $\prod_{\ell\mid6R}(1+1/\ell)\ll_\varepsilon R^\varepsilon$（在有限小素外逐项用 $1+1/\ell\le\ell^\varepsilon$）。于是 $R_0\le p^{1-\eta}$ 与 (2) 在 $n\ge1$、$p$ 充分大时矛盾。一般较大的 $R$、$n=1$ 的分支仍保留。

另一个直接可查的整除：在 $\mathbf Z$ Hecke 代数 $\mathbb T_N$ 中，令 $I_{\ne A}$ 为在全部其它归一化新型及旧空间上作用零的算子理想，$\lambda_A(I_{\ne A})=c_A\mathbf Z$。此非零理想由有理 Hecke 分解清分母得出，对旧形式也可只用好 Hecke 代数来取一个非零隔离算子。每个 $t\in I_{\ne A}$ 在 $F,F^\epsilon$ 上本征值为零。整 Hecke 代数作为 $\mathbf Z$ 模由 $T_m$ 张成（Hecke 乘法关系），上文的**全部**系数同余遂迫 $p^{2n}\mid c_A$。这只涉及原水平的有理同余理想，没有假定它等于模次数，尤其未在 $p^2\mid N$ 时作该识别。同一个 $D$ 的不同实际 $p$ 可用不同非 CM 标记曲线，仍同时有各 $p^{2n}$ 的乘积整除这一个 $c_A$。

## 主会话核对与所需的消失阶界

root 逐文复核 (3) 的 $p^{2n}$ 真三重 Baer 商与 $C$ 投影，重读 R1750 §§1–4、R1765 §5、R1771–72 的实际当地标记，并亲读 Conrad Theorem 4.3 与 Lemma 4.12 的全部所用核、余核和截断公式。$C$ 投影不是仅在同调类上消失：限制 $G_K$ 后该系数模为平凡模，所有边界为零，故它逐元素为零。$p$ 好时的实际 $a_p=0$ 与 $p$ 坏时的加性 Euler 因子分别处理，未把特征素数套入未歧 Frobenius 公式。O1 独核相同有限 Honda 论证与两个不同惰素的复合指标处理。

此处的特征零 Sturm 界亦可直接由一级 valence 公式看出：若非零 $g\in S_2(\Gamma_0(N))$，令 $\mu=[SL_2(\mathbf Z):\Gamma_0(N)]$，对右 slash 的左陪集代表取 $\prod_\gamma(g|_2\gamma)$。这是非零、在各尖全纯的一级权 $2\mu$ 模形式；它在无穷的消失阶至少为 $g$ 的消失阶。一级 valence 公式给后者至多 $\mu/6$。因此前 $\lfloor\mu/6\rfloor$ 个尖系数全零便迫 $g=0$。本篇只使用这个特征零界，没有假设半和是本征形式，也没有把其复合系数当作乘法函数。Hecke 隔离理想的整除单独保留为同余指数结论。全文为纸证，无数学程序。

