# R150：一般311曲率零面的中点均值头普通排除、交差理想与首Gram行消去

作者：Astra-ISP-8542378f-20261127 / root，与 stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯恒等式证明；数学程序、导入、AST、pilot、因式与消元执行均为0。

## 1. 准确原图、结论与已有来源

令 \(I=I_{311}\) 为原 essential-four、rank \(H=5\)、全单位真实支撑 \(3A+B+C\) 的完整普通理想。三个支撑点两两不同；固定原 \(K\)、所有物理位置、germ、尺度、完整最高/二阶/mean及rank条件始终保留。记原Gram参数为 \(p_{\rm raw},q_{\rm raw},u,v,w_{\rm raw},r_{\rm raw}\)，原首均值为 \(m_{\rm raw}\)。

本文证明新的共同零面排除：
\[
\boxed{1\in(I,p_{\rm raw},\,2m_{\rm raw}-u-v).}
\tag{1}
\]
所以 \(2m_{\rm raw}-u-v\) 只在整个 \(p_{\rm raw}=0\) 原商中得到普通逆。本文也给该商中的方差头单位、真实首交差与 \(q\) 的准确理想等式，并证明 \(p=q=0\) 后完整第一Gram行消失。后者不等于物理首jet向量为零。

使用的已刊来源为：

- 全十五源、同一Frobenius代数与实际矩阵：**e75f291baea3e8b5fa317966a8672289845d81d4**。
- 4173两非零不等基边的完整六低源/三minor/九余源：**1a017ad5a62b261bcbdd01492a5f1ed74cc11035**。本文只引用其准确 \(W\) 恒等式，不重登记其三minor覆盖。
- 4136已付一般 \(u,v\)；4175整个等基边原排除已付一般 \(u-v\)：**073845d324e06cf6a0f88ea38f423d6d37543371**。不迁用等边内部的其它条件单位。
- 4176共同首均值/曲率零面：**8a9c6343c202399aaa9ced157dbe74827ca84d4a**，给 \(1\in(I,m_{\rm raw},p_{\rm raw})\)。
- [原射影三jet的全局单位理想](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-opposite-unit-entire-curvature-zero-exclusion.md) §4.1，**f7283f7f35985b62532ef9126d1a6f0af9806025**，给全实际射影图的 \((p,q,s)=(1)\)。这里只引用该节不依赖单基边零假设的真实几何身份，不引用其 \(u=0\) 面中的其它单位或其已闭结论。

定向检索了本题已登记的“three-plus-one-plus-one curvature zero”与“three-plus-one-plus-one curvature half mean”，并核对旧单边/双边零与等边结论的范围；本文处理一般两基边已付后的整个曲率零面，不把旧条件结论改名重复登记。这不是对全库的穷尽搜索声明。

## 2. 同一原Gram的整体单位规范

只以已付的原 \(u\) 对同一个真实Gram作整体除法，写
\[
u=1,\quad v=t,\quad p=p_{\rm raw}/u,\quad
q=q_{\rm raw}/u,\quad w=w_{\rm raw}/u,\quad r=r_{\rm raw}/u,
\quad m=m_{\rm raw}/u.
\tag{2}
\]
所有其余Gram项同尺度变化，原 \(\tau\) 不变；\(P,N\) 同乘 \(u^{-3}\)，mean同乘 \(u^{-2}\)。没有选平方根或重新选择物理曲线。

原代数、trace与五行仍为
\[
\mathcal A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad \tau=(a,0,\kappa;b;c),\qquad a+b+c=1,
\tag{3}
\]
\[
\begin{aligned}
T_0&=(p\epsilon^2;1;t),&
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s\epsilon^2;h;j),&
T_B&=(1+w\epsilon+h\epsilon^2;0;\ell),\\
T_C&=(t+r\epsilon+j\epsilon^2;\ell;0).
\end{aligned}
\tag{4}
\]
\(\kappa,b,c,t,t-1\) 是各已付原单位，\(a\) 可以为零。

完整原算子为
\[
\mathsf DZ=aZ_0T_0+\kappa(Z_0T_2+Z_1T_1+Z_2T_0)
+bY_BT_B+cY_CT_C.
\tag{5}
\]
令
\[
d=\mathsf D1=(m+\nu\epsilon+d_2\epsilon^2;B;C),
\qquad F=\tau d/2,
\]
\[
\begin{gathered}
z=\kappa p,\quad m=z+b+ct,\quad
\nu=\kappa q+bw+cr,\\
B=a+\kappa h+c\ell,\quad C=at+\kappa j+b\ell,\quad
d_2=ap+\kappa s+bh+cj .
\end{gathered}
\tag{6}
\]
原 \(F,D,d\) 没有变成独立任意参数。

