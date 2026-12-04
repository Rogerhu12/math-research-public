# R1906　原双深反圆分 p 主角色、全部约化类型的精确导子与指定分母筛

日期：2026-12-05。以下是原异常表示的必要条件及其精确可解性边界；不宣称任一异常素数投影有限。

设 $E/\mathbf Q$ 非 CM、$p>37$，实际剩余像属于 R1750 (1750.19) 的非分裂正规化子范围，保全局指数 $\iota_g=1$ 或 $3$、本位指数 $\iota_{\rm loc}=1$ 或 $3$。$K$ 为同一 Cartan 商虚二次域，唯一 $w\mid p$ 满足 $F=K_w=\mathbf Q_{p^2}$。$h\ge1$ 为原全局最高整正规化子层，$k=2h-1$。对 $q\ne p$、$v_q(j(E))<0$，置
$$
t_q=v_p(-v_q(j(E)))\ge h,\qquad
T=\{q:v_q(j(E))<0,\ t_q<2h\}.
$$
$H(f)$ 表示阶 $\mathbf Z+f\mathcal O_K$ 的整个环类域。

## 1. 同一实际轴给出的全型双深角色

[R1740 (1740.3)、(1740.7)](R1740-original-all-local-Cartan-types-Tate-depths-and-maximal-unramified-division-quotient.md) 及 [R1750 (1750.17)、(1750.19)–(1750.23)](R1750-original-finite-Honda-Baer-variation-and-depth-one-Cartan-kernel.md) 给真实本位闭群
$$
H_0\subset N(O),\qquad O=\mathcal O_F\subset M_2(\mathbf Z_p),
$$
其中 $H_0$ 含 $1+pO$ 和某个真实半线性外元 $s=m_d\tau$。$O\bmod p^h$ 与原全局最优 Cartan 轴相同。有限地方深度 $\nu=h$ 也允许；没有将完整本位群 $H_0K_\nu$ 当作正规化子。原射影剩余域有 $\iota_{\rm loc}/\iota_g$ 个 $p$ 位，本条以 $K$ 为基，只有一个 $w$。

用 $M_2(\mathbf Z_p)=O\oplus O\tau$、$\tau u=\bar u\tau$。对 $\gamma\in G_K$，写
$$
\rho(\gamma)=u+p^h v\tau,\qquad u\in O^\times .
$$
乘积的 Cartan 分量为 $uu'+p^{2h}v\bar v'$，所以
$$
u/\bar u\bmod p^{2h}
$$
是真同态且不受 $\mathbf Z_p^\times$ 标量影响。投到范数一单位群的 $p$ 主因子，得
$$
\eta:G_K\twoheadrightarrow C_{p^k}.
\tag{1}
$$
真实 $s$ 的共轭把 $u$ 送至 $\bar u$，故在该角色上反演；其它外元相差 $G_K$，亦反演。因此核域 $L/K$ 对 $\mathbf Q$ 伽罗瓦，外共轭作用为取逆。

本位 $1+pO$ 给整个范数一主单位像：对数将 $u/\bar u$ 化为 $x-\bar x$，且 $2$ 可逆。互反等变与反演迫 $F^\times$ 中的 $\mathbf Q_p^\times$ 映入阶至多二的群，故被这个 $p$ 主角色杀掉，尤其 $p$ 本身被杀。因
$$
(O^\times/\mathbf Z_p^\times)_p\simeq\mathbf Z_p
$$
只有一个阶 $p^k$ 的商核，原 $L_w/F$ 全分歧，其导子准确为 $p^{k+1}=p^{2h}$。这里没有使用有限 $\nu$ 情形的全 LT 描述。

## 2. 每个实际分母位的准确惯性

若 $q\ne p$ 且 $E$ 潜在好约化，实际有限惯性的阶只有素因子 $2,3$，包括野 $2,3$；故 (1) 在该位平凡。

在 Tate 位，至多二次扭后惯性为
$$
1+p^{t_q}\mathbf Z_p A
$$
的真实像，$A$ 是本原幂零秩一整矩阵；二次标量扭不影响 (1)。R1740 §4 证明 $t_q\ge h$。剩余射影惯性为一，所以 $K$ 在 $q$ 未分歧，过 $K_q$ 不缩小其惯性。

