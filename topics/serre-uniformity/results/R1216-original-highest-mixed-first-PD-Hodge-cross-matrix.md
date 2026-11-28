# R1216：原最高混合 packet 的实际 first-PD Hodge 交叉矩阵

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；global_route / root。

**已证明，保持原 $p\equiv11\pmod{12}$ 行。** 在原最高 cusp/PS 整 packet 的实际 $p$-divisible 群上，模 $\pi_0^2$ 的 Hodge 变形已有非零的首阶交叉项。其 generic-tail 与 high-PS-centre 两块之间的矩阵由同一个原 SS 节点直接给出：
$$
\boxed{\quad
\mathcal K(L,T)=2m\sum_{A(s)=0}
       \frac{\tau_sL_sT(s)}{r(s)A'(s)}.
\quad}
\tag{1216.1}
$$
这是实际 first-PD 比较中的矩阵，全部 $\tau_s$ 保留。两侧均取整个原空间时它非退化；其反向块是极化所给的转置。原中心 $db/u$ 的一维 Hodge 方向在这一阶的图中为零。

本篇计算 mixed packet 的实际首阶 Hodge 图。它不把 R1215 的环境饱和格认作纯 cusp 因子的 Néron 微分格，也不把纯有理投影 $q$ 预先延伸成整个 BT 群的整幂等元。纯因子的 Lie、Frobenius 与 whole-MW 比较仍须另付。

## 1. 同一个整群、晶体和原特殊 Hodge 空间

保持
$$
p=12g-1=6n+5>37,\qquad m=(p-1)/2=3n+2,
$$
$$
e_0=m(p+1),\quad R=W[\pi_0],\quad \pi_0^{e_0}=p,
\quad a=m^2,\quad c=a-1,\quad b_*=a+p=(m+1)^2.
\tag{1216.2}
$$
$W=W(k)$ 可先作包含原所有剩余数据及 tame 角色的有限未分歧扩张。原惯性与自然曲线 deck 约定为
$$
\sigma(\pi_0)=\xi\pi_0,\quad\sigma|_W=1,
\qquad\delta^*b=\zeta^2b,\quad\delta^*u=\zeta u.
$$

令 $E=E_m$ 为 R1193 (1193.8)、R1195 (1195.10) 的真实整幂等元。它来自原 full-$p$ 模型的 pull–push、原正规化子平均、同一个六标记及 $\kappa_4$ 下降。逐个 $p^j$ 约化，其 $\mathbf Z_p$ 系数给原 $\mathcal J[p^j]$ 的相容自同态；由 $E^2=E$ 取像，得到实际 BT 因子
$$
\mathcal G=E\mathcal J[p^\infty].
\tag{1216.3}
$$
这里没有把单独的 $q=e_{V_m}e_N$ 改称整算子。$E$ 对原主极化为自伴：群元素的 Rosati 是逆，两个自对偶 finite-type 的中央和及 $e_N$ 都被该反 involution 固定。因此原主极化在 (1216.3) 上给实际完美交错配对。

本篇先使用**自然曲线拉回**的 de Rham / crystalline 约定。令 $M$ 为 $\mathcal G_k$ 的一阶 crystalline cohomology 的 $W$-格；其 Hodge 子空间就是原曲线微分空间的 $E$ 部分。若改写为协变 Dieudonné / 实际 Lie 作用，应沿 R1035 (1035.3) 使用 $(u^\dagger)^*$；特别 deck 改为 $(\delta^{-1})^*$。以下正负角色均指自然 $\delta^*$。

原特殊曲线是 compact type；其一阶 cohomology 分为各正 genus 分量的直接和。R1193 (1193.9)、R1211 §3 给这个 packet 的全部特殊晶体权
$$
\{a,-a,c,-c\},\qquad -c\equiv b_*\pmod{e_0}.
\tag{1216.4}
$$
原特殊 Hodge 空间有以下准确三部分。记 $r=1-b^3$，$A=A_p=bQ(b^3)$，$\deg A=m-1$。

| Hodge 部分 | 原实际微分 | 惯性权 | 维数 |
|---|---|---:|---:|
| $H_g$ | 每条 generic SS 尾的 $\omega_s^{\rm hi}$ | $a$ | $m-1$ |
| $H_b$ | $\omega_T=uT(b)db/(rA)$，$\deg T\le m-2$ | $b_*=-c$ | $m-1$ |
| $H_c$ | $db/u$ | $c$ | $1$ |

原 $A$ 单首、根简单且与 $r$ 互素。$H_g$ 的坐标准确是
$$
L=\sum_{s\in\mathcal S}L_s\omega_s^{\rm hi},\quad
\mathcal S=\{A(s)=0\},\quad
\omega_s^{\rm hi}=-2(1+O(z_s^{p+1}))\,dz_s.
\tag{1216.5}
$$
这些是原完整 Hodge 空间，不是只保某个 affine 尾的极部。原有理链为树，不另贡献 Hodge 方向。

由极化，$H^1(\mathcal O)$ 中对应的三部分分别具有权 $-a,c,b_*$，维数仍为 $m-1,m-1,1$。

## 2. 合法 first-PD 厚化与实际 Hodge 图

取
$$
S=R/(\pi_0^2)=k[\pi_0]/(\pi_0^2),\qquad J=(\pi_0).
$$
在 $J$ 上令 $\gamma_1(x)=x$，$\gamma_j(x)=0$ 对 $j\ge2$。这是实际 nilpotent PD 结构，因 $J^2=0$ 且 $p>2$；它与底上的 canonical PD 相容，也被原 tame 作用保持。

沿 R1198 所消费的 Grothendieck–Messing nilpotent-PD 比较，
$$
\mathbb D(\mathcal G_k)(S)=M\otimes_WS,
$$
而实际 $\mathcal G/S$ 由其实际 Hodge 提升给出。这里只用一般 BT deformation theorem，不要求 centre 的 $F,V$ 都 topologically nilpotent，也不把整个 mixed 群预设为常数群。

特殊纤维标记把 Hodge 的首阶差定义为
$$
\phi_1:H_g\oplus H_b\oplus H_c\longrightarrow H^1(\mathcal O),
\qquad \operatorname{Fil}_S=\operatorname{graph}(\pi_0\phi_1)
\pmod{\pi_0^2}.
\tag{1216.6}
$$
这里可以先选任意保持原角色的特殊补空间；得到的首阶映射到商 $H^1(\mathcal O)$ 与该补空间无关。晶体评价及其特殊标记固定，不允许再作一个任意 $\pi_0$-translation 改变 (1216.6)。

系数只可能是 $\pi_0$ 的一次项。若 source 权是 $w$、target 权是 $w'$，该项要求 $w-w'\equiv1\pmod{e_0}$。代入上表，恰只有
$$
H_g(a)\longrightarrow H_b^\vee(c),\qquad
H_b(b_*)\longrightarrow H_g^\vee(-a)
\tag{1216.7}
$$
两块可以非零：$a-c=1$、$b_*+a=e_0+1$。其余差均不等于 $1$，包括与 $H_c$ 有关的全部块。因此只须实际计算原 generic node 的交叉，而不能由最低型的两角色论证在本篇宣布 $\phi_1=0$。

## 3. 原节点上的水平 Čech 类与符号

在每个同一 SS 节点，沿 R1193 (1193.10) 保留
$$
z_sw_s=\rho_s\pi_0,\quad
b-s=\kappa_sw_s^m+\cdots,\quad
u=\lambda_sw_s+\cdots,\quad
\tau_s=\lambda_s\rho_s.
\tag{1216.8}
$$
所有显示系数都是原实际单位。中心微分的节点常数为
$$
\omega_T=
\left(\frac{m\lambda_sT(s)}{r(s)A'(s)}+O(w_s)\right)dw_s.
\tag{1216.9}
$$
这由 $A(b)=A'(s)\kappa_sw_s^m+\cdots$ 与 $db=m\kappa_sw_s^{m-1}dw_s+\cdots$ 直接得出；$\kappa_s$ 准确消去。

现在只看尾上的一条常数项 $a_s\,dz_s$。相对节点关系给
$$
a_s\,dz_s=-\pi_0\rho_sa_sw_s^{-2}dw_s.
$$
采用原总 Čech–de Rham 微分
$$
d(\alpha_t,\alpha_c,h)=\alpha_c-\alpha_t-dh.
$$
在 centre punctured chart 上，原尾类的水平延伸有 overlap
$$
h_{\rm flat}=-\pi_0\rho_sa_s/w_s.
\tag{1216.10}
$$
该符号可以在**绝对**微分中锁定，而非只选一个相对 primitive：
$$
dz_s=\frac{\rho_s}{w_s}d\pi_0-
       \frac{\pi_0\rho_s}{w_s^2}dw_s,
\qquad
0-a_sdz_s=d(-\pi_0\rho_sa_s/w_s).
\tag{1216.11}
$$
故 (1216.10) 正是同一 PD 晶体 / Gauss–Manin 首阶水平比较的跨分量项。系数的未分歧常数提升只用于这个一次项，改变其提升不影响模 $\pi_0^2$ 的结果。

实际 Hodge 形式的 Čech 函数槽为零。它减去 (1216.10) 后，在商 $H^1(\mathcal O)$ 中的首阶类由
$$
\frac{\rho_sa_s}{w_s}
=-\frac{2\rho_sL_s}{w_s}
\tag{1216.12}
$$
表示，其中用了原 $a_s=-2L_s$。这同一计算对所有 SS 节点求和。

更高 $z_s$ 次数在一次 plumbing 参数下不能改变 (1216.12)：所需节点评价只取 $a_s$. 原 CM 节点厚度三，其 smoothing 在 $S$ 上为零；有理链无新的 $H^1$ 方向。可能的同分量变形只进入同分量块，而这些 first-order 块已由 (1216.7) 的实际 tame 权排除。因此原所有交叉均已包含，不以“某个节点项非零”代替完整 first-PD 图。

## 4. 完整交叉矩阵、尺度与非退化性

原 Serre 规范是
$$
\langle\omega,f\rangle=-\sum\operatorname{Res}(f\omega),
$$
与 R1036 的 $\operatorname{Res}(f_s\omega_s)=-2$、配对值 $2$ 相同。定义
$$
\mathcal K(L,T)=\langle\omega_T,\phi_1(L)\rangle.
$$
将 (1216.9)、(1216.12) 代入，逐个节点得到
$$
-\operatorname{Res}_{w_s=0}
\left(-\frac{2\rho_sL_s}{w_s}\right)
\left(\frac{m\lambda_sT(s)}{r(s)A'(s)}dw_s+O(w_s)dw_s\right)
=\frac{2m\tau_sL_sT(s)}{r(s)A'(s)}.
$$
于是 (1216.1) 的**正号**及全部尺度已由同一原 Čech–Serre 约定固定。

若用原首中心多项式 $S_L$ 记尾值，即
$$
L_s=\frac{mS_L(s)}{2\tau_sA'(s)},
$$
则同一式准确成为
$$
\boxed{\quad
\mathcal K(L,T)=m^2\sum_{s\in\mathcal S}
       \frac{S_L(s)T(s)}{r(s)A'(s)^2}.
\quad}
\tag{1216.13}
$$
这里只使用 $S_L$ 的实际 SS 值；它的可能 $A$ 倍数对本式为零，不能反过来据本式删除实际正首中心的 $A$ 方向。

两侧完整空间都是 $m-1$ 维。因 $A$ 单首、有 $m-1$ 个不同根，评价映射
$$
k[b]_{\le m-2}\longrightarrow k^{\mathcal S},
\qquad T\longmapsto(T(s))_s
$$
是同构。矩阵 (1216.1) 在这些坐标中为单位对角矩阵乘该评价矩阵：
$$
\operatorname{diag}_{s\in\mathcal S}
\left(\frac{2m\tau_s}{r(s)A'(s)}\right).
$$
每个对角元均非零。因此
$$
\boxed{\quad \mathcal K:H_g\times H_b\longrightarrow k
\text{ 是完美双线性配对。}\quad}
\tag{1216.14}
$$
此处是两种不同 Hodge 来源之间的实际交叉，不是把 R1212 的 generic Frobenius Gram 限制到 $\ker\mathfrak c$ 后假设仍完美。

## 5. 反向块、deck 分解及整张首阶图

原实际 Hodge 子格对极化为 isotropic。将两条 Hodge 提升写成 $h+\pi_0\phi_1(h)$，在一次项比较交错配对，得到
$$
\langle h',\phi_1(h)\rangle
=\langle h,\phi_1(h')\rangle.
\tag{1216.15}
$$
所以反向块恰是 (1216.1) 的转置。相对于 $(H_g,H_b,H_c)$，首阶对称双线性型完整为
$$
\boxed{\qquad
\begin{pmatrix}
0&\mathcal K&0\\
\mathcal K^{\mathsf t}&0&0\\
0&0&0
\end{pmatrix}.
\qquad}
\tag{1216.16}
$$
其秩是 $2(m-1)$，核准确为原中心的 $k\,db/u$。

由于原自然 deck 固定底参数 $\pi_0$，并保持 cup，(1216.14) 按**相反**自然 deck 角色配对。准确维数为

| generic 部分 | centre high-PS 部分 | 共同维数 |
|---|---|---:|
| 自然负 $\zeta^2$ | 自然正 $\zeta$，$T\in k[b^3]_{\le n}$ | $n+1$ |
| 自然正 $\zeta$ | 自然负 $\zeta^2$，$T\in b^2k[b^3]_{\le n-1}$ | $n$ |
| 自然旧角色 $1$ | $T\in bk[b^3]_{\le n-1}$ | $n$ |

每一行的交叉块仍完美。这跟 R1212 的 $\Pi=F\alpha^{-1}$ 所给 deck 自伴关系是两件不同的准确陈述：本篇用 cup 和 Hodge 变形，未把该 $\Pi$ 插入一个槽，也未将 $\sigma$-半线性偷偷改为双线性。

## 6. 对实际纯 Lie 比较提供的输入与边界

式 (1216.16) 证明原 mixed packet 模 $\pi_0^2$ 已有单位交叉项。因而 R1035 最低型中“先由角色排除整个小 PD 图，再作第二次 PD 比较”的零图步骤，不能原样用于最高 mixed packet。

新输入精确到以下范围：

1. 同一个实际整 $E$-BT 因子及其实际 first-PD Hodge 图已读出；两个高维块之间的相互作用没有未知单位。
2. 原 $q\Gamma_\pm$ 及 R1215 的环境饱和交保持原定义。只因 (1216.14) 完美，不能把 $q$ 当作保持整个实际晶体的整幂等元，也不能把环境饱和交认成实际纯因子的 Néron 格。
3. 若进一步把本图用于纯 cusp 因子的 display、实际 quotient 或极化比较，必须同时运输原整同源图、$F,V$ 及实际 Hodge 子格。本篇不从 first-order 非退化性推 whole-MW 法向为单位，也不把任何单一有限条件当作全 $p$-adic 盘的排除。

另一个已核边界：R1212 的有理二次 twist 本身不能确定整个纯最高因子的整 Hodge 权。Halle–Nicaise，*Jumps and Monodromy of Abelian Varieties*，Documenta Math.16 (2011)，p.952，Corollary4.5、Remark4.6（[正式原文](https://ems.press/content/serial-article-files/26137)）区分素于p同源下的不变性，并指出即使tame时p次同源也可改变jumps。root/global均已亲读该页。因此一般同源捷径未用于本篇或R1212 §8；后者用的是独立的实际CM完整BT来源。

Serre 主目标仍 OPEN。

## 来源与核验

- R1193 §§1–3、R1195 §4：原 full-level pull–push 的真实 $E_m$ 整幂等元、完整 tame 角色、最高尾微分与原节点单位。
- R1198 §3 及其已实读的 Messing 原文入口：nilpotent-PD 的实际 BT deformation functoriality；本篇另行给出 $R/(\pi_0^2)$ 的合法 PD 结构与实际 Čech 水平计算，不使用复解析 plumbing 公式代替特征 $p$ 比较。
- R1035 §§1–2：自然曲线与协变 Lie / Rosati 约定；本篇不借其最低型的零图结论。
- R1211 §3、R1214 §§7–8、R1215 §§2–4：全部 centre Hodge 角色、正首中心 $A$ 方向及环境饱和格的准确边界。
- R1200 §§2–4、R1204 §§1–4：同一 $\tau_s=\lambda_s\rho_s$、Cartier–Weil 相位、原首中心与 generic 取值的尺度。
- R1036 (1036.2)：原 Serre 配对归一。

全文为纸面证明，未执行数学程序。o2_high_coefficient 独立核准 (1216.10)–(1216.14) 的 Čech 号、留数尺度、原简单根评价和完整交叉矩阵；这一核验不扩大为尚未完成的纯 $q$-BT 比较。

root全文独立核验：原E的实际BT与极化来源、合法PD与常数特殊标记、所有九组惯性权差、绝对Čech正号、完整评价矩阵、反向转置及各deck/旧块均PASS；未将该来源提升为未付的纯BT整性。
