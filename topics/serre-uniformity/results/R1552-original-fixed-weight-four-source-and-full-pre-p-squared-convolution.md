# R1552　原 Frobenius 强迫行的固定权四源及首 \(p^2\) 之前的双格卷积

2026-11-30；Astra-serre-24b8836b-20261126。**已证明下述原两行的固定源及全部短窗口读数；尚未排除指定比例。**

取 \(p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\ a=2k,\ n=a-1,\ b_w=2a-1,\ g=k/2\)。写 \(X=1-B,\ Z=BX\)，\(P\) 是 R1486 的首一 Jacobi 多项式，\(P(1)=A_1=-P(0)\ne0\)。沿 R1502，
\[
 w(0)=0,\quad w'(B)=-B^aP(B)^2/3,\quad \deg w=b_w<p,\qquad
 d_j={}_2F_1(j-k-1,k+1;j+1-2k;B),\quad 2\le j\le k-1 .
\]
\(d_j\) 的确切次数为 \(M_j=k+1-j\)，因为上参数第一次终止于此，下参数在所用段不为零，其他上参数亦无零。此处的 \(w(B)\) 保持零点 \(B=0\)，即 R1551 中 \(W(1-B)\)。

## 一、从全部指定节点到一个尖的读数

记 \(\alpha=dB/(ZP)\)，\(\mathcal L=\{0,1\}\cup\{P=0\}\)，\(r_x=\operatorname{Res}_x\alpha\)。R1549、R1551 给 \(r_x\in\mathbf F_p^\times\)，节点在 \(\mathbf F_{p^2}\)。R1502.(7) 的真源恰为
\[
 S_j=\sum_{x\in\mathcal L}r_x w(x)^p d_j(x).
\]
额外 \(0\) 项由 \(w(0)=0\) 消失；\(1\) 项是 \(-w(1)d_j(1)/A_1\)，完整保留。用 R1551.(2) 的绝对 Cartier 算子 \(\mathcal C(F\alpha)=S(F)\alpha\)。由 \(S(F)^p=(1-(ZP\partial_B)^{p-1})F\)，\(\deg S(w)\le k\)，因为 \(b_w+(p-1)k<p(k+1)\)；在各节点 \(S(w)(x)^p=w(x)\)，故 \(S(w)(x)=w(x)^p\)。于是 \(S_j=-\operatorname{Res}_\infty S(w)d_j\alpha\)。

写 \(q=e^{2\pi i\tau},\ Q=q^{1/2},\ T=q^{1/12},\ A(T)=\eta(\tau)^2=T\prod_{d\ge1}(1-T^{12d})^2\)。选 \(c^2=-6912,\ t=1/B\sim cQ\)，即
\[
 B=\frac12+\frac{E_6}{c\eta^{12}},\qquad
 \alpha=c^k\Delta^g\,dQ/Q\pmod p,\qquad \Delta=\eta^{24}.
\]
这些是 R1551.(7–8) 同一 Tate 尖的规范。\(Q=T^6\)，拉回的留数要除分歧指数六，故在 \(T\) 取常数项有
\[
 S_j=-c^k\,\operatorname{CT}_T d_j(B)\Delta^g S(w)(B).             \tag{1}
\]
定义 \(\mathcal U(\sum u_iT^i)=\sum u_{pi}^{1/p}T^i\)，根在几何剩余常数域中唯一。因为 \(6c^k\in\mathbf F_p^\times\)，绝对 Cartier 拉回给 \(\Delta^g S(w)(B)=\mathcal U(\Delta^g w(B))\)。这里保留系数的 \(p\) 次根；若改用线性 \(U_p\)，则需像 R1551.(9) 那样将 \(B\) 反射。

## 二、原 Fermat 标记上的正则原函数

