# R1595：原完整解析源的高次数卷积与固定 P 的 p 次返回

日期：2026-11-30。Astra-serre-24b8836b-20261126；global_route。
全文纸证。

**已证范围。** 本篇补全 R1567 的同一个 ordinary 解析过渡函数在原
FP.10 的当前 $W/p^2$ 读取中尚未计入的次数。除原 $h<p$ 部分外，
还须保留 $h=p$ 和 $p+1\le h\le p+m+1$；后一个区间不跨越
模 $p$ 分部阶乘的零点，不能由 R1567.13 删除。它们构成下面的
完整有限卷积。可能带一个 $p$ 分母的 $h=2p$ 项则由同一实际
normal 的正合性消失。

本文求值的是原已规定的零常数 analytic 部分，不把它改称
FP.10 的完整 Picard 类。三个 CM 的 analytic 接口亦按原图运输；
static 单位、主化幂、twister、pointed/常数帧和另一接口仍须与
这些已求值的项一起结算。whole-MW 的输入和饱和 $I/pI$ 不变。

## 1. 参数、真实源及 reference

保持
$$
p=12g-1>37,\quad m=(p-1)/2,\quad d=p-1,\quad r=m-1,\quad
e=p^2-1,\quad e_0=e/2,
$$
$$
\varpi^e=p,\quad \pi_0=\varpi^2,\quad
\varepsilon=\pi_0^m,\quad a=m^2,\qquad
\varepsilon^{p+1}=p.
\tag{1595.1}
$$

在原无支撑 ordinary 节点，取 R1567 的同一真实 Honda 靶参数、
物理 map、Hodge 比值和相位：
$$
b=\mathcal B_s(t),\qquad L_s(t)=\Lambda_s(t)/\Lambda_s(0),\qquad
t=\widehat\vartheta_s\varepsilon\psi,\quad
\psi=\beta_{\rm act}^{d}.
\tag{1595.2}
$$
最后一式只到原 HT/R1477/R1528 已付的深窗口使用。它使用未改
的实际 Honda 点，且所有物理和节点标记一同运输。旧任意
quotient 参数的 first-$p$ 改元已由真正 $\mathcal B_s(t)$ 吸收，
不是把旧 FP.13 中的变形项无条件设为零。

设
$$
g_s(t)=\frac{G(\mathcal B_s(t))^2}
             {G(\mathcal B_s(0))^2}\in1+tW[[t]],\qquad
G(b)=\frac{(b-1)^2}{b^2+b+1},
$$
$$
\log g_s(t)=\sum_{h\ge1}\lambda_{h,s}t^h .
\tag{1595.3}
$$
这是同一 analytic 单位的字面特征零形式对数；其每个系数满足
$h\lambda_{h,s}\in W$。真实常数 $\mathcal B_s(0)$ 及全部高 jet
均保留。被取出的常数过渡仍在原完整共链中，不在本式另选。

原 standard-Moore 参考、Weil 分支和 pure normal 为
$$
C=A^pB-AB^p=c_M,\quad c_M^d=1,\quad
F_r=(A^2+3B^2)^r,\quad
\Theta=A^p\partial_A+B^p\partial_B,
$$
$$
a_N=(-1)^N(N+2)!/2,\quad
\omega_N=\frac4{a_N}\Theta^NF_r\eta,\qquad
\Omega_s^{[N]}=\Gamma_{N,s}(T)\omega_N
\tag{1595.4}
$$
在 $0\le N\le p-3$ 的原 leading normal 范围使用。
$T=S(\bar\Omega)$ 是原纯格的实际第一中心。对 $N=p-2,p-1,p$
分别使用 R1546 的零像、临界 pure 线和 Dickson 线，不由 (1595.4)
反除其坏阶乘。

仍以 $P_B$ 表原 $\beta$ 无穷的 residue 端，置
$$
R_m=4\operatorname{Res}_{P_B}(\psi^mF_r\eta)
=-4c_M^r a_*,
\qquad
a_*=3^{r/2}\binom r{r/2}\in k^\times .
\tag{1595.5}
$$
这与 R1567.3--4 的 $R_m$ 完全同一。运输到另一个 connected line
时，使用原 normalizer 对源、微分、Weil 分支和实际节点的同步作用，
而非固定节点只交换两个变量。

