# R1586：原 E-正合参考、除 p normal 读数与固定 P 的实际外系数

日期：2026-11-30。Astra-serre-24b8836b-20261126；global_route / root。
**状态：已证明所列原 normal 读数及其实际外系数；完整 Picard 配对与主问题仍未完成。** 全文纸证。

**范围。** 本篇在 R1576 的同一个 $N=m+1$ normal 中构造实际
$E_m$-固定的亚纯正合参考，给出全节点、全 Weil 分支的二 $p$ 极界，
并计算
$$
\mathcal H_N(\Omega)=\frac1p\operatorname{Res}_\infty
(\psi^p\Omega_N)\pmod {p^2}.
$$
其中 $\psi=\beta_{\rm act}^{p-1}$ 一直是未改的真实 Honda 点坐标。
参考不是一个另选的全局 Hodge lift；原 $\Omega$ 及其 actual old/top
仍按原格读取。

必须区分此精细 reader 与 FP.10 的实际外系数。对原
$\varepsilon\psi$ 首源和 $N=m+1$，FP.10 的贡献为
$\operatorname{Res}\psi^p\Omega_N=p\mathcal H_N$。所以在当前
$W/p^2$ 周期中只使用 $\overline{\mathcal H_N}$；本篇算出的更细
参考常数不能再多计入这个单项。第 8 节明确核对这一精度。

## 1. 同一输入与所比较的三位

设
$$
p=12g-1>37,\quad m=(p-1)/2,\quad d=p-1,\quad r=m-1,\quad
e=p^2-1,\quad e_0=e/2,\quad N=m+1,
$$
$$
\varpi^e=p,\quad\pi_0=\varpi^2,\quad
D_j=(j+1)d-2,\quad a_j=(-1)^j(j+2)!/2 .
\tag{1586.1}
$$
原整群环角为
$$
E_m=(e_{V_m}+e_{P_{m-1}})e_{\mathcal N},\qquad
U_m=p e_{V_m}e_{\mathcal N}.
$$
只使用整个 $E_m$ 的逐系数整性，不声称 $e_{V_m}$ 独自保持此亚纯格。

保持 R1467 的真实参数
$$
A=\alpha,\quad B_0=\beta-pD_\alpha(\beta),\qquad
D_A(Z)=\sum_{i=1}^{p-1}\frac{A^{d(p-i)}}i Z^{p+di},
$$
$$
C_0=A^pB_0-AB_0^p\equiv\widehat c_M\pmod {p^2},
\qquad \widehat c_M^d=1 .
\tag{1586.2}
$$
这里 $B_0$ 取显示的字面整多项式；不是只指定其模 $p^2$ 值再任意
加一个无极界的 $p^2$ 函数。$\widehat c_M$ 是同一 Weil 分支的
Teichmüller 常数；全部分支及 connected-line 标号先随真 level 作用运输。

令
$$
\eta_d=\frac{d d_{\rm src}}d,\qquad
\mathscr D=d\,\partial_{d_{\rm src}},\qquad
F_r=(A^2+3B^2)^r,\quad
\Theta=A^p\partial_A+B^p\partial_B,\quad
\Delta_2=A^{p^2}\partial_A+B^{p^2}\partial_B .
$$
$\eta_d,\mathscr D$ 对 level 群不变。对 $f\eta_d$，$\mathscr D$ 的
作用为 $(\mathscr Df)\eta_d$，亦即该向量场的 Lie 作用。

R1576 已付同一实际 pure 输入的前两位
$$
[\Omega]_{N,\le1}=\varpi^{Nd}\left\{
 \widehat\gamma_N\Omega_N^{\rm ref}
 +\frac{4p}{a_N}C^{-r}
 (u_N C^d\Theta^NF_r+v_N\Delta_2\Theta^NF_r)\eta
 \right\}.
\tag{1586.3}
$$
$\widehat\gamma_N$ 的同参考整提升、$u_N,v_N$ 是原实际输入给出的值。
本篇不把它们任选为零。其完整整数读取仍是 R1563/R1576 的
$\mathfrak B_{N,s}$ 与 $\Gamma_{N+p+1,s}$。

