# R106：真实材料核心的 Gauss12 测度余项与浮点规则分层合同

**已证明：下列条件误差恒等式、完整物理参数列导数界、两层积分误差传递，以及理想 Gauss12 第六 Peano 核的有理绝对值包围。** 本条不宣称当前某个有限核心已经取得数值误差证书。实际 binary64 节点、权、逆弧长误差、累计和及中心归一化仍须按本条合同绑定后才可代入。

本条支付的是此前尚未支付的有限求积责任。它引用 [R102](R102-true-material-core-finite-Fourier-tail.md) 的真材料导数递推、[R104](R104-original-core-contour-and-complete-window-convolution-tail.md) 的原核心/窗口区分及 [R105](R105-complete-true-position-Wiener-exponential-tail.md) 的真积分位置定义，不重算这些结果，不把它们的 Fourier 尾界改称浮点 Gauss 误差。

## 1. 实际来源、变量与适用范围

本次只读绑定的原材料模块是 scripts/resume_transfer/material_flattened_support_core.py，SHA256：

    1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20

原 PlanarSupportCore 来源 SHA256：

    a529904e265ddc95635c6c6601ea173eb0e1383a75e458d3eaee024fe7078ead

原 _support_fields 的 theta 参数是材料弧长，以下记为 $u$；返回的 phi 才是支持函数的正常角 $\varphi$。前缀计算角 $\psi$ 是第三个变量。本条积分、变差和导数均在 $u$ 中，不把 $D_\varphi$、$D_u$、$D_\psi$ 混用。

设真实三重周期为 $T=2\pi/3$，$L=T/2$，保护半宽、过渡宽度为 $S,b>0$，且 $S+b<L$。原窗口的准确多项式是

$$
W_4(t)=126t^5-420t^6+540t^7-315t^8+70t^9,\qquad
W_4'(t)=630t^4(1-t)^4.
\tag{1}
$$

它接常数后只有 $C^4$ 正则性。令 $x=u-L$，在 $|x|\le S$ 取 $W=0$，在 $|x|\ge S+b$ 取 $W=1$，过渡段取 $W_4((|x|-S)/b)$，并令 $\chi=1-W$。原函数为避免相消而在 $t=1/2$ 两侧使用对称写法；在准确实数多项式中这不是新的接头。

本条先对一致的真积分核心证明误差公式。原代码中的浮点 period、halfperiod、网格端点、窗口求值、相位求值与这个真对象的差异属于第 5、9、10 节的显式误差项。不能对带舍入分支的程序输出本身假定 $C^4$ 或更高正则性。

原构造器允许配置 quadrature_order；本条理想 Gauss12 常数只适用于已绑定的实际阶数为 12 的调用。其他阶数仍可使用第 3 节的一般恒等式，但不能沿用这里的十二节点核常数。

## 2. 物理支持参数与外层坐标

原构造器逐字定义

$$
(a_1,\ldots,a_M)=(q,\mathrm{corrections}_1,\ldots,\mathrm{corrections}_{M-1}),
\qquad m_j=3j,
$$

$$
\rho(\varphi)=1+\sum_{j=1}^M(1-m_j^2)a_j\cos(m_j\varphi),\qquad
u=\varphi+\sum_{j=1}^M\frac{1-m_j^2}{m_j}a_j\sin(m_j\varphi).
\tag{2}
$$

因此在这一明确来源中，$q=a_1$ 是第一支持系数，未同时缩放其他系数。原 _support_fields 中的参数列是对每个独立物理 $a_j$ 的导数。原 WarpedBVP 的设计分支固定这个首系数，外层第一未知为加性 $\delta$；固定度量分支用第一未知 $\log(q_{\rm actual}/q_{\rm seed})$，其余支持尺度由冻结的 gauge 确定。只有在相应真实外层才乘这些尺度。

若另一个合法输入采用 $a_j=a_j(q,\ldots)$，则必须完整使用