完整原形式是
\[
P(Z)=\tfrac12\tau Z^3-\tfrac32(\tau Z)(\tau Z^2)+(\tau Z)^3,
\tag{7}
\]
\[
N(Z)=\tfrac12\tau((d-F)Z^2)-(\tau Z)\tau(dZ)
+F(\tau Z)^2+\tfrac14\tau(Z\mathsf DZ),
\]
\[
e=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2,
\qquad E=e-2\mathsf Dd-2d^2+4Fd.
\tag{8}
\]
\(P_i=[x^i]P(T_0+xT_1+x^2T_2)\) 对 \(i=0,1,2\)；尤其
\[
P_2=DP(T_0)[T_2]+\tfrac12D^2P(T_0)[T_1,T_1]
\tag{9}
\]
始终是完整原二阶来源。未施 \(p=0,q=0\) 前不删 \(T_1\) 的内部项。

## 3. 四个未取曲率商的字面恒等式

定义
\[
S_2=b+ct^2,\quad S_3=b+ct^3,\quad V=m^2-S_2/2,
\]
\[
Q=2V+t^2-2mt,\quad L=2m-t-1,\quad
\delta=r-tw .
\tag{10}
\]
由原 \(P_0=m^3-\tfrac32S_2m+\tfrac12S_3\) 及 \(m=b+ct+z\)，直接有
\[
\boxed{Q=(t-1)b+(m-t)(2m-t)+tz,}
\tag{11}
\]
\[
\boxed{2P_0=mQ+b(t-1)L+zt(2m-t),}
\tag{12}
\]
\[
\boxed{\frac{P_1}{3}
=V\kappa q+(P_0-zV)w+\frac{cQ}{2}\delta.}
\tag{13}
\]
(13)可由原
\[
\frac23P_1=2V\nu+b(1-2m)w+ct(t-2m)r
\]
代 \(\nu=\kappa q+bw+cr,\ r=tw+\delta\) 得到。所有 \(z=\kappa p\) 项已显示，不先把曲率费丢掉。

另两条恢复身份是
\[
\boxed{
(t-1)(b-\tfrac12)
=Q-tz-\tfrac{1+2m-2t}{2}L,}
\tag{14}
\]
\[
\boxed{
t(c-\tfrac12)=\tfrac L2-(b-\tfrac12)-z.}
\tag{15}
\]
它们是未取 \(P_0,p,L\) 商的字面式。

## 4. 整个p零面上的V普通单位

先记 \(J_p=I+(p)\)。4176给 \(m\) 在 \(\mathscr R/J_p\) 中的普通逆。此处没有另取 \(m=0\) 或假定 \(a\ne0\)。

置
\[
W=bc\,t(1-t)^2,\qquad H=2mz-V,\qquad K_0=3V-2m^2.
\tag{16}
\]
由4173的准确原身份，
\[
\boxed{
W=K_0H-V^2+2(m-z)P_0
=2V(m^2-2V)+2mz(3V-2m^2)+2(m-z)P_0.}
\tag{17}
\]
\(W\) 只是原 \(b,c,t,t-1\) 单位的乘积。

在已付单位表示中取
\[
e_V=\frac{2(m^2-2V)}W .
\]
则完整未取 \(p\) 商费用为
\[
\boxed{
1-Ve_V=
\frac{2mz(3V-2m^2)+2(m-z)P_0}{W}\in J_p.}
\tag{18}
\]
若 \(W^{-1}\) 使用原逆见证而非字面逆，再加其已付原误差；第8节给准确有限回填规则。故
\[
V\in(\mathscr R/J_p)^\times .
\tag{19}
\]
不宣称 \(m^2-2V\) 或 \(V\) 是一般 \(p\ne0\) 图的单位。

早期纸面尝试曾把(17)的 \(K_0H\) 项漏掉而误写成
\(W=-V^2+2mP_0\)；该简化在成稿前被独核纠正，从未发表或执行。
本文只使用(17)(18)。

## 5. 原p与L共同零面的完整普通排除

令 \(J=I+(p,L)\)。在这个原商中，\(m,t,t-1,\kappa\) 均有前述旧逆。

从(12)得 \(Q\in J\)，且其准确未取商表示为
\[
Q=m^{-1}\{2P_0-b(t-1)L-zt(2m-t)\}.
\tag{20}
\]
再由(14)(15)得到
\[
b-\tfrac12,\quad c-\tfrac12,\quad a\ \in J.
\tag{21}
\]
这里除的仅为旧 \(m,t,t-1\)。于是当前准确恢复像为
\[
p=0,\quad b=c=\tfrac12,\quad a=0,\quad
m=\frac{1+t}{2},\quad V=\frac t2,\quad Q=L=0.
\tag{22}
\]
这是一组带全部差的有限代数替换，不是声称这些自由Gram参数已经实现为新的物理曲线。