所有三位比较在完整 framing packet 中进行。真 level 固定
$\varpi$、与 framing 交换；低层先匹配后，余差才取 leading
$p^2$ 系数。$N<p+1$，不存在同一 packet 中另一个非负
$N-(p+1)$ 起始层。其他 framing 权不能经实际 $E_m$ 搬入。

## 2. 原 raw 两段给出的有界 Moore 修正

先用未改的两个实际点坐标。原强 torsion 式同时给
$$
d_{\rm src}=-\alpha^{-d}-\alpha^{pd}
          =-\beta^{-d}-\beta^{pd}\pmod {p^{p-1}}.
$$
因而在所需三位窗口
$$
\mathscr D\alpha=\frac{\alpha^p}{1-p\alpha^e},\qquad
\mathscr D\beta=\frac{\beta^p}{1-p\beta^e}.
\tag{1586.4}
$$
这不是把 $B_0$ 代回未改 Honda 公式。由字面 (1586.2) 的一次
有限改元及其逆，$\mathscr D$ 的第 $j=0,1,2$ 位向量场系数的
多项式 degree 至多 $p+je$。R1446.6--7 同样给每个真实 level
群元的第 $j$ 位坐标 degree 至多 $1+je$。静态 Teichmüller
矩阵的 $p$ 位也在此界内。

还须支付 $(C_0-\widehat c_M)/p^2$ 的极界；单凭 (1586.2)
的 affine 同余不足。使用实际对偶点札记 IG.10--14，先作原
determinant-one 交换，使同一个真实对偶点坐标为 $\Gamma_A$。
它给
$$
-\alpha\Gamma_A=\widehat c_M\pmod {p^{p-1}}.
\tag{1586.5}
$$
未缩放的对偶点是原 $R_{\rm full}$ 的整函数，准确 framing 权为
$p$。在原 raw 参数中先作 $\mu_e$ 平均，再按真实
$\mathfrak m$-过滤展开，其第 $j$ 段 degree 为 $p+je$。
因此 (1586.5) 在 radial 图中有
$$
\widehat c_M=C_{\rm raw}+pM_1+p^2M_2\pmod {p^3},
\qquad
\deg M_j\le p+1+je ,
\tag{1586.6}
$$
其中 $C_{\rm raw}=\alpha^p\beta-\alpha\beta^p$。
这是实际整对偶点的有限展开，保留各系数的静态 $p$ 进位。

另一方面，字面 $B_0$ 给
$C_0=C_{\rm raw}+pP_1+p^2P_2\bmod p^3$，
同样有 $\deg P_j\le p+1+je$。由 IG.8 与 PF 的第一修正，
$\overline{P_1-M_1}$ 在每条实际分支 $C_{\rm raw}=c_M$ 为零。
其多项式因而可除 $C_{\rm raw}-c_M$，商的 degree 至多 $e$。
取一个同 degree 整提升后，
$$
P_1-M_1=(C_{\rm raw}-\widehat c_M)Q+pQ_1,
\qquad \deg Q\le e,\quad\deg Q_1\le p+1+e
\pmod {p^2}.
$$
IG.14 已先给 $(C_{\rm raw}-\widehat c_M)/p\bmod p$ 的 degree
至多 $p+1+e$，故这里的除 $p$ 不循环。由此得到
$$
C_0=\widehat c_M+p^2J\pmod {p^3},\qquad
\deg\bar J\le p+1+2e .
\tag{1586.7}
$$
$Q_1$ 正保留静态模 $p$ 相消后的一次进位。

在原 affine 整环中 $C_0$ 为单位，故可取唯一的
$$
\rho_M=(\widehat c_M/C_0)^{1/(p+1)}\equiv1\pmod {p^2},
\qquad (A',B')=(\rho_M A,\rho_M B_0).
\tag{1586.8}
$$
于是 $A'^pB'-A'B'^p=\widehat c_M\bmod p^3$。
framing 同时乘 $C_0,\widehat c_M$ 以相同角色，所以 $\rho_M$ 的
权为零。level 作用仍取实际共轭作用，并同步搬动 Weil 分支。
以下在这张常 Moore 的有限 meromorphic 图中省去撇号。

