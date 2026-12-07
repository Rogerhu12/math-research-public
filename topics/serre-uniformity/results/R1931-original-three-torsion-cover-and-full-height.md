# R1931：原三挠非分歧覆盖与小实导子下的完整高度

2026-12-06（UTC+8），Astra-serre-272e3495-20261206。以下结论为**已证明**。保留实际原三挠角色，不自由另选一个扭。

设 $p>37$，$E/\mathbf Q$ 非 CM，模 $p$ 像包含于非分裂 Cartan 正规化子 $N_p$，并假设
$j(E)=t^3$，$t\in\mathbf Q$。令
$$
B(t)=t^2+12t+144=(t+6)^2+108,\quad
\eta=\chi_{B(t)},\quad D=\operatorname{cond}(\eta).
$$
存在绝对常数 $c,C>0$，若
$$
(D,3p)=1,\qquad
\sqrt D(1+\log D)^3(\log p)^2\le c p^2,
\tag{1}
$$
则原曲线的完整有理高度满足
$$
h(j(E))\le C p^2\log p.
\tag{2}
$$
其中既包括既约分母，也包括实绝对值。对固定 $\epsilon>0$，$D\le p^{4-\epsilon}$、$(D,3p)=1$ 在充分大 $p$ 时足够。特别，$p\equiv1\pmod3$ 的全部原整 $j$ 自动为有理立方，由 R15 可代入本定理；一般非整 $j$ 未自动为立方。若另有 $p\equiv1\pmod{12}$ 且 $t\in\mathbf Z$，则 $p\nmid D$ 自动，$3\nmid D$ 等价于 $t\not\equiv3\pmod9$。

## 1. 实际三挠字符及真秩零因子

[R1320 §1](R1320-original-three-Cartan-quotient-and-entangled-discriminant.md) 的四条三同源线与两块分拆计算适用于任意有理 $t$：取 $E:y^2=x^3+ax+b$，$c_4/t=\delta$，则 $\delta^3=\Delta$；三种分拆的坐标 $y$ 满足
$(y+4a/3)^3=-\Delta/27$，唯一有理分拆的坐标为
$\delta(t-12)/36$。其平方类为 $B(t)$。四条线的置换符号为 $\chi_{-3}$，故实际模三非分裂 Cartan 商号为
$$
\varepsilon_3=\chi_{-3B(t)}=\eta\chi_{-3}.
\tag{3}
$$
该推导不需要 $p$ 的模三条件。实际射影像恰为 $D_8$：固定线或稳定两线分别违反 Lemos 的有理同源与分裂 Cartan 定理；阶四传递作用必正则，与真实复共轭固定两线相矛盾。因此 $\eta$ 是原点指定的非平凡实二次角色。

Le Fourn (2017)，定理1，在 $d=3$、实二次角色 $\eta$、$(D,3p)=1$ 给准确 $3p^2$ 新空间、$W_{p^2}=+$ 的中央一次矩
$$
2\pi+O\!\left(\frac{\sqrt D(1+\log D)^3(\log p)^2}{p^2}\right).
$$
取 (1) 中 $c$ 足够小，存在规范化真新形式 $g$，其 $W_{p^2}=+$ 且
$L(g\otimes\eta,1)\ne0$。这里 $W_3$ 未预先指定。

令 $f=g\otimes\chi_{-3}$。在3，$g$ 是未分歧二次扭的 Steinberg，扭以分歧二次角色后准确导子指数二，局部号为
$\chi_{-3,3}(-1)=-1$：两个分歧 Weil 成分无惯性不变量，单值化修正为一；未分歧二次因子成对相消，规范化 Gauss 和的平方给所述号。在 $p$ 未分歧二扭保持偶导子指数二的号。于是 $f$ 准确水平 $9p^2$，$(W_9,W_{p^2})=(-,+)$，且按本原自守扭有完整等式
$$
L(f\otimes\varepsilon_3,s)=L(g\otimes\eta,s),
\tag{4}
$$
包括3处缩回 Steinberg 的 Euler 因子。临界非零按模符号在系数嵌入下同时成立，Kato 的秩零推论给
$A_f^{\varepsilon_3}(\mathbf Q)$ 有限。

取
$$
X=X_{C_{\rm ns}(3)\times N_p},\qquad
X'=X_{N_{\rm ns}(3)\times N_p},
$$
以及二次覆盖的对合 $s$。两定义群都满行列式。原点在 $X'$ 有理，提升 $P$ 在
$L=\mathbf Q(\varepsilon_3)$ 上，$d_P=[P-sP]$ 取 $\varepsilon_3$ 号。Dose–Lido–Mercuri–Stirpe (2023)，定理3.8，对两商相减给反型谱恰为 $9p^2$-new、$(W_9,W_{p^2})=(-,+)$，各一次；只含3的余项为 $S_2(\Gamma_0(9))=0$。完整标记曲线向分裂 Cartan 商的拉推与远 Hecke 相容，故该标准 $A_f$ 是实际反型的有理同源因子，$d_P$ 在其上投影为挠。

## 2. 整对应及同一尖点首系数

这两个三水平曲线的每个尖宽均为 $3p$：非平凡模3、模$p$ 幺幂都不在相应正规化子中。所以覆盖在尖点不分歧，通常 $sC\ne C$，不能直接挪用 R1928 的固定尖点等式。