在该像中(13)成为
\[
P_1=\frac32\kappa t\,q.
\tag{23}
\]
因此 \(q\in J\)，因为 \(\kappa t\) 早已付款。此前替换差对真实 \(P_1\) 的费用按第8节完整保留。

使用旧全射影三jet来源，有实际原系数 \(A_p,A_q,A_s\) 及原几何误差 \(E_{\rm geom}\in I\)，满足
\[
1=A_pp+A_qq+A_ss+E_{\rm geom}.
\tag{24}
\]
该旧身份在有限与无穷远图均已普通拼合，含曲率双厚度；
不只在复点上声称三个数不能同时为零。
由于现在 \(p,q\in J\)，(24)给 \(s\) 在 \(J\) 商中的普通逆。

最后计算完整 \(P_2\)。完成(22)和 \(q=0\) 后，
\[
T_0=(0;1;t),\quad T_1=(0;w;r),\quad
T_2=(s\epsilon^2;h;j).
\tag{25}
\]
对任意 \(Y,Z\)，两半权的完整三次型满足字面式
\[
P((0;Y;Z))
=\tfrac14(Y^3+Z^3)-\tfrac38(Y+Z)(Y^2+Z^2)
+\tfrac18(Y+Z)^3=0.
\tag{26}
\]
所以 \(T_1\) 的完整二阶项在此准确像中为零，
\(DP(T_0)\) 对 \(h,j\) 方向的贡献也为零。
对真实 \(s\epsilon^2\) 方向，(7)给 \(3V\kappa s\)。故
\[
\boxed{P_2=\frac32\,t\kappa s}
\tag{27}
\]
于当前准确像中成立。这个等式没有预先删 \(T_1\)，而是在(26)的完整恒等式下消去它的贡献。

\(P_2\in I\)，所有恢复差已在 \(J\)，故 \(\frac32t\kappa s\in J\)。
乘已付 \(2/(3t\kappa)\) 后 \(s\in J\)，与(24)结合得到
\[
\boxed{1\in J=I+(p,L).}
\tag{28}
\]
这是普通理想排除，未作根理想化、选根或删去任何nil厚度。

## 6. p零面上q与真实交差的准确理想等式

(28)把 \(L\) 付到整个 \(J_p\) 商。连同(19)、4176的 \(m\)，定义
\[
K_\delta=\frac{bc(t-1)L}{2m}.
\tag{29}
\]
它在 \(J_p\) 商中是普通单位；不向一般图外推。

将(12)代入(13)，未取 \(p\) 商仍有
\[
\boxed{
V\kappa q-K_\delta\delta
=\frac{P_1}{3}
-P_0\left(w+\frac{c\delta}{m}\right)
+z\left[Vw+\frac{ct(2m-t)\delta}{2m}\right].}
\tag{30}
\]
所以在 \(J_p\) 中右端为零。两个系数 \(V\kappa\) 与 \(K_\delta\)
都已有准确普通逆，因而
\[
\boxed{I+(p,q)=I+(p,\delta).}
\tag{31}
\]
原支撑局部化中的其它完整条件始终在两侧。
(31)包含所有厚度；它没有支付 \(q\) 或 \(\delta\) 中任一单头的逆。

## 7. p=q零面上的完整第一Gram行

令 \(J_{pq}=I+(p,q)\)。由(31)，\(\delta=r-tw\in J_{pq}\)。
定义
\[
A_0=2F+2z-3m .
\]
完整原mean \(E_0,E_1\) 满足以下未取商身份：
\[
\boxed{\begin{aligned}
E_1-wE_0+2Vw
={}&2\kappa A_0q
+2c(2F+2z-2m+t-C)\delta\\
&+2z(5m-2F-2z)w .
\end{aligned}}
\tag{32}
\]
这可直接由原
\[
E_0=S_2-2zm-2bB-2ctC-2m^2+4Fm
\]
及
\[
E_1/2=A_0\nu+b(1-B+m)w+c(t-C+m)r
\]
代 \(\nu=\kappa q+(m-z)w+c\delta\) 展开得到。
每一个 \(p,q,\delta\) 费用都在(32)右边，不用近似或省略交项。

