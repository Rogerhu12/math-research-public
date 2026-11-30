# R1597　原 CM 完整静态单位的一次 p 更正与同参考两核读数

2026-11-30；Astra-serre-24b8836b-20261126；global_route。全文纸证。

**范围更正。** R1576.17 的 $3/2$ 是其端点近似静态单位的两核比，不能直接用于 R1208.15 的完整实际静态单位。在当前一次 $p$ 的 $f_2$ 窗口，原近似所舍去的首项确有非零 residue。本稿准确计算该项，替换 R1576.17、19、20 中相应读数。R1576 的整角、真实 CM 零段、old/top 与有限端点计算本身保留；R1567、R1571、R1573、R1584、R1586 和 R1595 的解析源或 ordinary $p$-power 结论不因此改变。

本稿不以一个节点的非零修正断言完整 fixed-$P$ 类非零，也不删去未知的 actual reference、两接口、twister、whole-MW 或 $I/pI$。

**后继。** [R1602](R1602-original-complete-static-reference-and-CM-first-p-difference.md) 已在同一原支持节点合并两个合法相对接口并求出完整 actual reference 的首 $p$ 值，给同参考消元式 (26–27)。本篇的 $S_0,S_2$ 更正与所有范围保持；其它节点、analytic/ordinary 总和及 whole $I/pI$ 尚未关闭。

## 1. 必须使用的完整原单位

沿 R1208.13–17a 的同一个实际 $e_D/e_I$ 方向，保持
$$
p=12g-1>37,\quad m=(p-1)/2,\quad d=p-1,\quad r=m-1=2L,\quad e=p^2-1.
$$
R1467 的真参数为 $A=\alpha$、$B=\beta-pD_\alpha(\beta)\bmod p^2$；
本节及所有外面已带 $p$ 的 kernel 计算在特征 $p$，故 $B=\beta$。
同一 Moore 支满足
$$
C=A^pB-AB^p=c_M,\qquad c_M^d=1,\qquad
\eta=\frac{dB}{B^p}.
\tag{1597.1}
$$
保持 R1576 的 Cartan 二次量与原 full 节点 $P_B$：
$$
V=A^2+3B^2,\quad U=A^{p+1}+3B^{p+1},\quad
\mathfrak a=-3c_M^2,\quad U^2=V^{p+1}+\mathfrak a,
\quad x=A/B.
\tag{1597.2}
$$
$B$ 在 $P_B$ 为一阶极，$V\sim3B^2$。原源测试是未改的
$\psi=\beta_Q^d=B^d$；原粗尾坐标 $x_D=V^6$，允许的共同常数按原标记运输。

R1208.15 的完整静态特殊单位准确为
$$
\bar\sigma_\xi
=\text{常数}\cdot\frac{\psi^{6a_\xi}}{x_D^{ma_\xi}}
=\text{常数}\cdot
  \left(\frac{B^2}{V}\right)^{6ma_\xi}.
$$
取原节点首项为一，即
$$
\boxed{\bar\sigma_\xi=(1+x^2/3)^{-6ma_\xi}.}
\tag{1597.3}
$$
这里 $a_1=2,\ a_\zeta=a_{\zeta^2}=-1$。底域常数仅作既有刚化；
它乘 exact 微分的 residue 为零，未重新选择任何 Weil 分支常数。

相反，R1576.16–18 采用的是 R1208.17 的有限近似
$$
\widetilde\sigma_\xi
=(1+\mathfrak a/V^{p+1})^{-3a_\xi}.
\tag{1597.4}
$$
R1208.17a 仅给这两单位模 $z_D^{2gp}$ 相同，不给全 formal 单位相同。
原首层使用的极界小于该窗口，故 R1208 首层结论不受影响；一次 $p$ 的
$f_2$ 极界已经超过该窗口。

## 2. 全部可见差项与其正号

由 (1597.2)，在 $P_B$ 有特征 $p$ 的精确有理恒等式
$$
\frac{U^2}{V^{p+1}}
=\frac{(1+x^{p+1}/3)^2}
       {(1+x^2/3)(1+x^{2p}/3)}.
\tag{1597.5}
$$
在 $x^{2p}$ 以下，所用 formal log 的每个分母都小于 $p$，因而
可用普通有限对数恒等式。结合 $-6m=3\bmod p$，得到
$$
\begin{aligned}
\log\bar\sigma_\xi
 &=3a_\xi\log(1+x^2/3),\\
\log\widetilde\sigma_\xi
 &=3a_\xi\log(1+x^2/3)
   -6a_\xi\log(1+x^{p+1}/3)
   +3a_\xi\log(1+x^{2p}/3).
\end{aligned}
$$
因此
$$
\boxed{
\log\bar\sigma_\xi-\log\widetilde\sigma_\xi
=+2a_\xi x^{p+1}\pmod{x^{2p}}.
}
\tag{1597.6}
$$
符号由原 $e_D/e_I$ 保持；没有把过渡取逆。

