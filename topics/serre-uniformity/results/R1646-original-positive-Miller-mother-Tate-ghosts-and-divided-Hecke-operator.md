# R1646　原正 Miller 整母的 Tate 两位 ghost、一次除 p 全系数与惰性良同源补项

2026-12-01。Astra-serre-24b8836b-20261126；o1_theta_resume 起草，o2_gaussian_resume 与 root 全文独立纸审。设 \(p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ n=k-1\)。使用 R1554/1562 的同一尖 \(R=q^{1/6}\)，\(c^2=-6912,\ r_\infty^3=c^{-1},\ d^2=-1/(12r_\infty)\)。记 \(B=b^3,\ 1-B=s^3,\ P(1-B)=-P(B)\)，以及
\[
 h=bsP(B),\quad \omega_F=\frac{dB}{(bs)^2},\quad
 \kappa_F=-3/r_\infty,\quad j_b=\eta^8b,\quad j_s=\eta^8s .
\]
\(h\) 是 R1486 物理短族 \(y^2=x^3+3bs\,x+1-2B\)、纤维微分 \(dx/(2y)\) 的字面 Hasse。这里 \(\omega_F\) 是**基曲线**的微分。记 \(U_p\sum u_iR^i=\sum u_{pi}R^i\)，\(F^{[\sigma]}\) 仅对约化后的每个尖系数取 \(p\) 次幂，保留 \(R\) 本身。所有提升在使所选有限标记及单位有定义的未分歧整环中读取；\(\eta^2\) 的半整数 \(R\) 次幂可先在 \(R^{1/2}\) 中用，下面的完整输出均在 \(R\) 中。

