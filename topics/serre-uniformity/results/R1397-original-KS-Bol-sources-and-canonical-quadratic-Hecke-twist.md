# R1397：原 KS 规范的二、三阶 Bol 源及 canonical 二次 Hecke twist

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；global_route。

**已证明。** R1394 的 $N^2/N^3$ 不是无来源的形式导子：它们分别来自原 weight-$p-1$ cusp form 的二阶 Bol，以及先乘原 Hasse 后的三阶 Bol。本文给出全局 Frobenius Hodge 线构造、原 KS 的全部常数、真实 $q_6$ 归一、完整极界和 full-six Hecke 返回。

二阶输出在 canonical Igusa 归一中与原 Hecke 作用相容；三阶输出准确带二次特征 $\left(\frac Np\right)$。它不因 $N\equiv1\pmod3$ 自动消失。本文不将三阶输出认作原同一个 $\mathcal R$ 模中的端同态，不支付新的 Lie 格单位运输，也不证明原 $I/pI$ 共同根排除。

## 1. 原基曲线、椭圆族与两种不同微分

保持 R1275、R1307、R1394：
$$
p=6n+5\equiv11\pmod {12},\quad m=3n+2,
$$
$$
E':b^3+z^3=1,\quad B=b^3,\quad r=z^3=1-B,\quad
A=bQ(B),\quad A_1=-Q_0,
$$
$$
U=\gamma_E bz,\quad V=v_0(b^3-z^3),\quad
V^2=U^3+v_0^2,
$$
$$
\omega_E=dU/(2V)
=\kappa_E\,dz/b^2=-\kappa_E\,db/z^2,\qquad
\kappa_E^2=-1/\gamma_E.
\tag{1397.1}
$$
$D=d/\omega_E$ 是**基曲线**上的导子，$DU=2V$。

同一个 good 椭圆族是
$$
\mathscr E_g:\ Y^2=X^3+3bzX+(1-2b^3),\qquad
\varpi_g=dX/(2Y).
\tag{1397.2}
$$
$\varpi_g$ 是族的 Hodge 微分，不是 $\omega_E$。在需要完整 fine level 的论证中，把这些原式拉回原共同 full-six 曲线；不把 $E'$ 擅称为整个 $X(6)$。

原 R1257 (1257.5) 为
$\operatorname{KS}(\varpi_b^2)=db/(2r)$。good 变化是
$r=q^6,z=q^2,\varpi_b=q^{-1}\varpi_g$。因此准确有
$$
\boxed{\quad
\operatorname{KS}(\varpi_g^2)
=\frac{db}{2z^2}
=-\frac{\omega_E}{2\kappa_E}.
\quad}
\tag{1397.3}
$$
记 $c_{\rm KS}=-1/(2\kappa_E)$。

原 canonical Hasse 和 cusp 输入在这个 good frame 中为
$$
\mathrm{Ha}_g=zA,\qquad
\mathcal F_{T,g}=12zT,\qquad
f_1=\mathrm{Ha}_g/A_1=zA/A_1,
$$
$$
T\in\mathscr T=k[B]_{\le n}\oplus b^2k[B]_{<n}.
\tag{1397.4}
$$
确实，原 $b$-frame 是
$\mathrm{Ha}_b=r^{n+1}A$、$\mathcal F_{T,b}=12r^{n+1}T$；
weight-$p-1$ 的 frame 变化乘 $z^{-m}$，而 $3(n+1)=m+1$，给 (1397.4)。

## 2. Bol 的全局定义，不要求全局水平 f0

在原 fine 曲线记 Hodge 线为 $\mathcal L$、Gauss–Manin 丛为 $\mathcal H$，采用原极化行列式和 KS。负权 Bol 算子是
$$
\mathrm{Bol}_2^-:\mathcal L^{-1}\longrightarrow\mathcal L^3,
\qquad
\mathrm{Bol}_3^-:\mathcal L^{-2}\longrightarrow\mathcal L^4.
\tag{1397.5}
$$
它们来自同一个 rank-two connection；这里只用阶数 $2,3<p$。

为明示构造及其号，在 (1397.3) 的恒定 KS frame 中取
$v=\varpi_g$ 和 $e$，使
$$
\nabla_Dv=c_{\rm KS}e,\qquad
\nabla_De=d\,v,\qquad
-c_{\rm KS}d=U/4.
$$
最后一个等式正是原 PF/Lamé 方程
$(D^2+U/4)f_1=0$ 的同一 Gauss–Manin 系数。