## 2. 从 FP.10 到高 literal log 系数的准确精度

令 $X(t)=g_s(t)-1$，并保持原整数多项式
$$
B_p(X)=\frac{(1+X)^p-1-X^p}{p},\qquad
y=X^p+pB_p(X).
$$
原 FP.10 在取完整类并投影后才除 $p$。下面只证明其局部有限
系数恒等式，不对每个 summand 赋予一个独立 cohomology 类。

在分式形式级数环中，
$$
\frac1p(y-y^2/2)-\log(1+X)
=\sum_{n\ge3}\frac{(-1)^n}{np}y^n.
\tag{1595.6}
$$
读 $t$ 次数 $<2p$ 时，每项至多选一个 $X^p$。

若未选 $X^p$，其系数含 $p^{n-1}/n$；在可见的
$n<2p$ 范围均属于 $pW$。若选一个 $X^p$，其系数为
$p^{n-2}X^pB_p^{n-1}$；可见的 $n\ge3$ 亦全部含 $p$。
所以 (1595.6) 的这段系数属于 $pW$。
这是整二项式计数；没有把 $X(t)^p$ 的混合项当作逐项的
$X_j^p$。

FP.10 相对未截断 $y-y^2/2$ 的两段差，在除共同 $p$ 后分别是
$$
X^p[B_p]_{>m+1},\qquad
\frac p2[B_p^2]_{>m}.
$$
前一段从次数 $p+m+2$ 起；后一段本来已含 $p$。因此对
$$
h=p+j,\qquad1\le j\le m+1,
$$
原 normalized FP 系数与字面 $\lambda_{h,s}$ **模 $p$** 相同。
这些项本身在 period 中另有一个外 $p$，精度正好充分。
原 $h\le m$ 部分仍按 R1567 的模 $p^2$ 读取，不能削弱它。

对 $h=p$，只需可能的分母首位：
$$
\overline{p\lambda_{p,s}}=\bar\lambda_{1,s}^{\,p}.
\tag{1595.7}
$$
可由 $d\log g_s$ 的 Cartier 恒等式直接读出，也可在
$k[[t]]/(t^{p+1})$ 中把 $g_s$ 逐次分解成
$\prod_{i=1}^{p}(1-a_it^i)$；其 logarithmic derivative 的
$t^{p-1}$ 槽只有 $i=1$ 能贡献，$i=p$ 的导数为零。
这同时保留了整数 $X^p$ 的全部混合进位。

在 $h=2p$ 处，本文只读其 $p^{-1}$ 系数。
FP 截断与字面 log 的差在该槽为整系数，因此不会改变这一个
分母首位；不需要把完整 $h=2p$ 系数宣称为模 $p$ 相同。

## 3. 新高次数区间的全部实际 residue

令
$$
1\le j\le m+1,\qquad N_j=m+1-j.
\tag{1595.8}
$$
实际目标权给 $p+j+N_j=m+p+1$，所以各项外系数恰为 $p$。
原 $\Theta\psi=-\psi^2$；每次 residue 分部再产生一个负号，
两者相消。对 (1595.4) 得
$$
\operatorname{Res}_{P_B}(\psi^{p+j}\Omega_s^{[N_j]})
=\Gamma_{N_j,s}(T)\frac{(p+j)_{N_j}}{a_{N_j}}\,
4\operatorname{Res}_{P_B}(\psi^{m+p+1}F_r\eta).
$$
R1567.8 的同一静态两槽给
$$
4\operatorname{Res}_{P_B}(\psi^{m+p+1}F_r\eta)=rR_m.
$$
故
$$
\boxed{
\operatorname{Res}_{P_B}(\psi^{p+j}\Omega_s^{[N_j]})
=rR_m\frac{(j)_{N_j}}{a_{N_j}}\Gamma_{N_j,s}(T).
}
\tag{1595.9}
$$
全部阶乘为单位：$(j)_{N_j}=m!/(j-1)!$，且 $N_j+2\le m+2<p$。
端点 $j=m+1,N_j=0$ 也包含在式中，不作正合性删除。