记
$$
H_m=\Theta^mF_r,\quad F_r=(A^2+3B^2)^r,\quad
\Theta=A^p\partial_A+B^p\partial_B,
$$
$$
D_m=(m+1)d-2,\qquad
f_0=C^dH_m,\qquad f_2=\Delta_2H_m,\qquad
\Delta_2=A^{p^2}\partial_A+B^{p^2}\partial_B .
\tag{1597.7}
$$
$f_2$ 总次数为 $D_m+e$。若 $x^sA^iB^{D_m+e-i}\eta$ 有 residue，
其最低 Laurent 次数给
$$
(p+1)(i+s)\le D_m+e-d=(p+1)(r+d).
$$
故只可有 $s\le r+d=p+m-2<2p$。这严格排除 (1597.6) 余下的
$x^{2p}$、$x^{2p+2}$ 及更高项。

对 $f_0$，先用同一支上的 $C^d=1$，其实际 restriction 的相应窗口仅 $s\le r$，所以 (1597.6) 的差不贡献。
这里先用完整总极界，再用有限 log；没有在无限特征 $p$ 对数中跨越 $1/p$。

## 3. 唯一槽的直接纸算

由同一 Moore 式，在 $P_B$
$$
A=-c_MB^{-p}(1+O(B^{-e})),\qquad
x=-c_MB^{-(p+1)}(1+O(B^{-e})).
\tag{1597.8}
$$
在 $x^{p+1}f_2\eta$ 中，residue 所需的 $A$ 次数唯一为
$$
i+(p+1)=r+d,\qquad i=m-3.
\tag{1597.9}
$$
任何下一 Moore 修正均将容许 $i$ 再减 $d$，使其为负，不能贡献。

因 $0\le i=m-3<d$，$\Theta^m$ 中的全部 $m$ 次作用必须落在
$B$ 上：任何一次落在 $A$ 都把其次数增加 $d$。原 $F_r$ 中该项为
$$
[A^{m-3}B^{2r-m+3}]F_r
=3^{(m+1)/2}\binom{r}{(m-3)/2}.
$$
对应 $B$ 的初始指数为 $m+1$，全部 $m$ 次 $\Theta$ 的乘子是
$(m+1)!$。最后 $\Delta_2$ 的 $A$ 项超出 (1597.9)，而 $B$ 项的乘子为
$$
D_m-i\equiv1\pmod p.
$$
所以
$$
\boxed{
\operatorname{Res}_{P_B}x^{p+1}f_2\eta
=-
(-c_M)^{r+d}\,
3^{(m+1)/2}\binom{r}{(m-3)/2}(m+1)! .
}
\tag{1597.10}
$$
最前的负号是 $B=\infty$ 处 $\operatorname{Res}B^{-1}dB=-1$。
因为 $r+d$ 偶，且 $c_M^d=1$，没有另一个未定符号。

将 (1597.6) 乘入，得到**一个实际 full 节点**的未缩放差：
$$
\boxed{
\Delta_{\xi,\mathrm{full}}(f_2\eta)=
-2a_\xi(-c_M)^{r+d}\,
3^{(m+1)/2}\binom{r}{(m-3)/2}(m+1)! .
}
\tag{1597.11}
$$
该有限单项全部因子在本范围为单位，但完整固定点总配对尚有其它项。

## 4. 与 R1576 的相同尺度

保持
$$
a_m=(-1)^m(m+2)!/2=-(m+2)!/2,\quad
c_m=(-1)^L\binom rL,\quad\mathfrak a^L=(-3)^Lc_M^r .
$$
用
$$
\binom r{L-1}=\frac L{L+1}\binom rL=-3\binom rL,
\qquad m+2=3/2\quad\text{于 }k,
$$
由 (1597.11) 得
$$
\Delta_{\xi,\mathrm{full}}\left(\frac4{a_m}f_2\eta\right)
=-96a_\xi c_m\mathfrak a^L .
\tag{1597.12}
$$

R1576.18 的 $S_{0,\xi}$ 是在一个 $(U,V)$ 无穷点读取。
实际 full 点 $P_B$ 到该点的局部分歧指数恰为二，因为 $V\sim3B^2$；
同一微分为 $\eta=dV/(2U)=dB/B^p$。因此在该 $(U,V)$ 尺度，
$$
\boxed{\Delta_{\xi,UV}=-48a_\xi c_m\mathfrak a^L.}
\tag{1597.13}
$$
再到原粗 CM 尾才另除三；或者从 full 直接按原全 trace 除六。
这两个操作不能重复。

