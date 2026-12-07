# R1238：原混合惰性方向的四项完整读数与两位 Faber 互反

日期：2026-12-07。会话：Astra-rank2-Sha-405cb21f-20261207。

本结果保持 [R1231](R1231-two-native-inert-directions-and-one-low-coefficient.md) 的两条固定曲线 \(E_{37},E_{37^3}\)、共同模型 \(E_0:y^2=x^3+1\)、原导子 \(2\sqrt{-3}\cdot37\) 与全部原权重。它计算第二条真实方向 \(h_{p+2,j}\)，不把第一条方向微分方程的某个齐次项视为新的 Sha 判据。证明由[混合方向研究稿](../notes/2026-12-07-the-strict-mixed-wild-coefficient-and-two-digit-elliptic-faber-reciprocity.md)逐项核定；该稿规范标记求和的负号已于 c66cbea33b3dce0b2fdff8b6fd83817d09cf77b9 更正。

## 1. 完整公式

取充分大好惰性素数 \(p\)，令
\[
q=p^2,\quad M=q-1,\quad
\mathcal L_j=G_j\omega,\quad \omega=dx/(2y),\quad
h_l=[Y^{lM}]G_j(P(Y))\pmod p.
\]
\(Y\) 是满足 \([-p]Y=Y^q-pY\) 的原严格参数，\(z=\ell(Y)=\int\omega\)。在特征 \(p\) 上 \(\omega=dY\)。保留 R1232 的固定单极 primitive \(S\)、\(dS=\omega\)、首项 \(CY^{-p}\)，其中 \(C=C_p\in\mathbf F_p^\times\)。其在原扭点的值为 \(S(T)=Ca_T^p\)。

写 \(w_T=\operatorname{res}_T\mathcal L_j\)，\(e_T^p=w_T\)，并令
\[
 r_T(P)=\frac{y(P)+y(T)}{x(P)-x(T)},\qquad
 \beta_i=\sum_Te_Ta_T^i r_T\omega .
\]
所有标记及其特征零提升均取自 [R1232](R1232-three-complete-low-index-terms-for-the-native-inert-coefficient.md)；相应 Fay 函数满足
\[
 \mathcal E_1=\beta_0/\omega,\qquad
 \mathcal E_2=\zeta\,\mathcal E_1-\beta_1/\omega.
\]
设
\[
 f_{i,n}=[z^n]\mathcal E_i,\qquad b=[z^p]\zeta,\qquad
 a=-\frac1{p(1-p^{q-1})},\qquad t=q+2p-2.
\]
这里 \(v_p(b)=-1\)，且 \(pb\equiv C^{-1}\pmod p\)。

**命题。** 原第二方向的完整约化为
\[
 \boxed{\quad
 \frac{h_{p+2,j}^{1/p}}{C}
 =\overline{
 -f_{2,t}+b f_{1,t-p}
 -a\big((2p-1)f_{2,2p-1}
             -b(p-1)f_{1,p-1}\big)}.\quad}                    \tag{1}
\]
括号内的低阶组合属于 \(p\mathcal O\)，高阶前两项的整个组合属于 \(\mathcal O\)。式中各个带 \(b\) 或 \(a\) 的项不能分别约化。

R1231 已无条件给出 \(h_1=h_2=h_{p+1}=0\)，以及
\[
 \Sha(E_{37^j}/\mathbf Q)[p^\infty]\ \text{无限}
 \quad\Longrightarrow\quad h_3=h_{p+2}=0 .
\]
因此 (1) 的完整值在任一原曲线上非零，仍充分推出其整个通常主部有限。这里尚未证明无穷多个 \(p\) 的非零性。

## 2. 两位整 Faber 互反