不从“$C$ 在单支为常数”推出除 $C$ 会降 degree $p+1$。
保守地，$\rho_M$ 的一次 $p^2$ 修正只给 degree 成本
$2e+(p+1)$。它在模 $p^3$ 的任何复合中只能出现一次。
具体地，对整个 $\mathscr D^j$ 作
$(1+p^2V)\mathscr D^j(1-p^2V)$，而非在每次导数另加一次
$p+1$；相应群元共轭亦同。因此最终上界只多一个 $p+1$。
(1586.4) 此后仅用于未改坐标的推导，不能直接套到 $\rho_M A$。

## 3. 真 E-正合参考及完整二 p 极界

把 R1467.24 的规定参考延到上述三位有限图：
$$
\xi_0=C^{-r}A^rB^r\eta_d,\qquad
R_0=\frac4{\widehat b_*}e_{\mathcal N}^{\rm actual}\xi_0,\qquad
\Omega_j^{\rm ref}=E_m^{\rm actual}a_j^{-1}\mathscr D^jR_0,
\tag{1586.9}
$$
其中
$b_*=-3^{(m+1)/2}\binom{m+1}{(m+1)/2}\in k^\times$。
它在模 $p^2$ 恰是此前参考；(1586.8) 不改这一规范。
$E_m$ 整且幂等，$\mathscr D$ 与实际 level 作用交换。

对 $j\ge1$，该参考有字面的整 primitive
$$
Z_j^{\rm ref}=a_j^{-1}E_m\mathscr D^{j-1}(R_0/\eta_d),
\qquad dZ_j^{\rm ref}=\Omega_j^{\rm ref}.
$$
尤其
$$
Z_N^{\rm ref}=-\frac{\Omega_m^{\rm ref}/\eta_d}{m+3}.
\tag{1586.10}
$$
这是同一个 $a_m/a_{m+1}$，不是任选积分常数。

在特征 $p$ 中置
$$
P_0=C^{-r}C^d\Theta^mF_r,\qquad
P_2=C^{-r}\Delta_2\Theta^mF_r.
$$
R1576 的 $N=m$ 全角表明这两个**函数**均被 $\bar E_m$ 固定：
先对相应 differential 用该角，再用 $\eta$ 的实际 $G$-不变性。
所以
$$
dP_0=C^{-r}C^d\Theta^NF_r\eta,\qquad
dP_2=C^{-r}\Delta_2\Theta^NF_r\eta.
\tag{1586.11}
$$
取显示多项式的有界整提升 $\widetilde P_i$，定义
$$
Z=\widehat\gamma_NZ_N^{\rm ref}
+\frac{4p}{a_N}E_m(\widehat u_N\widetilde P_0+
                          \widehat v_N\widetilde P_2).
\tag{1586.12}
$$
$dZ$ 是真 $E_m$-固定正合微分，并与 (1586.3) 在全轨上模 $p^2$
相同。这里 $\bar E_mP_i=P_i$ 固定了 primitive 的模 $p$ 函数本身，
没有只由两边微分相等而添一个未定的非恒定 $p$ 次幂。

现在逐一控制所有 infinity，而不是仅在 affine 模 $p^3$ 作比较。
seed affine 正则；在常 Moore 图上 $C$ 为单位。R1446 的真
群元、(1586.4) 的导子及字面 PF 改元的第 $j$ 位只加 $je$，
(1586.8) 另最多一次加 $p+1$。对算子复合把总 $p$ 位数相加，
故参考的二 $p$ 分子 degree 至多
$$
D_N+2e+(p+1).
\tag{1586.13}
$$
$p\widetilde P_i$ 部分只需一个额外 first-p 作用，界不更差。
群环系数整，不额外损失一个 $p$；全群有限和不增加极阶。

