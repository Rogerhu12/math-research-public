# R1355：原纵坐标自配的互补奇角色及其显式非自动斜率

**已证明的是以下必要条件及斜率恒等式；四个原点的排除仍未完成。**

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

沿用 [R1353](R1353-original-odd-vertical-unit-characters-and-common-point-lift.md) 的 \(M:y^2=x^3+S,\ S=(3d)^3\)、\(G=(3d A,B)\)，以及 \(r=p\equiv5\bmod6\) 的原完幂。取 \(p>7,\ p\nmid6d\)，下文与 R1351 合并处沿用其充分大 \(p\) 条件。置 \(n=(p-5)/6\)、\(E=p^2-1,\ j=3,\ k=p-2\)。考虑同一函数 \(f_b=(y-b)/(y+b)\)；\(b=B\) 时 [R1353 §1](R1353-original-odd-vertical-unit-characters-and-common-point-lift.md) 已证明在 \(F=L(M[p])\) 每个有限位的赋值均为 \(p\) 倍。

在下文指定的原 \(p\) 位 tame 参数 \(t\) 上写 \(\log f_b=\sum H_m(b)t^m\)。对 \(i=j,k\) 定义两个整剩余坐标
\[
 U_i(b)=\overline{H_i(b)},\qquad
 V_i(b)=\overline{H_{E+i}(b)-
              \bigl(H_{ip}(b)-H_i(b)^\sigma/p\bigr)^\sigma}.
\]
这里 \(\sigma\) 是 \(L_{(p)}=\mathbf Q_{p^2}\) 的未分歧 Frobenius。令
\[
        R(b)=j\,U_j(b)V_k(b)-k\,V_j(b)U_k(b).
\]
真正原点满足 \(R(B)=0\)。这个必要条件没有平滑理想或高权 Hecke 值。它在同一 \(b\bmod p\) 的第二位上是仿射的：
\[
 R(b+pu)=R(b)+u\,\mathcal S(b),\qquad
 \mathcal S(b)=-6b S^n K_n\!\left((b^2-S)/S\right).                       \tag{SH.1}
\]
定义
\[
 \begin{split}
 P(v)&=\sum_{r\ge0}\frac{(-1)^r\binom{2r}{r}}{4^r(6r+1)}v^r,\qquad
 H_n(X)=[v^n]\frac{(1+v)^{-1/2}P(v)^2}{1-Xv},\\
 K_n(X)&=5H_n(X)+6(X+1)H_n'(X).
 \end{split}
\]
\(K_n\) 在 \(\mathbf F_p[X]\) 中恰为 \(n-1\) 次，首系数 \(-8/7\)。因此除至多 \(2n-1\) 个 \(\mathbf F_p\) 纵坐标外，第二位的斜率非零；每个这样的剩余类至多一个第二位能通过。这里的「至多」也适用于当地量取值于 \(\mathbf F_{p^2}\) 的统一表述。对四个指定 \(A\)，被检验的是超奇异 \(j\) 模量所对应的 \(X=A^3=-j(A_d)/1728\)。文末给这一点上的等价三次条件。

## 1. 从全部有限位到两个当地成分

