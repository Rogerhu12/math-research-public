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