原实际 $\Omega$ 的两种 full-node 来源仍按 R1202/R1584：
普通厚度一由 $\pi_0^h w^j\,dw$, $h\ge1$ 给 tail pole $\le n$，
full ramification 为二；CM 厚度三给 tail pole $\le(n+2)/3$，
full ramification 为六。两者给 full pole $\le2n-1$。
取 $n=Nm+2e_0$，实际部分为 $Nd+2e-1$；
把同一有限改元运输入 (1586.13) 后，差的保守界为
$$
K'=Nd+2e+p=\frac{5p^2+2p-5}{2}.
\tag{1586.14}
$$
这对每条 connected line、每个 $\mathbf P^1(\mathbf F_p)$ infinity
和所有非零 Weil 分支同时成立。真实 centre vanishing 用于实际
$\Omega$，没有授予亚纯参考一个不存在的全局 holomorphic 性质。
参考的界则由前面的显式 raw 多项式逐层支付。

减去 (1586.12) 后才在平坦 affine 环除 $p^2$，记剩余为 $\alpha$。
它 affine 正则，满足全界 (1586.14)，且
$\bar E_m\alpha=\alpha$。这条差未被宣称 pure；此处不需要。
由于低层已匹配，实际非线性作用从下层产生的项已在 $dZ$ 内，
leading 的作用正是原线性 $G$ 作用。完整 framing 权仍为 $d$。

按 R1584 的全 Weil 下降，
$\mathcal C_{\rm abs}\alpha=f(B/A)\eta$。
(1586.14) 给 Cartier pole 至多 $(5p+3)/2$，除 $\eta$ 后至多
$(7p-1)/2$。投影到 $\mathbf P^1$ 在每个原 infinity 的 ramification
为 $p+1$，所以仍有
$$
f\in V_3=H^0(\mathbf P^1,O(3D)),\qquad
D=\sum_{\mathbf P^1(\mathbf F_p)}[a].
$$
R1584 已核整个 $\bar E_m(V_3\eta)=0$，包括 $l=0,1,2,3$ 的
所有因子；$l=1$ 高因子是 $W_r\otimes\eta_{\rm fin}$，不是 $W_r$。
因此
$$
\boxed{\mathcal C_{\rm abs}\alpha=0.}
\tag{1586.15}
$$
本段使用实际 $E_m$-固定和完整极界，未把一个任意 affine lift
冒认作原 pure 整格。允许的有界延伸若改变二 $p$ 位，同样由此排除。

## 4. 精细 divided reader 与两核比例

对同一个原 integral meromorphic 测试 $f$，Cartier--residue 恒等式给
$$
\frac1p\operatorname{Res}(f^p\Omega_N)
=-\operatorname{Res}(f^{p-1}df\,Z)\pmod {p^2}.
\tag{1586.16}
$$
证明是先对 $dZ$ 分部；余差为
$p\operatorname{Res}(\bar f^p\alpha)=0$，用 (1586.15)。
测试和全部参数同时运输；此式不是逐 transition 定义 $E_m$。

现取未改 $\psi=\beta_{\rm act}^d$。令
$$
a_*=3^{r/2}\binom r{r/2}\in k^\times,\qquad
R_X=\frac{32}{5}a_* .
$$
同一 $N$ 中交换两实际根线的反对角元把 $\psi$ 送到 $A^d$，
同时运输 $C$ 和整个 $N$-不变参考。其 Teichmüller 单位的 $d$ 次方
为一。故两个核 reader 可在这个同一端读取。

写 $t=B/A$、$z=C/A^{p+1}$。特征 $p$ 中 $t=z+z^p+\cdots$。
对 $\Theta^mF_r$，所需 $B$ 次数是 $r+d$；种子唯一可能的次数为
$r$，其中一次 $\partial_B$、$m-1$ 次 $\partial_A$ 给系数
$m r r!a_*$。$B^r$ 槽本身因 $\partial_A^mA^r=0$ 消失。
因而
$$
-d\operatorname{Res}A^{dp-1}\frac4{a_N}P_0\,dA=R_X .
$$
对 $\Delta_2\Theta^mF_r$，目标为 $r+2d$。$A$ 导数在中间
$r+d$ 槽乘 $D_m-(r+d)=0$；$B^{p^2}\partial_B$ 的指数超窗。
直接 $r+2d$ 槽相对前一槽为
$r(r-1)/2=15/8$，且 $C^d=1$。于是
$$
\boxed{
\mathcal H_N(\Omega)=
\widehat\gamma_N\mathfrak R_N+
pR_X\left(u_N+\frac{15}{8}v_N\right)\pmod {p^2},
}
\tag{1586.17}
$$
其中
$$
\mathfrak R_N=
\frac1{m+3}\operatorname{Res}\bigl(
 \psi^{p-1}\mathscr D\psi\,\Omega_m^{\rm ref}\bigr).