对 \(a\in\Delta=\operatorname{Gal}(F/L)=\mathbf F_{p^2}^\times\)，\(f_B(T)\) 和 \(f_B([a]T)\) 在所有非 \(p\) 位的 Hilbert 符号为一。因为赋值为 \(p\) 倍，可在当地 \(p\) 次幂以外取成单位；剩余特征非 \(p\) 时两个单位的 \(p\) 次 Hilbert 符号平凡。无穷位复。由全局互反、唯一 \(p\) 位，所有有序配对 \((f_B([a]T), f_B([a']T))_{\mathfrak p}\) 都为一。故用 \(\mathbf F_p[\Delta]\) 整数代表在两侧分别取幂等元后仍成立，尤其可取 \(\chi_j=\{\lambda^j,\lambda^{pj}\},\chi_k=\{\lambda^k,\lambda^{pk}\}\)。这两型不同，互为到 \(\mu_p\) 的对偶，且都属原奇函数的 \(3\bmod6\) 支。

取 [R1349 §1](R1349-original-inert-denominator-three-critical-CM-values.md) 在原 \(M\) 上构造的 \(t,\varpi=t(T)\)，有 \(\varpi^E=p,\ z(t)=ct+O(t^{p^2}),\ c\equiv1\bmod p\)，其中 \(z\) 是 \(dx/(2y)\) 的不变积分。对一般 \(b\in\mathbf Z_p\)，\(f_b(t)\in1+t^3\mathcal O_{L_p}[[t]]\)，\(mH_m\) 全整，且
\[
                 H(t)-p^{-1}H^\sigma(t^p)\in\mathcal O_{L_p}[[t]]
\]
由 Frobenius 同余及取对数得到。因 \(i<p\)，\(H_i,H_{E+i}\) 均整（\(E+i\not\equiv0\bmod p\)），所述 \(U_i,V_i\) 确实有定义。

对 \(i=j,k\)，Artin–Hasse 的两组单位 \(E_p([\xi]\varpi^i),E_p([\xi]\varpi^{E+i})\) 在投影后给整个当地单位格，其中 \([\xi]\) 是 Teichmüller 提升，\(E_p(x)=\exp(\sum_{m\ge0}x^{p^m}/p^m)\)。首组幂层为 \(i,ip,ip+E,\ldots\)，次组为 \(E+i,2E+i,\ldots\)，因为 \(i<p+1<ip\) 且两链均避临界深度。各层剩余系数全覆盖，故可逐深生成，如 R1351 §3。记 \(C,D\) 为投影对数的 \(\varpi^i,\varpi^{ip}\) 系数。在 \((C,D^\sigma)\) 上两列前项为
\[
 \left(1+{\bf1}_{i=3}p+O(p^2),\,p^{-1}+O(p^2)\right),\qquad
                        \left(p+O(p^3),\,O(p^{p-1})\right).
\]
首列中的 \(p^2\) 次幂项贡献 \(p^{i-2}\)，其余高次属所记余项。令 \(x_0,y_0\in\mathcal O_{L_p}\) 为这两组的整标量坐标。行列式为单位。第二行给 \(x_0\equiv pD^\sigma\bmod p^2\)，首行给 \(p y_0\equiv C-(1+{\bf1}_{i=3}p)pD^\sigma\bmod p^2\)。

具体地，\(D-H_{ip}\in p\mathcal O_{L_p}\)，而
\[
 C\equiv H_i+p H_{E+i}+{\bf1}_{i=3}\,p^3 H_{3p^2}\pmod {p^2}.
\]
在 \(C=\sum_s p^s H_{i+sE}\) 的 \(s=2,3\) 中只有 \(s=i=3\) 指标被 \(p\) 整除。在 \(D=\sum_s p^sH_{ip+sE}\) 的 \(s=1,2,3\) 中指标均为 \(p\) 单位。任一和的 \(s\ge4\) 满 \(s-v_p(m)\ge2\)，因 \(m<(s+1)p^2,\ s+1<p^{s-3}\)。由上面的 Frobenius 整性，\(p^2 H_{3p^2}\equiv H_3\equiv p H_{3p}^\sigma\bmod p\)。故 \(i=3\) 时额外项与首列中的 \(p\) 修正正好相消。对两个 \(i\) 都得到 \(\bar x_0=U_i,\ \bar y_0=V_i\)。在乘法单位模 \(p\) 次幂中可用这两个剩余系数的 Teichmüller 代表，因为两列对数对 \(\xi\) 的整格作用分别为线性的 \((\xi,\xi^\sigma)\)；改变整代表一个 \(p\) 倍就是 \(p\) 次幂。

## 2. 低低配对和两个临界配对

记 \(e_1=p+1,\ C_*=p(p+1),\ \Gamma=\overline{(\zeta_p-1)/\varpi^{e_1}}\)。在第二变量作用于第一变量的 Artin 规范，深度 \(v,w\) 的两 Artin–Hasse 单位在 \(v+w=C_*\)、\(p\nmid v\) 时的 Hilbert 指数为 \(-v\operatorname{Tr}_{\mathbf F_{p^2}/\mathbf F_p}(ab/\Gamma^p)\)；超过临界深度则为零。低低深度 \(v=j,w=k\) 之和为 \(e_1\)，须单独支付。按 [Vostokov §8.1.1，印刷页 82](https://msp.org/gtm/2000/03/gtm-2000-03p.pdf#page=94) 的显式互反公式及 [R1267 §3](R1267-original-integral-j-full-marked-Hilbert-pair-and-Gaussian-cancellation.md) 的 tame lift，\(\zeta_p\) 可提升为 \(P_0(X^{e_1})\)，因为它固定于 tame 角色 \(a^{p+1}\) 的核，固定域的整环就是 \(W[\varpi^{e_1}]\)，\(W=\mathbf Z_{p^2}\)。其 \(s(X)=P_0(X^{e_1})^p-1\) 满足 \(1/s\bmod p\) 唯一负幂为 \(\Gamma^{-p}X^{-C_*}\)。

对 \(\alpha=E_p([a]X^v),\ \beta=E_p([b]X^w)\)，\(l(\alpha)=p^{-1}\log(\alpha^p/\alpha^\Delta)=[a]X^v\) 恰等，其中 \(\Delta\) 在此公式中指 Witt Frobenius 配 \(X\mapsto X^p\)。故 \(l(\beta)d\log\alpha-l(\alpha)d\log(\beta^\Delta)/p\) 的各指数加一为 \(v+w,p^m v+w,v+p^m w\)，\(m\ge1\)。对 \(j+k=e_1,\ 3\le j,k<p\)，前一项和 \(m=1\) 两项均严格小于 \(C_*\)，\(m\ge2\) 均严格大于 \(C_*\)；没有残数。两个高深度的配对亦为零。余下的低高、高低对都恰到 \(C_*\)。其第一变量深度分别是 \(j,E+j\)，后者模 \(p\) 为 \(j-1=-k\bmod p\)。同一公式或 R1267 的临界 Artin–Schreier 计算给上述统一符号。

若第二个分量受 \([a]\) 作用，其两个剩余坐标都乘 \(a^k\)。于是第 1 节得到的全部配对迫使
\[
        \operatorname{Tr}_{\mathbf F_{p^2}/\mathbf F_p}
        \left(a^k(jU_j V_k-kV_j U_k)/\Gamma^p\right)=0
                                  \qquad(a\in\mathbf F_{p^2}^\times).
\]
\(a^k\) 的像张成 \(\mathbf F_{p^2}\)，因为该像含一而没有包含在 \(\mathbf F_p\) 中（\(p+1\nmid k\)）。迹配对非退化，得到 \(R(B)=0\)。
可取 \(T\) 在全局复共轭的不动实线内，代替原 Rubin 标记；本篇所有有限位论证及互反式对其任一共轭成立。这样 \(H_m(b)\in\mathbf Q_p\)（\(b\in\mathbf Z_p\)）。事实上 R1349 的参数 \(t_0=e^{-1}\sum_{a\in\mu_e}a^{-1}[a](s)\)，此处 \(e=E\)，取有理首项一的原参数 \(s\)。对系数作 \(\sigma\) 时因 \(M/\mathbf Q\) 有 CM 而 \([a]\mapsto[a^\sigma]\)，故 \(t_0\) 在 \(\mathbf Q_p[[s]]\)。全局复共轭固定唯一 \(p\) 位并在底域作 \(\sigma\)，又固定 \(T\)，所以 \(h_0=t_0(s(T))^E/p\in1+p\mathbf Z_p\)。使 \(u^E=h_0^{-1}\) 的 Hensel 根在 \(1+p\mathbf Z_p\)，由此所得 \(t=u t_0\) 仍为有理参数。故在这个标记下 \(R(b)\in\mathbf F_p\)。这没有改变关于全部 \(a\) 的迹方程。

## 3. 计算真正斜率及同一原点消元

将 \(b\) 换为 \(b+pu\) 时，\(f_{b+pu}/f_b\in1+pt\mathcal O[[t]]\)，且
\[
      \log(f_{b+pu}/f_b)\equiv pu\,\partial_b\log f_b
                                       \pmod {p^2\mathcal O[[t]]}.
\]
这是把 \(f_b=(1-b/y)/(1+b/y)\) 的整参数 \(1/y\) 代入后直接取对数。于是 \(U_i\) 不变，\(V_i\) 改变 \(u\,\partial_b U_i\)，因其定义中只有 \(H_i/p\) 的变动能留下。此处 \(i<p\) 的 \(U_i\) 都是由原有理函数得到的 \(b\) 的多项式。故斜率为 \(jU_j\partial_b U_k-k(\partial_b U_j)U_k\)。

令 \(x=s^{-2},y=-s^{-3}\sqrt{1+Ss^6}\)。则 \(z=sP(Ss^6)\)，且
\[
 \partial_s\log f_b=\frac{6b s^2}{\sqrt{1+Ss^6}\,(1+(S-b^2)s^6)} .
\]
\(i=j,k<p\) 的当地 \(U_i\) 正是 \(z^i\) 对数系数模 \(p\)，因 \(z=ct+O(t^{p^2})\) 且 \(c\equiv1\bmod p\)。Lagrange 反演在 \(k=p-2\) 给
\[
     U_j=2b,\qquad U_k=-3b S^n H_n(X),\quad X=(b^2-S)/S.
\]
确实提取次数为 \(s^{p-5}=s^{6n}\)，指数 \(P^{-k}\) 可换成 \(P^2\)，因 \(P^p\equiv1\) 到所需次数，分母 \(6r+1\) 均为 \(p\) 单位。对 \(b\) 求导并用 \(b^2/S=X+1,\ 3-k\equiv5\bmod p\) 即得 (SH.1)。

写 \(g(v)=(1+v)^{-1/2}P(v)^2=1-\tfrac9{14}v+\cdots\)，故 \(H_n=X^n-\tfrac9{14}X^{n-1}+\cdots\)。在 \(K_n\) 中 \(X^n\) 的系数 \(5+6n=p\) 消去，次项为 \(-6(-9/14)-5=-8/7\)。因此 \(\deg K_n=n-1\)，\(\mathcal S(b)\) 的例外剩余类至多 \(1+2(n-1)\)。选择上述实标记后，每个其余剩余类恰有一个 \(b\bmod p^2\) 满足这一当地自配行。

在 R1351 的范围内，可与其第一行去掉第二位。仍令 \(R_2(a)=D_1+2L_1+aQ_p(a)\)。对 \(a\equiv A,\ b\equiv B\bmod p\) 的任意整数代表及充分大 \(p\nmid B\)，取
\[
        Q(a,b)=\frac{b^2-S(a^3+1)}p .
\]
R1351 给 \(A\equiv a+pR_2(a)\bmod p^2\)，所以原 \(B\equiv b+pu\) 的 \(2bu=3Sa^2R_2(a)-Q(a,b)\) 于 \(\mathbf F_p\)。代入 \(R(B)=0\) 得到
\[
           2bR(b)+\mathcal S(b)(3Sa^2R_2(a)-Q(a,b))=0 .                   \tag{SH.2}
\]
即使 \(\mathcal S(b)=0\) 也未作反除。以 (SH.1) 和 \(R_2(a+pt)=R_2(a)-t\) 直接可核左边不随两代表改变。这一剩余点条件只涉及原两条有理函数的整展开。

## 4. 在原超奇异模量上的等价椭圆式

在 \(\mathbf F_p\) 的固定好模型 \(y^2=x^3+S\) 上，取不变导子 \(D=2y\partial_x+3x^2\partial_y\)。置
\[
               C=D^{p-1}x,\qquad W=D^{p-2}x .
\]
\(C\) 是非零常数。给出直接证明。写 \(\omega=dx/(2y)=y^{-p}(x^3+S)^{(p-1)/2}dx/2\)，多项式的 \(x^{p-1}\) 系数为零（\(p-1\) 不被三整除），次数小于 \(2p-1\)。因此 \(\omega\) 可逐项整除指数积分，在函数域中有 \(Dv=1\)。\(D^p\) 仍为导子，作用在这个分离变量 \(v\) 上为零，故 \(D^p=0\)。相反，\(x\omega\) 中 \(x^{p-1}dx\) 的系数为
\[
         (2y^p)^{-1}\binom{(p-1)/2}{(p-2)/3}S^{(p+1)/6}\ne0 .
\]
函数域在其 \(p\) 次幂子域上以 \(1,x,\ldots,x^{p-1}\) 为基，微分的像没有 \(x^{p-1}dx\) 分量；于是 \(x\notin\operatorname{im}D\)。在同一 \(p\) 维空间上 \(D\) 为单幂零块（核为 \(p\) 次幂子域，维一），从而 \(C\ne0\)。它被 \(D\) 杀、仅在原点可有至多 \(p+1\) 阶极，故为 \(p\) 次幂且其根至多有单极。椭圆曲线没有只在原点有单极的非常数函数，因此 \(C\in\mathbf F_p^\times\)。

\(DW=C\) 且 \(W\) 在原点的首项为 \(s^{-p}\)，因为 \(D=(1+Ss^6)^{1/2}\partial_s,\ (-1)^{p-2}(p-1)!\equiv1\)。有
\[
 D^{p-3}x=\frac{W^2-x^p}{2C},\qquad
 D^{p-4}x=\frac{W^3-3x^pW-2y^p}{6C^2}.                                   \tag{SH.3}
\]
第一式清分母后相减的函数被 \(D\) 杀，且取消 \(2p\) 阶首极，故为常数（同上）。其非平凡三次旋转角色排除此常数。第二式由第一式知差也被 \(D\) 杀；\(y^p\sim-s^{-3p}\) 恰消最高极，剩余为仅有低于 \(3p\) 阶极的 \(p\) 次幂。其根在 \(1,x\) 的张成中；差在 \([-1]\) 下为奇，因而为零。

对当下真点 \(P=(3d A,B)\) 及 \(i=j,k\)，有
\[
               U_i(B)=\frac{6}{i!}D^{i-2}x(P).
\]
可先在特征零证明。水平直线 \(y=B\) 的三点为 \(P,[\zeta_3]P,[\zeta_3^2]P\)。其反号给极点。\(D^2\log f_B(z)\) 等于这三点平移的 \(-x(z-Q)+x(z+Q)\) 之和：二阶极的主部相同、差为常数，而二者在 \(z\mapsto-z\) 下均奇。\(i\equiv3\bmod6\) 使三点的导数贡献相同，由原点取 \(i-2\) 阶导即得。\(i<p\) 可直接约化。沿同一曲线以纵坐标为变量，若 \(x(P)\ne0\)，\(\partial_B=D/(3x(P)^2)\)，局部可选三次根的任一分支，和式保持不变。

所以对原剩余点 \(P=(x,y)\) 且 \(p\nmid xy\)，\(\mathcal S(B)=0\) 当且仅当
\[
            3C y\,(W(P)^2-x)
                   +2x^2\,(W(P)^3-3xW(P)-2y)=0                           \tag{SH.4}
\]
于 \(\mathbf F_p\)。这里用了 \(D x=2y,\ D^2x=6x^2\)、(SH.3) 及 \(x^p=x,\ y^p=y\)。更具体地，Wilson 给 \((p-2)!=1\)，故 \(U_k=(W^3-3xW-2y)/C^2\)、\(\partial_B U_k=(W^2-x)/(Cx^2)\)。将 \(\mathcal S=6y\partial_B U_k-2kU_k\) 乘单位 \(C^2x^2/2\) 正好得到 (SH.4) 的左边，未留下未定比例。这是在实际指定点上检测 \(K_n(A^3)\) 的固定三次式，仍包含 \(C,W(P)\)。另由 \(P+6vP'=(1+v)^{-1/2}\)，可将 \(H_n=-\tfrac23(1+3X\partial_X)[v^n]P^3/(1-Xv)\)，从而与原三次形式积分同源。未证明 (SH.4) 对四个固定点恒无解，亦未将 \(K_n\) 当作 Deuring 多项式；(SH.2) 在斜率非零时仍要核其实际常数项。


## 独立核验与原来源

root 已逐项核对原虚单位在全部位的 Hilbert 互反、两整角色坐标的所有低项与尾界、原实标记的有理性、Lagrange 斜率及代表变换。Vostokov 原作者章节印刷页 81–82 的定义及定理已亲读：有限剩余域、含 μ_p、p≠2 的条件全部满足；本文所用第二变量 Artin 规范与原文第一变量规范相差整体负号，不影响 R(B)=0。固定 tame 子域的 ζ_p 提升只要求常数项模 p 为一，并未假定其整常数项准确等于一。

椭圆式另经函数域 p 维导子、完整极界、μ₃/[-1] 角色及 Wilson 标量独核。全文纸面；未运行数学程序。全局 Serre 目标与四点的实际剩余条件仍 OPEN。
