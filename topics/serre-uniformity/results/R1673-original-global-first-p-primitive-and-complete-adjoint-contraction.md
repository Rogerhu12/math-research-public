# R1673　原首 p 分子的全局有界原函数与完整伴随收缩

2026-12-01。Astra-serre-24b8836b-20261126，global_route。全文纸证，未运行数学程序。

本篇沿 R1666 的实际纯格恒等式，把原 ordinary 分子的首 p 位写成一个确定的 Hasse 补项和一个有界多项式的导数。这个多项式同时承载全部 SS 简单极、三个 CM 极和无穷远余项；不是在各盘独立选原函数。其两个全局 p 次幂歧义由原三 CM 的取值和两角色唯一固定。

随后在 R1651 的同一个完整测试中分部。结果将全部 SS 与 cusp 的合计换成这个实际多项式的短 CM jet，并仍保留原整提升的第一位、字面 Hasse 源、高度二项、critical/top 和上尾。所有除 p 在原 I 内进行。本文不把得到的有界多项式当成任意可选校正，也不声称原 whole 障碍非零。

## 1. 同一个实际分子与自然整参考

保持
$$
p=6k-1\equiv11\pmod {12},\quad p>37,\quad
m=3k-1,\quad n=k-1,\quad a=2k,
$$
$$
B=b^3,\quad r=1-b^3,\quad A=bP(B),\quad
\deg A=m-1,\quad \mathscr DA=0,\quad
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b.
\tag{1673.1}
$$
$P$ 为原首一 Jacobi 多项式，$\Sigma=\{A=0\}$ 包括 $b=0$，与三点 $r=0$ 不交。字面整 Hasse 商仍是 $\mathcal A=H_b/r^k$，不重标，且
$$
E=\overline{\mathscr D\mathcal A/p}.
$$

记原纯格为 $P_{\rm pure}$，原 whole 子格为
$$
\mathcal M=-d_\zeta\iota\Phi(M^{\rm sat})\subset P_{\rm pure},
\qquad (M^{\rm sat})^\vee=I.
$$
对实际 $\Omega\in P_{\rm pure}$，R1611 给唯一
$$
S=\mathcal S(\bar\Omega)=\mathscr DT,\qquad
T\in\mathscr T=\mathbf k[B]_{\le n}\oplus b^2\mathbf k[B]_{\le n-1}.
$$
选这个原输入的一个整提升 $\widetilde T$，定义
$$
Y_\Omega=\overline{\frac{\nu_{\rm ord}(\Omega)-\mathscr D\widetilde T}{p}}.
\tag{1673.2}
$$
$\nu_{\rm ord}$ 是 R1538/R1542 在同一真实靶参数、物理 bounded 框中的实际 trace。R1546/R1555 给 $Y_\Omega$ 的 SS 极至多二阶，三 CM 极至多一阶，无穷远多项式阶至多 $m-1$。这些界及其系数保留实际 $H(\mathcal B_s(0))/p$；不将其移到任意 Hasse 零提升。

置 R1538.21 的同一函数
$$
\begin{split}
B_H(T)&=-\frac EA T+
 \frac1m\left(b^2-r\frac{A'}A\right)
             \left(T'-\frac{A'}A T\right),\\
R_T&=r^aA B_H(T),\qquad
\ell_H(T)=[b^{p-1}]\operatorname{Pol}_\infty R_T .
\end{split}
\tag{1673.3}
$$
下文中 $1/m=-2$ 只在剩余域使用。$B_H$ 已包含 literal $E$，不是把整 $\mathscr D\mathcal A$ 设零后的表达。

## 2. 实际双极与唯一 Cartier 共振同时相消

R1666.1 已在原实际节点证明 $\vartheta_s^{p+1}=1$。R1538.23 给
$$
(\mathcal JT)(s^p)
 =2r_s^{a+1}A'_sA'_{s^p}T(s)=\mu_s^{-1}T(s).
$$
因 $A'_{s^p}=(A'_s)^p$，代入 R1611.32 得
$$
\boxed{\qquad a_{-2,s}(\mathscr DT)=-2r_sT(s)\qquad(s\in\Sigma).\qquad}
\tag{1673.4}
$$
这一步只使用已经同步的实际 $\vartheta$；没有认同 R1212 与 R1546 的旧同名参数。