\tag{1586.18}
$$
$15/8$ 是在实际正合参考已经支付后才进入 (1586.17)。
两条裸 primitive 的有限系数不能独立代替这一比较。

## 5. 同参考值的两个 seed 矩

对未改 $\beta$，(1586.4) 准确给
$$
\mathscr D\psi=\frac{d\psi^2}{1-p\psi^{p+1}}.
$$
记
$$
L_1=\operatorname{Res}\psi^{m+p+1}\Omega_0^{\rm ref}\pmod {p^2},
\qquad
L_2=\operatorname{Res}\psi^{m+2(p+1)}\bar\Omega_0^{\rm ref}\in k .
$$
对 $h=p+1$ 作 $m$ 次真分部。一次校正满足
$b_j(h)=(h+j)\sum_{i=1}^j(h+i)^{-1}\bmod p$，
且
$(p+1)_m=m!(1+p\mathsf H_m)$、
$(-d)^m=1-mp\bmod p^2$。
(1586.18) 中额外的 $p\psi^{2p+2}$ 项贡献
$(2)_m/m!=m+1$。所以
$$
\boxed{
\mathfrak R_N=
\frac{d\,m!}{(m+3)a_m}
\left\{[1+p(\mathsf H_m-m)]L_1
+p(m+1)\mathsf H_{m+1}L_2\right\}
\pmod {p^2}.
}
\tag{1586.19}
$$
全部分母为 $p$ 单位。此处保留首个矩的真实第二位。

下面把该矩写为完全确定的剩余域有限和。用 R1566 §§2--5 的
**完整** actual $E_m e_T$ 权；不用其中只对 $\kappa_0-b_0$ 差值
成立的 CB.6。

对矩阵 $g^t=(\begin{smallmatrix}a&b\\c&d_1\end{smallmatrix})$，
其条目逐个 Teichmüller 提升；在下列剩余多项式取约化，令
$$
L_a=a+bt,\quad L_b=c+d_1t,\quad
P_g=(L_aL_b)^r,\quad K_1=C_p(a,bt),\quad K_2=C_p(c,d_1t),
$$
$$
J(t)=\sum_{i=1}^d t^{p+di}/i,\quad
J_L(t)=\sum_{i=1}^d L_a^{d(p-i)}L_b^{p+di}/i,
$$
$$
M_1=rL_a^{r-1}L_b^r,\quad M_2=rL_a^rL_b^{r-1},
$$
$$
U_g=M_1K_1+M_2K_2,\qquad
V_g=M_1(bJ+K_1-K_1^p)+M_2(d_1J+K_2-K_2^p-J_L).
\tag{1586.20}
$$
$C_p$ 是原整数多项式 $((X+Y)^p-X^p-Y^p)/p$ 的约化；
显示式没有反除 $L_a,L_b$。

对每个 $q\in\mathbf F_p$，在 $g=nn_q$、$n\in\mathcal N$ 上
以 $(\det g)^{-r}$ 作完整平均，所得记为 $P^{(q)},U^{(q)},V^{(q)}$。
全部 $2(p+1)$ 个正规化子元素都参与。
用 $[t^i]$ 表系数，定义
$$
\Xi_q=
U^{(q)}_{r+d}+V^{(q)}_{r+2d}+dV^{(q)}_{r+d}
-\frac{r(r+1)}2\bigl(V^{(q)}_r-P^{(q)}_r\bigr),
\qquad
\Xi=\sum_{q\in\mathbf F_p}k(q)\Xi_q .
\tag{1586.21}
$$
这里 $k(q)$ 完全给定：若 $c_j=\binom mj$，越界取零，
$h_0=2$，$h_j=2c_j^2+4c_{j-1}c_j-4c_{j-1}^2/j$，则
$$
k(q)=\sum_{j=0}^{m+1}\frac{h_j}{4^j}
 \sum_{i=0}^{\lfloor j/2\rfloor}
 \binom j{2i}\binom{2i}i2^{j-2i}(1+3q^2)^i .