写 $A=a+c\tau$。由迹零、行列式零，
$$
\operatorname{Tr}_{F/\mathbf Q_p}(a)=0,\qquad N(a)=N(c).
$$
若 $p\mid a$，未分歧二次范数的估值迫 $p\mid c$，违反本原性；故 $a$ 为单位。对原惯性生成元，(1) 由
$$
\frac{1+p^{t_q}a}{1-p^{t_q}a}
$$
读取，其主单位深度恰为 $t_q$。因此每个 $q\in T$ 的每个上方位惯性阶准确为
$$
p^{s_q},\qquad s_q=2h-t_q,
\tag{2}
$$
并且导子指数一；$t_q\ge2h$ 时此角色在该位未分歧。

Tate Frobenius 的剩余本征值比为 $q$，两根在 $\mathbf F_p$，剩余像阶素于 $p$。Cartan 中具有有理本征值的元素只能是标量，外元迹零，故
$$
q\equiv\epsilon_q\pmod p,\qquad
\epsilon_q=(D_K/q)\in\{1,-1\}.
\tag{3}
$$
$q\equiv1$ 时为标量、$K$ 在 $q$ 分裂；$q\equiv-1$ 时为外元、$K$ 在 $q$ 惰性。这也排除 $q=2,3$。环类 $q$ 单位商的阶为 $q-\epsilon_q$，于是
$$
s_q\le v_p(q-\epsilon_q).
\tag{4}
$$

确切地，
$$
\boxed{\quad L\subset H(f),\qquad f=p^{2h}\prod_{q\in T}q,\quad}
\tag{5}
$$
且这是最小环类导子。这里不只得到射线域：在惰性或分歧位，局部 $\mathbf Q_q^\times$ 被反演关系杀掉；在分裂位，对角 $\mathbf Q_q^\times$ 的两项由共轭交换、角色互逆，乘积被杀。其它地方的单位已被杀；各非平凡惯性的精确深度给最小性。

## 3. 杀掉分母修正后的真正回缩

置
$$
b=\min\bigl(2h,\min_{v_q(j)<0}t_q\bigr),
\qquad \min\varnothing=\infty.
$$
将 (1) 的靶投到 $C_{p^{b-1}}$，各分母位惯性在原靶中位于 $p^{t_q-1}C_{p^k}$，故全被杀。$w$ 仍给完整的当地 $p$ 主核。因此导子 $p^b$ 的正合列
$$
1\longrightarrow C_{p^{b-1}}
\longrightarrow\operatorname{Gal}(H(p^b)/K)_p
\longrightarrow\mathrm{Cl}(K)_p
\longrightarrow1
\tag{6}
$$
分裂。$b=1$ 时左端平凡，结论按字面理解。

若 $K$ 为 $p$-rational 且 $p\mid h_K$，其反圆分环类 $\mathbf Z_p$ 塔群无扭；R1901 §2 给本位主单位嵌入为 $p^a\mathbf Z_p$，$a>0$。不存在对该本位核满的阶 $p$ 角色，所以必须 $b=1$。因 $t_q\ge h$，得
$$
\boxed{\ h=1,\quad j(E)\notin\mathbf Z,\quad
        \text{至少有一个实际分母位 }t_q=1.\ }
\tag{7}
$$
同一结论只需上述反圆分塔群无扭，无须另外使用 $p$-rational 的更强性质。这将 R1901 的 $p$ 主回缩推广到所有剩余类及原非整支；没有把整个驯野正合列在其它类型中也说成分裂。

## 4. 给定真实候选数据的有限精确检验

本节的充分性只指 (5) 所要求的抽象环类角色存在，不推出曲线存在。

