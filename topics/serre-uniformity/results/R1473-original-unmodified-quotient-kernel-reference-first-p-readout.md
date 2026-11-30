# R1473　原未改商核上的 actual-N 参考首 p 读数

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；global_route。**已证明以下原参考的有限读数恒等式；实际Ω补偿仍未求。** 全文纸证，未执行数学程序、未重扫素数窗口。保持 R1467 的同一实际参考及全部参数、frame、normal 和 Weil 规范。

本篇把 R1467 的 actual-$N$ 参考全部 ordinary normal 读数，归结到同一个确定的 $N=0$ 参考常数和一个显式 harmonic correction。所有读数保持在未改的真实商核 $\beta$ 上；若中间改用 constant-Moore 坐标 $B$，同时保留其准确 $+h$ 补偿。原实际 $\Omega$ 的两个剩余系数不作任何赋值。

保持
$
p=12g-1>37,\quad m=(p-1)/2,\quad r=m-1,\quad e=p^2-1,\quad
a_N=(-1)^N(N+2)!/2.
$
$N$ 在本篇均为 normal 指标；完整正规化子的群作用仍按 R1467 写在 $E_m,e_N$ 中。

## 1. 保留实际 source

记
$$
\psi=\beta^{p-1},\qquad h=m-N,\quad0\le N\le m-1,\qquad
\mathsf H_j=\sum_{a=1}^j1/a.
$$
这里 $\beta$ 是未改的真实 Honda 商核坐标。由同一实际 torsion 式以及
$\mathscr D=(p-1)\partial_d$，
$$
\mathscr D\beta=\beta^p(1+p\beta^e)\pmod{p^2},\qquad
\mathscr D\psi=(p-1)\psi^2(1+p\psi^{p+1})\pmod{p^2}.
\tag{1473.1}
$$
这条式子可以在真实 $\beta$ 上用；新 constant-Moore 的 $B$ 已改动，不能同样直接代入。R1467 中 $\mathscr D$ 在该实际平坦 affine 图上为整导子：对未改的 $A$，源参数 $d$ 的导数系数为单位；其余参数由同一真实关系运输。因此有限次施加 $\mathscr D$ 不损失所用的 $p^2$ 精度。

写
$$
\mathscr D^j\psi^h=(p-1)^j(h)_j\psi^{h+j}
  (1+p b_j\psi^{p+1})\pmod{p^2}.
$$
全部分母 $h,\ldots,h+j$ 都小于 p。递推准确为
$$
b_0=0,\qquad b_{j+1}=1+b_j\frac{h+j+1}{h+j}\quad\text{于 }k,
$$
所以
$$
\frac{b_j}{h+j}=\sum_{a=1}^j\frac1{h+a}.
$$
在 $j=N=m-h$ 时得到
$$
\boxed{\quad
\mathscr D^N\psi^h
=(p-1)^N(h)_N
\left\{\psi^m+p\,m(\mathsf H_m-\mathsf H_h)\psi^{m+p+1}\right\}
\pmod{p^2}.
\quad}
\tag{1473.2}
$$
两个最初非平凡端点亦一致：$b_1=1$、$b_2=(2h+3)/(h+1)$。

## 2. 一次参考常数和全部 normal

R1467 的真实参考满足
$$
\Omega_N^{\rm ref}=a_N^{-1}\mathscr D^N\Omega_0^{\rm ref},
\qquad
\mathscr D(f\eta_d)\eta_d^{-1}=\mathscr D f,
\qquad df=(\mathscr Df)\eta_d.
$$
故可以在原同一个 full-node formal residue 中分部；这不是 char p 的近似分部。

定义两个确定的参考数
$$
L_s=\operatorname{Res}_\infty(\psi^s\Omega_0^{\rm ref}),\qquad
\ell_0=\overline{L_m}
=-4\,3^{r/2}\binom r{r/2}\in k^\times .
$$
$L_s$ 以 actual E/N 群作用、真实 beta、同一 eta_d 及 PF node 运输定义。特别
$$
L_m=\frac4{\widehat{\mathfrak b_m}}
\operatorname{Res}_\infty\left(
 \beta^{m(p-1)}\,E_m^{\rm actual}e_N^{\rm actual}\xi_0
\right)\pmod{p^2}
\tag{1473.3}
$$
是一个明确的有限群/有限 Laurent 读数，没有未选的 actual Omega。
各 normal 的全部参考值为
$$
\begin{aligned}
\operatorname{Res}_\infty(\psi^h\Omega_N^{\rm ref})
&=\frac{(-1)^N}{a_N}
 \operatorname{Res}_\infty((\mathscr D^N\psi^h)\Omega_0^{\rm ref})\\
&=\frac{(h)_N}{a_N}
\left\{L_m+p\ell_0
 \left[-N+rm(\mathsf H_m-\mathsf H_h)\right]\right\}
\pmod{p^2}.
\end{aligned}
\tag{1473.4}
$$
此处只用了
$(1-p)^N=1-Np\bmod p^2$ 及
$\overline{L_{m+p+1}}=r\ell_0$。
最后一个比值就是 R1467 §9 的同一静态两个槽：$\beta$ 与 $B$ 在模 $p$ 相同，唯一次项为 r，另一可能 A 指数超出 F 的次数。