\tag{1586.22}
$$
这是 R1566 CB.4 的原双类型权。故 $\Xi$ 是一个无未知几何量的
有限二项式式子；计算只需 (1586.20) 到 $t^{r+2d}$。

证明 (1586.21) 的尺度。令 $P,U,V$ 表上述完整整权的和。
R1566 同一个端上的微分为
$$
\Omega_0^{\rm ref}=
\frac4{\widehat b_*}C^{-r}A^{-3}
\{P(t(z))+pU(t(z))+pz^{-d}(V-P)(t(z))\}\,dA
\pmod {p^2}.
$$
静态 $P$ 取真实第二位，其 degree 为 $2r=d-2$；
其余括号只用剩余权。$L_1$ 读 $z^{r+d}$，而 $L_m$ 读 $z^r$。
静态差在整数层准确相消。$p z^{-d}$ 部分必须保到 $r+2d$。
使用 $t=z+z^p$，两次回返系数为 $\binom r2$，得
$$
L_1=rL_m-\frac{4p}{\widehat b_*}\Xi,\qquad
L_m=-4a_0(1+p\kappa_0),\qquad
L_2=\binom r2(-4a_*),
\tag{1586.23}
$$
其中 $a_0=3^{r/2}\binom r{r/2}$ 是整数字面值，$\bar a_0=a_*$。
只在乘 $p$ 的两块使用 $t=z+z^p$ 模 $p$；静态所读次数
$r+d<2p-1$，其混合特征逆级数尚无下一项。这也支付了有限窗。

令
$$
\widehat R_X=
\frac{16m(m-1)}{(m+1)(m+2)(m+3)}\,a_0\in W^\times,
\qquad \overline{\widehat R_X}=R_X,
$$
$$
\chi_X=\frac38\mathsf H_m-\frac34+
\frac{\Xi}{r a_*b_*}\in k .
\tag{1586.24}
$$
(1586.19)--(1586.23) 给完全规定的参考值
$$
\boxed{\mathfrak R_N=
\widehat R_X\{1+p(\kappa_0+\chi_X)\}\pmod {p^2}.}
\tag{1586.25}
$$
$\widehat R_X$ 不是其剩余值的任意提升；首项须保显示的整数式。
式中 $\kappa_0$ 在下一节与同参考 old 常数一起消去。

## 6. 代回原 actual ordinary 分子

R1576 已将 R1563 的 old/top 读取延到 $N=m+1$。令
$$
\ell_N=-N+2\mathsf H_{N+2}-3,\qquad
L_N^{\rm old}=4\widehat c_M^{-r}
 \{1+p(b_0+\ell_N)\}.
$$
仍在先比较实际整系数后除 $p$：
$$
u_N=\frac{c_M^r}{4}
 \overline{\frac{\mathfrak B_{N,s}(F)-\widehat\gamma_N L_N^{\rm old}}p},
\qquad
v_N=\gamma_N(\mathsf H_{N+2}-11/6)
-\frac{c_M^r}{N+3}\Gamma_{N+p+1,s}(T).
\tag{1586.26}
$$
$F=\nu(\Omega)\bmod p^2$ 是 R1560 原固定 W 基/Teich 系数参考给出的
实际 ordinary 分子。$\mathfrak B$ 使用 R1563.14 的完整 $F$、
字面 $H(\mathcal B_s(0))/p$ 和真实 Hensel 根；$\Gamma$ 保全部
原高 Hodge jet。没有另选 Hasse 零点或 regular 补偿。