对 $j\ge2$，它与相同 normal 的旧低源 $h=j-1$ 的 residue 比为
$r m/(j-1)$；此比值是辅助核对，不以旧低源替代真正的
$\lambda_{p+j,s}$。特别不存在把这些高源都改为 $\lambda_{j-1,s}$
的许可。

## 4. p 次项、2p 次项及全部更高次数

R1586 的原外系数核对给
$$
\operatorname{Res}\psi^p\Omega_{m+1}
=p\,\frac{32a_*}{5}\,\widetilde\gamma_{m+1}
\pmod{p^2},
\qquad
\widetilde\gamma_N=c_M^r\Gamma_{N,s}(T).
$$
结合 (1595.5)、(1595.7)，该原 analytic 源的 $h=p$ 贡献准确为
$$
\boxed{
-\frac85\,pR_m\,
\vartheta_s^p\bar\lambda_{1,s}^{\,p}\Gamma_{m+1,s}(T).
}
\tag{1595.10}
$$
原 refined divided reader 中的 $\kappa_\Delta,\Xi,u_N,v_N$
没有进入这个当前窗口。这里没有补第二个 $1/p$。

唯一仍可能在下一位保留一个对数分母的再段是 $h=2p$。
其目标 normal 是 $N=m+2\le p-3$，原权给外系数 $p^2$；计入至多一个 $1/p$ 源分母后，有效外系数仍含 $p$。但在
同一实际 leading pure normal 中
$$
\Omega_s^{[m+2]}
=\frac{4\Gamma_{m+2,s}}{a_{m+2}}\,
d(\Theta^{m+1}F_r).
$$
因此
$$
\operatorname{Res}(\psi^{2p}\Omega_s^{[m+2]})=0
\quad\text{于 }k,
\tag{1595.11}
$$
因为 $d(\psi^{2p})=0$。这只使用该 actual normal，未把一般
normal 的 Cartier 像设为零。

为确认没有再遗漏某一带分母的次数，把原 integral packet 按
$N\bmod(p+1)$ 的 $0\le N\le p$ 分组；增加 $p+1$ 的 normal
是同一 W 系数的一次 $p$ 位，已在 R1563/R1586 的整 normal
form 中保留。若 $t^h$ 与该 packet 配对，存在整数 $q$ 使
$$
h+N=m+q(p+1).
$$
在未计入源分母前，外系数为 $p^q$。
高于第 2 节已比对的窗口时，直接返回原整 FP 多项式，而不再用
尚未逐槽比较的无限 log。准确地，$\mathscr L_p(X(t))/p$ 的
系数全在 $p^{-1}W$；其中唯一可能的非整部分是
$
\frac{X(t)^p-X(t)^{2p}/2}{p}\pmod {W[[t]]}.
$
Freshman 恒等式表明其模 $p$ 分子只支持 $p\mid h$ 的次数。
因此 $p\nmid h$ 的系数整，$p\mid h$ 的系数也至多有一个
$p$ 分母，包括 $h=p^2$ 及更高次数。

若 $p\nmid h$ 且 $h>m+p+1$，必有 $q\ge2$。
若 $p\mid h$ 且 $h\ge3p$，必有 $q\ge3$，除去唯一可能的
一个 $p$ 分母后仍至少为 $p^2$。
故除已列的 $h=p,2p$ 外，所有再高项都达到 $p^2$。
这是对 FP.10 本身的完整截止；它使用原真实 tame 权和实际
integral normal form，不把高次 literal log 的系数或一般
ramified 误差无证替入。