满标记去标量后的群为 $S_4\times\operatorname{PGL}_2(\mathbf F_p)$。三处型是
$\tau=\mathrm{St}_3\otimes\operatorname{sgn}$：$\operatorname{Ind}_{D_8}^{S_4}\varepsilon_3$ 维三，不含平凡或符号，在换位上特征标为负，故恰为此型。其所需秩一线可在四点标准表示乘符号中取
$(1,-1,1,-1)/2$。任一三轮换固定一点、轮换另三点；两个非平凡加性字符槽的投影长度平方均为 $1/3$。特别没有依赖 $p$ 或原点的退化常数。

$p$ 处型 $\pi$ 有 $N_p$ 正不变线，真新性排除平凡型，非平凡一维行列式型亦无 $N_p$ 不变元。设 $e_p$ 为 $N_p$ 正平均，$u_\psi$ 为标准幺幂非平凡加性字符槽投影。它秩一，且
$\operatorname{tr}_\pi(u_\psi e_p)>0$。若一槽为零，型特征域与 $\mathbf Q(\zeta_p)$ 无交使全部非平凡槽为零；$e_p$ 的非零像遂固定于 $U$ 及 Cartan 所生成的整个群，矛盾。

在同一个实际尖点、固定 $\psi$ 下，令 $F_\pi$ 为型特征域，
$$
A_\psi=\sum_{\tau:F_\pi\hookrightarrow\mathbf C}
p|N_p|\operatorname{tr}_{\pi^\tau}(u_\psi e_p)
\in\mathbf Z[\zeta_p],\qquad
M_\pi=|N_{\mathbf Q(\zeta_p)/\mathbf Q}A_\psi|.
$$
R1928 §1 的满标记实现给 $F_\pi\subset K_f$。每个被加项在全部复嵌入下为正且不超过 $p|N_p|$，而 $[F_\pi:\mathbf Q]\le p^2$，故
$$
1\le M_\pi\le(p^2p|N_p|)^{p-1},\qquad \log M_\pi\ll p\log p.
\tag{5}
$$
CRT 下三处首槽为固定 $1/3$，$p$ 处按以上型域整迹。由 (5) 的各共轭正性，某个同尖点系数共轭的反型微分有首系数至少 $\exp(-Cp\log p)$。在远离 $3p|N_p|$ 的位，全部这些微分的参数展开整。其半径 $1/2$ 圆上的大小为 $p^{O(1)}$，沿 R1928 §6 的短整数代表及 Deligne 系数界得到。

还可在全 $J_X$ 上选取实际整数自同态 $V$，只活于所选有理 $f$ 包，其上是同源，且
$$
\|V\|\le\exp(Cp\log p).
\tag{6}
$$
为核对 R1928 §3 的全部输入：满标记三分支覆盖的两环上链为两份正则表示，固定 $\tau\boxtimes\pi$ 的重数至多
$2\dim(\tau\boxtimes\pi)\le6(p+1)$；同型其它系统仅 $O(p)$ 个。反型全为准确 $9p^2$ 新，坏素指标系数零；Sturm 界 $O(p^2)$ 给足够的远 Hecke 系数。整数网格分离全部系统后，将未除群阶的中心特征标对应、同型分离多项式、目标取值的正平方及系数域整迹按 R1928 式(4)合成，再乘 $1-s$。所有展开系数为整数，目标各嵌入不为零，每个乘积只有 $O(p)$ 个多项式大小因子，得到 (6)。这里群的三处因子阶24固定，几何 $j$ 度为
$\mu=3p(p-1)$。

## 3. 全部有限位

写 $j(E)=a/b$，$b>0$、$(a,b)=1$；此 $b$ 是既约分母。若 $q\mid b$，Zywina 定理1.5 给
$q\ne p$、$q\equiv\pm1\pmod p$ 及 $p\mid v_q(b)$，从而 $q\ge2p-1$。因 $j=t^3$，还有 $3\mid v_q(b)$，所以 $3p\mid v_q(b)$。所有群平均的分母在此都是单位。

在原局部域把 $P$ 放在一个尖点 $C$ 的盘，$sP$ 在 $sC$ 的盘。两尖点在 $\mathbf Q(\zeta_{3p})$ 上，故加上它们不增加 $q$ 处分歧指数，仍至多二。$d_C=[C-sC]$ 是 Manin–Drinfeld 挠点。因 $d_P$ 的目标投影有挠，
$$
\mathrm{pr}_f(d_P-d_C)
$$
为挠且约化为零；好约化的形式核在分歧指数 $\le2<q-1$ 时无挠，所以它等于零。这保留了原尖点的常数项，未把 $C$ 误认为被 $s$ 固定。

令 $x$ 为宽 $3p$ 的参数，$v_q(q)=1$，
$t_q=v_q(x(P))=v_q(b)/(3p)\ge1$。
目标微分写成 $\omega=\sum_{n\ge1}a_nx^{n-1}dx$，系数整。对映射
$R\mapsto\mathrm{pr}_f([R-sR]-[C-sC])$
拉回形式对数，得到零常数项等式
$\sum_{n\ge1}a_nx(P)^n/n=0$。
对 $n\ge2$，$(n-2)t_q\ge v_q(n)$，故 $v_q(a_1)\ge t_q$。