由 R1566 CB.11，
$$
\kappa_\Delta=\kappa_0-b_0
=3q_p(2)-\frac34q_p(3)-\frac78
-\frac1{4\binom{(p-3)/2}{(p-3)/4}^{\,2}}.
$$
代 (1586.17、25、26) 得
$$
\boxed{\begin{aligned}
\mathcal H_N(\Omega)
={}&\frac{\widehat R_X\widehat c_M^r}{4}
          \mathfrak B_{N,s}(F)\\
&+pR_X\left\{
 \gamma_N(\kappa_\Delta+\chi_X-\ell_N)
 +\frac{15}{8}v_N\right\}\pmod {p^2}.
\end{aligned}}
\tag{1586.27}
$$
这已经没有额外的逐盘 old 自由量或未知参考常数。
若再消 $v_N$，括号准确为
$$
\gamma_N\left\{\kappa_\Delta+\frac14\mathsf H_m
-\frac{257}{240}+\frac{\Xi}{r a_*b_*}\right\}
-\frac{15c_M^r}{8(m+4)}\Gamma_{m+p+2,s}(T).
\tag{1586.28}
$$
(1586.28) 的常数仅在剩余域使用；首行的 $\widehat R_X$ 不可据此
替为 $32a_0/5$。原 $\widehat\gamma_N$ 提升的改变在 (1586.26)
中给相反 old 补偿，(1586.27) 因而读取原同一输入。

## 7. 全节点、CM 与 whole 格的使用范围

在每个 full 节点逐一应用 (1586.16)。对支持 CM 点，先按 R1555
的实际有向 bounded character 变换
$u_b=z u_F$、$\nu_F=-z^2b^{-2}\nu_b$，并用 R1576 的同一个
p 共轭靶图和真实 $\mu_3$。物理 $\vartheta_s,\widehat\tau_s$、
Weil 标号、ram3/6 及 twister 两接口均照原图运输。本篇的标准
$C^d=1$ 不能把这些物理单位改为一。

参考 (1586.12) 是用来评价已指定 normal 的实际有限亚纯函数；
它不是整个紧模型的一个新整 Hodge section，更不是原
$\mathscr L_P$ 的新 transition。其逐节点替换只因 (1586.15--16)
有相同 residue，才可以放进原完整 Čech--Serre 配对。
不据此令单个 $X^p$ summand 成为 cocycle。

对 whole-MW，仍只代入 R1560 的实际
$F_a=\Psi_*(a)$ 和
$a=-d_\zeta(Q^2r+Qs)$、$(r,s)\in M^{\rm sat}$。
允许的同首中心变化仍由 $V_{\mathcal M}$ 给出，不扩大为任意 $V$。
同一全局基与 $\vartheta$ 的运输保持原 $I/pI$，不将该模嵌入
$\mathcal R/p\mathcal R$。

## 8. FP.10 的外 p：当前窗口真正使用的子式

现恢复 FP.1--10 的准确尺度：
$$
a=m^2,\quad \varepsilon=\pi_0^m,\quad
\pi_0^{e_0}=p,\qquad
\pi_0^{-a}\frac1p
 \left\langle dE_m[\mathscr L_p(X)],\Omega\right\rangle .