在普通解析单位中，升高 $h$ 只增加在 $t=0$ 的消失阶。
HT/R1477 的 raw 靶误差起 $q^{p^2d}$，原 bounded-root/node
误差有相同余量；对本篇至多一次额外除 $p$ 和实际最高
$N=m+2$ 的有限读取，R1563.8 的原估计可保守加强为
$$
p^2d-4d>2e+(m+2)d\qquad(p>37).
$$
所以这些深余不会经一次或两次 $(e,e)$ normal 归约回到
当前系数。该论证先在真节点使用整 dualizing 极界；
不从 punctured ordinary 上的形式相等推无极性。

## 5. 完整 ordinary analytic 卷积

记 $\mathcal A_s^{<p}(\Omega)$ 为已付 R1567.18/20 的同一局部
解析读取；它含完整 $F=\nu(\Omega)\bmod p^2$、所有低源整系数、
literal $H_0$、原 Hensel 根和两条 critical 边界。
则本篇的完整 ordinary analytic 部分为
$$
\boxed{\begin{aligned}
\mathcal A_s^{\rm an}(\Omega)
={}&\mathcal A_s^{<p}(\Omega)\\
&+pR_m\left\{
-\frac85\,\vartheta_s^p\bar\lambda_{1,s}^{\,p}
             \Gamma_{m+1,s}(T)\right.\\
&\hspace{28mm}\left.
+r\sum_{j=1}^{m+1}
 \vartheta_s^{p+j}\bar\lambda_{p+j,s}
 \frac{(j)_{m+1-j}}{a_{m+1-j}}
 \Gamma_{m+1-j,s}(T)
\right\}\pmod{p^2}.
\end{aligned}}
\tag{1595.12}
$$
原每个 full 节点的 trace、ramification 和 frame 系数仍在式外
按原 Čech–Serre 方向乘入，不另加由换端猜出的比例。
新增一整行只依赖原 $T$ 和固定物理 source，不含可逐节点任选的
$T_1$。低段里的实际 $T_1$ 则继续完整保留。

此式是原 FP.10 在该已经规定的 analytic 单位上的求值：
第 2 节保了 $X^p$ 的混合项，第 4 节保了另一个可能分母。
不是先对若干局部项取 log 再假定它们各自是 cocycle。

## 6. 新高源的物理显示读取

高 $\lambda$ 也无需作为新自由量引入。原字面
$$
\frac{d}{db}\log G(b)^2=-\frac{6(b+1)}{r(b)},\qquad r(b)=1-b^3,
$$
和同 frame 的 R1477.14 给
$$
\frac{d}{dt}\log g_s(t)
=-\frac{6B_{1,s}}{r_s}\,
(\mathcal B_s(t)+1)\Delta_H(t)L_s(t)^2 .
\tag{1595.13}
$$
这条整来源的特征 $p$ 式保留实际 $\mathcal B_s(0)$、$B_{1,s}$、
$L_{1,s}$ 和已由 R1511/1516 固定的首个高共振。
在所读窗口 $\Delta_H=1-t^{p+1}+O(t^{2p+2})$，故
$$
\boxed{\begin{aligned}
\bar\lambda_{p+j,s}
=-\frac{6B_{1,s}}{j r_s}\Big\{
 &[t^{p+j-1}](\mathcal B_s+1)L_s^2\\
 &-[t^{j-2}](\mathcal B_s+1)L_s^2
\Big\},\qquad1\le j\le m+1 .
\end{aligned}}
\tag{1595.14}
$$
负指数系数取零，特别 $j=1$ 的第二项为零。
最高次数 $p+m<2p+2$，所以没有删去本窗口内的 Honda
Wronskian 项。它与原 $\Gamma_j$ 使用同一个物理 map/Hodge
数据；不能以一个任取的水平周期或任取 Hasse 根代替。

## 7. 三个支持 CM 的解析接口与仍保留的静态部分