$$
\partial_q F=\sum_{j=1}^M(\partial_{a_j}F)\,\partial_q a_j.
\tag{3}
$$

本条的单列式不能把这种多模参数化的 $q$ 导数冒作第一模导数。特别是高阶参数误差界不能省掉某列，仅因为当前设计的某个外层缩放恰为零。

## 3. 带五阶导数跳跃的 Peano 恒等式

令 $I=[a,b]$、$h=b-a>0$。设 $f\in C^4(I)$，$f^{(4)}$ 绝对连续，且 $f^{(5)}$ 有一个有界变差的一侧代表。定义有限测度

$$
\mu=Df^{(5)}.
$$

对本条有限分片光滑的函数，

$$
\mu=f^{(6)}(u)\,du+
\sum_{\xi\in(a,b)}[f^{(5)}]_\xi\,\delta_\xi,\qquad
[f^{(5)}]_\xi=f^{(5)}(\xi+)-f^{(5)}(\xi-).
\tag{4}
$$

取任意实节点 $\widehat u_i\in[0,1]$ 与权 $\widehat w_i$，定义

$$
\delta_j=\frac1{j+1}-\sum_i\widehat w_i\widehat u_i^j
\quad(0\le j\le5),
$$

$$
\widehat K_6(t)=\frac{(1-t)^6}{720}
-\frac1{120}\sum_i\widehat w_i(\widehat u_i-t)_+^5.
\tag{5}
$$

则有准确恒等式

$$
\begin{split}
\int_a^b f(u)\,du-h\sum_i\widehat w_i f(a+h\widehat u_i)
={}&
\sum_{j=0}^5
\frac{h^{j+1}}{j!}\,\delta_j f^{(j)}(a+)\\
&+h^6\int_{(a,b)}
\widehat K_6\!\left(\frac{u-a}{h}\right)\mu(du).
\end{split}
\tag{6}
$$

这里 $f^{(5)}(a+)$ 是左端点在本 panel 内的一侧值。只计 panel 内部的原子；相邻 panel 的共同端点不重复计数。$h=0$ 的准确积分与规则同时为零，可单独处理。

**证明。** 从有界变差代表的基本积分公式出发，连续积分五次，得到

$$
f(x)=\sum_{j=0}^5\frac{f^{(j)}(a+)}{j!}(x-a)^j
+\frac1{120}\int_{(a,b)}(x-u)_+^5\,\mu(du).
\tag{7}
$$

先对有限个光滑片和阶跃的 $f^{(5)}$ 可逐次积分直接验证；一般有限测度情形由相同积分公式和有限测度 Fubini 定理成立。把积分减求积的线性泛函作用于 (7)。多项式项给出 (6) 的第一行，截断幂给出 $h^6\widehat K_6$，即得结论。对复数可分别作用于实部、虚部；对有限维向量或矩阵可使用同一个线性恒等式和相应的测度全变差。证毕。

若 $A_j\ge |f^{(j)}(a+)|$、$V_5\ge|\mu|((a,b))$，则

$$
|E_I(f)|\le
\sum_{j=0}^5\frac{h^{j+1}}{j!}|\delta_j|A_j
+h^6\|\widehat K_6\|_\infty V_5.
\tag{8}
$$

对没有内部跳跃的单一光滑片，可取

$$
V_5\le h\sup_I |f^{(6)}|.
\tag{9}
$$

若分别取得全部参数列的欧氏误差 $e_j$，完整矩阵的 Frobenius 误差至多为 $\sqrt{\sum_j e_j^2}$。单列最大值只能作为明确的列最大范数，不能无因子地称为完整矩阵二范数。

## 4. 理想 Gauss12 核与核的符号

理想十二节点 Gauss–Legendre 规则在 $[0,1]$ 上准确积分 degree 至多 23 的多项式，故 (6) 的六个 $\delta_j$ 均为零。若另有经过有理包围证明的常数

$$
C_6\ge \sup_{0\le t\le1}|K_6(t)|,
\tag{10}
$$

