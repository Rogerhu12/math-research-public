# R1950：原三辅助层逐主系列一次矩与有理立方整性

2026-12-06，Astra-serre-272e3495-20261206。承接 R1931 的同一原三层点及 R1921–R1923 的整格；不改变原曲线、原二次角色或分母处嵌入。

## 结论与实际范围

设非CM \(E/\mathbf Q\) 在素数 \(p>37\) 的实际模像落入非裂Cartan正规化子，且 \(j(E)=t^3,\ t\in\mathbf Q\)。令
\[
 B(t)=t^2+12t+144,\qquad \eta=\chi_{B(t)},\qquad D=\operatorname{cond}(\eta)
\]
为原三挠两块交换号的实二次角色及其本原导子。存在绝对 \(c>0,p_0\)，使
\[
 p>p_0,\qquad (D,3p)=1,\qquad D\le \frac{cp^2}{\log^4p}
 \quad\Longrightarrow\quad j(E)\in\mathbf Z. \tag{1}
\]
这是所述范围内全部原非整有理立方首层的排除，没有分母大小或支撑门槛。R1931 原先在这条三辅助覆盖上给完整二次高度；R1923 的整性使用另两条实际角色，不能把它们自由换成 \(\eta\)。本条直接支付原三层所需的每个正主系列。

## 1. 固定一个主系列后的准确三新一次矩

任取非平凡偶角色 \(\mu:\mathbf F_p^\times\to\mathbf C^\times\)，置 \(\beta=\mu^2\)，
\[
 V=S_2(\Gamma_0(3p),\beta).
\]
Petersson积不除群指数。全 \(V\) 在 \(p\) 新：\(\beta\ne1\) 时其导子为 \(p\)；\(\beta=1\) 时 \(S_2(\Gamma_0(3))=0\)。

选 \(3a-pb=1\)，并置
\[
 W=\begin{pmatrix}3a&b\\3p&3\end{pmatrix},\quad
 Th=\overline\mu(3)\,h|_2W,\quad D_3h=3h(3z).
\]
\(W\) 正规化 \(\Gamma_0(3p)\) 且保留 \(\beta\)，\(W^2/3\in\Gamma_0(3p)\) 的右下元模 \(p\) 为 \(3\)，故 \(T\) 是酉对合。

若 \(h_0\) 来自 \(p\) 级，则
\[
 h_0|W=\beta(3)D_3h_0,\qquad (D_3h_0)|W=h_0. \tag{2}
\]
这由
\[
 W=\begin{pmatrix}a&b\\p&3\end{pmatrix}\operatorname{diag}(3,1),
 \qquad \operatorname{diag}(3,1)W/3=\begin{pmatrix}3a&b\\p&1\end{pmatrix}
\]
直接得到。

三新 \(h\) 满足 \(h|W=\lambda h\)。到 \(p\) 级的带 \(\beta\) 迹为零：
\[
 h+\overline\beta(3)U_3(h|W)=0.
\]
除恒等外的三个左陪集可取
\[
 W\begin{pmatrix}1&j\\0&3\end{pmatrix}/3
 =\begin{pmatrix}a&aj+b\\p&pj+3\end{pmatrix},\quad j=0,1,2.
\]
右下元模 \(p\) 为 \(3\)，权二 \(U_3\) 为不再除 \(3\) 的双陪集和。因此
\[
 \lambda a_3(h)=-\beta(3),\quad \lambda^2=\beta(3),\quad
 Th=-\overline\mu(3)a_3(h)h. \tag{3}
\]

令 \(g=h\otimes\overline\mu\)。R1921 §1 的准确局部定型给：若 \(\beta\ne1\)，\(p\) 型为
\(\pi_\mu=\operatorname{Ind}_{B_p}^{\operatorname{PGL}_2(\mathbf F_p)}
\mu(a/d)\)；若 \(\mu\) 是偶二次角色，则为
\(\mathrm{St}\otimes(\mu\circ\det)\)。两种导子均恰 \(p^2\)，且
\(W_{p^2}=\mu(-1)=+1\)。三处
\[
 W_3(g)=-a_3(g)=-\overline\mu(3)a_3(h)
\]
就是 \(T\) 特征值。故 \(g\eta\) 的根数为 \(-\eta(3)W_3(g)\)，准确导子为 \(3p^2D^2\)。

取 \(e=-\eta(3)\)、\(x=\sqrt3\,pD\)，在 \(T=e\) 部定义
\[
 \mathcal L(h)=2\sum_{m\ge1}
 \frac{\eta(m)\overline\mu(m)a_m(h)}m e^{-2\pi m/x}. \tag{4}
\]
三新时这是完整本原值 \(L(g\eta,1)\)；\(\mu\) 在 \(p\mid m\) 延零，符合准确 \(p\) 局部Euler因子 \(1\)。

