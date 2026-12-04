# R1887：原曲线在全部三次域合成中的确切挠群

**状态：已证明。** 2026-12-05（UTC+8），Astra-serre-c19f8e22-20261205。

令 $F=\mathbf Q(3^\infty)$ 为所有三次数域在固定 $\overline{\mathbf Q}$ 中的合成。设 $E/\mathbf Q$ 无 CM，$\bar\rho_{E,p}$ 非满，$p>37$。则
$$
E(F)_{\rm tors}=E[2].
\tag{1}
$$
对 R1885 从同一异常对构造的每条平面四次曲线 $C/\mathbf Q$，亦有
$$
\operatorname{Jac}(C)(F)_{\rm tors}=\operatorname{Jac}(C)[2].
\tag{2}
$$
其28条几何双切中至多一条为超拐切线；若存在，必为唯一有理双切。因此其余27条均有两个不同接触点。本结论不固定 $j$ 的立方类、二挠域或分歧支集，也不假设整 $j$。

## 1. 已刊输入及真正的不可约性

P. Lemos，*Some cases of Serre's uniformity problem*，Math. Z. **292** (2019), 739–762，Theorem 1.3，说明有非平凡有理循环同源的非 CM 有理椭圆曲线在每个 $p>37$ 满像。因此本题的 $E$ 没有任何有理素度同源，每个 $E[r]$ 都是不可约的 $\mathbf F_r[G_{\mathbf Q}]$ 模。使用的是实际原曲线，不是任意构造的有限群表示。

H. B. Daniels、Á. Lozano-Robledo、F. Najman、A. V. Sutherland（下称 DLNS），*Torsion subgroups of rational elliptic curves over the compositum of all cubic fields*，Math. Comp. **87** (2018), 425–458，Theorems 3.5–3.6，给出：

- $F/\mathbf Q$ 正规，并包含所有有理二次域；
- 其有限正规子扩张的群为 generalized $S_3$ type，即嵌入有限个 $S_3$ 的直积；此类群也在取子群、商下封闭，指数整除6。

原二挠方程各根的次数至多三，故 $E[2]\subset E(F)$。若奇素数 $r$ 满足 $E(F)[r]\ne0$，正规性使这个空间成为原不可约模的非零子模，所以 $E[r]\subset E(F)$。

## 2. 排除原四挠：完整的二进估值

假如 $E(F)$ 有四阶点，则 $2E(F)[4]$ 是 $E[2]$ 的非零 Galois 子模，故等于整个 $E[2]$。两个二挠基向量的四挠原像在 $\mathbf Z/4$ 上组成基，因此 $E[4]\subset E(F)$。

DLNS Lemma 6.1 的假设正是 $E(\mathbf Q)[2]=0$ 和 $E(F)[4]=E[4]$。其结论为 $-\Delta(E)$ 是有理平方，且对某 $t\in\mathbf Q\setminus\{-1\}$，
$$
 j=j(E)=-4\,\frac{(t^2-3)^3(t^2-8t-11)}{(t+1)^4}.
\tag{3}
$$
由于 $E$ 无 CM，$j\ne0,1728$。由 $c_4^3-c_6^2=1728\Delta$，$j-1728=c_6^2/\Delta$ 是非零负有理平方。

D. Zywina，*On the surjectivity of mod $\ell$ representations associated to elliptic curves*，Bull. London Math. Soc. **54** (2022)，§1.1、Lemmas 2.2、2.4，在当前 $p>37$ 的非满像假设下给出：真实非分裂 Cartan 商角色 $\varepsilon$ 在复共轭上取 $-1$；有限分歧只可能发生于
$$
q\ge3,\quad v_q(j-1728)>0\text{ 为奇数};
\qquad\text{或}\qquad q=2,\quad v_2(j)\in\{3,6,9\}.
\tag{4}
$$
其中表示素数 $p$ 本身也不分歧。负平方性排除(4)的全部奇素数。对(3)逐支计算2处：

1. 若 $v_2(t)<0$，两个二次因子都由 $t^2$ 严格主导，分母由 $t$ 主导，故 $v_2(j)=2+4v_2(t)\le-2$。
2. 若 $v_2(t)>0$，或 $t=0$，两个二次因子及 $t+1$ 均为奇单位，所以 $v_2(j)=2$。
3. 若 $v_2(t)=0$，有 $t^2\equiv1\bmod8$。两个二次因子均模8为6，估值恰一；又 $v_2(t+1)\ge1$，故
$$
v_2(j)=2+3+1-4v_2(t+1)=6-4v_2(t+1)\le2.
$$

所以2亦不分歧。这将给一个非平凡虚二次扩张而没有任何有限分歧，与二次域判别式公式矛盾。于是没有四阶点，亦无更高2幂阶点。