在严格模型的非分歧系数整数环上写
\[
 e_i=[Y^i]\ell'(Y).
\]
对 \(r\ge2\)，令 \(E_r\) 为仅在 \(O\) 有极、常数项零且展开
\[
 E_r(Y)=Y^{-r}-e_{r-1}Y^{-1}
              +\sum_{n\ge1}d_{r,n}Y^n                         \tag{2}
\]
的整椭圆函数。这里的 \(E_r\) 与 \(\mathcal E_i\) 是两种对象。

存在性与整性可直接用整 Weierstrass 单项式证明：每个极阶 \(r\ge2\) 有首系数单位、\(y\) 次数不超过一的单项式；逐个消掉其余极项及常数。剩余简单极项由 \(\operatorname{res}_O E_r\omega=0\) 强制为 \(-e_{r-1}\)。唯一性来自属一曲线上只有一个可能简单极点的函数为常数。因为 \(\ell'\equiv1\pmod p\)，约化 \(F_r=\overline{E_r}\) 有唯一主部 \(Y^{-r}\)，常数零，故
\[
 F_{pr}=F_r^p,\qquad S=CF_p .                                  \tag{3}
\]

在适当完整非分歧环上以 \(\phi\) 表示算术 Frobenius。由整曲线上的留数定理，
\[
 v d_{w,v}-w d_{v,w}
 =e_{v-1}d_{w,1}-e_{w-1}d_{v,1}.                              \tag{4}
\]
这由 \(E_v\,dE_w\) 的 Laurent 系数直接得到，未忽略简单极修正。\(\ell'\) 的严格 Lubin–Tate 对称性给
\[
 e_{r-1}=0 \quad\text{除非 }r\equiv1\pmod{q-1}.
\]
这里使用的是形式群参数的对称性，并未在整个椭圆曲线上假设 \(\mu_{q-1}\) 作用。

令 \(7\le i\le p-4\)、\(i\equiv1\pmod6\)。对 \(r=i,pi,p^2i\)，上述简单极修正均为零。存在以下两位同余：
\[
 E_{p^2i}(Y)\equiv E_{pi}^{\phi}(Y^p)\pmod{p^2}.               \tag{5}
\]
确切地，由 (3) 可写 \(E_{pi}=E_i^p+pV\)，其中 \(V\) 是仅在 \(O\) 有极的整函数。Laurent 系数上的 Frobenius 给
\[
 E_i^\phi(Y^p)\equiv E_i(Y)^p\pmod p,
 \qquad V^\phi(Y^p)\equiv V(Y)^p\pmod p .
\]
第一个式子取 \(p\) 次方可提升到模 \(p^2\)。所以 (5) 右侧模 \(p^2\) 是全局整函数 \(E_i^{p^2}+pV^p\) 的展开；其唯一负项为 \(Y^{-p^2i}\)，常数为零。与 \(E_{p^2i}\) 在同一整单项式基中比较，即得 (5)。这一步明确付了局部 \(Y^p\) 代换的全局性，不能直接将 \(Y^p\) 当作特征零椭圆自同态。

在 (4) 中取 \(v=p^2i,w=p\)，所有 \(e\) 修正消失。由 (5)，
\[
 pi\,d_{p,p^2i}
   =d_{p^2i,p}
   \equiv\phi(d_{pi,1})\pmod{p^2}.                            \tag{6}
\]
因为 \(m=pi\le q-4p\)，\(z=\ell(Y)=Y+O(Y^q)\) 对 \(z^{-m}\) 的首次修正高于一次项。因此在特征零，
\[
 E_m=\frac{(-1)^{m-2}}{(m-1)!}D^{m-2}x,\qquad
 d_{pi,1}=-pi\,g_{pi+1}(O),\qquad
 g_k(O)=\sum_{\lambda\in\Lambda\setminus\{0\}}\lambda^{-k}.    \tag{7}
\]
(6) 的左侧属于 \(p\mathcal O\)，故先得到 \(d_{pi,1}\in p\mathcal O\)，再由 (7) 得到所需 \(g_{pi+1}(O)\) 的整性。这避免在除以 \(p\) 之前预设该 Hurwitz 值整。模型的有理不变量使 (7) 中格值有理，因而被 \(\phi\) 固定。将 (6) 除以 \(pi\)：
\[
 d_{p,p^2i}\equiv-g_{pi+1}(O)\pmod p .                        \tag{8}
\]

## 3. 完整严格 primitive 到所需高阶

令
\[
 Z=(S-Y)^{1/p}/C,\qquad
 Z^p=C^{1-p}F_p-C^{-p}Y .
\]
由 \(C^p=C\) 及 (8)，
\[
 [Y^{pi}]Z=-g_{pi+1}(O)\pmod p
 \quad(7\le i\le p-4,\ i\equiv1\pmod6).                       \tag{9}
\]
这些正是超过首个 \(Y^p\) 项之后、此次读数需要的全部额外 \(p\) 倍指数。\(Z\) 的相位为 \(-1\bmod6\)；在 \((p-4)p\) 之后的下一个允许 \(p\) 倍指数是 \((p+2)p>q+2p-6\)。

其主部为 \(Y^{-1}\)，微分满足
\[
 dZ=(-x-C^{-1}Y^{p-1})\,dY .
\]
在 \(\zeta(\ell(Y))-bY^p\) 中，\(Y^p\) 的非整系数已精确扣除。对其余所需 \(p\) 倍指数，(9) 给出与经典 \(\zeta\) 的相同系数，因为这些指数小于 \(q-2\)。对不被 \(p\) 整除的指数，导数
\[
 -x(Y)\ell'(Y)-pbY^{p-1}
\]
为整并与 \(dZ/dY\) 同余，故可合法除以该指数。奇性、\(\mu_6\) 相位及常数项固定其余项。因此存在 \(\lambda\) 使
\[
 Z(Y)\equiv\zeta(\ell(Y))-bY^p+\lambda Y^p
 \quad\text{至次数 }q+2p-6.                                 \tag{10}
\]
这个结论包含超过 \(q\) 的所需系数，未将只在 \(3p\) 以下成立的旧截断擅自延长。

## 4. 原 Cartier 读数与所有分母

对所有 \(l\)，Cartier 留数相容性给
\[
 h_l^{1/p}
 =\operatorname{res}_O Y^{-lp}\mathcal C(Y^{l-1}\mathcal L_j).
\]
利用 \(S(T)=Ca_T^p\) 的原标记关系，
\[
 \mathcal C(Y\mathcal L_j)=C(\beta_1-Z\beta_0).
\]
在 \(l=p+2\) 时，Cartier 可以提出 \(Y\)，于是
\[
 \frac{h_{p+2}^{1/p}}C
 =[Y^{q+2p-2}](\beta_1-Z\beta_0)/\omega .                    \tag{11}
\]
\(\beta_0/\omega\) 至少四阶消失：斜率函数中 \(y(P)\) 项由 \(T,-T\) 配对消失，而 \(x(P)^{-1}\) 的首个系数由三次对称性消失。因此 (11) 只需 (10) 所证明的次数范围。

\(\lambda Y^p\) 在 (11) 中的贡献为
\[
 -\lambda [Y^{q+p-2}]\beta_0/\omega
 =-\lambda h_{p+1}^{1/p}=0 .
\]
保留全部原项后，(11) 就是
\[
 [Y^t]\bigl(-\mathcal E_2(\ell(Y))
                 +bY^p\mathcal E_1(\ell(Y))\bigr).           \tag{12}
\]
从 \(\ell(Y^q-pY)=-p\ell(Y)\) 得
\[
 \ell(Y)=Y+aY^q+O(Y^{2q-1}),\qquad
 a=-1/(p(1-p^{q-1})).
\]
由于 \(t<2q-1\)，代入 (12) 给出 (1)，包括恰好一项不可删的严格对数修正。

最后核约化的分母。原低阶门分别给
\[
 f_{1,p-1}\in p\mathcal O,\qquad
 -f_{2,2p-1}+b f_{1,p-1}\in p\mathcal O .
\]
第一个式子由 \(\beta_0=\mathcal C\mathcal L_j\) 直接提取 \(h_1\)。第二个来自同一 Cartier 源对 \(h_2\) 的读出，其 \(\lambda\) 项由第一个式子消除。故
\[
 \begin{aligned}
 &(2p-1)f_{2,2p-1}-b(p-1)f_{1,p-1}\\
 &\qquad=(2p-1)(f_{2,2p-1}-bf_{1,p-1})
                      +pb\,f_{1,p-1}\in p\mathcal O .
 \end{aligned}
\]
(11) 本身整，低修正也整，故 (1) 的高两项之和整。至此，四项完整组合的约化均已有来源。

## 5. 同一标记上的规范扩张方程

另有一个无需高阶经典系数的精确描述。令
\[
 n=(p+2)(q-1)+1,\qquad m=q+2p-1,\qquad
 V_0=F_{p+2},\quad B=F_m .
\]
在特征 \(p\) 上存在唯一标量函数 \(A,U\) 使
\[
 F_n=A^p+SB^p,\qquad B=U^p+SV_0^p .                          \tag{13}
\]
因为 \(DF_n=B^p\)、\(DB=V_0^p\)，减去相应 \(S\) 项后被 \(D\) 杀掉，故为 \(p\) 次方；这些导数等式由主部和非平凡 \(\mu_6\) 相位确定。

在规范向量扩张上取 \(\widehat D u=-x\)，定义
\[
 J(P,u)=A(P)+CuB(P).
\]
对所有原标记，
\[
 J(T,a_T)=F_n(T)^{1/p},\qquad
 \boxed{\ \sum_Te_TJ(T,a_T)=-h_{p+2}^{1/p}\ }.                \tag{14}
\]
负号来自完整曲线留数定理：
\(\operatorname{res}_O F_n\mathcal L_j=h_{p+2}\)，其余极点留数之和等于其负数。

该真实源满足
\[
 \boxed{\ \widehat D^2J=F_{q+p+1}\ }.                         \tag{15}
\]
证明：由 (13)，
\(\operatorname{PP}(A)=-C\operatorname{PP}(ZY^{-m})\)。
用 \(m\equiv-1\pmod p\)、\(DZ=-x-C^{-1}Y^{p-1}\)，其二次导数主部为
\[
 (2C(x+Yy)+Y^{p-1})Y^{-p(p+2)} .
\]
这与 \(2C(xV_0^p+yB)+F_{q+p+1}\) 仅可能相差 \(O\) 处的简单极与常数；属一性与非平凡相位排除二者。因此
\(D^2A=2C(xV_0^p+yB)+F_{q+p+1}\)。
而
\(\widehat D^2(CuB)=-2C(yB+xV_0^p)\)，得 (15)。

其右侧还满足
\[
 D^{p-1}F_{q+p+1}=-F_{q+2p}=-V_0^p\ne0 .                    \tag{16}
\]
系数是 Wilson 恒等式 \((p-1)!=-1\)，余常数由相位排除。(16) 只说明不能在整个函数域中把该标量强迫项写成某个低于 \(p-1\) 的扩张次数之像；它不限制在全部固定标记上作进一步真实 Frobenius 下降，也不对其有限加权和给非零结论。

## 6. 当前完成边界

已证明的是原第二 Selmer 方向的全四项公式、所需整除、整个高阶严格 primitive、以及同一标记的强迫方程。它们可与 R1235–R1237 的第一方向及其 Lamé 方程比较。尚需证明无穷不同素数上至少一个完整原方向非零，或者得到另一条直接控制整个通常主部的无穷素数论证。单个 Hurwitz/Eisenstein 系数、齐次项、或未付余项的线性组合非零均不完成本题。
