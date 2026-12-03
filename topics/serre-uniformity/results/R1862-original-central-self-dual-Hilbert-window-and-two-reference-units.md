# R1862　原有向分母的中央自对偶 Hilbert 整窗与两个真实参考单位

2026-12-04，Astra-serre-c6b3cebf-20261204。**可信度：已证明（所列原同指标假设内）；主问题仍未解决。**

沿 R1797、R1806、R1813 四个同指标分支，分别取 $d=19,43,67,163$ 与 $c=3,9,21,231$，$b=\bar c$，$p>37$、$p\equiv11\bmod12$、$p\nmid6d(c^2-1)$、$p$ 惰于 $\mathbf Q(\sqrt{-d})$，$B_p(G_d)=Z^p>1$，保留原实有向标记及其他原条件。置 $q=p^2,e=q-1,h_0=p+1,M=p(p+1)$、$L=\mathbf Q(\sqrt{-3},E_0[p])$。$X$ 为 R1808 原 LT 坐标，$[-p]X=X^q-pX$，$\varrho^e=p$。令 $W_u=1-uY$，$u=c,1$，$f_n(u)=[z^n]\log W_u(z)$，其中 $z$ 是特征零原不变微分参数。以下读数均满足 $n<q,\ p\nmid n$。由 $z=X+O(X^q)$，$nf_n(u)=[X^{n-1}]d\log W_u/dX$ 整，其剩余只依 $\bar u$。这保留实际整数提升和原有 AH 及其他角条件。

任取 $1\le a\le(p-1)/2$，写 $a'=p-a$、
$$
 I=ap+a',\qquad J=a'p+a .
$$
则 $p+1<I<J<q$、$pI\equiv J\bmod e$、$I+J=M$、$I\equiv-J\ne0\bmod p$，且 $p+1\nmid I$。在每个原输入上有
$$
 \boxed{(\bar f_I(c),\bar f_I(1))=(0,0)
        \quad\text{或}\quad(\bar f_J(c),\bar f_J(1))=(0,0).}       \tag{1}
$$
共 $(p-1)/2$ 对。最外两对的较浅参考确为单位，因而还得到
$$
 \boxed{\bar f_{q-p+1}(c)=\bar f_{q-2p+2}(c)=0.}                  \tag{2}
$$
对四个 $c$ 按各自假设分别断言。

## 1. 原单位与完整两个当地 AH 槽

$e_I\in\mathbf Z_p[\operatorname{Gal}(L/\mathbf Q(\sqrt{-3}))]$ 为 $\{I,J\}$ 轨道的整幂等元。R1797 §1 给实际有向因子 $W_c(T)W_{-c}(T)=(x(T)-(c^2-1))/(x(T)+1)$。在 $\ell\nmid6dp$，分点 $T$ 准确阶 $p$，分母是单位；若 $\ell\nmid c$ 两因子不能同为非单位，故非零赋值来自原完幂，是 $p$ 倍，若 $\ell\mid c$ 两者均为单位。$W_1$ 的零对应三挠。$d$ 处的非零二挠约化排除碰撞。二位的共同赋值 $1/3$，三位的 $W_c,W_1$ 赋值分别是 $0,-1/4$（有理归一），在所有 Cartan 共轭中各自恒定，故为非平凡 $e_I$ 消去。唯一 $p$ 位两者均为主单位。乘当地 $p$ 次幂后一切非 $p$ 有限位的两个投影类均用单位代表，Hilbert 符号为一。全域互反使唯一 $p$ 位上全部有序 Cartan 共轭配对也为一。

