# R1237：原 mixed Fay 的精确径向投影与实际 principal 差的低层二次公式

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

**已证明。** 对 $p>37$、$p\equiv3\bmod4$，置 $m=(p-1)/2$，$\epsilon=\left(\frac2p\right)$。由同一个原 Kronecker 核的完整 Fay 式，可在特征零将 R1231 的 $I$ 隔离成一个素于 $p$ 的径向平均，在最高 gauge 层进一步读取 **R1179 缺席观测的同一个 principal 差** $d_m$。其系数
$$
\kappa_p=(37-28\epsilon)/4\ne0
\tag{RF.1}
$$
对整个范围都是单位。右边仅使用同一原 gauge 核的严格低层及一个准确的权二初项修正。这里计算 $d_m$；它仍不需要为零。

## 1. 完整原 Fay 式和精确根单位读取

与 R1116 §§8–9、R1179 §§14–15、R1231、R1235 相同，令
$$
 K_w(T,U)=e^{wTU}\frac{\sigma(T+U)}{\sigma(T)\sigma(U)},\quad K=K_0,\quad
 g=\cosh(\eta TU)-\cosh(\eta'TU),\quad \Delta=gK .
$$
在原特征零提升上作以下有限次系数读取。用总次数下标 $K_j,\Delta_j$，令 $\boldsymbol\mu=\mu_{p-1}$ 为整底中的 Teichmüller 根单位，定义
$$
 (\mathcal PK)(T,U)=\frac1{p-1}\sum_{r\in\boldsymbol\mu}r^{-1}K(rT,rU).
$$
它在次数 $j$ 上准确等于 $\mathbf1_{j\equiv1\pmod{p-1}}$，不涉及任何 $p$ 分母。在 $[T^pU^p](\mathcal PK)\Delta$ 中 $-1\le j\le2p-3$，因为 $\Delta$ 从总次数三开始。只可能有 $j=1,p$；未加 gauge 的 Gaussian 核只含 $j\equiv-1\bmod4$，故 $j=1$ 层确为零。于是
$$
 \boxed{\quad I=[T^pU^p](\mathcal PK)\Delta=[T^pU^p]K_p\Delta_p .\quad}
\tag{RF.2}
$$
第二式的两条非整端列没有被直接约化：$\Delta_p$ 的四个端列为零，见 R1231 (FC.2)–(FC.5)。这是一个独立计算 $I$ 的投影；R1231 的 $S_{\rm reg}=S+4\ell$ 仍保其显示的有限 carry。

原核满足如下特征零 Fay 恒等式：
$$
 K_w(x,u)K_w(y,v)=K_w(x-y,u)K_w(y,u+v)+K_w(y-x,v)K_w(x,u+v).
\tag{RF.3}
$$
确实，三项的 gauge 指数都等于 $w(xu+yv)$。对未加 gauge 的标准 sigma 核，可固定一般 $y,u,v$，将差视为 $x$ 的函数。三项在平移 $x$ 一个周期时有相同的 $u$-线丛 multiplier；$x=0$ 的留数由两边的 $K(y,v)$ 抵消，$x=y$ 处右端两个留数分别为 $K(y,u+v)$ 与其负数。一般 $u$ 的非平凡次数零线丛无全纯截面，故差为零，再按解析和形式延拓得 (RF.3)。

写 $k_{ij}(w)=[T^iU^j]K_w$，$F_n(w)=k_{n+1,n}(w)$。对 $n\ge1$ 定义
$$
 A_n(w)=[T^nU^n]K_w(T,U)^2,
$$
$$
 H_n(w)=\frac2{p-1}\left(A_n(w)+\sum_{r\in\boldsymbol\mu\setminus\{1,-1\}}r^{-1}
 [T^nU^n]K_w((r-1)T,rU)K_w(T,(r+1)U)\right).
\tag{RF.4}
$$
此式在特征零准确等于 $[T^nU^n](\mathcal PK_w)K_w$。证明是对 $r\ne\pm1$ 在 (RF.3) 取 $(x,u,y,v)=(rT,rU,T,U)$。第二支在求和中改 $r\mapsto-r$ 再交换 $T,U$，由 $K_w$ 的对称性及 $K_w(-T,-U)=-K_w(T,U)$，其被加数与第一支相同：核前的负号正好抵消 $(-r)^{-1}$ 的负号。$r=1,-1$ 直接在原左边读取，两项均给 $A_n$，不在两个变换后的极点上分开代值。若需要，每个 $A_n$ 也可由 (RF.3) 的同点极限
$$
 K_w(T,U)^2=2(\zeta(T)+wT)K_w(2T,U)-\partial_U K_w(2T,U)
$$
读取。此恒等式亦可由标准 sigma 加法得出，加 gauge 后 $2wT$ 恰与导数所生项相消。

在 (RF.2) 中先投影，再按 $g$ 展开，此时第二个未加 gauge 的核层为 $p-2h\ge-1$。所以
$$
 \boxed{\quad I=\sum_{\substack{2\le h\le m+1\\h\;\mathrm{even}}}
 \frac{\eta^h-\eta'^h}{h!}H_{p-h}(0).\quad}
\tag{RF.5}
$$
所有较高 $h$ 已在特征零被准确投影排除；这不把任一有极项先模 $p$。对显示的 $h$，$n=p-h\le p-2$。在 (RF.4) 中两边均正规时，每个坐标指数至多 $p-2$。R1228 §§2–3 的同一 sigma 展开给整性：总权至多 $2p-2$，唯一非整输入 $G_{p+1}$ 只插一次；其内部二项式有 $p$，而端单项 $T^pU,TU^p$ 乘低核后即使乘 $1/T,1/U$ 仍有一坐标至少 $p-1$。若一个因子是 $T^{-1}$ 或 $U^{-1}$，另一个必为 $F_n(0)$ 或其转置，由 R1235 (DL.2) 的 $n!(n+1)!$ 单位而整。$r,r\pm1$ 在显示的非退化和内均为单位。因此 (RF.5) 是完整可约化的同源读取。

## 2. 在最高 gauge 系数对实际加 gauge 核保留 $j=1$

现固定 $n=m$。不对 $K_w$ 假定 bare Gaussian 的层支撑。在总 $2m=p-1$ 的乘积里，投影允许 $j=1,p$ 两个层。由权二初项、对称性以及 $K_{w,-1}=1/T+1/U$，准确有
$$
 (K_w)_1=w(T+U),\qquad
 H_m(w)=2F_m(w)+2w F_{m-1}(w).
\tag{RF.6}
$$
第二项对一般 $w$ 必须保留。各 $F_n(w)=\Theta^n w/(n!(n+1)!)$ 由 R1235 §1 在任意初值 $w$ 的同一证明得到；$n=m,m-1$ 时整。正规因子在本节读取的总次数至多 $p-2$，因为总次数为 $p-1$ 的两个正规因子各自至少一次，且核仅含奇次数。所需 sigma 权至多 $p-1$，包括权 $p-1$ 的 Gaussian 零；所有所用 gauge 阶乘均小于 $p$。

对 $i,j,k,l\ge0$ 且 $i+k=j+l=m$，置
$$
 J_{ijl}=\frac1{p-1}\sum_{r\in\mathbf F_p^\times\setminus\{1,-1\}}
           r^{j-1}(r-1)^i(r+1)^l,
\quad
 \mathcal L_m(w)=2\sum_{i+k=j+l=m}
 \left(J_{ijl}+\frac1{p-1}\right) k_{ij}(w)k_{kl}(w),
\tag{RF.7}
$$
其中最后的和只取四个非负指数。$J_{ijl}$ 中的 $r$ 已是余域元素。$1/(p-1)$ 来自 (RF.4) 的完整退化平方 $A_m$；它的正规乘积仍在。由 (RF.4)，剩下的恰是一个因子为 $1/T$ 或 $1/U$ 的四个贡献，每个的未缩放核系数都是同一个 $F_m(w)$。

## 3. 四个轴权与单位因子

记 $\langle f\rangle=(p-1)^{-1}\sum_{r\in\mathbf F_p^\times\setminus\{1,-1\}}f(r)$。按第一因子为 $1/T,1/U$ 和第二因子为 $1/T,1/U$ 的顺序，四个非退化权为
$$
\begin{aligned}
 A_1&=\left\langle\frac{(r+1)^m}{r(r-1)}\right\rangle=(m-2)2^{m-1}-(m+1),\\
 A_2&=\langle r^{-2}(r+1)^{m+1}\rangle=\binom{m+1}{2}+2^{m+1},\\
 A_3&=\langle r^{m-1}(r-1)^{m+1}\rangle=1+2^{m+1},\\
 A_4&=\left\langle\frac{r^m(r-1)^m}{r+1}\right\rangle=-3m2^{m-1}.
\end{aligned}
\tag{RF.8}
$$
核算如下。全 $\mathbf F_p^\times$ 的正规化平均只保留指数为 $p-1$ 的倍数的单项式；在无极时删去 $1,-1$ 正好再加这两处的值。$A_2$ 只读分子二次项，另添 $r=1$ 的 $2^{m+1}$。$A_3$ 的次数恰 $2m=p-1$，无常数，首项系数一；另添 $r=-1$ 的 $2^{m+1}$。

对 $A_1$，用 $1/(r(r-1))=1/(r-1)-1/r$，令 $Q=((r+1)^m-2^m)/(r-1)$。$\deg Q<p-1$，且
$$
 Q(0)=2^m-1,\quad Q(1)=m2^{m-1},\quad Q(-1)=2^{m-1},\quad
 \left\langle\frac1{r-1}\right\rangle=-3/2.
$$
末式由平移后全非零元倒数和为零，去掉 $r=0,-1$ 后除 $p-1$ 得到。故 $\langle(r+1)^m/(r-1)\rangle=m2^{m-1}-1$，而 $\langle(r+1)^m/r\rangle=m+2^m$。对 $A_4$，置 $B=r^m(r-1)^m$，$Q=(B-2^m)/(r+1)$，此时 $\deg Q=p-2$，且
$$
 Q(0)=-2^m,\quad Q(1)=-2^{m-1},\quad Q(-1)=B'(-1)=-3m2^{m-1},\quad
 \left\langle\frac1{r+1}\right\rangle=3/2.
$$
合并即为 (RF.8) 最后一项。所有有极表达均只在 $r\ne\pm1$ 上求和。

使用 $m=-1/2\bmod p$ 及 $2^m=\epsilon$，(RF.8) 给
$$
 \sum_{j=1}^4 A_j=3/8+(7/2)\epsilon.
$$
退化平方的四个轴另给 $4/(p-1)=-4$，(RF.4) 外有因子二。因此 $H_m$ 右端轴的总系数为 $-29/4+7\epsilon$。与 (RF.6) 比较，得到
$$
 \boxed{\qquad \kappa_p F_m(w)=\mathcal L_m(w)-2w F_{m-1}(w).\qquad}
\tag{RF.9}
$$
$\epsilon=1$ 时 $\kappa_p=9/4$；$\epsilon=-1$ 时为 $65/4$。分子素因子只可能为 $3,5,13$，在 $p>37$ 处均为单位。特别 $w=0$ 时，(RF.9) 给原 $\mathfrak c_m$ 的独立低二次表达；bare 正规因子从三次开始，其层甚至至多 $p-4$。

## 4. 在完整 actual mask 中准确代回 principal 差

在 Gaussian 点 $K$ 仅有 $-1\bmod4$ 的总次数。在 $(K_w)_p$ 的 gauge 展开里 $p-2h\equiv-1\bmod4$，所以只出现偶数 $h$；(RF.6) 的 $F_m(w)$ 已经是原 centered gauge 的 principal 系数。令
$$
 U_m(w)=\mathcal L_m(w)-2w F_{m-1}(w).
$$
则对同一实际点对及其原标记，有
$$
 \boxed{\quad d_m=\frac{U_m(\eta)-U_m(\eta')}{\kappa_p}.\quad}
\tag{RF.10}
$$
$U_m$ 是偶多项式，这亦由 (RF.9) 及上述 parity 立即可见。在 R1135 两种 twist 的全部实际运输后，仅需原 $Z=\eta^2,Z'=\eta'^2$；没有限制在一条 fine line 或把 $Z'$ 换成 $-Z$。

若两点的全部实际 good 标签相同，由 $s\leftrightarrow p-s$ 对称性及 R1179 (CD.15)–(CD.16)，原 (RF.2) 在余域准确为
$$
 \boxed{\quad I=\frac{2\mathfrak c_m}{\kappa_p}
     \bigl(U_m(\eta)-U_m(\eta')\bigr)
 +2\sum_{\substack{m<s\le p-2\\s\;\mathrm{odd}}}
 B_{p+1-2(p-s)}^{p-1}\mathfrak c_s d_s.\quad}
\tag{RF.11}
$$
这里 $\mathfrak c_m$ 是 R1179 §15 已由真实 CM 同源、norm 和 Tate 来源定准的同一个常数。新的 (RF.10) 独立读取它所乘的实际差。最后一项完整保留低偶角色的出现例外；没有对 $I,S_{\rm reg},U_m(\eta)-U_m(\eta')$ 或剩余项赋零。R1235 的 $S_{\rm reg}-I$ 边界可直接和 (RF.11) 合用。排除同一分裂节点上的实际共同纤维仍需进一步约束。

来源为 [R1116](R1116-original-Gaussian-forced-tangents-and-Kronecker-band.md)、[R1135](R1135-original-Gaussian-low-row-fiber-constraint.md)、[R1179 §§14–15](R1179-original-Gaussian-CM-norm-and-middle-Tate-moments.md)、[R1228](R1228-original-Gaussian-complete-Fay-high-boundary.md)、[R1231](R1231-original-Gaussian-mixed-Fay-regularization-and-finite-carry.md) 及 [R1235](R1235-original-Gaussian-Fay-boundary-and-reversed-discriminant-log.md)。本篇全为纸面推导，没有数学程序执行。

root逐式核Fay两支r↦−r/T↔U的符号、r=±1原左端、严格次数及非整端点排除、gauge权二项；四axis分别以全有限域正规平均及有理除法核RF.8，合并37−28χ(2)及真实maskRF.11。未执行数学程序，不把低层恢复当联合纤维排除。