这同时排除了整个(3)参数族在 $p>37$ 的异常，不以固定立方类阈值或有限抽样代替全参数证明。

## 3. 排除奇挠

若有奇素数 $r$ 阶点，第1节给 $E[r]\subset E(F)$。Weil 配对于是给 $\mathbf Q(\mu_r)\subset F$。其 Galois 群为阶 $r-1$ 的循环群；指数整除6，故 $r=3$ 或7。

对 $r=3$，令 $H=\operatorname{im}\rho_{E,3}$。generalized $S_3$ 群有正规 Sylow 3 子群，且商为初等2群：在 $S_3^m$ 的子群中取与 $A_3^m$ 的交即可，取商后性质保持。若 $H$ 的 Sylow 3 非平凡，则因 $|\mathrm{GL}_2(\mathbf F_3)|=48$，它阶三。非平凡三阶幺元有唯一不动直线，正规性迫 $H$ 保持此直线，违反不可约性。若该 Sylow 平凡，$H$ 是初等2群，可在 $\mathbf F_3$ 同时对角化，也违反不可约性。

对 $r=7$，DLNS Lemma 5.13 给
$$
E[7]\subset E(F)\ \Longrightarrow\ j(E)=2268945/128.
$$
Zywina Theorem 1.5 对当前非满 $p>37$ 给出：既约 $j$ 分母的每个素因子必须同余于 $\pm1\bmod p$（其列明例外均在 $p\le37$）。这里分母素数2不满足。因此7也排除，(1)得证。

## 4. 同一原三fold与 Jacobian

使用 R1885 的原 $Y=E^2\times E^\varepsilon$、可选二图商 $Y_2$ 及最后的 $p$ 图商 $Y_2\to X$。在 $F$ 上所有有理二次扭平凡，$Y_2\simeq E^3$：其真实重数格为 $\mathbf Z^3$ 或 $\mathbf Z^3+\mathbf Z(0,1,1)/2$，均有 $F$ 上的整基。

最后同源次数为 $p^2$，所以对 $r\ne p$ 在整个 $r$ 进挠群上给同构。对 $r=p$，令 $\Gamma\simeq E[p]$ 为原图核，乘 $p$ 的交换图给
$$
0\longrightarrow Y_2[p]/\Gamma\longrightarrow X[p]
\longrightarrow\Gamma\longrightarrow0.
\tag{5}
$$
在 $F$ 上左端同构于 $E[p]^2$，右端同构于 $E[p]$。这是原图 $(v,0,\Theta v)$ 的商；可选二图在模 $p$ 可逆，$\Theta$ 在 $F$ 定义，因为 $F$ 包含原符号域。由(1)，两端均无 $G_F$ 不动元，正合性给 $X(F)[p]=0$。原 Torelli 二次扭也在 $F$ 平凡，故(2)成立。

## 5. 真正指定双切上的结论与边界

R1885 给全部双切在 $\mathbf Q(E[2])K\subset F$ 定义。若某条线的切触除子为 $4U$，其唯一接触点也在 $F$。两条不同超拐切线给不同的 $U,V$，且
$$
4U\sim4V\sim K_C.
$$
但是 $2U\not\sim2V$，否则这两个不同有效除子给度二线性系，迫非超椭圆的平面四次曲线 $C$ 超椭圆。故 $[U-V]$ 在 $J(C)(F)$ 精确四阶，违反(2)。超拐性质 Galois 不变，唯一可能的超拐切线必有理；R1885 已给恰一条有理双切，因此其余27条全普通。

如果某条普通双切的两个接触点本身已在 $F$，相同的度二论证及(2)还给它们之差非挠。一般接触点只保证在其线域的二次扩张，**本条不把这两点假定为 $F$ 点**。对所有普通接触点的非挠问题另行继续。

本条未迫任何原极化拥有两条超拐，也未证明指定接触差的 $p$ 连接类非零。没有得到绝对 $p$ 上界；主目标仍未完成。

## 来源

- Lemos，2019，Theorem 1.3：https://doi.org/10.1007/s00209-018-2189-8
- DLNS，2018，Theorems 3.5–3.6、Lemmas 5.13、6.1：https://math.mit.edu/~drew/mcom3213.pdf
- Zywina，2022，§1.1、Lemmas 2.2、2.4、Theorem 1.5：https://arxiv.org/pdf/1508.07661
- 原几何对象：[R1885](R1885-common-rational-threefold-class-number-quartics-and-unique-bitangent.md)、[R1886](R1886-actual-Mordell-Weil-Kummer-fields-quartic-test-and-Cartan-field-recovery.md)。

本条的计算为上述符号估值推导；未运行或扩样任何旧数值探针。