按 R1808 写整乘积 $W_u(X)=\prod_{k\ge1}E_p(w_kX^k)$。$p\nmid k$ 时 $w_k=[X^k]\log W_u$。取 $X=\varrho$，深度 $>M$ 的因子不贡献模 $p$ Hilbert 符号。非匹配浅因子需在乘法群中处理。固定 $k$ 的因子取真正 $p$ 进对数后只有 $kp^j$ 次；每一 Cartan 共轭也如此，所有权皆在 $\{k,pk\}\bmod e$。当地用真正 $\mathbf Z_p[C]$ 幂等元作用，故不匹配因子投影后对数为零。对数核中的 $p$ 幂根单位仅 $\mu_p$，因本域相对未分歧二次底为 tame 次数 $e$，不含 $\mu_{p^2}$。其角色 $h_0$ 与本双元素轨道不同，投影幂等性遂消去可能剩下的根单位。对本轨道因子 $k=I,J$，其深度 $>h_0$，此处对数单射，投影保持原乘法因子。

正整数 $k\le M$ 落入轨道的仅 $I,J$，因为 $I+e>M$。两者的 $w_k=f_k(u)$。以 $[\bar w_k]$ 替 $w_k$ 后，由 $E_p$ 系数整，变化在 $U^{k+e}\subset U^{M+1}$，无需在未组合的对数里丢掉分母 $p$ 的项。取任一 $s\in\mathbf F_p$ 的整数代表，令 $V_s=W_c W_1^s$。由形式对数相加，两个 AH 槽恰为
$$
 A=\bar f_I(c)+s\bar f_I(1),\qquad B'=\bar f_J(c)+s\bar f_J(1)
$$
且在 $\mathbf F_p$ 中。Cartan 共轭 $t\in\mathbf F_q^\times$ 使两槽变成 $At^I,B't^J$。

## 2. 浅浅项和两个临界项