直接在 $b=s$ 展开 (1673.3)，得到全部两项
$$
\operatorname{PP}_s B_H(T)
 =-\frac{2r_sT(s)}{(b-s)^2}
  -\frac{E(s)T(s)}{A'_s(b-s)}.
\tag{1673.5}
$$
确设 $x=b-s$、$A'/A=x^{-1}+A''_s/(2A'_s)+O(x)$。乘积的双极系数为 $r_sT(s)/m$；其简单项除 $1/m$ 外为
$(r_sA''_s/A'_s-4s^2)T(s)$。由 $\mathscr DA(s)=0$ 这后一项为零，余下正是 $-ET/A$。特别这里没有遗漏 $T'(s)$ 或 $H_0$ 的项。

令
$$
\Delta_\Omega=Y_\Omega-B_H(T),\qquad
P_\Delta=r^aA\Delta_\Omega .
$$
(1673.4–5) 消掉全部 SS 双极，所以乘 $A$ 后在这些点正则。三 CM 处 $B_H$ 正则而 $Y$ 至多简单，故
$$
P_\Delta\in\mathbf k[b],\qquad
r^{a-1}\mid P_\Delta,\qquad \deg P_\Delta\le2p-2.
\tag{1673.6}
$$
最后的次数来自 $r^aA$ 的次数 $p+m$、$Y$ 的阶 $\le m-1$，以及 R1538.24–28 对 $R_T$ 的完整次数界。

R1666.3 的全实际格恒等式是
$$
[b^{p-1}]\operatorname{Pol}_\infty(r^aAY_\Omega)=\ell_H(T).
$$
因此
$$
\boxed{\qquad [b^{p-1}]P_\Delta=0,\qquad
             \operatorname{Car}^{\rm lin}_b(P_\Delta\,db)=0.\qquad}
\tag{1673.7}
$$
在次数 $2p-2$ 内，唯一不可积分的指数正是 $p-1$。本步骤消费实际高权 $U_p/p^2$ 恒等式；不是由 $\Delta$ 的极阶自行推 Cartier 零。

## 3. 唯一全局多项式与全部边界

由 (1673.7)，有 $R_\Omega'\!=P_\Delta$、$\deg R_\Omega\le2p-1$。这个次数内的导数核恰为 $\langle1,b^p\rangle$。

按原两 deck 分解：$Y_+$、$B_H(T_+)$ 的指数为 $1\bmod3$，故其 $P_\Delta$ 指数为 $2\bmod3$、原函数角色为零；负侧的 $Y_-$、$B_H(T_-)$ 角色为零，原函数角色为二。因 $p\equiv2\bmod3$，两侧的全部歧义分别是常数与 $b^p$。在 $c^3=1$ 的三点，前者原函数取同一个值，后者的值按 $c^2=c^p$ 运输。因此恰可用这两个歧义，使
$$
R_\Omega(c)=0\quad(c^3=1).
$$
结合 $R_\Omega'$ 被 $r^{a-1}$ 整除及 $a<p$，在每个 CM 点的 $1,\ldots,a-1$ 次系数均为零，遂 $r^a\mid R_\Omega$。定义
$$
Z_\Omega=R_\Omega/r^a .
$$
准确得到
$$
\boxed{\begin{split}
Z_\Omega&=Z_0(B)+b^2Z_2(B),\\
\deg Z_0&\le a-1,\qquad \deg Z_2\le a-2,\\
Y_\Omega&=B_H(T)+\frac{rZ_\Omega'-b^2Z_\Omega}{rA}.
\end{split}}
\tag{1673.8}
$$
因为 $ar'=2k(-3b^2)=-b^2$ 于 $\mathbf k$，求导 $r^aZ$ 即给末式。若两多项式均满足此式，其 $r^a$ 倍之差为 $\alpha+\beta b^p$，并在三个 CM 点全零，故 $\alpha=\beta=0$。唯一性在这里指已列明的次数、角色和三 CM 正规化，不假定任意函数域原函数唯一。

在原 Igusa 函数域 $u^m=r^kA$、$u^{p-1}=r^aA^2$ 中，(1673.8) 给真正全局 identity
$$
\boxed{\qquad
 \frac{\Delta_\Omega}{uA}\,db
   =d\left(u^{-p}r^aZ_\Omega\right).
\qquad}
\tag{1673.9}
$$
边界不能删去：
- 每个 SS 点这个原函数可能有 $p$ 阶极，包含导数在特征 p 看不到的最高项。
- 在原三个 Igusa CM 点，$v(r)=m,\ v(u)=k$，其极阶至多 $pk-am=k$；在三次 good cover 中相应至多 $3k=m+1$。
- 每个原无穷点有 $u\sim\epsilon b^2$，而 $\deg(r^aZ)\le2p-1$，所以原函数至少一阶零。

(1673.9) 是 actual ordinary 首 normal 的剩余函数域恒等式。它不自动给紧整模型上同一首 $p$ Picard 共链的平凡化，亦不删原 $-p\alpha_su^{-p-1}du$。后面只在已经付清的 R1651 完整留数式中使用它。

## 4. 全 SS 简单系数、CM 取值及允许提升的同步变化

从 (1673.5),(1673.8) 可直接读出
$$
r_sZ_\Omega'(s)-s^2Z_\Omega(s)
 =r_sA'_s a_{-1,s}(S)+r_sE(s)T(s)
 \qquad(s\in\Sigma),
\tag{1673.10}
$$
$$
Z_\Omega(c)=3A(c)v_{-1,c}(S)\qquad(c^3=1).
\tag{1673.11}
$$
因此所有实际简单极和三 CM 极都是同一个有界多项式的 Hermite 数据；不另给各 SS 一个独立 regular 常数。无穷远部分也由 (1673.8) 的同一个多项式给出。

定义
$$
\mathscr K(U)=r(AU'-A'U)\qquad(U\in\mathscr T).
$$
直接用 $\mathscr DA=0$ 核
$$
\frac{r\mathscr K(U)'-b^2\mathscr K(U)}{rA}=\mathscr DU.
\tag{1673.12}
$$
次数和角色均属于 (1673.8) 的空间，且其规范原函数
$r^a\mathscr K(U)$ 已在三 CM 取零。因而：
$$
\begin{array}{ll}
\Omega\mapsto\Omega+p\Omega',\ \widetilde T\ \text{固定}:&
 Z_\Omega\mapsto Z_\Omega+\mathscr K(T'),\
 \mathcal S(\bar\Omega')=\mathscr DT',\\[2pt]
\widetilde T\mapsto\widetilde T+p\widetilde U,\ \Omega\ \text{固定}:&
 Z_\Omega\mapsto Z_\Omega-\mathscr K(U).
\end{array}
\tag{1673.13}
$$
在 Igusa 曲线上，$u^{-p}r^a\mathscr K(U)=r u^{-1}(U/A)'$，恰为 R1538.30 的原 primitive，并非新选的 exact 代表。

可固定一个 $W$ 线性参考映射 $\mathcal Q:P_{\rm pure}\to\widetilde{\mathscr T}$，其约化为 $\mathscr D^{-1}\mathcal S$，取 $\widetilde T=\mathcal Q\Omega$。此时 $\nu-\mathscr D\mathcal Q$ 整体被 p 整除，所得 $Y$、$Z$ 对 $\bar\Omega$ 为 $\mathbf k$ 线性；在 $\Omega+p\Omega'$ 时参考也同步改变，所以 (1673.13) 的两项相消。若采用逐输入 Teich 系数参考，则应保留该式的两项，不能混合两个约定。无论哪种约定，whole 允许改变输入时只能用 $\Omega'\in\mathcal M$，其首中心属于真正 $V_{\mathcal M}$。

## 5. 原全留数合计的实际分部

固定 R1651 的原非零共同根、同一提升和测试 $W_\pm$。本节所有带横线的测试取模 p；以下为简洁略去横线。定义
$$
\begin{split}
\tau(\mathscr D\widetilde T)
 &=\operatorname{Res}_\infty
  \{(\mathscr D\widetilde T)_+W_+
       +(\mathscr D\widetilde T)_-W_-\}\,db,\\
\mathcal B_\star(T)
 &=\sum_{c^3=1}\operatorname{Res}_c
       \{B_H(T_+)W_++B_H(T_-)W_-\}\,db,\\
\mathcal A_\star(Z)
 &=\sum_{c^3=1}\operatorname{Res}_c\left[
 Z_0(B)\left\{d(W_+/A)+\frac{b^2W_+}{rA}db\right\}\right.\\
 &\hspace{40mm}\left.
 +b^2Z_2(B)\left\{d(W_-/A)+\frac{b^2W_-}{rA}db\right\}\right].
\end{split}
\tag{1673.14}
$$
$\tau$ 使用整测试与整参考，其余两行在剩余域。$\mathcal B_\star$ 保留 literal $E$，并没有因为 $B_H$ 在 CM 正则就设零：$W_\pm$ 本身有极。

对一个匹配角色，恒等式为
$$
\Delta W\,db
=d(ZW/A)-Z\left\{d(W/A)+\frac{b^2W}{rA}db\right\}.
\tag{1673.15}
$$
所以 $\sum_{\rm CM}\operatorname{Res}(\Delta W\,db)=-\mathcal A_\star(Z)$。另一方面，R1651 的整个 $b$ 线留数定理（全 SS、三 CM、无穷远各一次）给
$$
C^0(Y)+D_\star(Y)=-\sum_{\rm CM}\operatorname{Res}(YW\,db).
$$
代入 (1673.8)，得到
$$
\boxed{\qquad
\overline{C_\star(\Omega)/p}+D_\star(\Omega)
 =\overline{\tau(\mathscr D\widetilde T)/p}
       -\mathcal B_\star(T)+\mathcal A_\star(Z_\Omega).
\qquad}
\tag{1673.16}
$$
这里 $D_\star$ 仍是全部 $a_{-1}W+a_{-2}W'$；$C_\star$ 仍是 R1651.14 的真实短 cusp 行。不是将两者分别舍去，而是将其完整和识别为右边。三个 CM 不另作 fine 平均，SS 不另叠加 node packet trace。

取上节的固定 $W$ 线性 $\mathcal Q$ 时，$\tau(\mathscr D\mathcal Q\Omega)$ 是真整线性泛函；在共同根处其约化为 R1651 的 $C_\star|_{\mathcal M}=0$，所以限制于 $\mathcal M$ 属于 $pI$。式 (1673.16) 只对这个完整行在 I 内除 p，不把 I 嵌入 ambient 模 p 环。对逐输入 Teich 参考，则按 R1668.7 先合完整 Hecke 系数再除 p。

更改参考 $\widetilde T+p\widetilde U$ 时，第一项增加 $C^0(\mathscr DU)$，而
$$
\mathcal A_\star(\mathscr K(U))=C^0(\mathscr DU).
\tag{1673.17}
$$
这是 (1673.15) 对 regular $\mathscr DU$ 的同一个全留数定理。因此 (1673.13) 恰抵消参考变化。whole 的 $p\Omega'$ 变化按 R1651 的共同根给 $C^0(\mathcal S\bar\Omega')=0$；对 ambient 输入则不成立。

## 6. 两 deck 合并为一个短 CM jet

仍令 $X=1-B$、$b_0(X)=(1-X)^{1/3}$、$A_1=P(1)$。R1275/R1651 的同一有限水平窗给
$$
A(b_0(X))=A_1G(X)\pmod{X^k}.
$$
只在本节所需窗使用此式，不称 $G$ 是一个无限整水平多项式。令 $\Psi=\bar\Psi_\star$、$q(X)=\Psi(X)/G(X)$。其最低次数为 $1-k$。

从 (1673.14) 逐 deck、逐三 CM 换到 X，准确为
$$
\begin{split}
\mathcal A_{\star,+}
 &=\operatorname{Res}_{X=0}Z_0(1-X)
       \left\{3(K_+/P(1-X))'
                      -\frac{K_+/P(1-X)}X\right\}dX,\\
\mathcal A_{\star,-}
 &=\operatorname{Res}_{X=0}Z_2(1-X)
       \left\{3(1-X)(K_-/P(1-X))'
                      -\frac{K_-/P(1-X)}X\right\}dX .
\end{split}
\tag{1673.18}
$$
这是三个 b-CM 点的和；每个 $dB=3b^2db$ 的因子由该轨的三个点抵掉。也可在唯一 good CM 参数 $X=z^3$ 中读同一个拉回留数，不能再除一次三。

在留数中可用
$K_+=b_0^{-1}\Psi+O(X)$、
$K_-=b_0^{-2}\Psi+O(X)$。
被删部分的导数虽有常数，乘 $Z$ 正则后仍没有极，$1/X$ 项也正则。
利用 $P(1-X)=A_1G/b_0$，负式中 $b_0^{-1}$ 的导数与另外一项准确合并。因此两式成为
$$
\boxed{\begin{split}
\mathcal A_\star(Z)
 &=\frac1{A_1}\operatorname{Res}_{X=0}
       Z(b_0(X))\{3q'(X)-q(X)/X\}\,dX\\
 &=-\frac1{A_1}\operatorname{CT}_X
       q(X)(3X\partial_X+1)Z(b_0(X))\\
 &=-\frac1{A_1}\sum_{j=0}^{k-1}
          (3j+1)[X^{-j}]q\,[X^j]Z(b_0(X)).
\end{split}}
\tag{1673.19}
$$
正负角色在 (1673.18) 同步以后才合并；不能先把任一未匹配角色的 b=1 数值当成三 CM 的和。这个有限式保留 $j=0$，因此没有删去原临界常数。号也由 (1673.15) 固定：它是总式 (1673.16) 中正的 $\mathcal A_\star$。

另可回到 R1651 的真弦变量 $\xi=zG/F$，令 $z=z(\xi)$，并置
$$
J_{3/2}(y,\xi)=\sum_{i=1}^k\binom{3/2}{3i}y^i\xi^{3i},
\qquad y=\bar x_\star/\bar A_\diamond^3.
$$
在当前留数窗内
$$
q=\frac{F^{p+1}}G\,\xi^{-3k}J_{3/2}
   =z\,\xi^{-m-2}J_{3/2}.
$$
第二个等号只在所需模 p 有限窗成立：$F^p=1+O(X^p)$，乘 $X^{1-k}$ 后不能进入此 CT。由一次分部和这个未分歧变量改变，得到
$$
\boxed{\qquad
\mathcal A_\star(Z)
 =-\frac1{A_1}[\xi^{m+1}]
       J_{3/2}(y,\xi)\,
          \partial_\xi\!\left(z(\xi)Z(b_0(z(\xi)^3))\right).
\qquad}
\tag{1673.20}
$$
$i=k$ 在 (1673.20) 确可乘导数的常数项，必须保留。本式没有对 $y$ 或测试外系数作 Frobenius。$y$ 也不因 $\vartheta^{p+1}=1$ 就被宣称属于 $\mathbf F_p$。

上述截断合法性依赖第三节先固定全部 $1,b^p$ 歧义，使 Z 在三 CM 正则。若保留任意未正规化 primitive，则 $Z=r^{-a}(\alpha+\beta b^p)$ 可有 CM 极，原先的 $O(X)$ 项便可能产生留数；不能在那种表示中沿用 (1673.19) 而删它们。

## 7. 在原 whole 障碍中的同一个元素

把 R1651.18 的全高度二、critical/top 和上尾组合仍记为 $G_\star(\Omega)$，不重标。由 (1673.16)，原下一位准确为
$$
\boxed{\quad
\bar C_*^{-1}\operatorname{Ob}(w_0)
 =-\bar K_\diamond\left\{
    \overline{\tau(\mathscr D\widetilde T)/p}
       -\mathcal B_\star(T)+\mathcal A_\star(Z_\Omega)\right\}
       +G_\star(\Omega)
       \pmod{\mathbf k R_0'(x_\star)}
\quad}
\tag{1673.21}
$$
作为同一 $\mathcal M$ 上的行，即原 $I/pI$ 中的元素成立。因此共同根可提升还必须满足
$$
\overline{\tau(\mathscr D\widetilde T)/p}
       -\mathcal B_\star(T)+\mathcal A_\star(Z_\Omega)
       -\bar K_\diamond^{-1}G_\star(\Omega)
       \in\mathbf k R_0'(x_\star).
\tag{1673.22}
$$
这将所有 SS 简单系数与三个 CM 系数限制为 (1673.10–11) 的同一有界多项式，并把总伴随对它的读取压成 (1673.19) 的 k 个 CM jet。尚存的整 first digit 是 $\tau/p$ 与所用实际 Z 的同步组合；不能自由选 Z 的低系数来取消它。R1668 的 actual Hecke 第一位公式可直接读这一项。

对 R1672 的真实饱和母/前驱测试，必须将其完整整组合代入本式；同深分支的第三端、差一层分支除 p 后的第三端也保留。若要消原 Hensel 导数，只可在真实 $\mathcal M$ 中形成两个 actual 测试的相应线性组合。这里没有把任意同次数多项式 Z，或 R1668 的 ambient 本原对照输入，认成该 whole 的成员。

本篇付清了一个全局原函数及其精确全伴随行。它不将 (1673.9) 的 exactness 当作 Picard 周期为零，不省 SS 的 p 阶原函数项，也未证明 (1673.22) 在原指定导数商中必定不成立。主目标保持 OPEN。

## 来源与核对

R1538.19–30：字面 Hasse companion、全部有限极与无穷次数、原 rational primitive。
R1611.4–5、25–32：实际输入格、同一 $\mathcal J$、双极及物理 $\vartheta$。
R1546、R1555：实际 $Y$ 的全部 SS、三 CM 与 cusp 极界。
R1664.3、R1666.1–5：同一分母的真实坏后读取、$\vartheta^{p+1}=1$ 和整个实际格的 $\mathfrak K_\Omega=\ell_H$；R1666 正式全文的六级 all-cusp vanishing stability，不以仅 $a_1$ 公式代全 $U_p$ 交换。
R1651.5–20：同一有限 $\Psi$、三 CM ram、全 SS 与 cusp、原 I 内除 p、全部 $G_\star$。
R1668.4–7：负测试修正、actual Hecke 第一位、whole 与 ambient 允许变化的区别。

O2 独立窄核：唯一 Cartier 共振、$\langle1,b^p\rangle$ 两角色的三 CM 正规化、全部 primitive 极界、$\mathscr K$ 的实际输入方向，以及 (1673.15),(1673.18–19) 的完整符号与唯一三次因子。没有运行数学程序。