固定候选 $K,p,h,T,t_q$，包括 (3)、(4)。取 $p$ 处单位商的坐标
$$
\ell_p:U_p\longrightarrow\mathbf Z/p^k,
$$
以及各 $q\in T$ 的循环单位主因子坐标
$$
\ell_q:U_q\longrightarrow
\mathbf Z/p^{v_p(q-\epsilon_q)}.
$$
这些坐标在 $p'$ 部上为零。以素于 $f$ 的理想 $\mathfrak a_i$ 代表普通 $\mathrm{Cl}(K)_p$ 的直和循环基，写
$$
\mathfrak a_i^{p^{r_i}}=(\alpha_i).
$$
存在 $p$ 槽满且各 $q$ 槽准确有 (2) 惯性的环类角色，当且仅当存在全部
$$
u_q\in(\mathbf Z/p^{s_q})^\times
$$
使对每个 $i$ 都有
$$
\boxed{\quad
\ell_p(\alpha_i)+
\sum_{q\in T}p^{t_q-1}u_q\ell_q(\alpha_i)
\equiv0\pmod{p^{\min(r_i,k)}}.
\quad}
\tag{8}
$$

证明：环类正合列核的 $p$ 部是这些当地单位主因子的直积，因为 $\mu(K)$ 阶素于 $p$。归一靶使 $p$ 槽系数为一；准确 $q$ 惯性阶等价于所写的单位 $u_q$。将 $\mathfrak a_i$ 的环类取 $p$ 主投影 $g_i$，关系为 $p^{r_i}g_i$ 等于 $\alpha_i$ 的当地分量，所有地方使用同一互反符号。核角色可以延拓，当且仅当这些右侧值可被 $p^{r_i}$ 除；下层的直和循环基恰只给这些独立关系，故得 (8)。同时改互反反号不改变可解性。

若 $p\nmid h_K$，系统无行，局部阶可行后抽象角色自动存在。若 $h=1$ 且某 $\alpha_i$ 的 $p$ 槽模 $p$ 非零，则至少一个 $t_q=1$ 的实际分母位必须在其 $\ell_q$ 上读到非零值。

## 5. 任意固定有限分母支撑都有无限多个实际不合格域

固定 $p>37$ 和有限素数集 $S$，各 $q\in S$ 满足 $q\equiv\pm1\pmod p$。存在无限互异虚二次域 $K$，$p$ 惰性，各 $q$ 具有 (3) 要求的分解型，却不能作任何 $T\subset S$ 的原异常曲线之 Cartan 商域。

沿 [R1901 §3](R1901-original-double-depth-ring-class-splitting-and-ideal-power-test.md)，在 $(O_F/p^2)^\times$ 取范数一 $z$，其剩余阶为 $p+1$、主分量阶为 $p$。取固定正整数
$$
x\equiv\operatorname{Tr}(z)\pmod{p^2},\qquad
x\equiv0\pmod{\prod_{q\in S}q}.
$$
由 CRT 和 Dirichlet，在一个可逆同余类中取无限充分大素数 $\ell\nmid x$，使
$$
\ell\equiv1\pmod{p^2},\qquad
(-\ell/q)=\epsilon_q=q\bmod p\in\{1,-1\}\quad(q\in S).
$$
置
$$
K=\mathbf Q\!\left(\sqrt{x^2-4\ell^p}\right),\qquad
\alpha=\frac{x+\sqrt{x^2-4\ell^p}}2 .
$$
多项式模 $p$ 不可约、模 $p^2$ 的根为 $z,\bar z$。各 $q$ 的判别式为 $-4\ell^p\ne0$ 且具所需二次号。因 $(\alpha),(\bar\alpha)$ 互素、乘积为 $(\ell)^p$，有 $(\alpha)=\mathfrak a^p$，且 $\mathfrak a$ 素于 $pS$。

每个 $q\in S$ 上 $\alpha/\bar\alpha\equiv-1\pmod q$，故所有奇 $p$ 阶温和环类修正都杀它的 $q$ 槽。但
$$
(\alpha/\bar\alpha)^{p+1}
\equiv z^{\pm2(p+1)}\not\equiv1\pmod{p^2},
$$
所以 $p$ 槽模 $p$ 非零。关系 $(\alpha)=\mathfrak a^p$ 要求各槽的总读数能被 $p$ 除，与上述两点矛盾。这个直接主理想检验不必要求 $\mathfrak a$ 预先选成循环基。