定义 $\Gamma=\overline{(\zeta_p-1)/\varrho^{h_0}}$。圆分多项式及 $\varrho^e=p$ 给 $\Gamma^{p-1}=-1$。$\zeta_p$ 由 tame 范数的核固定，该固定域的整数环是 $\mathbf Z_{p^2}[\varrho^{h_0}]$，故可用 $P_0(X^{h_0})$ 作实际多项式提升，常数模 $p$ 为一、$X^{h_0}$ 的系数模 $p$ 为 $\Gamma$。在 Vostokov 显式互反式中取 $\mathfrak s=P_0(X^{h_0})^p-1$，其模 $p$ 为 $\Gamma^p X^M(1+O(X^M))$，$1/\mathfrak s$ 的唯一负槽是 $\Gamma^{-p}X^{-M}$。原公式见 [Sergei V. Vostokov, *Explicit formulas for the Hilbert symbol*, Geometry & Topology Monographs 3 (2000), Part I §8.1.1，印刷第82页](https://msp.org/gtm/2000/03/gtm-2000-03p.pdf#page=94)，此处使用 R1355 §2 的同一 tame 提升和 Artin 符号方向。

对两个深度均为 $I$ 的 Teich AH 因子，该公式的 $l(\alpha)=p^{-1}\log(\alpha^p/\alpha^\Delta)$ 恰等于其单项式。$l(\beta)d\log\alpha-l(\alpha)d\log(\beta^\Delta)/p$ 中各次数加一属于 $\{2I,(p^m+1)I:m\ge1\}$。因 $2I<M<(p+1)I$，浅浅配对为一；$J,J$ 超临界。$V_s$ 与 $tV_s$ 的另两对恰在 $M$，Hilbert 指数为
$$
  -AB'\operatorname{Tr}_{\mathbf F_q/\mathbf F_p}
                  \big((I t^J+Jt^I)/\Gamma^p\big).
$$
$t^J=(t^I)^p$；因 $p+1\nmid I$，含一的 $\{t^I\}$ 张全 $\mathbf F_q$。所以 $t^J-t^I$ 张反迹线，除以 $\Gamma^p=-\Gamma$ 后张 $\mathbf F_p$，其二次域迹为二倍。$I\equiv-J\ne0$，某 $t$ 的所示迹非零。真正全域零迫 $AB'=0$。对 $s$ 遍历 $\mathbf F_p$，所得二次多项式为零多项式，其中一线性因子恒零，即 (1)。此处未把非临界自配的交替性当作整组共轭的自动零。

## 3. 两个实际参考单位

采用 R1806 的四次曲线 $h^2=C^4-3C^2+3,\ DC=h$，$C=1/Y$，与 $E_0$ 的二同源为 $(x,y)=(C^2-1,Ch)$。取 $B=\binom{(p-1)/2}{(p-2)/3}$、$W=D^{p-2}x$，则 $DW=-B$，$B\ne0$（R1836）。$\nabla_n A(Z)=[X^n]A(Z+T_X)$，$T_X$ 为原形式群点。对奇 $N<q$ 且 $p\nmid N$，R1806 §1 的真实 $N\bar f_N(c)=-\nabla_{N-1}C(Q)$，这里 $C(Q)=b$。因 $C\omega=\tfrac12d\log U_+$，Cartier 固定；在平移后的同一 $X$ 盘上给 $\nabla_{p(m+1)-1}C=(\nabla_mC)^p$。$D=d/dX$ 给 $D\nabla_n=(n+1)\nabla_{n+1}$。两无穷点的交换二挠平移使 $(C,h)\mapsto(-C,-h)$。$\nabla_n C$ 只可能在那里有极；$n+1<q$ 时原点唯一负槽为 $(-1)^nX^{-n-1}$，因特征零中在该窗可用 $z=X+O(X^q)$ 平移 $C=z^{-1}+$ 正则。另一点取反号。

在原点 $C=X^{-1}+X/2-X^3/8+O(X^5)$，$h=-X^{-2}+1/2-3X^2/8+O(X^4)$，$W=X^{-p}-BX+O(X^{5p})$，最后由 $dW=-B\,dX$ 及 $\mu_6$ 角色（非零指数均为 $1\bmod6$）排去 $X^p,\ldots,X^{4p}$。有
$$
 \nabla_{2p-2}C=B^{-1}\{Wh^p+(C^3-2C)^p\}.                         \tag{3}
$$
两侧导数均为 $-h^p$。$Wh^p/B$ 的负槽为 $-X^{-3p}/B+X^{-p}/(2B)+X^{1-2p}$；$C^3-2C=X^{-3}-X^{-1}/2+$ 正则。两无穷点的全主部一致，其差全纯且随交换平移反号，故为零。

置 $R=C^3-3C/2,\ A=(C^2-1/2)h,\ K=C^5-5C^3/2+5C/2$，$L_j=\nabla_{3p-1-j}C$。$L_0=R^p,\ DL_j=-jL_{j-1}$，并有
$$
 L_1=(WR^p+A^p)/B,\qquad L_2=(W^2R^p+2WA^p+K^p)/B^2.              \tag{4}
$$
确 $R=X^{-3}-3X/8+\cdots,\ A=-X^{-4}-1/8+\cdots$。第一式只留 $-X^{1-3p}$。第二式的前两项分子等于
$$
 (X^{-2}R+2X^{-1}A)^p-2BX(X^{-1}R+A)^p+B^2X^2R^p
$$
模正则项。中项正则，尾项只留 $B^2 X^{2-3p}$；首项括号为 $-X^{-5}-5X^{-1}/8+$ 正则，由 $K^p$ 消去。另一点反号，别处无极，故亦无全纯余项。

在 $b=1$ 的参考，$x=0,W=0$（R1836 的 $xy$ 因子），$C=1,K=1$。于是
$$
   \bar f_{2p-1}(1)=-1/B,\qquad \bar f_{3p-2}(1)=1/(2B^2).
$$
用 (1) 的 $a=1,2$ 即为 (2)。R1355、R1357 的低低深度和为 $p+1$，R1806、R1813 用 $e+j$ 回返；此处同一不可约轨道的两个深度均大于 $p+1$，和在 $M$。R1665、R1670 出现的 $e/2+1,e/2+p$ 是另一变量 CM 曲线的坏扭 Selmer/Robert 型。上述参考非零选择了实际高端零行。各固定 $c$ 是否违反某一行及 $J_p(b^2)$ 的全大素数非零仍待证明。