$$
$X^p$ 在 $\mathscr L_p$ 中的字面系数为一，$E_m$ 是整角，没有
另一个隐含 $1/p$。对一个原 ordinary 首源
$X=\varepsilon a_{1,s}\psi+\cdots$，取 $N=m+1$，直接有
$$
\frac{\varepsilon^p\pi_0^{Nm}}{p\pi_0^a}=1.
\tag{1586.29}
$$
因此这个首 diagonal monomial 对 FP 的实际贡献是
$$
a_{1,s}^p\operatorname{Res}\psi^p\Omega_N
=p\,a_{1,s}^p\mathcal H_N(\Omega)
\equiv
\boxed{p\,a_{1,s}^p R_X\gamma_{N,s}}\pmod {p^2}.
\tag{1586.30}
$$
应再乘原该节点已固定的 trace/ramification/frame 单位并在完整
cochain 中求和。对中心主化因子
$G(B_s(u'))^2/G(B_s(0))^2$，
$a_{1,s}=c_s\ell_{1,s}$，其中 $\ell_{1,s}$ 是 R1196.27 的真实
线性 Taylor 值；其首单位已随同原 quotient 参数运输。

由 actual old 的首值，
$\gamma_{N,s}=c_M^r\overline{\mathfrak B_{N,s}(F)}/4$，
故 (1586.30) 已是同一个原输入上的实际子行
$$
p\,a_{1,s}^p\,\frac{8a_*}{5}\,c_M^r
 \overline{\mathfrak B_{m+1,s}(F)} .
\tag{1586.31}
$$
这条子式只用 $T=S(\bar\Omega)$；不能把它单独称为 whole-MW 上
非零。其全部 SS 和 CM 支撑的求和、与其余 FP.10 项的相消仍须实际核。

特别，(1586.27) 中的 $\kappa_\Delta,\Xi,u_N,v_N$ 是更细 reader
的正确数据，但**不进入 (1586.30) 的当前 $W/p^2$ 单项**。
原 source 的更高 normal、$X^{2p}$、$pB_p$、
$-pX^p[B_p]_{\le m+1}$、$-p^2[B_p^2]_{\le m}/2$ 和混合二项
进位仍按 FP.10 全部保留；这里没有将它们并入或删除。

这也精确补充 R1584 的范围：其实际 second-p 变化的 Cartier
不变性仍成立；对 (1586.30) 这个具体原 FP 单项，外面的 $p$
使精细 reader 的二位变动自动高于当前窗口。
不能为符合一个先前期待而移动 normal 或添加整分母。

## 来源与独立窄核

- R1446.6--7：原 raw 第一、第二段和实际 level 作用的 degree。
- 原 Honda dual-point 札记 IG.4、IG.10--14：
  真 raw framing 权、对偶点常数及有界 Moore 修正的来源。
- R1467 §§2、6、8：同一 actual-N 参考、整 $E_m$、真实导子、
  full-node 运输；R1576 §§1--2：两个新增 normal 的完整角与两核。
- R1584 §§2--4：全部节点极界、全 Weil 固定域、$V_0,\ldots,V_3$
  的准确 determinant 因子和整个 $E_m$ 消去。
- R1566 §§1--5：未改 beta 的同一端、完整实际 $P,U,V$ 与
  双类型权；其 CB.6 不被用于本篇另一个泛函。
- R1563/R1576：实际 old/top、字面 H0 和 full-node 深余；
  FP.1--10、R1196.1、1196.27：最后准确的外系数与原主化来源。
- O2 独立纸核两 primitive 的 $32/5$ 与 $15/8$、(1586.19) 的
  两矩递推，以及一次二p共轭最多增加一个 $p+1$ 的界；
  同端 (1586.21) 的五槽差另经 O2 独核；静态整相消、两个高槽和
  中间 carry 全保。强调 (1586.7) 须使用真实 raw 对偶点而不能只靠 affine 同余。
  全部几何范围及其推导已在 §§1--3 明列。

全文没有执行数学程序或重跑登记探针。原完整 fixed-P 配对、
whole-MW 与饱和 $I/pI$ 的最终非包含仍 OPEN，继续按实际源求和。


**root 复核。** 重读实际 Honda 对偶点札记 IG.4、IG.10–14 与 R1566 完整 $P,U,V$。原 raw 权先给 $J$ 的非循环次数界，再作指数 $1/(p+1)$ 的唯一二 $p$ 改元；全算子只共轭一次，节点界、Cartier 后极阶及 $p+1$ 分歧均核。直接从唯一 $B^{r+d}$ 种子与 $r+2d$ 槽核 $32/5$、$15/8$；全五槽差、两个 seed 矩、$\chi_X$ 和 $-257/240$ 的标量代换逐式核准。原 FP.10 的 $\varepsilon^p\pi_0^{Nm}/(p\pi_0^a)=1$ 另从完整整共链读取；本项确为 $p\mathcal H_N$，未把精细第二位重复计入。所有其余高源、CM/static、两接口及 $I/pI$ 继续保留。
