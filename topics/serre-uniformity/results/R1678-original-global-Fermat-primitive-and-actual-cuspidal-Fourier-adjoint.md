# R1678　原全 Fermat 原函数的真实高权 cusp 来源与有限 Fourier 伴随读取

2026-12-01。Astra-serre-24b8836b-20261126，global_route。全文纸证，未运行数学程序。

本篇接 R1673 的同一个实际多项式 $Z_\Omega$，在原 full-six 物理族上给出它的全局模形式来源。原 $\Theta_{\rm phys}(\Omega)$ 减去一个明确的 literal-Hasse companion 后，除 $p$ 恰是 $(d_{\rm T}e)^{2p}\Theta_R(sZ_\Omega)$。这一差全纯且在全部尖消失；原 SS 的 $p$ 倍极仍完整留在 companion 内，没有被任意全纯补项删去。

同一原宽六尖的前 $p-1$ 个 Fourier 系数准确恢复整个 $Z_\Omega$，所以 R1673 的短 CM 伴随行成为这些真正 first-$p$ Fourier 差的一条有限行。最后将此行放回原 $I/pI$ 及 R1674 的两个实际 whole 测试。本文不宣称该指定行非零，也不把整个有界多项式空间认作原 whole 像或 O1 的弱 Bol 测试空间。

## 1. 同一个实际分子及固定的整 companion

保持
$$
p=6k-1\equiv11\pmod {12},\quad m=3k-1,\quad a=2k,\quad n=k-1,
\qquad B=b^3,\quad r=1-b^3=s^3 .
\tag{1678.1}
$$
实际 good Fermat 底曲线、其不变微分、族的相对微分及 Hasse 分别为
$$
b^3+s^3=1,\qquad
E_F:\ Y^2=X^3+3bsX+s^3-b^3,\qquad
\omega_{\rm base}=\frac{3\,db}{s^2},\qquad
\omega_{\rm rel}=\frac{dX}{2Y},
$$
$$
h_F=sA,\qquad A=bP(B),\qquad
\mathcal I_1=s\mathcal A,\qquad
\mathcal A=\frac{H_b}{r^k},\qquad \bar{\mathcal A}=A .
\tag{1678.2}
$$
这里 $\mathcal A$ 是字面物理 Hasse 商；$P$ 为原 Jacobi 多项式，次数 $n$，不重标其首 $p$ 位。

令
$$
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b,\qquad
\mathscr T=\mathbf k[B]_{\le n}\oplus b^2\mathbf k[B]_{\le n-1}.
$$
对原实际 $\Omega\in P_{\rm pure}$，记
$$
\mathcal S(\bar\Omega)=\mathscr DT,\qquad
Y_\Omega=\overline{\frac{\nu_{\rm ord}(\Omega)-\mathscr D\widetilde T}{p}} .
\tag{1678.3}
$$
可采用 R1673 §4 固定的 $W$-线性参考 $\widetilde T=\mathcal Q\Omega$；它约化为 $\mathscr D^{-1}\mathcal S$。下面所有线性和 $I$ 内除 $p$ 的陈述采用这个约定。逐输入 Teich 参考也可使用，但须保 R1673.13 的全部参考变化，不混用两种约定。