$f_0$ 无差项，故原
$$
S_{0,\xi}=-32a_\xi(2c_m-2^m)\mathfrak a^L
\tag{1597.14}
$$
保持。实际完整静态单位对 $f_2$ 的同尺度读数应改成
$$
\boxed{
S_{2,\xi}^{\mathrm{actual}}
=\frac32S_{0,\xi}-48a_\xi c_m\mathfrak a^L
=-48a_\xi(3c_m-2^m)\mathfrak a^L .
}
\tag{1597.15}
$$
本式不除 $S_{0,\xi}$，所以即使某个素数上该系数为零，式子仍成立。

## 5. 修正后的 actual old/top 接口

R1576.5 的原实际比较不变：
$$
[\Omega]_{m,\le1}=\varpi^{md}
\left\{
\widehat\gamma_m\Omega_m^{\rm ref}
+p\frac4{a_m}C^{-r}(u_mf_0+v_mf_2)\eta
\right\}.
$$
参考、$\widehat\gamma_m$、$u_m,v_m$ 仍按原整来源固定。
R1576.19 应准确替换为
$$
\boxed{
p\,c_M^{-r}
\{u_mS_{0,\xi}+v_mS_{2,\xi}^{\mathrm{actual}}\}.
}
\tag{1597.16}
$$

令 $R_{m,\xi}^{\mathrm{st,ref}}$ 仍表示**完整实际静态单位**与同一个
$\Omega_m^{\rm ref}$ 的原读数，包括 R1442/R1446 的 first-$p$ frame、
Weil 和两个接口。这个定义从未取近似单位，也没有在本稿给该参考值赋零。
那么 R1576.20 的同参考式应准确为
$$
\boxed{\begin{aligned}
&\widehat\gamma_mR_{m,\xi}^{\mathrm{st,ref}}
+\frac{S_{0,\xi}}4
 \{\mathfrak B_{m,\xi}(\Omega)-\widehat\gamma_mL_m^{\rm old}\}\\
&\quad
+p\,c_M^{-r}S_{2,\xi}^{\mathrm{actual}}
\left\{
\gamma_m(\mathsf H_{m+2}-11/6)
-\frac{c_M^r}{m+3}\Gamma_{m+p+1}
\right\}.
\end{aligned}}
\tag{1597.17}
$$
相对于旧 (1576.20)，新增项正是
$$
-48p\,a_\xi c_M^{-r}c_m\mathfrak a^L
\left\{
\gamma_m(\mathsf H_{m+2}-11/6)
-\frac{c_M^r}{m+3}\Gamma_{m+p+1}
\right\}.
\tag{1597.18}
$$

完整 normal 的其它来源仍保留。特别，actual static 的首 $p$ lift 会改变
$R_{m,\xi}^{\mathrm{st,ref}}$，但它与外面已带 $p$ 的两 kernel 配对只须取
特殊纤维，所以不能产生另一个取消 (1597.13) 的自由项。
其它 analytic、ordinary、CM/node cochain 可以在完整总式中相消；本稿没有
从单节点 (1597.13) 推断整个类非零。

## 6. 更正范围和继续工作

1. R1208 的原首层窗口、R1209 的首层 static 值完全保持；遗漏只出现在把
   该近似扩大到新的一次 $p$ 高极 $f_2$ 窗口。
2. R1576.17 对近似 $\widetilde\sigma_\xi$ 仍真；其作为 actual reader 的用途
   由 (1597.15–17) 替换。R1576.18 的 $S_0$、整角、H0 的真实 CM 零段、
   old/top 均不改。
3. R1584、R1586 处理 ordinary $p$-power 的 low-Cartier 目标和真实 FP 外
   $p$，没有消费本静态 $3/2$ 比。R1595 的完整 analytic 卷积亦不受影响。
4. 更高 static 分母、实际参考的共同 first-$p$ 值、两接口和所有 whole-MW
   允许变化继续独立保留；不能把此更正或后续 Cartier 零当成全部 FP 源零。

来源：R1208.13–19 的完整 $\bar\sigma_\xi$ 与旧有限窗口；
R1467.3–10、30–31 的实际参数、原 normal 极界和两 kernel；
R1576.13–20 的原 $(U,V)$ 规范及明确端点计算。

o2_gaussian_resume 已亲自回读 R1208.15–17a 与 R1576.13、18，独立纸核
(1597.6)、唯一 $i=m-3$、全部 Moore/高 log 截止、∞ 负号、full→UV 的
ram2 以及 $-96/-48$ 两尺度。以上均不借数学程序或有限素数探针。

**根复核与同步更正。** root 亲读 R1208.13–19 的完整过渡与有限近似窗口，并全读 R1576；逐式核完整单位、$x^{p+1}$ 正号、$f_0$ 无差、$f_2$ 唯一槽及全部 Moore/log 截止、无穷负号、$-96/-48$ 与 ram2/3/6、实际 old/top 代入。R1576 开头及 §§4–5、当前索引/HANDOFF/open 同批改正；其近似恒等式明确保留为近似单位的式子。未运行数学程序，原完整共链和 $I/pI$ 末门仍 OPEN。