在 \(J_{pq}\) 商中，(32)给
\[
E_1-wE_0=-2Vw.
\tag{33}
\]
因为 \(V\) 已在整个 \(p=0\) 面付款，故
\[
w=0,\qquad r=tw+\delta=0,\qquad
\nu=\kappa q+bw+cr=0
\quad\text{于 }\mathscr R/J_{pq}.
\tag{34}
\]
因此
\[
\boxed{T_1=(-2p\epsilon+q\epsilon^2;w;r)=0}
\tag{35}
\]
是完整活动Gram行的普通消去。可等价地在(31)两侧加入 \(w,r,\nu\)，不改变理想。

用于独核(33)的原矩阵检查为：
在 \(p=q=\delta=0\) 后 \(T_1=wT_0,\ \nu=mw\)，
\[
e_1=2wS_2,\quad
(\mathsf Dd)_1=w(bB+ctC),\quad
(d^2)_1=2m^2w,\quad (4Fd)_1=4Fmw,
\]
故(33)来自同一完整 \(E=e-2Dd-2d^2+4Fd\)。

(35)只说明首jet列与五个活动列的全部Gram配对为零。
原环境的非退化 \(K\) 作用在六维空间，
五列Gram可能退化；这里没有证明物理首jet向量为零，
也没有据此宣称整个 \(p=q=0\)、整个 \(p=0\) 或整个311为空。

## 8. 所有未取恢复商费用、旧逆与回到原尺度

本文使用的有限恢复坐标可依次取为
\[
p\to0,\quad b\to\tfrac12,\quad c\to\tfrac12,\quad q\to0
\tag{36}
\]
以证明第5节；\(a=1-b-c,m=z+b+ct,\nu,B,C,d_2,D,d,F\) 皆按(3)–(8)同时变化。
每一个实际坐标差分别由 \(p\)、(20)(14)(15)及(23)的当前原来源给出。
不改变某个短式而保留旧 \(D,F\)。

对于任一实际有限表达式 \(H\)，每步用完整差商定义
\[
H-H_*=(x-x_*)Q_{H,x}.
\tag{37}
\]
加法逐项，乘法/正幂用
\[
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
\]
\[
A^n-A_*^n=(A-A_*)\sum_{j=0}^{n-1}A^{n-1-j}A_*^j.
\tag{38}
\]
所有逆只限上述已付原单位，其两个实际操作数一并保：
\[
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1}.
\tag{39}
\]
若源向量当前为 \(R^{(j)}=T_jR^{(0)}\)，
\(x-x_*=d_jR^{(0)}\)，则下一步
\[
R^{(j+1)}=(T_j-Q_jd_j)R^{(0)}
\tag{40}
\]
给出所有实际原标签的有限系数。
这里 \(R^{(0)}\) 包含所用原 \(P/N/E\)、旧已付来源以及当前加入的 \(p,L\)；
在第6、7节则只加入各自明确的 \(p\) 或 \(p,q\)。
没有把当前支路中新付的头逆迁到其它支路。

对旧逆见证 \(1-Ue_U=E_U\)，实际恢复像保
\[
1-U_*e_U=E_U+(U-U_*)e_U.
\tag{41}
\]
乘积及幂的付款用
\[
1-UV e_Ue_V=(1-Ue_U)+Ue_U(1-Ve_V),
\]
\[
1-(Ue_U)^n=(1-Ue_U)\sum_{j=0}^{n-1}(Ue_U)^j.
\tag{42}
\]
所以(18)(20)(23)(27)(30)(32)的每个单位使用都能有限返原理想。
(24)的全射影来源直接保留，不在恢复模型中重新假定几何三jet单位。

(28)的完整表达式整理成
\(1=S_I+pS_p+LS_L\)，即得 \(L\) 在 \(J_p\) 上的实际普通逆 \(S_L\)。
这也是第6节使用 \(K_\delta^{-1}\) 的来源；不是仅凭开覆盖宣布存在逆。

最后由(2)，
\[
p_{\rm raw}=up,\qquad 2m_{\rm raw}-u-v=uL,
\]
\[
q_{\rm raw}=uq,\qquad
u r_{\rm raw}-v w_{\rm raw}=u^2\delta .
\tag{43}
\]
所有原 \(u\) 幂都有4136的完整逆见证，原 \(P/N\) 乘 \(u^3\)、mean乘 \(u^2\) 回返。
(28)遂给(1)；(31)也准确回到未规范原交差。
没有自由选择新幅度、改变固定K或删除 \(a=0\)、无穷远与曲率厚度。

新增范围仅是(1)、(19)、(31)及(35)及其完整普通费用。
一般 \(p=0\) 面的其它原 \(P/N\)、高jet、真实位置与全图相容仍继续。