对全部系数共轭均如此。在同一个尖点、固定加性角色上取 §2 的整迹，三处因子 $1/3$ 为 $q$ 单位，得
$v_q(A_{\psi^u})\ge t_q$。普通范数与 $u$ 无关，故
$$
b\mid M_\pi^{3p},\qquad \log b\ll p^2\log p.
\tag{7}
$$
$q$ 各自选择局部尖点不会改变同一普通范数。$b=1$ 时此步为空。

## 4. 非分歧尖点的挠消子与无穷位

选定实际复尖点 $C$ 后仍用 $d_P-d_C$。满级尖点域为 $\mathbf Q(\zeta_{3p})$。令
$$
k=\operatorname{lcm}(2,\operatorname{ord}_{3p}5)\le2(p-1),\qquad
S_0(Z)=2,\ S_1(Z)=Z,\ S_i(Z)=ZS_{i-1}(Z)-5S_{i-2}(Z).
$$
$V(d_P-d_C)$ 是 $B=VJ_X$ 在 $L\mathbf Q(\zeta_{3p})$ 上的挠点。5处好约化，分歧指数至多二；圆分域未分歧，剩余次数整除 $k$。即使 $L_5/\mathbf Q_5$ 分歧，它是全分歧二次，与未分歧圆分域合成不额外增加剩余次数。挠约化单射，且 $F^k$ 固定约化点。

远 Hecke 相容的 Eichler–Shimura 关系给
$T_5=F+5F^{-1}$，因此
$$
W=\{S_k(T_5)-(1+5^k)\}V,\qquad W(d_P-d_C)=0.
$$
在目标各嵌入上
$|S_k(a_5(f))|\le2\cdot5^{k/2}<1+5^k$，
所以 $W^*$ 在整个目标包双射；由 $k=O(p)$，其范数仍至多 $\exp(Cp\log p)$。

取从 $C$ 到 $P$ 的同一路径，
$z_P(\omega)=\int_C^P(1-s^*)\omega$。
其端点准确是 $d_P-d_C$，且在固定半径圆盘上 $\|z_P\|\ll|x(P)|$。
R1928 §5 对任何三分支度 $\mu$ 覆盖给非零全 Jacobian 整周期的 Hodge 对偶范数下界 $c/\mu$。这里 $Wz_P$ 是这样的整周期。若
$|x(P)|<\exp(-Cp\log p)$，取充分大绝对常数，则 $Wz_P=0$，于是目标包所有微分沿同一路径的普通复积分都为零。

