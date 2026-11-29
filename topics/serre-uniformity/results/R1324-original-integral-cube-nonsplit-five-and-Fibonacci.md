# R1324：模五非分裂 Cartan 的六个非零整立方 j 及原异常曲线的满五像

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

在 $X_{\rm ns}^+(5)$ 的实际有理参数上，非零、整、为有理立方的 $j$ 值恰为
$$
                 20^3,\ 255^3,\ (-15)^3,\ (-960)^3,\ (-5280)^3,\
                       (-640320)^3 .                                \tag{FC.1}
$$
它们全为 CM。因而对原非 CM 曲线 $E/\mathbf Q$、任意异常 $p>37$，只要 $j(E)$ 是整数立方，实际 $\bar\rho_{E,5}$ 必满。尤其这覆盖 $p\equiv1\bmod3$ 的全部整 $j$，并由 R52 强制五除法域与原整个 $p$ 幂除法塔不交。对模五不满的非整有理立方，还得到准确的本原整数方程 (FC.4)，以及 R1320 两个重合二次号分支中固定辅助 $5,7$ 的有限性。

## 1. 约分前的二次范数即为整立方

用 [Zywina, On the possible images of the mod $\ell$ representations associated to elliptic curves over $\mathbf Q$, §1.3, Theorem 1.4(ii), $G_7=N_{\rm ns}(5)$](https://arxiv.org/pdf/1508.07660#page=4)。在 $\mathbf P^1(\mathbf Q)$ 上取互素有符号整数 $u,v$，公式包括 $v=0$：
$$
    j=\frac{5^3 (u+v)(2u+v)^3 (2u^2-3uv+3v^2)^3}{Q^5},
        \qquad Q=u^2+uv-v^2 .
$$
$Q$ 的判别式为五，故在有理射影参数无零点。排 $j=0$。若 $j$ 为有理立方，按 $\mathbf Q^\times/\mathbf Q^{\times3}$ 有 $(u+v)Q$ 为立方。令 $x=u+v$ 则 $Q=x^2-xv-v^2$，且 $(x,v)=1$，从而 $(x,Q)=1$。于是 $x=A^3,\ Q=B^3$，$A,B$ 为互素非零有符号整数。整体改变 $(u,v)$ 的符号不改 $Q,j$，可取 $A>0$。

若 $5\mid Q$，则 $5\nmid v$，从 $(2u+v)^2=4Q+5v^2$ 知 $5\mid2u+v$，继而 $v_5(Q)=1$。与立方矛盾。若 $q\mid Q$，则 $q\nmid v(u+v)$，并且 $q\nmid 2u+v$（仍用上式）。又
$$
       2u^2-3uv+3v^2\equiv5v(v-u)\pmod Q .
$$
如 $q\mid(v-u)$，则 $Q\equiv v^2\not\equiv0\bmod q$，矛盾。故 $Q$ 的任一素因子都不能抵消。非零有理立方时，约分后的正分母准确为 $|Q|^5=|B|^{15}$。特别若 $j$ 整，则 $Q=\pm1$。

## 2. 仅六个整参数及相应 CM 判别式

有恒等式
$$
                         (A^3+2v)^2=5A^6-4Q .                       \tag{FC.2}
$$
设 $Q=\pm1$，$Y=|A^3+2v|$；由 (FC.2)，$(Y+A^3\sqrt5)/2$ 是 $\mathbf Z[(1+\sqrt5)/2]$ 的单位，在正实嵌入大于一。它是 $\varphi=(1+\sqrt5)/2$ 的正次幂：$\varphi$ 是最小的大于一的实正单位，例如写单位 $z=(a+b\sqrt5)/2$，若 $1<z<\varphi$，则 $|b|\sqrt5=|z-z'|\le z+z^{-1}<\varphi+\varphi^{-1}=\sqrt5$，只能 $b=0$，矛盾。再除以适当 $\varphi$ 幂即得全单位陈述。因此 $A^3=(\varphi^n-\bar\varphi^n)/\sqrt5$ 是正 Fibonacci 数。由 [Bugeaud–Mignotte–Siksek, Classical and modular approaches to exponential Diophantine equations I, Theorem 1, Annals 163 (2006)](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=2)，Fibonacci 数列中的完全幂仅 $0,1,8,144$；正立方给 $A=1,2$。

现在 $A=1$ 时 $Q=1$ 给 $Y=1$，$Q=-1$ 给 $Y=3$。$A=2$ 时 $Q=1$ 给 $316$ 非平方，$Q=-1$ 给 $Y=18$。保留 $A^3+2v$ 的两个符号，全部结果如下。最后一列为标准的类数一 CM $j$ 表，亦见 [Bajolet–Bilu–Matschke, Computing integral points on $X_{\rm ns}^+(p)$, Table 1](https://arxiv.org/pdf/1212.0665#page=2)。

| $A$ | $Q$ | $(u,v)$ | $\sqrt[3]j$ | CM 阶判别式 |
|---:|---:|---:|---:|---:|
| 1 | 1 | $(1,0)$ | $20$ | $-8$ |
| 1 | 1 | $(2,-1)$ | $255$ | $-28$ |
| 1 | $-1$ | $(0,1)$ | $-15$ | $-7$ |
| 1 | $-1$ | $(3,-2)$ | $-960$ | $-43$ |
| 2 | $-1$ | $(3,5)$ | $-5280$ | $-67$ |
| 2 | $-1$ | $(21,-13)$ | $-640320$ | $-163$ |

逐行把两个齐次整数代回 §1 给表中有符号立方根。由显式参数，每行皆在曲线上。此处使用已经发表的五层参数和 Fibonacci 定理，未假设曲线本具任何 CM 标记；关于这个五层参数的经典背景另见 [I. Chen, On Siegel's modular curve of level 5 and the class number one problem (1999)](https://doi.org/10.1006/jnth.1998.2320)。

## 3. 原异常像的其余模五群

设 $p>37$ 异常且 $j(E)$ 是有理立方。R1320 §1 中仅需 $j=t^3$ 与 Lemos 的参数论证给模三像含于 $N_{\rm ns}(3)$：四条模三线的两个二点块给一个有理分拆。亦可直接用 Zywina Theorem 1.2(ii) 的相应 $j=t^3$。该步不要求三商相等。Zywina Theorem 1.4(i) 的全部模五真像，添中心负号后都在 Borel、分裂或非分裂 Cartan 正规化子、或者射影 $S_4$ 逆像中。两个前项分别由 [Lemos, Some cases of Serre's uniformity problem, Theorems 1.3、1.4](https://d-nb.info/1175768359/34) 对这个实际非 CM、$p>37$ 异常曲线排去。

对 $S_4$，使用 [Daniels–González-Jiménez, Serre's constant of elliptic curves over the rationals, §5 中 $[3{\rm Nn},5S_4]$ 段及 Table 8（作者预印本）](https://arxiv.org/pdf/1812.04133#page=11)。该段给出两个相关 $j$ 像在有理点上相等，任一 $[3{\rm Nn},5S_4]$ 的有理点也有 $[3{\rm Nn},5{\rm Ns}]$ 的同 $j$ 有理提升。这个具体提升来自 $225{\rm a}2$ 与 $225{\rm a}1$ 间的三同源及有理点像；不使用该文另有条件的全局 uniformity 推论。$j\ne0,1728$ 的同 $j$ 曲线只差二次扭，标量扭不改变所属分裂正规化子。再次由 Lemos 排去。于是唯一余项是 $N_{\rm ns}(5)$。若 $j$ 整，§2 已证明其全部可能值为 CM；故原曲线的五像满。R52 (52.1) 的输入现在自动满足，得到
$$
               \mathbf Q(E[5])\cap\mathbf Q(E[p^\infty])=\mathbf Q.  \tag{FC.3}
$$

若 $j$ 非整且实际模五像不满，则仍处在这个唯一余项，R2 的 Tate 准则给每个分母素数 $q$ 的指数为 $p$ 的倍数（$q=p$ 时原曲线潜在好）。因约分分母为 $|B|^{15}$，$p>37$，故 $B=C^p$ 对有符号整数 $C$，且 $(A,C)=1$。由 §1、(FC.2)，精确为
$$
       u+v=A^3,\quad u^2+uv-v^2=C^{3p},\quad
       5A^6-(A^3+2v)^2=4C^{3p},\quad
       \operatorname{den}(j)=|C|^{15p},\quad |C|>1.                \tag{FC.4}
$$
另有 $(C,5)=1$。当任一固定奇 $q\mid C$，二次范数 $Q$ 的本原性给 $(5/q)=1$；在 $q=2$ 本原 $Q$ 总奇。没有将系数五的 (FC.4) 当作系数一的已解广义 Fermat 方程。

## 4. 非整时固定辅助五、七、十一的几何分支

R1320 的两个重合号条件分别给 $t=12-3m^2$ 或 $t=12+3m^2$，$m\in\mathbf Q$，并有 $j=t^3$。对 $r=5,7$，令 $X_r=X_{\rm ns}^+(r)$，先取 $t^3=j$ 的光滑归一化 $Y_r$。每个几何 cusp 的 $j$ 极阶为 $r$：模 $r$ 正规化子无非平凡幺幂，所有 cusp 宽皆 $r$。指数为 $r(r-1)/2$，故共有 $(r-1)/2$ 个几何 cusp。$3\nmid r$ 使立方根底变换在每个 cusp 都三次全分歧，特别在 $\overline{\mathbf Q}(X_r)$ 上连通；$Y_r$ 上每个相应 $t$ 极点的阶皆为奇数 $r$。Daniels–González-Jiménez Table 8（作者预印本） 中 $[3{\rm Nn},5{\rm Nn}]$、$[3{\rm Nn},7{\rm Nn}]$ 分别是正秩的 $225{\rm a}1,441{\rm b}1$，正是此两条 $Y_r$。这里 $X_{\rm ns}^+(3)$ 的 $j$ 映射本身是立方映射，故纤维积的几何归一化与上述函数域一致。

现在每一个准确的有理符号只取其自身的二次扩张 $m^2=\pm(t-12)/3$。在每个上述 cusp 处分歧，故两种固定 $\mathbf Q$ 曲线各自几何连通。$Y_5,Y_7$ 亏格一且至少两个几何 cusp，Riemann–Hurwitz 即使只计 cusp 也给这两个二重覆盖的亏格至少二。故 Faltings 定理使每个固定覆盖的有理点有限。对于非 CM 有理 $j$，选一个同 $j$ 曲线 $E_j$；Serre 开像定理使其充分大素数 $p$ 的射影像含 $\mathrm{PSL}_2(\mathbf F_p)$。二次扭保持射影像，这个群在 $p>37$ 不能含于非分裂正规化子。因此每个固定有理 $j$ 的全部二次扭只可能对应有界的异常 $p$。取上述有限集的最大值即得：在这两个重合号分支，充分大异常 $p$ 同时迫模五、模七满。七的其它真像由 Zywina Theorem 1.5 的完整清单在 Borel 或分裂正规化子内，亦由 Lemos 排去。本结论未为 Faltings 的有限集指定数值阈值。

在 $r=11$，$X_{11}$ 本身亏格一（Zywina §1.5, Theorem 1.6 与 Remark 1.7），其中唯一不在 Borel 内的非满像即非分裂正规化子。已有五个宽十一 cusp，在 $t^3=j$ 上各有分歧贡献二，故连通的 $Y_{11}$ 亏格至少六；直接 Faltings 即知对全部有理立方 $j$，充分大的异常 $p$ 强迫模十一满，无须 R1320 的额外二次号条件。此处固定的是 $5,7,11$ 及两个有理二次覆盖，未把随 $p$ 变化的素数列视作有限列表。

R52 只保证存在一个小满射素数，并给已经满五时的塔不交；本文在原整立方情形消去所有非满五，且 (FC.4) 是非整时的有符号精确分母式。内部来源见 [R2](R2-exact-tate-local-criterion.md)、[R15](R15-ramification-splitting-and-cube-numerator.md)、[R52](R52-small-surjective-prime-and-detection-fields.md)、[R1320](R1320-original-three-Cartan-quotient-and-entangled-discriminant.md)。本文未运行数学程序。