对 $\mathcal L^{-1}$ 的局部系数 $f$，取
$f e-(Df/c_{\rm KS})v$，其连接的 $e$ 槽为零，剩余 $v$ 槽准确为 $-c_{\rm KS}^{-1}(D^2+U/4)f$。再用 KS 除以 $c_{\rm KS}$ 后得到负号的二阶式；本文的 $\mathrm{Bol}_2$ 规范取这一最高槽的**负投影**，以 Tate 展开的 $(q\,d/dq)^2$ 固定其号。对 $\mathcal L^{-2}$ 的系数 $f$，在 $\operatorname{Sym}^2\mathcal H$ 中取
$$
f e^2-\frac{Df}{c_{\rm KS}}ve+
\left(\frac{D^2f}{2c_{\rm KS}^2}-\frac{df}{c_{\rm KS}}\right)v^2.
$$
其两个较低槽同样消去；剩余最高槽乘 $2$。这两种构造只用连接、KS 与行列式，所以在换 frame 后相容。于是 good frame 的准确公式为
$$
\boxed{\quad
\mathrm{Bol}_2^-(f)
=c_{\rm KS}^{-2}(D^2+U/4)f
=4\kappa_E^2(D^2+U/4)f,
\quad}
$$
$$
\boxed{\quad
\mathrm{Bol}_3^-(f)
=c_{\rm KS}^{-3}(D^3+UD+V)f
=-8\kappa_E^3(D^3+UD+V)f.
\quad}
\tag{1397.6}
$$
因为 $DU=2V$，三阶式中的零阶项就是 $V$，没有另一个 $2$。

特征 $p$ 下，Frobenius 拉回线
$F_X^*\mathcal L\simeq\mathcal L^p$ 有 canonical Cartier connection；局部 frame $v^p$ 水平，transition 为 $p$ 次幂。故 (1397.5) 可以分别张量这条平坦线和其平方，得到真正的全局算子
$$
\boxed{\quad
\mathrm{Bol}_2:\mathcal L^{p-1}\to\mathcal L^{p+3},
\qquad
\mathrm{Bol}_3:\mathcal L^{2p-2}\to\mathcal L^{2p+4}.
\quad}
\tag{1397.7}
$$
它们在同一 good frame 中仍由 (1397.6) 表示。这里没有选一个全局水平 $f_0$，也没有将原 Gauss 共振源设为零；水平的是明确的 Frobenius Hodge 因子。

在原 Tate frame，KS 是 $dq/q$，二阶、三阶算子分别具有
$(q\,d/dq)^2$、$(q\,d/dq)^3$ 的 Fourier 展开。这由上述连接投影在 Tate frame 中直接计算，亦固定了 (1397.6) 的符号。

## 3. 二阶源的全部比例

R1279 与 R1394 给同一个原算子
$$
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b
$$
以及准确 gauge
$$
(D^2+U/4)(zT)=\frac{z^2}{\kappa_E^2}\mathscr DT.
\tag{1397.8}
$$
代 (1397.4)、(1397.6) 得
$$
\boxed{\qquad
\mathrm{Bol}_2(\mathcal F_T)_g=48z^2\mathscr DT.
\qquad}
\tag{1397.9}
$$

对 centre 输入 $S$，原 weight-$p+3$ KS section 是
$$
\mathcal F_{\rm cent}(S)_b=12r^{n+2}S,\qquad
\mathcal F_{\rm cent}(S)_g=12z^2S.
\tag{1397.10}
$$
原 Igusa 映射直接给
$$
\Phi_{p+3}^{\rm cusp}(\mathcal F_{\rm cent}(S))
=\frac{S\,db}{uA}.
$$
因此二阶恒等式也可写成
$$
\boxed{\quad
\mathrm{Bol}_2(\mathcal F_T)
=4\mathcal F_{\rm cent}(\mathscr DT).
\quad}
\tag{1397.11}
$$
这些都是完整 section 等式，不仅是 SS 评价或首项。

## 4. 三阶源正是 R1394 的实际 N³