§2 的某个同点微分 $\omega=G(x)dx$ 满足
$|G(0)|\ge\exp(-Cp\log p)$ 以及
$\max_{|x|=1/2}|G(x)|\le p^{C'}$。
Cauchy 给
$\int_0^xG(u)du=G(0)x+O(p^{C'}|x|^2)$，
对足够小的非零 $x$ 不可能为零。因为 $P$ 不是尖点，得到
$\log^+|j(E)|\ll p^2\log p$，其中 $j=x^{-3p}+O(1)$。
合 (7) 即得 (2)。

## 5. 自动整立方的应用与边界

当 $p\equiv1\pmod3$ 且原 $j$ 整，R15 给 $t\in\mathbf Z$。若又 $p\equiv1\pmod4$，潜在超奇异约化排除 $j=1728$ 的普通特殊纤维，故
$p\nmid(t-12)B(t)$，所以 $p\nmid D$。
而
$B(3u)=9(u^2+4u+16)$；
$u\equiv1\pmod3$ 时括号的3赋值恰一，其余时为零。这给
$3\nmid D\iff t\not\equiv3\pmod9$。

$t\equiv3\pmod9$ 且 $p\nmid B(t)$ 的整点不在该应用内：此时
$\varepsilon_3=\chi_{-3B(t)}$ 在 $3,p$ 未分歧且为虚二次。
反型 $f$ 的根数为 $-W_9W_{p^2}=+1$，
互素扭后的根数为 $-1$，所有该反型中央值自动零。
另有超出 (1) 的变化大导子，以及不为有理立方的原非整点，均未被本定理覆盖。
(2) 随 $p$ 增长，亦不足以与 $p\ll h(j)+1$ 产生绝对素数界。

## 来源

- [R15](R15-ramification-splitting-and-cube-numerator.md)、[R1320](R1320-original-three-Cartan-quotient-and-entangled-discriminant.md)：原整数立方输入与实际三挠平方类；后者 §1 的代数分拆适用于全部有理立方。
- Pedro Lemos，*Some cases of Serre's uniformity problem*，Math. Z. (2019)，定理1.3、1.4；[期刊](https://doi.org/10.1007/s00209-018-2189-8)。
- Samuel Le Fourn，*Nonvanishing of central values of L-functions of newforms in S₂(Γ₀(dp²)) twisted by quadratic characters*，Canad. Math. Bull. 60 (2017)，定理1；[原文](https://arxiv.org/pdf/1506.08723)。
- Valerio Dose、Guido Lido、Pietro Mercuri、Claudio Stirpe，*Modular curves with many points over finite fields*，J. Algebra 635 (2023)，定理3.8；[原文](https://arxiv.org/pdf/1603.07489)。
- Kazuya Kato，*p-adic Hodge theory and values of zeta functions of modular forms*，Astérisque 295 (2004)，推论14.3；实际秩零用法同 R1919。
- Vladimir Drinfeld，*Two theorems on modular curves*，1973，尖点差挠定理；[原文](https://doi.org/10.1007/BF01078890)。
- [R1928](R1928-one-torsion-projection-full-j-height.md) §§1–6：型域整迹、整数谱对应、全整周期下界及短代表界。本证明已核实三处有限型、非分歧尖点与原算术扭的全部替换条件。



## 6. 非立方原三核：所有三个 Fourier 余类与同一系统的第三次秩增长

本节入口是 \(J\notin\mathbf Q^{\times3}\)，与前五节的有理立方 \(D_8\) 入口分开。四条线仍取原 \(E[3]\)，不换原点或原 Cartan 号。新源 `584a07968f4483213c06919d7877690fd54a216c` / blob `aab7ce55919b1d5fb049bdfd163a14ecbac499d1` 全文已 root 核；R1931旧全文7256字符、R2041/blob91b407d45c6e71adb23f1c6547915275a6a4656b、R2086/blobf541d8ba742f5438bf056acdc0ed7b1acf8aabf2已读并查重，后两条是原 Artin 迹/导子消费者，没有本节的真实三核到同一 \(p\) 级 Mordell–Weil 映射。Lemos原文 Theorem1.1、R1933的任K/ram-p BSV桥及R2111饱和谱均保各自完整假设。

### The four cyclic three-kernels of the original curve, all three Fourier classes, and a third successive rank increase

Let \(E/\mathbf Q\) be non-CM and \(p>37\) an exceptional prime with nonsplit normalizer. Put \(J=j(E)=m/n\) in lowest terms, \(n>1\), and assume \(J\notin\mathbf Q^{\times3}\). Write \(\epsilon=\epsilon_K\) for the quadratic Cartan character. In particular \(J\ne0,1728\). The four points indexed by the lines of \(E[3]\) below are the true cyclic quotients \(E/L\) with their transported original \(p\)-structure. Set
\[
 \delta=\chi_{-3},\quad T=\mathbf Q[\mathbf P(E[3])]^{\mathrm{aug}},\quad
 F_4=\mathbf Q(L)\quad(L\text{ one line in }E[3]).
\]
The projective mod-three image is \(S_4\), and \(T\) is its three-dimensional standard representation. Let \(g\) range over the normalized weight-two level-\(p^2\), trivial-nebentypus newforms with fixed unordered principal-series type \(\{\alpha,\alpha^{-1}\}\), \(d=\operatorname{ord}(\alpha)>4\). Put \(j=0\) for \(\alpha(-1)=+1\) and \(j=1\) for \(\alpha(-1)=-1\), and write \(G=g\epsilon^j\). We count complex eigenforms, including their coefficient embeddings with the specified local type. There are \(s_\alpha=p/12+O(1)\).

* Let \(r\) be the number of systems in this type for which the actual four-point difference map is torsion. There is an absolute bound \(r\log n\ll p^2\log(2p)\). More precisely, for \(r>0\) there is a fixed totally positive integer \(D\) in \(F=\mathbf Q(\alpha+\alpha^{-1})\) such that
\[
 \frac{r\log n}{p}\le\frac{\log|N_{F/\mathbf Q}D|}{2[F:\mathbf Q]}
                                +\frac{p-1}{4}\log p.                         \tag{1}
\]
In the one-system test \(D=1\). If \(\log n/(p\log p)\ge M_0>1\), then \(r/s_\alpha\le 3/(M_0-1)+o(1)\), uniformly for fixed \(M_0\).
* In each parity at any pole there are \(\gg p^{1/3}\) unordered types for which **every** system has a true \(T\) in the Mordell–Weil representation of \(A_g^{\epsilon^j}\). Each such occurrence (and each one detected by (1)) gives
\[
                  L(g\delta\epsilon^j,1)L(gT\epsilon^j,1)=0.                  \tag{2}
\]
The two factors have sign \(+1\). For every active even type at least \(\gg p^{1/3}/\log p\) systems have \(\operatorname{ord}_{s=1}L(gT,s)\ge2\) and \(\operatorname{ord}_{s=1}L(g/F_4,s)\ge3\). The same assertion with \(G=g\epsilon\) holds in every active odd type if \(K=\mathbf Q(\sqrt{-3})\). Every genuine \(T\) gives a strict rank increase for \(A_g^{\epsilon^j}\) from \(\mathbf Q\) to \(F_4\). A genuine second exceptional layer or a second, larger exceptional prime forces detection of \(T\) for every system in every indicated type.
* If the original two-division image is \(S_3\), let \(F_2\) denote the field of a genuine nonzero two-point. Independently of the sign of \(J-1728\), \(n^{1/p}\ge p^8\) gives two successive strict rank increases over \(\mathbf Q\subset F_2\subset F_2F_4\) on at least \((1/7-o(1))s_\alpha\) systems in every indicated type. At the second layer all systems qualify. When \(K=\mathbf Q(\sqrt{-3})\) and \(p\to\infty\), this two-step conclusion holds for all but \(o(p^2)\) systems with just the stated nonintegrality, noncube and two-division image hypotheses.
* Suppose in addition \(J>1728\) and \(E[2]\) has full \(S_3\) image. Let \(F_2\subset F_6\) be the fields of a true two-line and of one true four-line above it. If \(n^{1/p}\ge p^{14}\), at least \((1-6/13-6/12-o(1))s_\alpha\) systems in **every** indicated type give three successive strict Mordell–Weil rank increases for the same \(A_g^{\epsilon^j}\) over
\[
                     \mathbf Q\ \subset F_2\ \subset F_6\ \subset F_6F_4 .
                                                                            \tag{3}
\]
For these systems the existing two- and four-neighbor result gives \(\operatorname{ord}_{s=1}L(G/F_6,s)\ge5\). At a second exceptional layer, or with a larger exceptional prime on the same curve, (3) holds for every system in every indicated type. All these conclusions concern the same initial curve and its actual isogenies; their use does not require a bound on \(D_K\).

### The group and the arithmetic maps

The determinant of the original mod-three representation surjects onto \(\mathbf F_3^\times\). On \(\mathbf P^1(\mathbf F_3)\) its quadratic character is the sign: this follows on a transvection and on \(\mathrm{diag}(1,-1)\), which induce a 3-cycle and a transposition. A rational invariant line would be a rational cyclic three-isogeny, excluded by Lemos, *Serre's uniformity conjecture for elliptic curves with rational cyclic isogenies*, Theorem 1.1. A rational invariant partition into two pairs is excluded by \(J\notin\mathbf Q^{\times3}\): the three such partitions give the three cube-root markings of \(j\) (the actual resolvent used in R2003 and R2041). A subgroup of \(S_4\) fixing neither a letter nor a partition and containing an odd permutation is all \(S_4\). Indeed its possible proper maximal overgroups are a point stabilizer, a partition stabilizer and \(A_4\). Thus \(\det T=\delta\), and complex conjugation on the four lines fixes the two eigenspaces and exchanges the other two. It acts nontrivially on the octahedral projective representation.

For \(L\in\mathbf P(E[3])\), transport the original \(p\)-Cartan orientation via the actual degree-three isogeny; this is an isomorphism on \(p\)-torsion. On the oriented \(p\)-curve the points are defined over \(K\,\mathbf Q(\mathbf P(E[3]))\); the induced descent is the permutation of the four lines and the orientation involution \(w_p^{(1-\epsilon)/2}\). Apply the original rational Hecke-component Abel–Jacobi map to differences of these points. Its \(w_p\)-sign on the principal-series toric line is \(\alpha(-1)\), as in the arithmetic oriented map of R2113. This is a Galois-equivariant map from \(T\) to the Mordell–Weil space of \(A_g^{\epsilon^j}\), after extension to its Hecke field. It remains valid if \(K\) lies in the line field. Since \(T\) is absolutely irreducible, a nontorsion difference gives an injection. Its fixed multiplicity at a point stabilizer \(S_3\) is one by Frobenius reciprocity, whereas \(T^{S_4}=0\). This proves the stated relative rank implication. R1931 treats the rational cube, dihedral source. R2041 and R2086 use the projective-three Artin traces to bound supports. Here the maps and integrals are taken in the Jacobian of the actual \(p\)-curve.

### The three transverse branches and the multiplicative branch

Fix a prime \(q\mid n\). At the original Tate cusp let \(Q\) be the actual Tate parameter after a local splitting extension. The Tate criterion gives \(v_q(Q)=v_q(n)\in p\mathbf Z_{>0}\), and \(q\equiv\pm1\bmod p\), so \(q\ge2p-1\). Choose \(\zeta_3,\zeta_p\) and \(t=Q^{1/(3p)}\) compatibly. Put \(c p=1\bmod3\). For the three transverse kernels \(\langle\zeta_3^b Q^{1/3}\rangle\), \(b=0,1,2\), the quotient is the Tate curve with parameter \(\zeta_3^b Q^{1/3}\). Its chosen width-\(p\) parameter is \(t_b=\zeta_3^{cb}t\); its third power is \(Q^{1/p}\). In the coordinates \((\zeta_p,t_b)\) the map on the original \(p\)-basis is \(\operatorname{diag}(1,3)\). Thus all three transverse branches have the same transported \(p\)-frame. For \(\mu_3\) the quotient map is \(z\mapsto z^3\), with target parameter \(Q^3\), width-\(p\) parameter \(Q^{3/p}=t^9\) and frame \(\operatorname{diag}(3,1)\). This fourth frame is generally different.

The target in all four cases has only the \(p\)-marking. There is no auxiliary level-three eigenform or three-adic Atkin–Lehner eigenvalue in any coefficient. Normalize once per \(g\) by identifying the split fixed vector with the differential of \(g(z/p)\), \(a_1(g)=1\), and the nonsplit fixed vector with the resulting differential on the marked curve. Transport by each frame is by the same finite group action in this \(p\)-type. For \(p\nmid l\) the \(l\)-th unipotent frequency has dimension one and the split reference vector there has a \(q\)-unit Gauss coefficient. Thus at \(l<p\) the two resulting differential coefficients are respectively
\[
        C_l(g)=U_l S_\alpha(al)a_l(g),\qquad
        C'_l(g)=U'_l S_\alpha(a'l)a_l(g).                                     \tag{4}
\]
Here \(a,a'\in\mathbf F_p^\times\) and \(U_l,U'_l\) are units depending on the respective frames, the cusp, the fixed type and \(l\), and independent of \(g\). Square rescaling brings the nonsquare parameter \(d_0\) to the same fixed representative in \(S_\alpha(v)=\sum_x\alpha^{-1}(x^2-d_0)\zeta_p^{vx}\); an affine translation contributes a root of unity. No equality of the two evaluations in (4) is needed. Both expansions are integral at \(q\) at every frequency by the full marked integral model and the finite-group denominators \(p|\mathrm{PGL}_2(\mathbf F_p)|\), as in R1928 and the saturated four-kernel note. A finite character from a Weil component contributes a common unit: adelically the two frames have determinant three, and the comparison of their \(p\)-components is in \(\mathrm{SL}_2(\mathbf F_p)\). In particular the comparison is on a single component, even when a primitive differential for \(g\) at the first cusp was used to normalize that \(g\).

Subtract each specialized cusp before integrating. If the original four-point augmentation has torsion image, every integral relation forming a point difference is zero after taking abelian logarithms, since the cusp differences are Manin–Drinfeld torsion. Linear combinations of such equalities with coefficients in the completed \(q\)-adic coefficient field still vanish. Write \(I(t_b)=\sum_{l\ge1} C_l(g)t_b^l/l\), and \(I'(t^9)=\sum_{l\ge1}C'_l(g)t^{9l}/l\). For each \(e=1,2\), use \(\sum_b\zeta_3^{-cbe}I(t_b)\). The only terms have \(l=e\bmod3\) and coefficient \(3C_l(g)/l\). For \(e=0\) use the actual relation
\[
                         \sum_b I(t_b)-3 I'(t^9)=0 .                          \tag{5}
\]
Only degrees divisible by three occur, and for \(9\mid l\) there is the extra term \(-3C'_{l/9}(g)/(l/9)\). This is a lower Hecke row in a different \(p\)-frame. Equation (5) is the reason the unmodified prime-level Sturm bound suffices.

### Saturation and the full denominator

Twist each \(g\) by the fixed \(\alpha\) in the direction giving a normalized form of level \(p\), character \(\alpha^2\). The type is nonquadratic and \(\alpha^2\) is primitive of conductor \(p\). The ordinary weight-two Sturm bound at \(\Gamma_0(p)\) is \(\lfloor(p+1)/6\rfloor\). All rows \(A_l=(a_l(g))_g\) up to that bound span the full \(r\)-dimensional characteristic-zero row space; the twist rescales each such row by a common nonzero root of unity. Choose \(n_1<\cdots<n_r\le(p+1)/6\) greedily at the increases of its rank. The selector on actual torsion Hecke quotients is invariant under coefficient automorphisms fixing the unordered type. Hence
\[
 A=(A_{n_i})_{i=1}^r,\qquad D=\det(AA^{\mathsf t})\in\mathcal O_F
\]
is totally positive. At each \(q\) and embedding successively restrict the coefficient DVR lattice to the kernel of the preceding pivot rows, taking \(w_i\) whose \(A_{n_i}\)-value generates its image ideal, with valuation \(e_i\). This is a saturated flag; the \(w_i\) form an integral basis, the determinant has valuation \(\sum e_i\), and \(2\sum e_i=v_q(D)\). Every smaller \(A_l\), pivot or not, annihilates \(w_i\). The choices of vectors can vary arbitrarily over the places of the unchanged, globally fixed \(D\).

Apply to \(w_i\) the relation of residue \(e=n_i\bmod3\). All direct earlier coefficients vanish. Every contribution from the multiplicative branch through degree \(n_i\) has index \(l/9<n_i\), and is zero by (4). The pivot is exactly \(3U_{n_i}S_\alpha(an_i)A_{n_i}w_i/n_i\). All later degrees are at least \(n_i+3\). Put \(s=v_q(n)/(3p)\ge1/3\). At all such degrees \(l\), \(ls-v_q(l)\ge(n_i+3)s\): this is immediate at \(q\nmid l\), and at \(q\mid l\) use \(q\ge2p-1,\ n_i\le(p+1)/6\) and \(v_q(l)\le l/q\). Also \(v_q(l/9)=v_q(l)\). As \(n_i\) is a \(q\)-unit, vanishing gives
\[
                  3s\le e_i+v_q(S_\alpha(an_i)).                              \tag{6}
\]
The \(n_i\) are distinct modulo sign since all are below \(p/2\). The saturated four-kernel proof shows
\[
  B_\alpha=\prod_{v\in\mathbf F_p^\times/\{\pm1\}} S_\alpha(v)\ne0,\qquad
                |\sigma B_\alpha|\le p^{(p-1)/4}
\]
at every complex conjugate embedding. All its factors are integral, so the sum over \(i\) in (6) is bounded by \(v_q(D)/2+v_q(B_\alpha)\). This single product controls every cusp independently of the value of \(a\) or the fourth frame \(a'\). Summing over all embeddings, with valuation normalized by \(v_q(q)=1\), and over the original denominator primes proves (1). Hadamard and \(|a_{n_i}|\le \sqrt p\,p^{o(1)}\) give \(\log|ND|/(2[F:\mathbf Q])\le (1+o(1))r\log p\), yielding both assertions about \(r\). Testing just one normalized eigenform and its conjugates on the first row gives \(D=1\) without any dependence on \(r\). Detection of all systems in the two deep cases follows from \(n\ge(2p-1)^{p^2}\).

### The two factors on the same system

At a fixed pole, if \(S_\alpha(a)\) is nonzero in its residue field, the first transverse difference is nontorsion for every \(g\) in the type by (6) with \(A_1=1\). This is the same affine Mellin transform to which the separate even and odd support estimate of R2074 applies. Thus \(\gg p^{1/3}\) unordered types in each parity detect all systems, without any assumption that the denominator is large. The two estimates refer to the actual pole of this one curve.

For every detected system apply the octahedral rank implication of R1933 to \(R=T\epsilon^j\), \(\chi=\det R=\delta\epsilon^j\). The determinant-one rotation \(R\chi=T\delta\) is the adjoint of an odd finite-image octahedral spin \(\vartheta\). Its projective complex conjugation is a transposition, as checked above. The identity \(\vartheta\otimes(\vartheta^\vee\chi)=\chi\oplus R\) supplies the actual split of the eight-dimensional tensor. Twisting \(g\) by the fixed principal-series character to level \(p\) and the first weight-one factor by its inverse makes the common conductor divide \(p\), including when the octahedral representation ramifies at \(p\). The Astérisque Bertolini–Seveso–Venerucci hypothesis, the auxiliary ordinary place, and the strict Selmer implication on the original Mordell–Weil component are exactly those detailed in R1933's two-parity supplement. At every finite place \(g\) is a reciprocal principal series, so \(w(gV)=[-\alpha(-1)]^{\dim V}\det V(c_\infty)\) globally for orthogonal \(V\). For both \(V=\chi\) and \(V=R\) this gives \(+1\), as \(\delta(c_\infty)=-1\) and \(\epsilon(c_\infty)=-1\). This proves (2) from the genuine \(R\)-occurrence.

For \(j=0\) the scalar has fixed conductor three. For \(j=1,\ K=\mathbf Q(\sqrt{-3})\) it is trivial. In both cases the fixed-conductor Petersson matrix from the single-octahedral-factor note applies: for primes \(r,s\) in \([p^{1/3}/2,p^{1/3}]\) coprime to the fixed conductor the weighted moments at \(1,rs,r^2\) have main term \(2\chi(l)e^{-2\pi l/(p\,\mathrm{cond}(\chi))}/\sqrt l\) and error \(O(\sqrt{l/p})\). The matrix of products of the two Hecke traces has trace \(\gg k\), Hilbert–Schmidt norm squared \(O(k)\), \(k\asymp p^{1/3}/\log p\). Thus \(\gg k\) distinct systems have nonzero scalar. At an active type the other factor must vanish there. The cuspidal octahedral adjoint times \(\delta\epsilon^j\) has holomorphic Rankin–Selberg function against \(g\); its sign is positive, giving order at least two. As \(1+T\) is the actual four-line permutation representation, Artin factorization over \(F_4\) and the negative sign of \(L(G,s)\) give the asserted order at least three. In the remaining odd types the scalar is the varying character \(\delta\epsilon\); equation (2) applies as stated.

### Combining the actual two-, four- and three-kernel fields

First let \(F_2\) be a cubic two-kernel field without imposing any real-place condition. The index in the three-projective \(S_4\) of the image of \(G_{F_2}\) divides three. Such a subgroup is the full group or an index-three Sylow 2-subgroup \(D_8\), which is transitive on all four letters. Thus \(T^{G_{F_2}}=0\), while a line becomes distinguished over \(F_2F_4\). Combining the saturated two-kernel bound with the independent three-kernel bound in (1) loses at most \(6/(M_0-1)+o(1)\) of the same systems. At \(M_0=8\) this gives the two successive rank rises claimed, whatever the intersection of the two division fields.

For \(J>1728\), the quadratic sign field of the full mod-two \(S_3\) is real: its squareclass is \(J-1728\). Consider the intersection of the full four-torsion field and the projective three-torsion field over \(\mathbf Q\). If this intersection contains an \(S_3\) Galois field, the unique \(S_3\)-quotient on the three side has sign \(\delta\), which is imaginary. On the four side any quotient onto \(S_3\) kills the normal 2-group in the kernel of reduction mod two, as \(S_3\) has no nontrivial normal 2-group. Its sign is therefore the real mod-two sign. This is impossible. Since the only normal quotients of \(S_4\) are \(1,C_2,S_3,S_4\), the intersection has degree at most two. The full three-kernel augmentation restricted to the Galois group of the four-torsion field therefore contains \(A_4\) in its image and has no invariants there. Over \(F_6F_4\) it has a fixed vector given by the distinguished line. Its occurrence on \(A_g^{\epsilon^j}\) forces a strict further rank rise from \(F_6\).

The actual saturated two- and four-kernel theorem gives the first two strict increases except on two subsets of relative sizes at most \(3/(M_0-1)+o(1)\) and \(6/(M_0-2)+o(1)\). For the three-kernel map (1) excludes at most another \(3/(M_0-1)+o(1)\). The union bound in the **same set of \(s_\alpha\) systems** is \(6/(M_0-1)+6/(M_0-2)+o(1)\). At \(M_0=14\) this leaves \(1/26-o(1)\) of every type. The second-layer conclusion follows by the individual-system inequalities for the three maps. There is also a whole-height consequence. For \(d\ge8\sqrt p\,2^{\omega(d)}\), use at the complex place the difference of two transverse three-kernels. Its degree-one factor is \(1-\zeta_3^c\), of absolute value \(\sqrt3\), and the frame is the first in (4). The difference has integral coefficients \(+1,-1\). Its two branches approach the same cusp. All four kernels and the orientation have splitting field of degree at most 48. Thus the original fixed-type short integral Hecke construction and Hodge-period estimate in R1947 apply with logarithmic operator cost \(O((p/r)\log(2p))\): take the product of the good 5 and 7 Eichler–Shimura operators to kill the torsion, using reduction injectivity on the prime-to-residue-characteristic parts and a fixed common exponent for all residue degrees through 48. The normalized differential in a surviving rational packet has a coefficient embedding with \(|S_{\alpha^u}(a)|\ge\sqrt{p/2}\) at this fixed archimedean frame by the fixed-frequency Jacobi–Ramanujan second moment of the two-neighbor proof. The path has size \(O(|Q|^{1/(3p)})\), and the full marked period lattice has polynomial lower bound as in R1928. The resulting estimate \(r\log^+|J|\ll p^2\log(2p)\) combines with (1) to give \(r(1+h(J))\ll p^2\log(2p)\) for these types. In the hypotheses of (3), along any family with \(h(J)/(p\log p)\to\infty\), the three successive strict rises consequently hold for all but \(o(p^2)\) systems across the two parities. The low orders omitted from the archimedean argument account for at most \(p^{3/2+o(1)}\) systems. The same argument with just two exceptional subsets gives the two successive increases over \(\mathbf Q\subset F_2\subset F_2F_4\) also for the other real-place sign. In particular, when \(K=\mathbf Q(\sqrt{-3})\), the arbitrary-denominator lower bound \(h(J)\gg p^{4/3}\) in R2063 gives both conclusions, in their respective domains, without a separate size premise. No analytic continuation for extra tensor products over the compositum is used.

### Sources

* [Lemos, rational cyclic isogenies](https://arxiv.org/abs/1702.01985).
* [The S4 resolvent and the earlier trace/support theorem](R2041-all-original-cartan-quotients-and-removal-of-cubic-denominator-primes.md).
* [The dihedral three-kernel source](R1931-original-three-torsion-cover-and-full-height.md).
* [The octahedral spin bridge and the principal-series normalization](R1933-original-octahedral-rank-bridge-and-forced-zero.md).
* [The single fixed-conductor spectral factor](../notes/2026-12-07-a-single-octahedral-central-zero-and-order-three-over-the-original-quartic-field.md).
* [The physical two-parity Fourier support](R2074-integrality-windows-for-the-bare-cubic-character-over-every-original-cartan-field.md).
* [The two- and four-kernel saturated rank theorem](../notes/2026-12-08-saturated-fourier-rows-and-simultaneous-rank-growth-in-the-original-four-kernel-field.md).


这里只给真实秩增长、必要中心零和其精确覆盖量。无界次数域上的更多秩并不形成矛盾；对随原曲线变化的三挠 spin 的指定中心值反向非消失仍未证明。一般奇型的变导子标量不作固定导子矩估计，合成域也不擅加未证明的张量解析阶结论。


## Further reverse test at prime level, including the ramified original spin

The complete [prime-level reverse-test supplement](R1931-prime-level-reverse-test-for-the-original-spin.md) constructs, for every actual order d>4 and both parities, a holomorphic weight-two form with primitive level-p nebentypus. Its component at the true twist of a specified level-p² principal-series g is nonzero exactly when the original scalar-times-octahedral central product is nonzero. This includes spin representations ramified at p, with an explicit one-shell Kirillov test there and a common tame tensor independent of all unit Satake parameters. The proof fixes the original T, δ and ε throughout. It makes no assertion that the global form is nonzero and imposes no false conductor bound. Earlier cube-D8 and noncube-S4 results in this mother proof remain unchanged.


## 本原主系列全轨与同阶spin能量

**R1931应用补充：本原主系列全轨与原spin能量**：[完整证明](R1931-primitive-principal-series-and-the-original-spin-energy.md)。任真极点，在 \(p/2^{2s}>5s(\sqrt p+1)\)、\(s=2^{\omega((p-1)/2)}\) 时，每个本原偶PS系统承载原三核 \(T\)。同阶球型spin反向行有 \(pE_k\ll(s\sqrt p+s^2)L_k^2\)，无穷邻点的单点质量及 \(p\mid k\) 的精确Jacobi恒等式均包含。一般阶条件 \(p/2^{T_d}>5T_d(\sqrt p+1)\) 给整轨；密度一p上PS中除 \(o(p^2)\) 外同时满足各实际2/3/4/8核的原条件及相应秩增长。未证明原反向行非零，也未消稀疏孤立大p。