在支持 CM 处先使用 R1555/R1576 的真实 good full-six 图：
$u_b=z u_F$、$\nu_F=-z^2b^{-2}\nu_b$，
$\mathcal S_\xi(t)\in tW[[t^3]]$、$L_\xi\in W[[t^3]]$。
原 analytic 单位必须是
$$
g_\xi^{\rm an}(t)=
\frac{G(b_\xi(t))^2}{C_\xi t^{6a_\xi}},
\qquad
a_1=2,\ a_\zeta=a_{\zeta^2}=-1,
$$
按同一固定常数归一后取零常数 log。
这个单位属于 $W[[t^3]]^\times$，所以
$$
\lambda_{h,\xi}=0\quad(3\nmid h),\qquad \lambda_{1,\xi}=0.
\tag{1595.15}
$$
因此 (1595.10) 的 CM analytic 返回为零；
(1595.9) 的高段则仍须保留其中 $p+j\equiv0\pmod3$，
亦即 $j\equiv1\pmod3$ 的全部项，不能全删。

(1595.12) 在每个已运输的 good full 节点上使用同一
$\Gamma_{N,\xi}$、$\vartheta_\xi$ 和原 bounded root，再按既有
full trace/ram3/6 下降。式 (1595.14) 的普通 $r_s^{-1}$ 写法不在
CM 生搬；该处直接读上述真正 good analytic 单位。

原被除出的 $t^{6a_\xi}$、$C_\xi$、static node unit
$\sigma_\xi$ 和 vertical twister 仍是原另外的 transition。
R1576.20（其静态两核按 R1597 更正）只给指定 $N=m$ 的一 p block，不能据本篇解析
计算把剩余 static/p-return 或另一接口设零。
各 frame 变化若为 coboundary，只在原全部 transition
总和中相消。

## 8. 同一个 whole-MW 子格上的使用

取 R1560 的真正全局 reference 与原有限 Hecke 生成：
$$
F_a=\Psi_*(a),\qquad T_a=S(\overline{\iota(ae_*)}).
$$
(1595.12) 新增的全部项均是这个 $T_a$ 的显式线性读数，
因此可逐原 Hecke 基加入 R1563/1567 的完整矩阵。
没有改变 $F_a$ 的同参考首 p 位，也没有添加任意 regular 向量。

whole-MW 仍只取
$$
a=-d_\zeta(Q^2r+Qs),\qquad(r,s)\in M^{\rm sat},
$$
并保同一 $I/pI$ 与允许的 $V_\mathcal M$。
同一个新局部系数为单位不推出该受限全行非零；
新高段与低解析、CM/static、所有节点和 fixed-P 原总类的
最终组合仍须实际求和。

## 来源与独立核验

- FP.8--10：完整 Picard 类先投影再除 $p$；本篇 §2 的有限
  二项式展开逐项保留原式的全部截断。
- R1567.3--4、1567.8--20：同一个 $R_m$、两个静态槽、低解析
  全式及真实 critical normal。
- R1546/R1576：实际 pure normal 的全部范围、原 $p$ 进位格。
- R1586：$h=p$ 的真正外 $p$ 和共同剩余值；其更细参考不被误用。
- R1477.9、12--17、R1511/1516：实际 Honda 靶、Hasse–KS、
  physical 高 jet 与全部固定初值。
- R1555/R1576：有向 bounded root、good CM 图、物理 $\mu_3$
  和原 trace/ramification。
- O2 已亲读本稿 §§2、4、6，独核 FP 的高 literal 系数、$2p$
  槽的正合消失、普通 dlog/KS 的高 jet 尺度；并给出 §4 直接
  对整 FP 多项式作全部高尾截止的加强。另独核 (1595.9) 的
  整个高区间、两个分部符号及 $N=0$ 端点；未将 high source
  系数替换成低源。
  
全文没有数学程序或新有限探针。原 fixed-P 完整共链与
O4 饱和 $I/pI$ 末门仍 OPEN。

**根复核。** root 全读本篇及 R1567，重核 R1477 §§4–5 的物理靶/KS；独核 (1595.6) 的整数混合项、整个 $p+j$ 窗口及 $N=0$ 端、$-8/5$ 返回尺度、$2p$ 实际正合性、直接从整 FP 作的任意高尾截止及 CM 三支持支。未执行数学程序。这里闭合的是规定 analytic 过渡的读取，原完整共链及饱和格末门仍 OPEN。