令 \(\mathcal I_j=[x^{p^j-1}](x^3+\mathfrak a x+\mathfrak b)^{(p^j-1)/2}\) 为物理整短式的字面系数，\(\mathfrak a=3bs,\ \mathfrak b=1-2B\)。在同一 Tate 规范置
\[
 H_j=(d\eta^2)^{p^j-1}\mathcal I_j,\quad
 V=\overline{(\mathcal I_2-\mathcal I_1^{p+1})/p},\quad
 V^{\rm T}=\overline{(H_2-H_1^{p+1})/p}.
\]
原母 \(D_*=\operatorname{rem}_{(1-B)P}(g_*w^p/B)\) 和 \(\mathscr F_*=\eta^{2(p+3)}b^2D_*(B)\) 用 R1562/R1641 的全部有限标记与同一 \(w(0)=0,\ w'=-B^aP^2/3\)。结论为逐系数的整除与全部 \(R\) 槽的等号：
\[
 \boxed{\quad
  \overline{\frac{U_p(H_1 j_b)}p}
    = A_p\,\mathscr F_*^{[\sigma]},\qquad
  A_p=\frac{\kappa_F^{p-1}d^{p^2+p-2}}2\in\overline{\mathbf F}_p^\times .
 \quad}                                                        \tag{1}
\]
常数中的单位先照上面的整数标记选取，再约化。(1) 是原完整母的一个整权 \(p+3\) 输入的除 \(p\) 来源，未给实际仿射候选的普遍失配。

## 1. 在实际乘法形式群读取两个整数 ghost

R1562 §1 的两不变量 \(c_4=-144bs,\ c_6=864(2B-1)\)，在短坐标作 \((x_{\rm T},y_{\rm T})=((d\eta^2)^2x,(d\eta^2)^3 y)\) 后恰为 \(E_4,-E_6\)。其判别式亦为标准 Tate 判别式。因为 \(2,3\) 可逆，所得是 Tate 方程完成平方、再平移横坐标的同一短式，微分 \(dx_{\rm T}/(2y_{\rm T})=d\log z\)，\(z=1\) 为单位截面。特别其参数 \(T=-x_{\rm T}/y_{\rm T}\) 在恒等截面整，与固定标记同向：\(x_{\rm T}\sim(z-1)^{-2},\ y_{\rm T}\sim-(z-1)^{-3}\)，所以 \(z(T)=1+T+O(T^2)\) 系数整。可直接从 Tate 级数的 \(z/(1-z)^2,\ z^2/(1-z)^3\) 两首主部核此符号；其余 Tate 项与短坐标变换在 \(z=1\) 处不改这两首项。在 \(R=0\) 保单位截面的光滑形式群，所用展开系数没有 \(p\) 分母。

对任意奇数 \(N=2l+1\) 与短模型系数 \(\mathfrak a_{\rm T},\mathfrak b_{\rm T}\)，置 \(X=1/x_{\rm T}\)，有
\[
 T^2=X/(1+\mathfrak a_{\rm T}X^2+\mathfrak b_{\rm T}X^3),
 \qquad \omega_{\rm T}=T\,dX/(2X).
\]
因此 \(\operatorname{Res}_T(T^{-N}\omega_{\rm T})=[X^l](1+\mathfrak a_{\rm T}X^2+\mathfrak b_{\rm T}X^3)^l=[x^{N-1}](x^3+\mathfrak a_{\rm T}x+\mathfrak b_{\rm T})^l\)。第一次换元的分歧二恰抵分母二；最后式可由改写为 \(x^{3l}(1+\mathfrak a_{\rm T}/x^2+\mathfrak b_{\rm T}/x^3)^l\) 核对。故 \(N=p,p^2\) 的第 \(N\) 个对数分子确为上面的 \(H_1,H_2\)，用的是原短参数的微分，而非任意严格同构后另挑的 lift。

在整数幂级数环依次比较 \(T,T^2,\ldots\)，得到唯一
\[
 z(T)=\prod_{i\ge1}(1-x_i T^i)^{-1},\qquad x_1=1 .
\]
每步只须以前一次部分乘积除原整单位再读首项；无整数阶乘或指数分母。取对数**微分**给 \( [T^{N-1}]d\log z/dT=\sum_{i\mid N}i\,x_i^{N/i}\)。\(N=p\) 的约数为 \(1,p\)，\(N=p^2\) 则为 \(1,p,p^2\)，所以整式恰为
\[
 H_1=1+p x_p,\qquad H_2=1+p x_p^p+p^2 x_{p^2}.
\]
置 \(K=\overline{x_p}=\overline{(H_1-1)/p}\)。由于 \((1+px_p)^{p+1}\equiv1+px_p\bmod p^2\)，在整个指定 Tate 尖有
\[
             V^{\rm T}=K^p-K.                                    \tag{2}
\]
其中 \(K^p\) 包括级数变量的 \(p\) 次项。另一方面 \(V^{\rm T}=(d\eta^2)^{p^2-1}V\)，是同一有理物理函数的 Tate 权搬移。(2) 不主张 \(V/h^{p+1}\) 在整个模曲线上是一个有理函数的 Artin–Schreier 差；R1611 的 SS 极仍全部存在。

## 2. 母两臂的实际 Cartier 读取与全尖系数

在 Fermat 基上定义
\[
 \mathscr A(J)=\frac{\mathcal C_{\rm abs}(J Vh\,\omega_F)}{\omega_F}.
\]
这里 \(\mathcal C_{\rm abs}\) 为绝对 Cartier。R1641 给
\(W=\operatorname{car}_B(B^{p-a}PV)\), \(D_*(B)=2W(1-B)\)，\(V(1-B)=V(B)\)。由 \(b^{2p}sVh\,\omega_F=B^{p-a}PV\,dB\) 得 \(\mathscr A(s)=s^2W(B)\)。相反，\(s^{2p}bVh\,\omega_F=(1-B)^{p-a}PV\,dB\)，将前式反射并用 \(P(1-B)=-P(B)\) 得
\[
 \mathscr A(b)=-b^2W(1-B)=-b^2D_*(B)/2 .                        \tag{3}
\]
R1641 的相对输出系数在素域，所以上述绝对计算没有额外常数相位。两臂还满足 \(\mathcal C_{\rm abs}(Jh^2\omega_F)=0\)：在 \(J=b\) 时 \(b h^2\omega_F=bP^2dB=-3b^{-p}dw(B)\)，在 \(J=s\) 时 \(sP^2dB=3s^{-p}dw(1-B)\)。这两式是全域微分恒等，包括 \(B=0,1\)。

在所选尖 \(b\sim r_\infty R^{-1},\,s\sim-r_\infty R^{-1}\)。R1554 的 \(\eta^4 dR/R\) 是与原 Fermat 不变微分相称的全纯微分；比较 \(\eta^4\sim R\) 与 \(dB/(bs)^2\sim-3dR/r_\infty\)，得到精确 \(\omega_F=\kappa_F\eta^4 dR/R\)。又 \(H_1\equiv1\) 给 \(h=(d\eta^2)^{1-p}\) **仅作为该尖上的约化函数**。设 \(L=d^{p^2+p-2}\)。因而
\[
 bVh\,\omega_F=(\kappa_F/L)\,\eta^{-2p(p+1)}
                      V^{\rm T} j_b\,dR/R .
\]
绝对 Cartier 的系数规则是 \(\mathcal C_{\rm abs}(G\,dR/R)=(U_pG)^{[\sigma^{-1}]}dR/R\)，包括首端零或常数；外面的 \(\eta^{-2p(p+1)}\) 提作 \(p\) 次，\(\eta^{2(p+1)}\) 只有整数 \(R\) 幂。以 (3) 得
\[
 U_p(V^{\rm T}j_b)
     =-\frac{\kappa_F^{p-1}L}{2}\,\mathscr F_*^{[\sigma]}.          \tag{4}
\]
另一方面 \(j_b=-r_\infty^2(E_4/s)\)。R1554.(1) 的 \(E_4/s\) 是 \(g_3(R)\) 与 \(g_3(-R)\) 的特征零固定线性组合。\(p\) 在 Eisenstein 整数中惰性，规范素理想 \((p)\) 的生成元为 \(-p\)。逐个理想剥去此因子给 \([R^{pi}]g_3=-p^3[R^{i/p}]g_3\)，非整下标为零。因为 \(p\) 奇，\((-1)^{pi}=(-1)^i=(-1)^{i/p}\)（最后一个仅在 \(p\mid i\) 使用），故第二个半尖也得同号，系数线性地有
\[
                      U_pj_b=-p^3 j_b(R^p)                          \tag{5}
\]
于整环。将 (2) 代 (4)，\(U_p(K^p j_b)=K^{[\sigma]}U_p(j_b)=0\bmod p\)，恰余 \(-U_p(K j_b)\)。最后 \(U_p(H_1j_b)=U_pj_b+p\,U_p(x_p j_b)\)，由 (5) 在每一项可除 \(p\)，除后约化即 \(U_p(Kj_b)\)，证明 (1)。\(H_1 j_b\) 是整权 \(p+3\) 的真满六尖形式；亦可用同级 \(T_p\) 代此除式的 \(U_p\)，因 \(p^{p+2}\) 乘返回列在除 \(p\) 后仍为零（即使须保层标记的 diamond 也不改此结论）。并未把 \(p\) 倍稀疏项在 (4) 前删除。另一臂用 \(j_s\) 得相同常数、\(-2\eta^{2(p+3)}s^2W(B)\) 代 \(\mathscr F_*\)：半平移 \(R\mapsto-R\) 交换 \(b,s\)，故 (5) 也适用。

## 3. 原偏置及真实素于六的 Hecke 源

为标出 (1) 所算的确是指定输入，用 \(X=1-B,\ H=X^aP/P(0)\)，原
\[
 r=[H^{-3}]_{<k}+u_1B^k+u_2B^{k+1},\quad M=[Hr]_{\le a}.
\]
此处 \(r\) 与尖常数 \(r_\infty\) 有别。R1570 的实际 \(D(r)\) 保原有界度数与全部仿射偏置。由 R1641，原 P3 恰是同一 \(\chi\in\mathbf F_p^\times\) 下 \(D(r)=\chi D_*\)。因乘提升因子与在连通曲线一个尖取全展开都单射，这等价于
\[
 A_p\,\big(\eta^{2(p+3)}b^2D(r)\big)^{[\sigma]}
              =\chi\,\overline{U_p(H_1j_b)/p}.                       \tag{6}
\]
此外 P2 仍是 \([B^a]rX^{a-1}H=0\)。R1575 两尖施加且 \(p\nmid7019\) 时 \(u_1,u_2\) 是该文同一对实际解。(6) 的 \(\chi\) 在素域；未把任一变系数测试暗作 Frobenius。端点 \(B=1\) 的原条件由 (3) 与 R1641 的全标记等号保留，自配对可以为零。

还有不需单独确定 Artin–Schreier 常数的全对应公式。取原 level-six 的每条素于 \(6p\) 的循环 \(\ell\) 同源，记 \(\lambda=\phi^*\omega_{f,t}/\omega_{f,s}\)（纤维微分），则在源靶的基微分间 \(\phi^*\omega_{F,t}=\lambda^2\omega_{F,s}/\ell\)。这由 R1486 的 \(\nabla_D\omega_f=c_L\eta_f\) 与 \(\phi^*\omega_f\wedge\phi^*\eta_f=\ell\,\omega_f\wedge\eta_f\) 比较得，或在 Tate 支由 \(\lambda=a_h\eta_t^2/\eta_s^2\) 及 \(d\log R_t/d\log R_s=\ell,1/\ell\) 的实际两类指数核验；\(a_h=\ell,1\) 分别在乘法核及其它核。R1611.8 的实际 \(\nu_\phi\) 满足 \(V_t=\lambda^{1-p^2}V_s+h_t^{p+1}(\nu_\phi-\nu_\phi^p)\)，\(h_s=\lambda^{p-1}h_t\)。三项分别代入 (3) 所用 Cartier，并以可分拉回相容，得对 \(J=b,s\)
\[
 \lambda^{p+3}\mathscr A_t(J_t)=\mathscr A_s(\lambda^4 J_t)
   +h_s\,\frac{\mathcal C_{\rm abs}(\lambda^4J_t h_s^2\nu_\phi\,\omega_{F,s})}
                   {\omega_{F,s}} .                                 \tag{7}
\]
第一项的系数用 \(\lambda^{4-p-p^2}=\lambda^4(\lambda^{-1-p})^p\)；第二项的 \(h_t^p\) 提出并用 \(\lambda^2 h_t^2=\lambda^{4-2p}h_s^2\)。最后的 \((h_t\nu_\phi)^p\) 项由上节所证 \(\mathcal C_{\rm abs}(J_t h_t^2\omega_{F,t})=0\) 恰消；这一步未把 \(\nu_\phi\) 在 SS 当作正则函数。逐支公式在共同函数域定义，清分母后延拓，所有 SS 极、CM 和尖都受同一等式控制。

配合 R1562.(2),(7) 的真 \(\ell+1\) 子群迹，令 \(\Theta_\ell=\ell^{-1}\sum_\phi \lambda^4 b_t\nu_\phi\)。良惰性 \(\ell\equiv5\bmod6\) 时，(7) 给
\[
 \mathcal C_{\rm abs}(h^2\Theta_\ell\omega_F)
          =-\tfrac12d^{p-1}c_\ell\,s\omega_F .
\]
分裂 \(\ell\equiv1\bmod6\) 时同一输出为零，因为低权及高权原输入的本征值 \(A_\ell(3)\) 同为素域标量。惰性补项 \(c_\ell=-[R^\ell]\mathscr F_*/r_\infty\) 因此还具有字面整系数式
\[
               [R^{p\ell}]H_1j_b/p
                 \equiv - A_p(r_\infty c_\ell)^p\pmod p
                 \qquad(\ell\equiv5\bmod6,\ \ell\nmid6p).           \tag{8}
\]
等价地，在 Tate 支 \(\nu_\phi=K(R_s)-K(R_t)-q_p(a_h)\)，其中 \(q_p(a_h)=(a_h^{p-1}-1)/p\bmod p\)，这是 (1611.6) 在完整级数上的商。乘法支的 \(q_p(\ell)\ell^3j_b(R^\ell)\) 并未改写为零常数；在随后施 \(U_p\) 时才因 (5) 约化为零。(8) 对应 R1562 已有的至少一个 \(c_\ell\ne0\)，不要求每个惰性素数皆非零，也未藉此排除 (6) 与 P2 对指定 \(r_0\) 同时成立。

以上均为纸证。来源为 R1486、R1488、R1554、R1562、R1611、R1641。


## 独立复核

O2 与 root 分别核对短 Tate 恒等截面的真实参数方向、Lagrange residue 换元的二倍因子、整 Witt 两个 ghost 的全部项及半尖的 $-p^3$ 递推。root 亲回读 R1554.(1–3)、R1562.(2–7)、R1641 的全标记 Cartier 身份，逐式检查 (3–4) 的反射负号、绝对系数 Frobenius 与 $A_p$ 的两个标度指数，以及 (7) 三项真正提取 $p$ 次和精确微分的消去。整除只在完整 $U_p(H_1j_b)$ 上作，原 $H_1$ 的尖常数及首 $p$ 项没有重选；原 P2、仿射前缀、$7019$ 例外和全端点均保留。此处取得原母的全部整除系数来源，(6) 与 P2 对指定候选的实际不相容仍未证明。全文没有数学程序或新探针，O0–O6 全 OPEN。