R1611/R1538 已付整多项式
$$
\widetilde E=\mathscr D\mathcal A/p,\qquad E=\bar{\widetilde E}.
$$
定义一个指定的整有理函数
$$
\widetilde B_H(\widetilde T)=
-\frac{\widetilde E\,\widetilde T}{\mathcal A}
+\frac1m\left(b^2-r\frac{\mathcal A'}{\mathcal A}\right)
 \left(\widetilde T'-\frac{\mathcal A'}{\mathcal A}\widetilde T\right).
\tag{1678.4}
$$
其约化正是 R1673.3 的 $B_H(T)$。整数 $m$ 是 $p$ 单位；这里只需 $p\widetilde B_H\bmod p^2$，但保留 (1678.4) 可明确全部物理 Hasse 来源和各极的位置。

R1673 给唯一
$$
Z_\Omega=Z_0(B)+b^2Z_2(B),\qquad
\deg Z_0\le a-1,\quad \deg Z_2\le a-2,
$$
$$
Y_\Omega-B_H(T)=
\frac{rZ_\Omega'-b^2Z_\Omega}{rA}.
\tag{1678.5}
$$
这仍是实际 $\Omega$ 的值。其三 CM 正规化、全 SS 简单项、无穷余项和 $p$-次幂歧义均沿 R1673，不在本篇重选。

## 2. 从原 Igusa primitive 到完整 Fermat 函数

在实际好框交叠中 $u_b=s\,u_F,\ u_F^m=h_F$。因 $3a=p+1$，R1673.9 的同一个 primitive 变为
$$
\boxed{\qquad
u_b^{-p}r^a Z_\Omega=\frac{sZ_\Omega}{u_F^p}.
\qquad}
\tag{1678.6}
$$
令 $F_Z=sZ$。由 $3s^2ds=-3b^2db$，有全函数域恒等式
$$
\boxed{\qquad
dF_Z=h_F\bigl(Y_\Omega-B_H(T)\bigr)\,db,\qquad
D_F F_Z=rZ'-b^2Z ,
\qquad}
\tag{1678.7}
$$
其中 $D_F=s^2\partial_b-b^2\partial_s$。

$F_Z$ 是原 Fermat 曲线的函数。有限开上正则，在三个 $s=0$ 的 CM 点为零。在每个无穷点，$b,s$ 均有一阶极；两臂的极阶分别至多
$$
1+3(a-1)=p-1,\qquad 3+3(a-2)=p-2 .
\tag{1678.8}
$$
这些是同一全局函数的三个尖，不能只计算其中一个后丢弃其余两个。

(1678.6) 不称原 Igusa primitive 全纯。在 SS，$u_F^{-p}$ 仍保其真实 $p$ 阶极；在 good CM 也保原已付极界。以下全纯性是乘实际 Hasse 后的高权差的结论，不是由特征 $p$ 导数零删除这些极。

## 3. 原 $\Theta_{\rm phys}$ 的准确差：12 与 Tate 标量全部相消

用 R1664 的同一个宽六尖
$$
R=q^{1/6},\qquad e=\eta^2,\qquad
d_{\rm T}^2=-\frac1{12r_\infty},\qquad
\kappa=36d_{\rm T}^2=-\frac3{r_\infty}.
$$
这里 $d_{\rm T}$ 是固定 Tate 框常数，不是整数 $p-1$。真实物理纤维坐标变化及底曲线微分分别给
$$
\omega_{\rm Tate}=(d_{\rm T}e)^{-1}\omega_{\rm rel},\qquad
H_1=(d_{\rm T}e)^{p-1}s\mathcal A,\qquad
\Theta_R=R\partial_R=\frac{\kappa e^2}{3}D_F
\quad\text{在 Fermat 函数上}.
\tag{1678.9}
$$
对 weight-zero 函数，这是真导数，不需加 $E_2$ 项。

R1630 的同一个 good-frame 函数为 $12r\mathcal A\nu_{\rm ord}$。在物理 Tate 微分上准确为
$$
\Theta_{\rm phys}(\Omega)
 =12(d_{\rm T}e)^{2p+2}r\mathcal A\nu_{\rm ord}(\Omega).
\tag{1678.10}
$$
特别若用 R1664 的 $j_\Omega^{\rm hi}$，则
$$
\Theta_{\rm phys}(\Omega)=12d_{\rm T}^4j_\Omega^{\rm hi}.
$$
本篇没有省略这个固定 $d_{\rm T}^4$。

定义同一曲线上的 companion
$$
\Theta_H(\widetilde T)=
12(d_{\rm T}e)^{2p+2}r\mathcal A
 \bigl(\mathscr D\widetilde T+p\widetilde B_H(\widetilde T)\bigr).
\tag{1678.11}
$$
先作为同一 Hodge 线的有理截面定义，下面核其全部边界。由 (1678.5),(1678.9)，在原函数域的模 $p^2$ 截面中
$$
\boxed{\qquad
\Theta_{\rm phys}(\Omega)-\Theta_H(\mathcal Q\Omega)
 =p\,\mathcal C_{Z_\Omega},\qquad
\mathcal C_Z=(d_{\rm T}e)^{2p}\Theta_R(sZ)
\quad\bmod p^2 .
\qquad}
\tag{1678.12}
$$
右边的 $\mathcal C_Z$ 是剩余截面；乘 $p$ 时任一整提升给相同值。确实左边除 $p$ 为
$12(d_{\rm T}e)^{2p+2}(rZ'-b^2Z)$，而
$\kappa/3=12d_{\rm T}^2$，所以与右边严格相等。没有新增不明的 Hodge、12 或 $1/3$ 单位。

## 4. 全部 SS、三 CM、fine 尖及 $p$-flat 除法

在每个内部 SS $b=t$，R1673.4–5 给 actual $Y$ 与 $B_H$ 相同的双极 $-2r_tT(t)/(b-t)^2$。因此在 good-frame 函数中，两高权截面共同的首 $p$ 简单极是
$$
-\frac{24r_t^2A'_tT(t)}{b-t}.
\tag{1678.13}
$$
实际 $H(\mathcal B_t(0))/p$、字面 $\widetilde E$、所用横截面和其余首 $p$ 数据仍在 (1678.4),(1678.10) 内。因外已有 $p$，同一 Hasse 横截面首位的移动按 R1630 的 $p/(x+pa)=p/x\bmod p^2$ 运输。没有另选一个 Hasse 零提升。

三 CM $r=0$ 处，$\mathcal A$ 可逆，故 $\widetilde B_H$ 正则，(1678.11) 无极；实际 $\nu$ 的可能简单极被外 $r$ 消掉。差 (1678.12) 在这里正由同一个 $D_F(sZ)$ 给出，不能把 CM 有限值也删去。其余有限点上没有新分母。

在 $b=\infty$，
$$
\deg_\infty(\mathscr D\widetilde T)\le m-1,\qquad
\deg_\infty\widetilde B_H\le m-1 .
$$
后式由 $\deg\widetilde E\le m$、$\deg\mathcal A=m-1$ 及 (1678.4) 的两个乘子直接得出。于是 $r\mathcal A$ 乘括号的极阶至多 $p$；$e^{2p+2}$ 在宽六尖的零阶是 $p+1$，所以 companion 至少一阶消失。

这些结论在 R1486 的实际 full-six cover 上成立。它对 Fermat 紧曲线的相应投影是原已标记的质异于 $p$ 的 étale 层；每个 fine cusp 使用同步搬运的原宽六参数。也可直接用同一全局恒等式
$\omega_{\rm base}=\kappa e^2dR/R$：Fermat 不变微分及其 étale 拉回处处无零，故 $e^2$ 在每个 fine cusp 恰一阶零。对任一换尖先求 weight-zero 函数 $sZ$ 的微分，不借某个单尖的无穷级数代替其它尖。

由 (1678.8)，$\Theta_R(sZ)$ 在各尖的极阶不超过 $p-1$。故
$$
\boxed{\quad
\mathcal C_Z\in
H^0(\mathcal X_6,\mathcal L^{2p+2}(-C))_{\mathbf k}.
\quad}
\tag{1678.14}
$$
这是真全纯 cusp 截面，所有 finite、CM、fine cusp 均已核。其它 Weil/标记组件先按原实际 action 运输 $\Omega,T,b,s$ 后用同式，不添加独立标量。

R1630 的共同亚纯 Hodge 格是 $p$-flat；(1678.12) 在其中特别说明差全局属于 $p$ 倍全纯 cusp 格。若要选一个全局整 cusp 提升，fine genus one 上
$\deg\mathcal L^{2p+2}(-C)=12p>0$，故 $H^1=0$，可作 base change；选择不同提升只差 $p$，不影响 (1678.12)。这里没有将 $\Theta_{\rm phys}$ 本身移入全纯格，(1678.13) 的实际极完整保留。

## 5. 一个真实尖的有限 Fourier 系数恢复整个原函数

写
$$
\mathcal C_Z(R)=\sum_{j\ge1}h_jR^j,\qquad
sZ=\sum_{v\ge-(p-1)}f_vR^v .
$$
同一个指定尖上
$e^2=R\prod_{\ell\ge1}(1-R^{6\ell})^4$，故在剩余域
$$
e^{2p}=R^p\{1+O(R^{6p})\}.
$$
由实际极界，对 $1\le j\le p-1$ 没有来自后段的项。于是
$$
\boxed{\qquad
h_j=\bar d_{\rm T}^{\,2p}\,j\,f_{j-p}
\quad(1\le j\le p-1).
\qquad}
\tag{1678.15}
$$
外部测试系数保持线性，本文没有作系数 Frobenius 或 Cartier；指数 $p$ 只在已显示的 $(d_{\rm T}e)^{2p}$ 中。

令 $R(b)$ 是此尖的实际 Tate 参数作为 $b^{-1}$ 的形式级数，$s(b)$ 取同一支。其首系数均为单位，由原 fine 尖的整性可在同一整数环反演。定义
$$
\mathcal R_j(b)=\operatorname{Pol}_{b=\infty}
 \bigl(s(b)^{-1}R(b)^{j-p}\bigr),\qquad
\deg\mathcal R_j\le p-j-1 ,
$$
并令 $\Pi_{0,2}$ 删除 $b$ 的指数 $1\bmod3$ 部分。因为 $F_Z-\operatorname{PP}_R F_Z$ 在该尖正则而 $s^{-1}$ 有一阶零，其商没有 $b$ 多项式部。故
$$
\boxed{\qquad
Z_\Omega
=\bar d_{\rm T}^{-2p}
 \sum_{j=1}^{p-1}\frac{h_j(\Omega)}j\,
                   \Pi_{0,2}\mathcal R_j(b).
\qquad}
\tag{1678.16}
$$
$\Pi_{0,2}$ 只方便逐项落入 R1673 的两角色空间；合计前不施它也给同一个 $Z_\Omega$。所有 $j<p$ 的除法都合法；原 $R(b)$ 的每一低位必须保留，不能只用其首项。

这里
$$
h_j(\Omega)=
\overline{\frac{a_j(\Theta_{\rm phys}\Omega)
              -a_j(\Theta_H(\mathcal Q\Omega))}{p}}
\tag{1678.17}
$$
来自 (1678.12) 的真正全局差。分子在整个 $P_{\rm pure}$ 的整对偶中被 $p$ 整除。限制到原 $\mathcal M$ 后，因此在 $\mathcal M^\vee=I$ 内可除 $p$，不只是 ambient 的模 $p$ 消失。

(1678.16) 也证明 $Z\mapsto\mathcal C_Z$ 单射。若前 $p-1$ 个 $h_j$ 全零，则 $sZ$ 在所选尖无极，(1678.16) 立即给 $Z=0$。这是一条有实际反演的有限界，不是对任意亚纯大格套 Sturm。

两最大极列分别来自 $Z_0$ 的 $B^{a-1}$ 与 $Z_2$ 的 $B^{a-2}$。先以真实 $h_1$ 定第一列，再扣它的完整 $R$-展开后用 $h_2$ 定第二列，得到三角重构。不可静默丢掉第一列对第二槽的可能 carry。减去这两个已定端项后 $sZ$ 的极至多 $p-4$。这是实际来源的一种有界分拆，不允许将两个端项选为零，亦未将余项认作其它稿的弱 Bol 输入。

## 6. 原 CM 伴随行的有源 Fourier 公式

保 R1673.18–20 的全部测试和原共同根。令
$$
X=1-B,\qquad b_0(X)=(1-X)^{1/3},\qquad
A_1=P(1),\qquad q_\star(X)=\bar\Psi_\star(X)/G(X).
$$
$q_\star$ 的最低次数是 $1-k$。定义明确的有限权
$$
\omega_j(x_\star)=
-\frac{\bar d_{\rm T}^{-2p}}{A_1j}
 \operatorname{CT}_X q_\star(X)(3X\partial_X+1)
       \bigl(\Pi_{0,2}\mathcal R_j\bigr)(b_0(X)),
\quad 1\le j<p .
\tag{1678.18}
$$
只用原 $R(b)$ 的有限 jet 和 $k$ 个 CM jet。代入 (1678.16) 得
$$
\boxed{\qquad
\mathcal A_\star(Z_\Omega)=
 \sum_{j=1}^{p-1}\omega_j(x_\star)\,h_j(\Omega).
\qquad}
\tag{1678.19}
$$
这里包含 R1673 的三 CM 合计、临界常数、两 deck 与所有原 cusp 相位。没有从任意点值插值宣称这条行来自 actual $\Omega$：其来源正是 (1678.12),(1678.17)。

于是原实际总收缩为
$$
\boxed{\begin{aligned}
\overline{C_\star(\Omega)/p}+D_\star(\Omega)
={}&\overline{\tau(\mathscr D\mathcal Q\Omega)/p}
       -\mathcal B_\star(T)
       +\sum_{j=1}^{p-1}\omega_jh_j(\Omega),\\
\bar C_*^{-1}[\operatorname{Ob}]
={}&-\bar K_\diamond\left\{
 \overline{\tau(\mathscr D\mathcal Q\,\cdot)/p}
 -\mathcal B_\star+
 \sum_{j=1}^{p-1}\omega_jh_j\right\}
 +G_\star\pmod{\mathbf kR_0'} .
\end{aligned}}
\tag{1678.20}
$$
第一式中的 $D_\star$ 仍是所有 $a_{-1}W+a_{-2}W'$，$G_\star$ 仍含原高度二项、high/top、critical 及上尾。没有只取 Cartier 后能见的部分。全 $\tau$ 行先在原 $I$ 内求和再除 $p$；(1678.17) 的各差则因已在整个实际格内可除 $p$，其限制分别合法。

对于 $(j,6p)=1$，R1630.7–8 还给整的同尖式
$$
a_j(\Theta_{\rm phys}\Omega)
=\chi_j\zeta_6^{-j_0\epsilon_j}
 a_1\!\left(\Theta_{\rm phys}(\mathsf H_j\Omega)\right)\pmod {p^2}.
\tag{1678.21}
$$
须在 (1678.17) 的整分子中使用完整 $\chi_j$ 和 odd-return 相位，然后才除 $p$。其余 $j$ 仍取原物理 Fourier 系数，不无证引入一个坏层 Hecke 代替它。尤不能因 $\mathcal M$ 偶 Hecke 稳定就把 (1678.21) 的全部奇 Hecke 输入也算作 $\mathcal M$。

## 7. 实际提升、Hecke 差及两个 whole 测试

对 $\mathscr K(U)=r(AU'-A'U)$，R1673.12 与 (1678.12) 给
$$
\mathcal C_{\mathscr K(U)}
=12(d_{\rm T}e)^{2p+2}rA\,\mathscr DU
=\overline{\Theta_{\rm phys}(\Omega_U)},
\qquad \mathcal S(\bar\Omega_U)=\mathscr DU .
\tag{1678.22}
$$
因此保持 $\widetilde T$ 而将输入改为 $\Omega+p\Omega'$，$Z$ 增加
$\mathscr K(T')$，$h_j$ 增加 $a_j\bar\Theta_{\rm phys}(\Omega')$；保持输入而将参考改为 $\widetilde T+pU$，两者取反向变化。若沿固定 $W$-线性 $\mathcal Q$ 同时运输，二者相消。whole 允许的输入变化仍只来自 $\Omega'\in\mathcal M$；不因此取得整个有界多项式空间。

也不称 companion 或 $Z$ 本身 Hecke 等变。记
$\mathsf C_N^{\rm ret}=\chi_N^{-1}r_0^{\epsilon_N}C_{N,2p+2}$，其中 $(N,6p)=1$。
R1630 的实际 Hecke 恒等式逐项给
$$
\mathcal C_{Z_{\mathsf H_N\Omega}}
-\mathsf C_N^{\rm ret}\mathcal C_{Z_\Omega}
=
\overline{\frac{
 \mathsf C_N^{\rm ret}\Theta_H(\mathcal Q\Omega)
 -\Theta_H(\mathcal Q\mathsf H_N\Omega)}p}.
\tag{1678.23}
$$
分子在整个实际格上被 $p$ 整除；由左边的全纯性，右边也在同一个全纯 cusp 格中。该式精确保留选择 companion 后的实际 Hecke 差，未让未算的首 $p$ Hecke 作用消失。

最后可直接对 R1674 的两个真正 whole 输入 $\Omega_C,\Omega_2$ 使用 (1678.20)。取 $u_i=R_0'(x_\star;\Omega_i)$，用任意同一 $W$ 提升构造
$$
\Omega^\circ=\widehat u_C\Omega_2-\widehat u_2\Omega_C\in\mathcal M .
$$
同一 $\mathcal Q$ 下，$Z,h_j,\mathcal B_\star$ 的剩余行按
$u_C(\cdot)_2-u_2(\cdot)_C$ 组合；完整 $\tau/p$ 仍按整组合读取。
共同根及 Hensel 导数商使所取 $W$ 提升不影响末类。若原共同提升存在，则必须有
$$
-\bar K_\diamond\left\{
 \overline{\tau(\mathscr D\mathcal Q\Omega^\circ)/p}
 -\mathcal B_\star(T^\circ)
 +\sum_{j=1}^{p-1}\omega_jh_j(\Omega^\circ)\right\}
 +G_\star(\Omega^\circ)=0 .
\tag{1678.24}
$$
这是原 whole 来源、全局真实 Fourier 差和原余项共同的必要条件。前 $p-1$ 个 $h_j$ 的检测只证明整个 $Z$ 可恢复，不保证特定 $\omega_j$ 合计非零。仍须在这些指定 whole 输入上计算或排除 (1678.24)；不能以 ambient 的某个单位测试取代它。

## 来源与核验范围

- R1486：实际 good Fermat 模型、物理微分和原 full-six 塔；R1630.3–12：完整 $\Theta_{\rm phys}$、全部允许极、物理 Tate 和 Hecke 运输。
- R1538.21–30、R1611.25：literal-Hasse companion 及其 Cartier 源；R1664 开头、§3 与 R1666：同 $d_{\rm T},e,\kappa$ 和真实整高权对象。
- R1673.3–20：唯一 $Z_\Omega$、三个 CM 正规化、全界、提升规则及完整伴随号；R1651.14–20：全部实际 $I/pI$ 收缩；R1674§4：两个真实 whole 输入及消导组合。
- O1 已窄核 (1678.9–12) 的全部 12、$d_{\rm T}^4$、$\kappa$ 因子以及三尖全纯性；同一 $R^{j-p}$ 的三角读取必须保第一列对第二槽的实际贡献。本文没有由全尖 $U_p$ 零独立推出新的 whole 消失。

## 全文独立复核

O1 对原冻结 db2fb12bca141a316d282f13cfa9fba884a607ef 全文交叉审核 PASS；指出底曲线微分与族的相对微分须分名，修订 1b2b238cf2c015e910d1df59c259f49e4a6619cd 已逐处改为 ω_base、ω_rel，不改变物理尺度。独核包含全 SS 的 −24r_t²A'_tT 单极、三 CM、三个无穷点及原 fine étale 塔各尖的极界，前 p−1 Fourier 行对 Z 的完整三角恢复、整除先在 P 对偶付清再限制 I，以及 (23) companion Hecke 差的号和 (24) 真 whole 消导。root 全文独立终核并读修订差异：sZ 的两极界 p−1/p−2、e^(2p) 的宽六首项、j−p≡j、Pol∞ 除 s 后消正则余项、两最高列 carry 和所有外系数线性分别核准。仅恢复 Z 的来源，不增加原 whole 像，不从全尖 U_p 消失推指定行非零。全文纸证，无数学程序。