若固定 $K=\mathbf Q(\sqrt{-d})$，这些 $\ell$ 给固定曲线
$$
dY^2=4X^p-x^2
$$
上的不同有理点，其光滑完备模型属 $(p-1)/2>1。Faltings 有限性只许有限多个，故 $K$ 无限互异。这里使用同 R1901 的 [Faltings 原结果](https://doi.org/10.1007/BF01388432)。所构域未假定通过全部已登记的驯筛；此项明确排指定有限支撑数据，不排某个 $p$ 的所有域和全部支撑。

## 6. 自由增加一个分母素数时，深度一条件可以总被修复

这一边界不能省略。取 $h=1$，固定任意 $p$ 惰的虚二次 $K$。若允许自由选择一个浅分母素数，则抽象系统 (8) 总能由一个 $q$ 修复，甚至可令 $q$ 全分裂于任意预给的 $p'$ 阶 Galois 域 $F_1\supset K(\mu_p)$。

沿 §4 取循环基，令 $\delta_i=\alpha_i/\bar\alpha_i$。其类在 $K^\times/K^{\times p}$ 线性独立。若 $\prod\delta_i^{u_i}$ 为 $p$ 次幂，比较理想给
$$
\prod[\mathfrak a_i]^{\,2u_i p^{r_i-1}}=1,
$$
由循环基与 $p$ 奇，逐项有 $u_i=0\bmod p$。素于 $p$ 的扩张 $F_1/K$ 由范数保证仍保独立。因此
$$
F_1(\delta_i^{1/p}:i)/F_1
$$
的 Kummer 群允许指定全部残余 $p$ 幂符号；它对 $\mathbf Q$ 正规，因为共轭保持 $\delta_i$ 或取其逆。

Chebotarev 给无限个 $q$ 全裂于 $F_1$，并在选定的上方素位使这些符号等于 $-\ell_p(\alpha_i)$。不同上位或共轭只同时改变可吸收到 $u_q$ 的单位归一。此时 $q$ 分裂于 $K$、$q\equiv1\pmod p$，环类 $q$ 槽的 $x/\bar x$ 之 $p$ 幂剩余符号正读这些 $\delta_i$。选择一个阶 $p$ 的 $q$ 槽便消掉 (8) 的全部行。如果目标向量全零，取 $q$ 也全裂于该 Kummer 域，仍可选非零阶 $p$ 局部角色。

这不产生原曲线、实际分母或有理系数新形式。即使 $F_1$ 包含原剩余分点域，所得仍只是一条可造的抽象角色。它与 §5 的固定支撑排除相容，也说明非整支后续必须使用原 $j$ 和实际分母的额外全局信息。

还可保任意预给的有限 $p$ 进分点层。若 $F_1=\mathbf Q(E[p])$ 是原真实剩余分点域，R1750 给实际全部 $\mathbf Z_p^\times$ 标量。取 $zI$、$z^2\ne1\bmod p$ 的真标量提升，它在 $\operatorname{Gal}(\mathbf Q(E[p^n])/F_1)$ 上共轭平凡，却在上述 Kummer 群上乘 $\det(zI)=z^2$，因为它固定 $K$ 中各 $\delta_i$、在 $\mu_p$ 上这样作用。两扩张在 $F_1$ 上若有非平凡公共商，该商同时承受这两个不相容作用，矛盾。所以它们线性无交，可进一步令辅助 $q$ 完全分裂于任意指定 $\mathbf Q(E[p^n])$。这个有限层自由仍不使 $q$ 成为原 $j$ 的分母素数。

## 范围与来源

R58 给驯导子一层；R1740/R1750 给全部真实本位轴、主核、Tate 深度及原分点塔中的最大 $W$ 商；R1901 在整 $j$、$p\equiv1\bmod12$ 给整个驯野环类列分裂。本条在所有剩余类和本位约化类型只主张 $p$ 主角色，保全局指数三，新增确切分母惯性、(8) 的有限检验及固定支撑排除。

环类正合列与互反相容可按 [Milne, Class Field Theory, Chapter V](https://www.jmilne.org/math/CourseNotes/CFT.pdf) 的 idèle 描述读取；本文在各实际地方逐项给出商及导子。root 回读 R1750 (17)–(23)，逐项核双深乘法、反演、分母幂零矩阵与有限延拓条件。全文纸证，无新数学程序。