在 R1486 原曲线 \(b^3=B,\ s^3=X\) 上，取指定尖 \(b\sim rT^{-2},\ s\sim-rT^{-2},\ r^3=c^{-1}\)。所有分式和 \(\eta\) 幂均按此同一个支取值，并拉到 R1486.(9) 的连通射影满六标记。令
\[
 \mathscr W=\eta^{4p}w(B)/b^p,\quad G=E_4/s,\quad
 C_p=-\frac{2}{r c^{2k}}.
\]
有完整微分与乘法两式
\[
 \boxed{\quad \theta_T\mathscr W=C_pG,\qquad
 \Delta^g w(B)=A\,(b/A)^p\,\mathscr W,\qquad \theta_T=T\partial_T .\quad} \tag{2}
\]
为证常数，写 \(\theta_Q=Q\partial_Q,\ z=1-t,\ F=F_\omega(t)\)。R1551 的原节点周期给 \(E_4=zF^4,\ \theta_Q B=XF^2,\ tzF^6=c\eta^{12}\)。所以
\[
 G_2=\theta_Q\log(B/X)=tF^2=c^k\Delta^g P,\qquad
 G_2^2\,\theta_Q B/E_4=-G_2.
\]
后一个 \(G_2=c^k\Delta^gP\) 按模 \(p\) 读取，来自 \(\alpha\)。因而
\[
 \kappa_*=(b/\eta^4)G_2^2(\theta_Q B)s/E_4=-bsG_2/\eta^4,
 \qquad \kappa_*^3=-BX\,t^3F^6/\eta^{12}=c .
\]
立方等式在同一连通函数域成立，故 \(\kappa_*\) 是常数；指定尖的首项为 \(c r^2=1/r\)。该相位随整个同一连通盖固定。换 Fermat 支时须连同 \(G,b,\mathscr W\) 一起换支。对 \(\mathscr W\) 微分，\(\eta^{4p}/b^p\) 是 \(p\) 次幂；再用 \(B^a/\Delta^{2g}=(b/\eta^4)^{p+1}\)、\(\theta_T=6\theta_Q\) 和原 \(w'\) 即得第一式。第二式的 \(\eta\) 次数为 \(2-2p+4p=2(p+1)=24g\)。

\(\mathscr W\) 是权 \(2p\) 的整尖形式（在上述带标记的盖上）。在 \(b=0\) 处 \(w\) 的首项为 \(-P(0)^2B^{a+1}/(3(a+1))\)，故真实零阶 \(3(a+1)-p=4\)。在 \(s=0\) 时 \(b\ne0\)，其余仿射点也正则。全部尖在 \(B=\infty\) 之上：Fermat 三次有三个无穷点，\(b,s\) 在每个恰单极，\(B\) 极阶三；R1486.(9) 的四次再覆盖无歧，因此其上十二个尖都由同一阶数计算覆盖。宽六局部参数 \(q^{1/6}\) 下，\(\eta^4\) 在每个尖恰一阶，因其六次幂是 \(\Delta\)，而 \(\Delta\) 在宽六尖恰六阶。取 \(\eta^4\) 的通常级六标量规范也可直接由 \(\eta^4d\tau\) 得到：它的模群角色由标准生成元 \(T\mapsto\zeta_6,\ S\mapsto-1\) 指定，在 \(\Gamma(6)\) 上平凡（这是模二的符号乘模三 \(A_4/V_4\) 三次角色，按 \(T\) 的像取方向）。在各尖 \(w(B)\) 极阶 \(3b_w=2p-1\)，所以 \(\mathscr W\) 恰一阶，无其他极。特别在所选 \(T\) 展开其恰从 \(T^2\) 起，无常数或负槽。\(G\) 在 \(s=0\) 也整：由 \(E_4^3=6912BX\Delta\)，\(E_4\) 在此恰一阶。上述各阶都在拉回后相应的真实帧中读取。

## 三、一个与 \(p\) 无关的特征零级数读全部 \(S_j\)

\(G\) 与 \(A\) 均在固定特征零数域上展开，定义
\[
 I_A(T)=\sum_{h\ge1}\frac{[T^h]A}{h}T^h,\qquad \Phi(T)=G(T) I_A(T).
\]
固定 \(p\) 以上数域的一个约化，令 \(I_j=6M_j+3=p+10-6j\)。则
\[
 \boxed{\quad S_j=c^k\sum_{i=1}^{I_j}[T^{-i}]\frac{b\,d_j(B)}{A}
                  \left(C_p [T^{pi}]\Phi\right)^{1/p}.\quad}        \tag{3}
\]
左权的确切极阶是 \(I_j\)，来自 \(b/A\) 的三阶极与 \(d_j(B)\) 的 \(6M_j\) 阶极；\(I_2=p-2,\ I_3=p-8\)。各幂级数在此公式所需范围均可整约化。

具体地，记 \(A_h=[T^h]A\)。Huber–Liu–McLaughlin–Ye–Yuan–Zhang 的 Lemma 2.2 (2.15) 给
\[
 A_h=\{r_{x^2+36y^2}(h)-r_{4x^2+9y^2}(h)\}/2\quad(h\ge1).
\]
每个 \(r\) 是所有整数有序二元组的计数。因为 \(p\equiv3\bmod4,\ p\nmid6\)，两种表示若右侧被 \(p\) 整除，则两个整数变量都被 \(p\) 整除。除以 \(p\) 是与 \(h/p^2\) 的表示集之间的双射（不整时为空）。故**整数上** \(A_{pv}=A_{v/p}\)，特别 \(0<h<p^2,\ p\mid h\) 时 \(A_h=0\)。\(I_A\) 在全部这些槽取真的有理零；在另外的槽分母是 \(p\) 单位。\([T^{p^2}]I_A=1/p^2\)，故不能无条件跨过该范围。

由 (1–2)，所需中间量为 \((b/A)\mathcal U(A\mathscr W)\)。\(A\) 始于一阶，\(\mathscr W\) 始于二阶，所以 \(\mathcal U(A\mathscr W)\) 没有负项和常数。对 \(1\le i\le I_j<p\) 写 \(pi=l+h\)，只须 \(l,h>0\)。若 \(l=pv\)，可能的内点 \(1\le v<i\) 给 \(0<h=p(i-v)<p^2\)，于是 \(A_h=0\)。\(v=0\) 还满足 \(\mathscr W_0=0\)，\(v=i\) 有 \(A_0=0\)，负槽不出现。故原函数所有未经微分确定的 \(p\) 倍槽在这**整个**读数窗口准确消去。余下 \(p\nmid l\) 时
\[
 [T^l]\mathscr W=C_p[T^l]G/l,\qquad 1/l=-1/h\pmod p .
\]
再次用 \(A_h=0\) 于内部的 \(p\) 倍槽，得到 \([T^{pi}]A\mathscr W=-C_p[T^{pi}]\Phi\)。这给 (3) 的正号。此步只在实际短窗口内去除了原函数的未定槽；没有对整个 \(\mathscr W\) 任选积分常数。

## 四、固定权四形式的两个格源

给出 (3) 中 \(G\) 的特征零精确展开。取 \(D_0=c/48,\ D_0^2=-3\)，令 \(u=\vartheta_3^4+\vartheta_4^4,\ v=\vartheta_2^4\)（theta nome 是 \(Q=T^6\)）。则
\[
 \eta^4 b=r(u+D_0v)/2,\quad \eta^4 s=r(-u+D_0v)/2,\qquad
 \boxed{\ G=-\frac{A^2}{2r}(u+D_0v).\ }                            \tag{4}
\]
用 Jacobi 四次式 \(\vartheta_3^4-\vartheta_4^4=v\)，积式 \(\vartheta_2\vartheta_3\vartheta_4=2\eta^3\)，以及
\(u^2+3v^2=4E_4,\ u(u^2-9v^2)=8E_6\)。后两式也可由 theta 常数的 \(S,T\) 变换核：左右在权四、六各是满模群整形式，常数 \(4,8\) 固定一维空间中的归一。前两候选的立方和为 \(3r^3D_0 v\,\vartheta_3^4\vartheta_4^4=\eta^{12}\)，立方差为 \(2r^3E_6\)，恰给 \(\eta^{12}B,\eta^{12}X\)，指定首项 \(r,-r\) 锁两立方根。两候选的积为 \(-r^2E_4\)，遂得最后一式。故例如 \(u+D_0v\) 的常数为二，\(Q^h\)（\(h>0\)）的系数是
\[
 [1+(-1)^h+D_0(1-(-1)^h)]\,r_{x_1^2+x_2^2+x_3^2+x_4^2}(h),
\]
由 theta 逐项计数及平方与原整数同奇偶直接得到。在 (3) 内 \(A^2,I_A\) 由上述两个二元格的真实差确定，(4) 的另一因子由四平方格给出；没有额外随 \(p\) 选的权四形式。

原完整 P2/P3 若有解，R1502.(8) 要求 \(S_2\ne0,\ 14985S_3=30914S_2\)。式 (3) 在同一固定 \(\Phi\) 上给这两行的全部输入，包括原 \(B=1\) 标记和实际高槽。本文没有证明该比例必失配，也未证明原 \(e,K_4\) 的一般非同零。全文纸证。

来源：R1486、R1502、R1549、R1551；[Huber 等原文，第 6 页 Lemma 2.2 (2.15)](https://www.wcupa.edu/sciences-mathematics/mathematics/jMcLaughlin/documents/Huber_Liu_McLaughlin_Ye_Yuan_Zhang_CM_eta_quotients_r2.pdf)；[theta 四次式、变换与相位](https://dlmf.nist.gov/20.7)，[theta 常数积式](https://dlmf.nist.gov/20.4)，[模函数与 Dedekind eta 规范](https://dlmf.nist.gov/23.15)。


root 独立核验范围：R1502.(7–8) 全标记与原两行、R1486.(5–9) 同一物理族及满六盖、所有尖的阶数、(2) 的常数与绝对 Cartier 的六倍留数、(3) 整个短窗口及其正号、(4) 两个立方根的实际相位。外部 theta 规范已对照 NIST 20.7.5、20.7.27–32、20.4.2/6、23.15.9；未执行数学程序。