取明确整数单位
$$
\widehat\ell_0=-4\,3^{r/2}\binom r{r/2}\in\mathbf Z_p^\times,
\qquad
L_m=\widehat\ell_0(1+p\kappa_0)\pmod{p^2}
$$
来定义固定参考常数 $\kappa_0\in k$。
由于 $rm=3/4$ 于 k，(1473.4) 等价于
$$
\boxed{\quad
\operatorname{Res}_\infty(\beta^{(p-1)h}\Omega_N^{\rm ref})
=\frac{(h)_N}{a_N}\widehat\ell_0
 \left\{1+p\left[
 \kappa_0-N+\frac34(\mathsf H_m-\mathsf H_h)
 \right]\right\}\pmod{p^2}.
\quad}
\tag{1473.5}
$$
例如 N=1、2 的括号修正分别为 $\kappa_0-5/2$ 和 $\kappa_0-4$。
此式保留了全部原 source 次数，没有把 beta 换成任意 Teich 参数。

## 3. 与 B 槽的准确关系

在新 fixed-P_level 图
$$
\beta=B+pD_A(B)\pmod{p^2}.
$$
R1467.34 因而给
$$
\overline{\frac1p\operatorname{Res}_\infty
 ((\beta^{(p-1)h}-B^{(p-1)h})\Omega_N^{\rm ref})}
=h\,\frac{(h)_N}{a_N}\ell_0 .
\tag{1473.6}
$$
所以若一个中间计算使用 $B$ 而非 $\beta$，
必须从 (1473.5) 的括号中再减 h；合并后是
$\kappa_0-m+\tfrac34(\mathsf H_m-\mathsf H_h)$。
这与在最后补回 $+h\cdot old$ 完全一致。两套表达式不能拼接时只取其中一半。

$\kappa_0$ 是 (1473.3) 已规定的参考常数，不是 actual Omega 的首 p 数据。
原则上可再以单位 $\widehat\ell_0/L_m$ 同时缩放所有参考来令该基准读数严格为 $\widehat\ell_0\bmod p^2$；这只是一种明确的参考重标，必须同步移动 实际 $\Omega$ 差的 old 系数。本文保留原 R1467 的参考，不借这种重标宣告未知实际项消失。

## 4. 放回真正 Omega 时仍保留的两系数

按 R1467.30–31，实际第 N 个 normal 为
$$
[\Omega]_{N,\le1}=
\varpi^{2Nm}\left\{
 \widehat{\widetilde\gamma}_N\Omega_N^{\rm ref}
 +p\frac4{a_N}C^{-r}(u_Nf_0+v_Nf_2)\eta
\right\}\pmod{\varpi^{2Nm}p^2}.
$$
因此未改 beta 槽的实际读数仍有
$$
p\,c_0^{-r}\left(u_N+\frac94v_N\right)R_h^{\rm old}
$$
这个补偿。它不因 (1473.5) 的各参考 normal 共用 $\kappa_0$ 而被迫满足同一递推。
同样，$\widehat{\widetilde\gamma}_N$ 的真实下一位、CM/twister、centre 两接口和原全 Picard 类仍同时保留。

本稿把 reference/source 换元清算为一个确定常数加显式 harmonic correction；尚未求实际剩余两系数，未证明原 I/pI 的共同根排除。


## 5. 仍须继续的实际箭头

(1473.5) 中 $\kappa_0$ 由 (1473.3) 唯一规定，尚未求出该有限群读数的剩余值；它不是可以任意挑选的实际 Hodge lift。对固定参考而言，所有 normal 共享这一个常数。相反，$u_N,v_N$ 来自原实际微分及全图 gluing，本篇没有证明它们共享同一个递推。

在原 fixed-$P$ 的总共链中，必须把真实 source/target、物理 Hodge frame、CM/twister 两接口以及原 $\widehat{\widetilde\gamma}_N$ 的下一位同时加入。尤其不能因为参考的 ordinary 行已化为一个常数，就把实际
$u_N+\tfrac94v_N$、inactive 部分或饱和 $I/pI$ 的低位设零。原 whole-MW 共同根与指定 CM 盘排除仍开放。

### 来源与核对范围

- [R1467](R1467-original-actual-normalizer-reference-and-one-p-lattice-extension.md) §§2、6、8–9：实际不变导子、规定参考、完整 normal/node 读取及两个剩余方向；同一 $\beta=B+pD_A(B)$ 的真实改元。
- 原 Honda source/target 札记：未改商核的真实 torsion/log 精度；此处不把改后的 $B$ 当成未改 Honda 参数。
- [R1199](R1199-original-highest-packet-complete-generic-pairing-and-kernel-log.md) §§2–4、[R1459](R1459-original-connected-source-first-p-contraction-and-pure-omega-compensation.md)：原 full-node residue、静态两槽及合法先运输后读取的范围。
- O2 已逐式独立核准 (1473.1–6) 的递推、所有分母、$N$ 次分部的 $1-Np$ 因子、$\ell_0$ 的原 full-node 符号和 $+h$ source 换元补偿。

这是原参考的实际有限读数，不是新素数探针；无数学程序执行。