记
$$
N=\kappa_E f_1^2D,\qquad S_T=N^3(T/A),\qquad
\mathcal H_T=(5b^2A-3rA')\mathscr DT-rA(\mathscr DT)'.
$$
R1394 已付
$$
S_T=\frac{r^2A^4}{A_1^6}\mathcal H_T.
\tag{1397.12}
$$
由 $(D^2+U/4)f_1=0$ 逐项展开，有准确共轭式
$$
(f_1^2D)^3(f/f_1^2)
=f_1^4(D^3+UD+V)f.
\tag{1397.13}
$$
而同一个 modular 输入满足
$$
f_1^2(T/A)=\frac{\mathrm{Ha}_g\mathcal F_{T,g}}{12A_1^2}.
$$
因此 (1397.6)、(1397.12)–(1397.13) 给
$$
\boxed{\quad
\mathrm{Bol}_3(\mathrm{Ha}\mathcal F_T)_g
=-96z^2\mathcal H_T.
\quad}
\tag{1397.14}
$$
特别
$$
\boxed{\quad
S_T=-\frac{f_1^4}{96A_1^2}
\,\mathrm{Bol}_3(\mathrm{Ha}\mathcal F_T)_g.
\quad}
\tag{1397.15}
$$
右边的 $f_1^4$ 是原 good-frame 函数。它不能从无穷远行中丢掉，或在换 Hodge frame 时当作任意标量。

R1394 (1394.21) 因而成为
$$
\boxed{\quad
\partial_\lambda^3L_\lambda(T)
=-\frac{1}{96A_1^2}
\operatorname{Res}_{b=\infty}
K_\lambda f_1^4
\,\mathrm{Bol}_3(\mathrm{Ha}\mathcal F_T)_g\,db.
\quad}
\tag{1397.16}
$$
$f_1^4$ 与 (1397.14) 中的 $z^2$ 合成 $z^6=r^2$，所以 (1397.16) 的被积式确在原 $b$ 函数域中。它不是在另一椭圆点或另一 Fourier 槽重新定义的泛函。

## 5. 完整 holomorphy、cusp 归一和 Katz 形式

在所有有限 good 点，$\mathscr E_g$ 的 discriminant 为非零常数，(1397.9)、(1397.14) 的系数均为多项式；包括 Hasse 的全部零点，不出现 SS 极。

在每个原无穷点，$b,z$ 各有一阶极。相对 Tate frame，$\varpi_g$ 有半阶零；本篇所有权均为偶数，所以得到整数 section 阶。三个相关输入的最高系数极阶及权的一半为
$$
\begin{array}{c|c|c}
\text{section}&\text{good 系数的最大极阶}&\text{权}/2\\
\hline
\mathcal F_T&m-1&m\\
\mathrm{Bol}_2\mathcal F_T&m+1&m+2\\
\mathrm{Bol}_3(\mathrm{Ha}\mathcal F_T)&2m+2&p+2
\end{array}
$$
最后 $2m+2=p+1$。所以三者在每个 cusp 都至少一阶零；在原 fine cover 上仍是 cusp section。$r_0$ 回返也不添加新的极。

令 $\theta_6$ 为原 Katz 导数，其 Fourier 作用为
$q_6d/dq_6$，权增加 $p+1$。原 $q=q_6^6$，Hasse 的 Tate 展开为一。因此 q-expansion 原理在同一个原 fine 空间给
$$
\boxed{\quad
\theta_6^2\mathcal F_T
=36\,\mathrm{Ha}^2\mathrm{Bol}_2(\mathcal F_T)
=144\,\mathrm{Ha}^2\mathcal F_{\rm cent}(\mathscr DT),
\quad}
\tag{1397.17}
$$
$$
\boxed{\quad
\theta_6^3\mathcal F_T
=216\,\mathrm{Ha}^2
\mathrm{Bol}_3(\mathrm{Ha}\mathcal F_T).
\quad}
\tag{1397.18}
$$
两边的权分别为 $3p+1$、$4p+2$，完全一致。没有先反除 Hasse 再假设所得 quotient 正则；正则性由 §§3–5 的实际公式证明。

同一 cusp 尺度还可独立核对。若 $z\sim\rho b$、$\rho^3=-1$，则
$c_{4,g}\sim-144\rho b^2$、$c_{6,g}\sim1728b^3$；
与 Tate $c_4=1,c_6=-1$ 比较，good frame 单位 $c$ 满足
$c^4=-1/(144\rho)$、$c^6=-1/1728$。这些原常数使 (1397.9)、(1397.14) 对 $a_1$ 的比准确为 $1/36$、$1/216$，与 $q=q_6^6$ 同步，不存在额外六层相位。

## 6. 标准 full-six Hecke 与 canonical raw Hecke 的区别

对 $(N,6p)=1$，保持 R1257 的标准 full-six 对应 $C_N$、原 $G/G'$ 及真实 $r_0$ 返回。由 Tate 展开或自然连接构造，
$$
C_N^{(p+3)}\mathrm{Bol}_2
=N^2\mathrm{Bol}_2 C_N^{(p-1)},
$$
$$
C_N^{(2p+4)}\mathrm{Bol}_3
=N^3\mathrm{Bol}_3 C_N^{(2p-2)}.
\tag{1397.19}
$$
乘 Hasse 的映射与标准 good-Hecke 相容：相差的权为 $p-1$，对每个 $d\mid N$ 都有 $d^{p-1}=1$，且 Hasse 的 Fourier 展开为一。$\mathrm{Bol}_2,\mathrm{Bol}_3$ 也与同一个 $r_0$ 换标记相容。因此式 (1397.19) 包括 inert 返回，不只是 split 的一半对应。

必须进一步重新支付原 full norm。若 weight 为 $w$，几何 Igusa 映射中的幂为 $u^{1-w/2}$；原 $u$ 的 full norm 角色为
$\operatorname N^{m+1}$。所以该角色的指数为
$$
\chi_w=(m+1)(1-w/2)\pmod {p-1}.
$$
R913 (913.36)–(913.39) 的两个实际修正给原对应的因子
$N^{-\chi_w-(w-2)}$。本次四个权的完整表是
$$
\begin{array}{c|c|c}
w&\chi_w&\text{原对应相对 }r_0^{\epsilon_N}C_N\text{ 的幂}\\
\hline
p-1&m+1&m+1\\
2p-2&m+1&m+1\\
p+3&m-1&m-1\\
2p+4&-2&-2
\end{array}
\tag{1397.20}
$$
这一计算在普通开上适用于各个实际有理 Igusa 微分；输出在紧化上的极界不能省略，见下一节。

记这四种 canonical 原作用为 $\mathsf H_N^{(w)}$。结合 (1397.19)–(1397.20) 得
$$
\boxed{\quad
\mathsf H_N^{(p+3)}\mathrm{Bol}_2(\mathcal F_T)
=\mathrm{Bol}_2(\mathsf H_N^{(p-1)}\mathcal F_T),
\quad}
\tag{1397.21}
$$
但三阶为
$$
\boxed{\quad
\mathsf H_N^{(2p+4)}
\mathrm{Bol}_3(\mathrm{Ha}\mathcal F_T)
=\left(\frac Np\right)
\mathrm{Bol}_3(\mathrm{Ha}\,
\mathsf H_N^{(p-1)}\mathcal F_T).
\quad}
\tag{1397.22}
$$
第三行的比是 $N^{-2}N^3/N^{m+1}=N^{-m}$，准确等于二次特征。这个特征与原 $\chi_{-3}$ 的 even/odd 分类不同，不因 $N$ 属于 even-Hecke 自动为一。

若人为把第三输出再乘 $N^m$，当然可以写一个未扭的矩阵关系；本文不把这种重命名叫作 canonical 原 target，也不据它给出 $N$-固定线或实际 Lie 格的单位同构。

## 7. 原 Igusa 微分和 primitive 的全部边界

在原 $I:u^m=r^{n+1}A$ 上，二阶输出确为
$$
\Phi_{p+3}^{\rm cusp}(\mathrm{Bol}_2\mathcal F_T)
=4\,\frac{\mathscr DT}{uA}\,db.
\tag{1397.23}
$$
它的 exact primitive 正是 R1206 的
$4r\,u^{-1}(T/A)'$；该原 primitive 的 SS $p$ 阶项须保持，本篇不另作不合法的低极归一。

三阶输出的 $b$-frame 系数由 (1397.14) 变为
$-96r^{2n+3}\mathcal H_T$。因为
$u^{p-1}=r^{2n+2}A^2$，准确有
$$
\begin{aligned}
\Phi_{2p+4}^{\rm cusp}
\bigl(\mathrm{Bol}_3(\mathrm{Ha}\mathcal F_T)\bigr)
&=-8\,\frac{\mathcal H_T}{u^2A^2}\,db\\
&=8\,d\!\left(\frac{r\,\mathscr DT}{u^2A}\right).
\end{aligned}
\tag{1397.24}
$$
第二行直接用
$u'/u=b^2/r-2A'/A$ 验证，保留完整的 $\mathcal H_T$。

设 $P_{3,T}=r\,\mathscr DT/(u^2A)$。它的所有极界为：

- 在原 generic SS 点，$u$ 为参数、$A$ 阶为 $m$，故 $P_{3,T}$ 极阶至多 $m+2<p$，微分极阶至多 $m+3<p$。
- 在三个 $r=0$ CM 点，$\operatorname{ord}r=m$、$\operatorname{ord}u=n+1$，故 primitive 至少为 $n$ 阶零。
- 在每个无穷点，$u\sim\xi_\infty b^2$、$\deg A=m-1$、$\deg\mathscr DT\le m-1$，primitive 至少一阶零。

所以 (1397.24) 的 primitive 没有未列出的 CM 或无穷远极。在这个**固定曲线、固定极界和无穷远零**的空间内它唯一：两个 primitive 之差是 $p$ 次函数；若有极，其阶至少 $p$，与上述所有极界矛盾，故为常数，再由无穷远零锁为零。

这一唯一性不自动适用于把任意 Hecke 对应逐支拉回后的较大极界。本篇不声称 primitive 层的 Hecke 回返没有 $p$ 次补项。

R1394 的同一个无穷远多项式还具有完整的原函数域身份：
$$
\boxed{\quad
S_T\beta_{\rm bd}
=-\frac1{8A_1^6}\left(\frac{u^3}{r}\right)^p
\Phi_{2p+4}^{\rm cusp}
\bigl(\mathrm{Bol}_3(\mathrm{Ha}\mathcal F_T)\bigr)
=d\!\left(-\frac{ur^2A^5\mathscr DT}{A_1^6}\right).
\quad}
\tag{1397.25}
$$
右边的 primitive 在所有有限点正则，只有原无穷点的极，极阶至多 $3p-1$。式中显示的 $p$ 次因子不能省略。这解释其 Cartier 为零，也说明 R1394 的完整无穷远行并不因为 SS 值为零而消失。

## 8. 与原 I/pI 的范围

本篇支付了 R1394 (1394.24) 中其余无穷远行的实际高权来源，而不只是将它称作一个形式伴随。所有 $T$、good frame、KS、full-six 和 Frobenius Hodge 因子都来自原对象。

但是高权 Hecke covariance 与原 $\mathcal R_W$ 模内闭合是不同的命题。特别：

- (1397.16) 保留 $f_1^4$ 以及完整 $K_\lambda$；不能把它们从 Hecke 对应中提出。
- (1397.22) 的 canonical 第三输出有真正二次 twist。
- (1397.24) 的有限极和 (1397.25) 的无穷远极是两种原同源表达，二者之间有显示的 $p$ 次函数。
- 本篇没有将任何这些关系在 $I/pI$ 中的相消改成其 ambient $\mathcal R_k$ 像中的相消。

所以原任务仍为同一个
$\mathbb T=\eta\mathbb V-\xi\mathbb U$ 的
$L_\lambda(\mathbb T)\ne0$，并保原一次列、inactive 因子和全 $\kappa$-socle。本篇不以 theta 的一般交换公式宣称这个目标完成。

## 来源与核验

- [R1275](R1275-original-marked-elliptic-Lame-CM-period-and-bounded-primitive.md)、R1279：同一 good family、$\kappa_E$、原 PF/Lamé gauge。
- [R1257](R1257-original-highest-Hecke-source-and-finite-CM-reachability.md) §§2–4：原几何 KS、尖点 $1/6$、full-six 返回和实际 $\mathcal F_T$。
- [R913](R913-original-Igusa-Cartier-functional-and-two-CM-companions.md) (913.36)–(913.39)：普通开上的两个完整 raw-Hecke 修正；本篇逐权重新代入，不省 nonsquare norm。
- [R1394](R1394-original-Mobius-raising-infinity-row-and-Hasse-boundary.md)：$N^2/N^3$、同一个 $S_T$、完整无穷远行及原 $I/pI$。
- [R1206](R1206-original-PS-return-explicit-primitive-and-p-poles.md)、R1229：原二阶 primitive 与全部 SS $p$ 极。
- R952/R1257：原 $\theta_6$ 的 $q_6$ 归一及 q-expansion 原理。

全文为纸面证明，未运行数学程序。O2 独立核了二、三阶共轭、$48/-96$、$36/216$ 和 $144/216$ 的全部原尺度；Frobenius Hodge 线的全局构造在 §2 自证。未增加任何数学探针，未重跑已有窗口。