则可直接在 (8) 使用 $C_6$。

这里必须包围绝对值。事实上

$$
\int_0^1 K_6(t)\,dt
=\left(\int_0^1-\sum_iw_i\,{\rm evaluation}_{u_i}\right)
\frac{u^6}{720}=0.
\tag{11}
$$

因此非零的 $K_6$ 必变号，不能假定它为正。逐节点排序分成 13 个多项式区间、对各段 Bernstein 系数取绝对值的有理上界，才是一种合法的全核证书。根与权的包围误差也须纳入该证书。该理想规则的证书不等于实际 NumPy 节点和权的证书。

### 4.1 已实际支付的理想核包围

本次有理源 [gauss12_peano_sixth_kernel.mjs](../scripts/resume_20261128/analytic/gauss12_peano_sixth_kernel.mjs) 给出

$$
\frac{1376986}{10^{16}}
<\|K_6\|_\infty
<\frac{137736}{10^{15}}=1.37736\times10^{-10}.
\tag{10a}
$$

这里两端是对实际完整有理输出作准确分数比较后选取的简短界；显示小数本身不承担向外舍入证明。原准确上界的十进制显示约为 $1.3773599260142278\times10^{-10}$，点值下界约为 $1.3769861081570292\times10^{-10}$。

计算及其完整性依据如下。用准确整数系数构造 $4096P_{12}(x)$，在 $[0,1]$ 的 $1/128$ 网格找到六个互不相交的异号区间，各作 64 次准确二分。偶对称性给出另外六根；次数为 12 已排除遗漏或重根。区间 Horner 包围 $P'_{12}$，确认其不跨零，然后用