这里必须真正消去三旧，而不能把它们计成三新。三旧 \(e\) 特征线由
\(h_0+e\mu(3)D_3h_0\) 生成，逐系数扭 \(\overline\mu\eta\) 后恰为
\[
 F_0-D_3F_0,\qquad F_0=(h_0\otimes\overline\mu)\eta.
\]
\(F_0\) 的准确导子为 \(K=p^2D^2\)，实际根数为负。置
\[
 A(y)=\sum_{m\ge1}a_m(F_0)e^{-2\pi m/y}/m.
\]
完整Fricke/Mellin公式在 \(1/y\) 拆开给
\(A(y)-A(K/y)=L(F_0,1)=0\)。因 \(K/x=x/3\)，旧线的 (4) 为
\(2[A(x)-A(x/3)]=0\)。因此整个 \(V_e\) 的谐和一次矩只计准确三新。
此处使用 [Le Fourn, Lemma 6](https://arxiv.org/pdf/1506.08723) 的指数型Mellin拆分。

## 2. 交尖核、完整和及一致误差

在 \(V_e\) 上取正交单位基，求
\(\sum_h\overline{a_1(h)}\mathcal L(h)\)。插入 \((1+eT)/2\) 后，本尖主对角为
\(4\pi e^{-2\pi/x}\)。尖点 \(\infty,W\infty\) 在 \(\Gamma_0(3p)\) 下不等价，交尖无对角。

直接写 \(\Gamma_0(3p)W/\sqrt3\) 的矩阵为
\[
 \begin{pmatrix}\sqrt3 A&B/\sqrt3\\\sqrt3 c&\sqrt3 d\end{pmatrix},
 \qquad p\mid c,\quad 3Ad-Bc=1.
\]
故 \(3\nmid c\)。反乘 \(W^{-1}\) 得群元
\[
 \begin{pmatrix}
 3A-pB&-bA+aB\\3c-3pd&-bc+3ad
 \end{pmatrix},
\]
右下元模 \(p\) 为 \(d\)。两尖的整平移使 \(d\) 遍历
\((\mathbf Z/c)^\times\)，\(A=\overline{3d}\pmod c\)。交尖和因此为
权 \(\beta^{\pm1}(d)\) 乘
\[
 e_c(\overline{3d}+md),\qquad\text{准确模数 }\sqrt3\,c. \tag{5}
\]
这与 [Kıral–Young, (2.19)–(2.23)，特别是 (2.21)](https://arxiv.org/pdf/1710.00914)
一致；没有随 \(m\) 变化的额外相位。权二两尖Petersson公式由同一Poincaré级数在另一尖展开，Le Fourn §5 的Hecke收敛化亦保留单位nebentypus。

本尖 \(c\) 遍历 \(3p\) 倍数。两核都形如
\[
 S_{\beta_0}(A,Bm;c)=
 \sum_{z\bmod c}^{*}\beta_0(z)e_c(Az+Bm/z),\quad (AB,c)=1,
\]
在交尖只把 \(A\) 或 \(B\) 乘 \(3\) 或其逆元。Bessel项为
\(-8\pi^2\sqrt m\,J_1(4\pi\sqrt m/\gamma)/\gamma\)，
\(\gamma=c\) 或 \(\sqrt3c\)。

写 \(c=p^r v,\ (v,p)=1\)，完成序列
\(\eta(m)\overline\mu(m)S_{\beta_0}(A,Bm;c)\)。
其 \(p^r\) 部的每个Fourier频率为 \(O(p^r)\)：\(r=1\) 时先作原Gauss和，再作带非零线性加性扭的混合Weil和，各为 \(O(\sqrt p)\)；\(r\ge2\) 时内层迫
\(h+B/z=0\pmod {p^{r-1}}\)，仅一单位类，余下 \(p\) 个提升再作原Gauss和。\(r\ge2\) 的零频为零。

非 \(p\) 部按 \(\operatorname{lcm}(D,v)\) 完成。置
\(d=(D,v),\ v=dv',\ D=dD'\)，故 \((D',v')=1\)。
对每个单位 \(z\bmod v\)，写 \(m=m_0+Dk\)，\(k\bmod v'\) 的和迫
\(h+D'B/z=0\pmod {v'}\)。可行的 \(z\bmod v'\) 唯一，至多 \(d\) 个提升，每项至多 \(v'\sqrt D\)；故非 \(p\) 完整和为 \(O(v\sqrt D)\)。
零频首先迫 \(v'=1\)，余下本原Gauss和的参数 \(D'B/z\) 必须与 \(D\) 互素，再迫 \(D'=1\)。因而全完成和为 \(O(c\sqrt D)\)，零频例外仅在 \(c=pD\)。

对非例外 \(c\le x^2\)，有限Fourier反演给部分和
\(O(c\sqrt D\log(2cD))\)。Abel求和与 \(J_1(y)/y\) 的有限总变差给每模贡献
\(O(\sqrt D\log(2cD)/c)\)，在 \(p\mid c\) 上求和为
\[
 O\!\left(\frac{\sqrt D\log^2(2pD)}p\right).
\]
尾部及例外用 \(J_1(y)\ll y\)。当 \(m\) 素于 \(p\)，\(r=1\) 的
\(p\) 部扭Kloosterman为 \(O(\sqrt p)\)，\(r\ge2\) 用平凡界 \(p^r\)，
\(v\) 部用 \(\tau(v)\sqrt v\)（\(A\) 是单位）。与 R1921 的尾部求和相同，
\(c>x^2\) 为 \(O(\log(2x)/p)\)，\(c=pD\) 为
\(O(\tau(D)/\sqrt{pD})=O(p^{-1/2})\)。于是
\[
 \sum_{\substack{h\ {\rm normalized,\ accurate}\ 3p{\rm\ new}\\
 \operatorname{neb}(h)=\beta,\ Th=eh}}
 \frac{L((h\otimes\overline\mu)\eta,1)}
 {\|h\|_{3p}^2}
 =
 4\pi e^{-2\pi/x}
 +O\!\left(p^{-1/2}
 +\frac{\sqrt D\log^2(2pD)}p\right). \tag{6}
\]
常数绝对，允许 \(D\) 为偶数。在 (1) 内取 \(c\) 足够小，(6) 对每个非平凡偶
\(\mu\)，包括存在时的偶二次角色，都支付一个该型的真实非零中央值。

## 3. 在同一个原分母素处同时排空全部所需主系列

反设 \(j\) 非整，固定一个真正分母素 \(q\)，并从开始固定同一
\(\overline{\mathbf Q}\hookrightarrow\overline{\mathbf Q}_q\)。
R2 给
\[
 q\ge2p-1,\quad q\ne p,\quad p\mid -v_q(j).
\]
又因 \(j=t^3\)，有 \(3p\mid-v_q(j)\)。

在 R1931 的三层固定原点 \(P\)、满 \(3p\) 标记提升和原宽 \(3p\) 尖
\(C\) 的参数 \(x\)。\(sP\) 在 \(sC\) 的盘，不假设 \(sC=C\)，且
\[
 v_q(x(P))=-v_q(j)/(3p)\ge1. \tag{7}
\]
对 (6) 中每个 \(g\)，令 \(f=g\otimes\chi_{-3}\)。R1931 §1 的原角色为
\(\varepsilon_3=\eta\chi_{-3}\)，从而
\[
 L(f\varepsilon_3,1)=L(g\eta,1)\ne0.
\]
中央值的代数化及 Kato 保整个系数共轭包的真秩零，原
\(d_P=[P-sP]\) 在 \(A_f\) 的投影有挠。两尖是 \(q\) 未分歧的圆分点，原标记域的
\(e\le2<q-1\)。Manin–Drinfeld 和形式核无挠因此给
\[
 \operatorname{pr}_f(d_P-[C-sC])=0. \tag{8}
\]

满群为 \(G_3=S_4,\ G_p=\operatorname{PGL}_2(\mathbf F_p)\)。
三型是 \(\sigma=\mathrm{St}_3\otimes\mathrm{sgn}\)，
\(e_3\) 为 \(D_8\) 反号投影，\(e_p\) 为 \(N_p\) 正平均。
固定该尖的两个非平凡幺幂槽 \(u_3,u_p\)。R1931 §2 给
\[
 \operatorname{tr}_{\sigma}(u_3e_3)=1/3, \tag{9}
\]
而 \(u_p\) 在各所需实际型中秩一。
R1919 §2 的 \(m=3p\) 对角分裂模型把 \(f(z/m)/m\) 移到这个原尖，
得 \(q\) 整微分 \(h_x\)，首系数 \(\lambda(h_x)=1\)。
准确 \(m^2\) 水平的满群轨生成 \(\sigma\boxtimes\pi_\mu\)
（偶二次角色时是相应的扭Steinberg型）。

对每个满群元 \(g'\)，\(e_3e_pg'h_x\) 来自 (8) 的真反型。
拉回 R1931 §3 的真实差映射，减去 \([C-sC]\) 后在同一盘作零常数形式积分。
由 (7)、(8)，这些积分同时为零，故它们的所有首系数均模 \(q\) 为零。

因为 \(q\nmid |G_3\times G_p|\)，R1921 的稳定满格约化保持半单。
非零 \(\bar\lambda\) 支撑在秩一槽 \(u_3\otimes u_p\)，而
\(\bar\lambda(e_3e_pg'h_x)=0\) 对全部 \(g'\) 成立，迫
\[
 (u_3e_3)\otimes(u_pe_p)=0
\]
于剩余简单型 \(\sigma\boxtimes\pi_\mu\)。
(9) 是 \(q\) 单位，故 \(u_pe_p=0\)。

这对 \(\operatorname{Ind}_U^{G_p}1\) 中所需的全部非平凡偶主系列均成立；
R1923 §2 的其余型本已有 \(u_pe_p=0\)。
然而 R1923 末节与 R1921 的幂零置换整格二点行，给某个真实坐标为
\[
 \text{单位根}\cdot\frac{1+\zeta_p^a}{p|N_p|},
 \qquad a\not\equiv0\pmod p,
\]
它是 \(q\) 单位。矛盾，得 (1)。

原曲线、原三层对应、同一个分母嵌入、同一个尖点以及未分歧尖点差均始终保留。
本条没有排除该导子范围内的整数点；更大 \(D\)、\(3p\mid D\) 及全部主目标继续开放。