$$
w_i=\frac{1}{(1-x_i^2)P'_{12}(x_i)^2},\qquad u_i=(1+x_i)/2
\tag{10b}
$$

包围变换到 $[0,1]$ 的权。每个权区间向外取 80 位二进制有理数。根区间及权区间的中点定义一条辅助有理规则，**不把中点说成准确 Gauss 根或权**。

辅助核在其十二个中点节点处分成 13 段。每段把准确六次幂系数转成 degree 6 的 Bernstein 系数，再作七层准确 de Casteljau 二分，共有 $13\cdot2^7=1664$ 叶。在每叶上，Bernstein 基非负且和为一，所以全系数绝对值最大值包围核绝对值。叶中点的准确核绝对值给出全域上确界的下界。

设中点节点、权为 $\widetilde u_i,\widetilde w_i$，相应半区间宽为 $r_{u,i},r_{w,i}$。由同一个截断五次幂 Lipschitz 估计，

$$
\|K_6-\widetilde K_6\|_\infty
\le\sum_i\left(\frac{r_{w,i}}{120}
 +\frac{|\widetilde w_i|r_{u,i}}{24}\right).
\tag{10c}
$$

这一项的准确有理结果约为 $2.5498738494277342\times10^{-21}$，已加在上界、从点值下界中减去。因此辅助分段使用中点而非真根，不造成覆盖缺口。

实际运算在 functions 的独立 V8 中完成，使用 BigInt 准确分数，核计算记录为 3547 毫秒。完整报告及准确根、权、分段系数留在 scratch；[实际小记录](../notes/2026-11-28-analytic-gauss12-measure-remainder.json) 只保存来源、报告 SHA、计数、标量结果和已证范围。保存到 Node 文件后的命令行包装只做语法及 help 检查，没有被当作这次 V8 运算重跑，也没有调用原材料核心或生成另一套浮点 Gauss 规则。

## 5. 实际 binary 规则的低阶矩缺陷与点值误差

原代码实际使用保存于核心的 gx、gw。对这些真实 binary64 数的准确有理值，定义

$$
\widehat u_i=(\widehat x_i+1)/2,\qquad
\widehat w_i=\widehat v_i/2.
\tag{12}
$$

这里先是准确实数映射，不把原 affine 浮点运算偷偷视为准确。对真实的 12 个节点、权，可用有理算术准确计算 (5) 中六个 $\delta_j$；不得重新生成另一套节点替代。

若理想节点、权已包围，且

$$
|\widehat u_i-u_i|\le\epsilon_{u,i},\qquad
|\widehat w_i-w_i|\le\epsilon_{w,i},
$$

其中两组节点均在 $[0,1]$，则截断五次幂在该范围 Lipschitz 常数至多为 5，故

$$
\|\widehat K_6-K_6\|_\infty
\le\frac1{120}\sum_i
\left(\epsilon_{w,i}+5|w_i|\epsilon_{u,i}\right)
 =:\Delta C_6.
\tag{13}
$$

证明只需逐项分解权差与节点差，使用截断幂绝对值至多为 1。它不依赖核的符号。

设原程序实际算出的被积值为 $\widehat f_i$，并已有

$$
|\widehat f_i-f(a+h\widehat u_i)|\le\epsilon_i.
$$

再令 $\epsilon_{\rm sum}$ 包围实际 einsum、权乘及最后乘 $(b-a)/2$ 的舍入，而不是只包围数学上的准确点积。则完整一格误差满足

$$
\boxed{
\begin{split}
|E_I^{\rm actual}(f)|\le{}&
\sum_{j=0}^5\frac{h^{j+1}}{j!}|\delta_j|A_j
+h^6(C_6+\Delta C_6)V_5\\
&+h\sum_i|\widehat w_i|\epsilon_i+\epsilon_{\rm sum}.
\end{split}}
\tag{14}
$$

$\epsilon_i$ 必须覆盖实际 affine 节点舍入、正常角反演、三角/指数求值、窗口和内部相位求值。若真实节点偏离 $a+h\widehat u_i$ 至多 $\epsilon_{x,i}$，可用 $\sup|f'|\epsilon_{x,i}$ 支付这一部分。原窗口的浮点接头比较或对称求值不能被忽略为“同一解析函数”；它们以真实点值包围进入此项。

本条不假设未读的 NumPy 内核乘加次序。使用通常的浮点 $\gamma_n$ 公式时，必须先绑定所采用的运算模型、操作次数、溢出/下溢处理；也可以直接对真实准确点积和返回值作有理/区间差的包围。两者都不能把 $\epsilon_{\rm sum}$ 无根据地设为零。

## 6. 原 weighted integral：全部 12 个接头

原 _weighted_integral 在材料偏移 $z$ 中的完整 $M+1$ 列为

$$
f_0(z)=\chi(L+z)\bigl(k-\kappa_0(L+z)\bigr),
$$

$$
f_j(z)=\chi(L+z)\bigl(k_{a_j}-\kappa_{0,a_j}(L+z)\bigr),
\qquad 1\le j\le M.
\tag{15}
$$

它没有正常角测度因子，因为真实积分变量就是 $z$，$du=dz$。这与在正常角中消去 $\rho$ 的 R104 Fourier 积分是两个不同的运算，不能交换其测度。

写 $f=\chi H$。片内有完整 Leibniz 式

$$
f^{(6)}=\sum_{r=0}^6\binom6r \chi^{(r)}H^{(6-r)}.
\tag{16}
$$

每个三重 sector 的接头按递增顺序为

$$
L-S-b,\quad L-S,\quad L+S,\quad L+S+b.
$$

由于 $W_4^{(5)}(0)=W_4^{(5)}(1)=15120$，这些点的 $\chi^{(5)}$ 跳跃依次为

$$
\frac{15120}{b^5}(+1,-1,-1,+1).
\tag{17}
$$

$H$ 在这些点光滑，$\chi$ 的前四阶导数连续，因此

$$
[f^{(5)}]_\xi=[\chi^{(5)}]_\xi H(\xi).
\tag{18}
$$

全材料周期 $[0,2\pi]$ 一共有 12 个这样的接头。任意采用全周期变差的界都必须计全 12 项。相反，对某个真实 Gauss panel，应只取该 panel 的片内积分及内部跳跃，不能把同一原子重复加给相邻两格。

若在一段上已有 $C_r\ge|\chi^{(r)}|$ 和 $H_j\ge|H^{(j)}|$，可用

$$
\int_{\rm piece}|f^{(6)}|
\le |{\rm piece}|\sum_{r=0}^6\binom6r C_rH_{6-r}
\tag{19}
$$

及 (18) 计算 $V_5$。保护片 $\chi=1$，补弧 $\chi=0$；其零项应保持精确为零。原代码实际只在正侧过渡的 transition grid 各格及格内 partial 调用这个 GL12，不必每一格都用全周期的粗界。

原网格由浮点 linspace、加减及 unique 生成。位置网格虽显式加入四个接头与中心，也不能仅凭字段名认定这些 binary 端点恰等于真 $L,S,b$ 的接头。若准确有理/区间比较证实某接头是 panel 端点，可用一侧公式；否则 (4) 正好保留跨过接头的那一项。

### 6.1 接头靠近 panel 端点时的准确局部公式

理想规则的首、末节点记作 $u_1,u_{12}$。在两个端点 collar 上，

$$
K_6(t)=\frac{t^6}{720}\quad(0\le t\le u_1),\qquad
K_6(t)=\frac{(1-t)^6}{720}\quad(u_{12}\le t\le1).
\tag{19a}
$$

右式直接来自所有截断幂为零。左式来自 degree 5 精确性：当全部节点仍在 $t$ 右侧时，规则准确求和多项式 $(u-t)^5$，其积分为 $((1-t)^6-t^6)/6$。因此真实接头距 panel 较近端点 $\epsilon$，且已证明它落在相应 collar 内时，第五阶跳跃对理想余项的绝对贡献只需支付 $|[f^{(5)}]|\epsilon^6/720$，无须使用整格的 $h^6C_6|[f^{(5)}]|$。

对实际节点、权，记其首、末节点为 $\widehat u_1,\widehat u_{12}$，仍使用 (5) 的准确矩缺陷。左 collar 的准确式变为

$$
\widehat K_6(t)=\frac{t^6}{720}
 +\frac1{120}\sum_{j=0}^5\binom5j(-t)^{5-j}\delta_j,
\qquad 0\le t\le\widehat u_1.
\tag{19b}
$$

证明是对 $(u-t)^5$ 展开，并保留每个单项式的实际积分缺陷。右 collar 在 $\widehat u_{12}\le t\le1$ 仍准确为 $(1-t)^6/720$，无需假设规则矩精确。因此距左端点 $\epsilon$ 的内部跳跃，可直接取

$$
|[f^{(5)}]|\left\{\frac{\epsilon^6}{720}
 +\frac1{120}\sum_{j=0}^5\binom5j
 h^{j+1}\epsilon^{5-j}|\delta_j|\right\}
\tag{19c}
$$

作为它在 (6) 中的贡献界；右 collar 只需第一项。这是对真实不对齐接头的局部改进，不删除任何原子，也不省略 (6) 已有的左端点多项式缺陷和 (14) 的点值、浮点加总误差。是否处于 collar 须由同一次真实节点和端点的准确比较决定，不能由“接头很近”的浮点显示决定。

## 7. 全部物理参数列可用的材料导数递推

假定真支持半径有已证明的正下界。由 (2) 的准确隐函数关系，

$$
\varphi_{a_j}
=-\frac{1-m_j^2}{m_j}\,\kappa_0(u)\sin(m_j\varphi(u)),
\qquad
\kappa_{0,a_j}=D_u\varphi_{a_j}.
\tag{20}
$$

这正对应原 _support_fields 的 phi_p 和 kappa_p，包括固定材料坐标下的正常角移动项。

设 $A_r\ge\|D_u^r\kappa_0\|_\infty$。对任意正整数 $m$ 定义

$$
E_{m,0}=1,\qquad
E_{m,n+1}=m\sum_{\ell=0}^n\binom n\ell A_\ell E_{m,n-\ell}.
\tag{21}
$$

由 $D_u e^{im\varphi}=im\kappa_0e^{im\varphi}$ 逐次 Leibniz 归纳，

$$
\|D_u^n e^{im\varphi}\|_\infty\le E_{m,n}.
$$

于是

$$
P_{j,n}:=
\left|\frac{1-m_j^2}{m_j}\right|
\sum_{\ell=0}^n\binom n\ell A_\ell E_{m_j,n-\ell}
\ge\|D_u^n\varphi_{a_j}\|_\infty,
$$

$$
\|D_u^n\kappa_{0,a_j}\|_\infty\le P_{j,n+1}.
\tag{22}
$$

这给出 (15) 全部列所需的准确、有限递推。为支付参数列的六阶材料导数，一般需要 $A_0,\ldots,A_7$。R102 的 $r=4$ 标量报告只计算到 $A_6$，不能宣称它已经覆盖这个额外责任。其原 curvature_polynomials 递推可对同一完整支持系数延伸到阶 7；这是增加一个明确的导数界，不是换输入或重求 BVP。

若 $k$ 随支持系数变化，(15) 的 $k_{a_j}$ 必须保留。当前 curvature_blend 为一时，原代码把这些数准确设为零；本条一般公式不依赖这个特殊化。若外层参数同时改变窗口、$\lambda$ 或 profile，必须另加这些真实链式项，不能使用本条的“固定窗口与 homotopy 的物理支持列”合同。

## 8. 原位置积分的正则性更高，但内部相位误差不能消失

令真材料曲率与相位为

$$
\kappa_\lambda
=\kappa_0+\lambda\{\chi(k-\kappa_0)+\beta W\},
\qquad \Phi_u=\kappa_\lambda,\qquad \nu=e^{i\Phi}.
\tag{23}
$$

原 _position_integral 的几何列、参数列分别是

$$
g_0=i\nu,\qquad g_j=-\nu Q_j,\qquad Q_j=\Phi_{a_j}.
\tag{24}
$$

由于 $\kappa_\lambda$ 及其固定窗口物理参数导数是 $C^4$，$\Phi,Q_j$ 是 $C^5$，所以 (24) 的五阶导数连续。**对位置积分的 $Dg^{(5)}$ 没有接头原子。** 六阶密度仍可在接头两侧不一致，须按真实分片包围，不能据此声称全局解析。

在一个片上，若 $K_\ell\ge|\kappa_\lambda^{(\ell)}|$，定义

$$
B_0=1,\qquad
B_{n+1}=\sum_{\ell=0}^n\binom n\ell K_\ell B_{n-\ell}.
\tag{25}
$$

同样由 $\nu'=i\kappa_\lambda\nu$ 归纳得到 $|\nu^{(n)}|\le B_n$。因此

$$
|g_0^{(6)}|\le B_6,\qquad
|g_j^{(6)}|
\le\sum_{\ell=0}^6\binom6\ell B_\ell\,|Q_j^{(6-\ell)}|.
\tag{26}
$$

$Q_j^{(r)}=\kappa_{\lambda,a_j}^{(r-1)}$ 对 $r\ge1$ 成立，其片内界由 (15)、(16)、(22) 和准确 $\beta_{a_j}$ 给出；$Q_j$ 的零阶界由原相位积分式给出。R102 现成的分片 $K_0,\ldots,K_6$ 足以构造几何列的 $B_6$。它报告的 $TV(\Gamma^{(7)})$ 不是这里的 $TV(g_0^{(5)})=TV(\Gamma^{(6)})$，不得直接改名使用。

实际代码在每个外层 Gauss 节点使用有限内层积分得到的 $\widehat\Phi,\widehat Q_j$。在实相位下有

$$
|e^{i\widehat\Phi}-e^{i\Phi}|\le|\widehat\Phi-\Phi|,
$$

$$
|\widehat\nu\,\widehat Q_j-\nu Q_j|
\le|\widehat Q_j-Q_j|+|Q_j|\,|\widehat\Phi-\Phi|.
\tag{27}
$$

因此这些误差必须作为 (14) 的点值误差加入，另加实际 exp 与乘法舍入。不能只对真 $\Phi$ 使用 Peano 界，就把实际内部相位当作无误差。

## 9. 原双层积分、beta、累计和与中心的误差传递

以下各式可逐个物理参数列使用。对 $z\ge0$ 定义

$$
\Omega_j(z)=\int_0^z\chi(L+t)H_j(L+t)\,dt,\qquad
D=L-S-b/2,\qquad
\beta_j=-\Omega_j(L)/D.
\tag{28}
$$

几何列 $H_0=k-\kappa_0$，其余 $H_j=k_{a_j}-\kappa_{0,a_j}$。原 inner 区采用闭式

$$
\Omega_0(z)=kz-(\varphi_0(L+z)-L),\qquad
\Omega_j(z)=k_{a_j}z-\varphi_{0,a_j}(L+z).
\tag{29}
$$

这里准确支持对称性给出 $\varphi_0(L)=L$ 和 $\varphi_{0,a_j}(L)=0$。它们不使实际反演/求值舍入自动消失。

过渡网格中的真实误差逐步满足

$$
e_{\Omega,j}(z_\ell)
\le e_{\Omega,j}(S)
+\sum_{i<\ell}e_{{\rm weighted},j,i}
+e_{{\rm cumsum},j,\ell}.
\tag{30}
$$

格内查询另加该格 partial 的 (14) 与原加法误差。外区原 _omega 使用已保存的终值，因此继承同一终值误差。真实累计和及初值误差必须保留，不能把逐格理想求积误差之和称作完整数组误差。

若 $D,\widehat D$ 有正下界，且已有 $e_D\ge|\widehat D-D|$，则

$$
|\widehat\beta_j-\beta_j|
\le\frac{e_{\Omega,j}(L)+|\beta_j|e_D}{|\widehat D|}
+e_{{\rm division},j}.
\tag{31}
$$

这是分解 $\widehat\Omega/\widehat D-\Omega/D$ 的直接三角不等式，适用于完整参数列。误差项中的 $L$、$S+b$、网格终点若使用不同实际舍入值，须先支付区间端点变化的积分差。

令

$$
C(x)=\operatorname{sign}(x)\int_0^{|x|}\chi(L+t)\,dt,\qquad
A(x)=x-C(x).
$$

原相位和参数相位分别由

$$
\Phi_j(u)=\varphi_{0,j}(u)
+\lambda\{\operatorname{sign}(x)\Omega_j(|x|)+A(x)\beta_j\}
\tag{32}
$$

给出；$\Phi_0$ 表示几何相位，$\Phi_j=Q_j$ 表示参数相位。由此

$$
e_{\Phi,j}(u)\le e_{\varphi_0,j}(u)
+\lambda\{e_{\Omega,j}(|x|)+|A(x)|e_{\beta,j}
+|\widehat\beta_j|e_A(x)\}
+e_{{\rm phase\ arithmetic},j}.
\tag{33}
$$

符号、abs、区间选择和周期移位的实际误差包含在对应坐标/点值项，不能在跳变的程序分支上直接套连续导数。

设 $P_j(u)=\int_0^u g_j(t)\,dt$。将 (14)、(26)、(27) 付给每个真实位置格和最终 partial 后，得到

$$
e_{P,j}(u)\le\sum_{\rm complete\ cells}e_{{\rm position},j,i}
+e_{{\rm position\ cumsum},j}
+e_{{\rm final\ partial},j}.
\tag{34}
$$

原中心定义为

$$
O_j=\operatorname{Re}\frac{P_j(T)}{e^{iT}-1}.
\tag{35}
$$

准确反射对称性给出真中心在相应实轴上；取实部是范数不增映射。若暂固定同一准确 $T$ 与准确分母，则

$$
e_{O,j}\le\frac{e_{P,j}(T)}{|e^{iT}-1|}
=\frac{e_{P,j}(T)}{\sqrt3}.
\tag{36}
$$

实际 period、expm1、除法有误差时，必须改用实际下界。写 $z=e^{iT}-1$、$\widehat z$ 为真实使用分母、$|\widehat z|\ge d_{\rm num}>0$，则

$$
e_{O,j}\le
\frac{e_{P,j}}{d_{\rm num}}
+\frac{|P_j(T)|\,|\widehat z-z|}{|z|d_{\rm num}}
+e_{{\rm center\ division},j}.
\tag{37}
$$

$e_{P,j}$ 在这里还包含积分上端点 $\widehat T$ 与 $T$ 的差。后续 sector rotation 和局部材料参数移位同样单列。特别是 $2\pi/3$ 的准确分母 $\sqrt3$ 不能直接冒作一个尚未包围的浮点 expm1 分母。

## 10. Supplied jets 与同一个有限位置函数的导数

原 evaluate 以位置累计积分构造 F，却分别用

$$
\widehat F_t=i e^{i\widehat\Phi},\qquad
\widehat F_{tt}=-\widehat\kappa\,e^{i\widehat\Phi}
\tag{38}
$$

返回 supplied jets。这些数组的存在并不证明它们是有限 Gauss 位置表达式 $\widehat F$ 的准确导数。原内部 $\widehat\Omega$ 随终点变化的有限 Gauss 表达式，其导数一般也不是被积函数在终点的返回值。

本条选择统一的真积分 $F$ 为比较对象，并分别支付三个数组的误差。例如

$$
|\widehat F_t-F_t|\le e_\Phi+e_{\rm exp},
$$

$$
|\widehat F_{tt}-F_{tt}|
\le e_\kappa+|\kappa|e_\Phi+e_{\rm product/exp},
\tag{39}
$$

以及 (34)–(37) 的位置误差。参数 jets 同样从原完整乘积公式逐项支付。需要更高的真材料导数时，可使用已证明的分片真曲率递推；不能从 supplied jet 的标签反推有限点函数的可微一致性。

## 11. 接入实际证书所需的准确输入

| 输入 | 必须绑定的实际内容 | 不能替代它的东西 |
|---|---|---|
| 核心定义 | 全物理支持系数、$q$ 的真实参数化、完整 settings、原 source SHA、已证 $\rho>0$ | 只读第一模或未验证 sampled floor |
| 理想规则 | 十二根及权的严格包围、全 13 段 $\sup|K_6|$ 证书 | 单侧最大值或浮点抽样 |
| 实际规则 | 本次 core 的全部 gx/gw binary 字节，六个准确矩缺陷 | 再生成另一套同阶规则 |
| 材料分区 | 全实际 panel/partial 端点、真 12 接头与覆盖关系 | 根据数组名字假设严格对齐 |
| 导数界 | 片内 weighted 六阶、全部五阶跳跃；position 六阶；全部物理参数列 | 把 $D_\varphi$ 界直接写成 $D_u$ 界 |
| 点值误差 | 原支持反演、窗口、内部相位/参数相位、affine/exp 的误差 | 仅引用已收敛迭代或有限残差 |
| 累计与中心 | 每个实际 cumsum、partial、beta 分母、expm1 分母和 rotation 的界 | 仅累加理想单格误差 |
| 结论范围 | 对统一真积分核心的分别位置/jet误差 | 新 BVP 接受、无限尾、同 g 收敛或完整曲面 |

R102 的已保存 scalar 材料/窗口导数界可以合法进入 (19)、(25)，但其聚合 TV 与 Fourier 尾不能未经推导替换本条的被积函数变差。R104、R105 仍只给它们已登记的真函数责任。本条没有重跑那些数值输入，也没有宣称当前浮点 GL12 已支付全部表中输入。
