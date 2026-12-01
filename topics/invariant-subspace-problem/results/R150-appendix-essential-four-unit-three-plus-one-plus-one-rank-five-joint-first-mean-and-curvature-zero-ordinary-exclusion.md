# R150：一般全单位311的首均值与曲率共同零面普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-12-01（UTC）。  
状态：完整纯证明；零数学程序、零导入、零AST、零预试。本文没有调用任何既有FIRST。

## 1. 新结论及准确旧来源

令 $\mathscr R$ 为本题原全单位、rank $H_5$、支撑 $3A+B+C$ 的完整坐标环，$I=I_{311}$ 为同一个固定 $K$、真实三jet、两个simple位置、全部原最高式、二阶式、mean及essential条件的普通理想。

原Frobenius代数、trace与首行均值是
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad \tau=(a,0,\kappa;b;c),\quad a+b+c=1,
$$
$$
m_{\rm raw}=\kappa p+bu+cv.
\tag{1}
$$
初始 $\kappa,b,c$ 为单位，$a$ 不假定可逆。

本篇证明整个原共同零面
$$
\boxed{1\in(I,m_{\rm raw},p).}
\tag{2}
$$
即 $(m_{\rm raw},p)$ 在一般原311商中生成单位理想。这没有把 $m_{\rm raw}$ 或 $p$ 任一个单独付为一般单位；整个311仍未排空。

使用的已刊原来源是：

1. [完整十五源与Frobenius环境](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**。
2. [整个单基边零面的C40普通排除与真实B/C交换](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-entire-one-base-edge-zero-C40-all-fields-original-multiplicities-ordinary-exclusion.md)，blob **cadcf741678f3892c24068e3ea01a919e959e3b8**。这里只用其全一般图 $u,v$ 的原ordinary逆。
3. [等基边整零首均值面排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-entire-zero-first-mean-head-ordinary-exclusion.md)，canonical blob **eb4e75ca1e3534f0e2bcb69251ea8e48dc7844b9**。这里只用其完整原身份 $1\in(I,m_{\rm raw},u-v)$，不迁该面任何单头单位。
4. [原曲率与全射影三jet普通理想](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-opposite-unit-entire-curvature-zero-exclusion.md)，blob **f7283f7f35985b62532ef9126d1a6f0af9806025**，只用§2(8)及§4.1(16)–(17)中不含基边零假设的 $(p,q,s)=(1)$。

去重已经查看上述准确范围、当前unit311结果/open，以及限定仓库的 “three-plus-one-plus-one zero mean curvature”、 “three-plus-one-plus-one m=p”、 “three-plus-one-plus-one mraw p zero” 检索。旧命中为等边 $m=0$、单边 $p=0$ 或双边零图；本篇是一般原 $(m_{\rm raw},p)=0$ 的新整面，不重新证明那些旧面。本篇保留独立历史证明，不使用第4170次返回所闭的整个等边Ψ图，也不依赖新的不等图六源模型。

## 2. Δ的原普通付款与同一Gram单位缩放

记
$$
J=(I,m_{\rm raw},p).
$$
旧等边 $m=0$ 的完整证书有
$$
1=J_{\rm eq}+A_{\rm eq}m_{\rm raw}+B_{\rm eq}(u-v),
\qquad J_{\rm eq}\in I.
\tag{3}
$$
因此 $u-v$ 在整个 $\mathscr R/J$ 中有普通逆 $B_{\rm eq}$。这里是运输已经成立的整面证书；没有先删等边点或忽略其nil厚度。

旧第2来源还给一般 $u,v$ 的ordinary逆。把同一个实际Gram整体乘 $\sigma=u_{\rm old}^{-1}$，以下记
$$
u=1,\qquad v=v_{\rm old}/u_{\rm old},\qquad
m=m_{\rm raw}/u_{\rm old},\quad p=p_{\rm old}/u_{\rm old}.
\tag{4}
$$
$\kappa,a,b,c$ 和原local参数不改变。$v,1-v$ 在本共同零面已付。

实际算子、均值和原形式同时运输：
$$
\mathsf D_{\rm new}=\sigma\mathsf D_{\rm old},\quad
\boldsymbol d_{\rm new}=\sigma\boldsymbol d_{\rm old},\quad
F_{\rm new}=\sigma F_{\rm old},\quad T_{i,\rm new}=\sigma T_{i,\rm old},
$$
$$
P_{i,\rm new}=\sigma^3P_{i,\rm old},\quad
N_{i,\rm new}=\sigma^3N_{i,\rm old},\quad
E_{i,\rm new}=\sigma^2E_{i,\rm old}.
\tag{5}
$$
这只是全部原条件的旧单位倍数，不取 $\sqrt u$，不自由选择另一个物理核，也不把 $\kappa$ 设为1。原三jet理想也仅作同一个单位缩放。

## 3. 从原P0返回 v=−1、c=b，保未取商费用

沿原完整坐标恢复，记
$$
z=\kappa p=m-b-cv,\quad S_2=b+cv^2,\quad S_3=b+cv^3.
$$
真实
$$
2P_0=2m^3-3mS_2+S_3
$$
直接给未取 $m,p$ 商身份
$$
\boxed{
b(1-v)(1+v)=2P_0-2m^3+3mS_2-v^2m+v^2\kappa p.}
\tag{6}
$$
因为 $b(1-v)$ 已在 $J$ 中有ordinary逆，(6)把 $v+1$ 返回J。另有字面
$$
\boxed{c-b=-m+\kappa p+c(v+1).}
\tag{7}
$$
所以在本原共同零商中可以准确写
$$
m=p=0,\quad v=-1,\quad c=b,\quad a=1-2b.
\tag{8}
$$
这些是原来源的普通等式，不是仅在残域中选出的点。

以下先在(8)商中展示各完整原身份；第8节逐阶段把全部费用返回 $J$。$q,s,h,j,w,r,\ell,F$ 此时尚未替换，$F$ 仍是同一实际 $\tau\mathsf D1/2$。

## 4. 两even源、完整N1及真正q付款

使用原坐标
$$
\boldsymbol d=(\nu\epsilon+d_2\epsilon^2;B;C),\qquad
\nu=\kappa q+b(w+r),
$$
$$
B=a+\kappa h+b\ell,\quad C=-a+\kappa j+b\ell,\qquad
2F=\kappa d_2+b(B+C).
\tag{9}
$$
令
$$
\delta=w+r,\quad
\varepsilon_d=B-C-1,\quad
\varepsilon_s=B+C-2F-b\ell.
$$
真实两even原式恰为
$$
\boxed{E_0=-2b\varepsilon_d,\qquad N_0=b\varepsilon_s/2.}
\tag{10}
$$
因而
$$
B=F+b\ell/2+1/2+(\varepsilon_s+\varepsilon_d)/2,
$$
$$
C=F+b\ell/2-1/2+(\varepsilon_s-\varepsilon_d)/2.
\tag{11}
$$

原一阶三次值为
$$
P_1=\frac{3b}{2}(\delta-2\nu).
\tag{12}
$$
完整N极化，包括两simple之间的交边，给
$$
\begin{aligned}
N_1-\nu E_0/2
={}&bw(B-F-b)+br(-C+F-b)+b^2\ell(r-w)/2\\
={}&b(1/2-b)\delta
+\frac b2\varepsilon_d\delta+\frac b2\varepsilon_s(w-r).
\end{aligned}
\tag{13}
$$
这里 $\ell$ 的两贡献准确抵消，不能只删最后交项。

结合(10)–(12)和 $\nu=\kappa q+b\delta$，得到完整ordinary返回
$$
\boxed{
b\kappa q
=N_1-\frac13P_1-(\nu/2-\delta/4)E_0-(w-r)N_0.}
\tag{14}
$$
只除旧 $b,\kappa$，故 $q$ 有本共同零面上的原来源。

## 5. 原三jet证书付aF，随后odd整行消去

原trace和两mean值的定义还给未取 $\varepsilon_s$ 商的精确式
$$
\begin{aligned}
\kappa^2s
&=2F-2b(B+C)+2b^2\ell\\
&=2(1-2b)F-4N_0.
\end{aligned}
$$
即
$$
\boxed{2aF=\kappa^2s+4N_0.}
\tag{15}
$$

这里使用的几何付款确实是整个实际射影三jet，而非单边图的条件单位。有限A图有原三角关系
$$
p=\sigma\gamma^2\lambda^2 f,\quad
q=\sigma\gamma^2\lambda^3q_{\rm b}-\theta_qp,\quad
s=\sigma\gamma^2\lambda^4s_{\rm b}+2\beta_Aq+\theta_sp,
\tag{16}
$$
$$
f=\alpha^2(\alpha-2)(\alpha+6),\quad q_{\rm b}=-f'/2,\quad
s_{\rm b}=54-24\alpha-12\alpha^2,
$$
以及完整旧整数身份
$$
864=16s_{\rm b}
+(\alpha+2)(16-14\alpha-3\alpha^2)q_{\rm b}
-2(\alpha+2)(3\alpha+11)f.
\tag{17}
$$
全部尺度 $\sigma,\gamma,\lambda$ 为原单位。无穷远三jet的实际第二jet自配对为 $-8$，旧来源已把有限图/无穷远与双厚度普通拼回。因此有准确的旧原身份
$$
\boxed{1=A_pp+A_qq+A_ss.}
\tag{18}
$$
(16)–(18)没有 $u=0,v=0$ 或权 $a$ 非零假设。

由(14)、$p=0$ 和(18)，$s$ 在J商中可逆。更具体地，(15)与(18)给
$$
\boxed{
1=a\,\frac{2FA_s}{\kappa^2}
+A_pp+A_qq-\frac{4A_s}{\kappa^2}N_0,}
\tag{19}
$$
$$
\boxed{
1=F\,\frac{2aA_s}{\kappa^2}
+A_pp+A_qq-\frac{4A_s}{\kappa^2}N_0.}
\tag{20}
$$
所以 $a$ 与 $F$ 只在当前J商中都获得了原ordinary逆；不是把它们预先当一般单位。

由(12)得到
$$
\boxed{a\delta=2\kappa q+\frac{2P_1}{3b}.}
\tag{21}
$$
因此 $\delta,\nu$ 都有J来源。完整原 $E_1$ 则为
$$
\boxed{
E_1=4F\nu+b(w-r)-2b(F+b\ell/2)\delta
+\frac{E_0}{2}(w-r)-2N_0\delta.}
\tag{22}
$$
只用旧 $b$ 付款，(22)给 $w-r$，再同(21)给
$$
\boxed{q=w=r=\nu=0\quad\text{在原J商中}.}
\tag{23}
$$
没有因五个活动pairings为零就猜测任何物理列为零；本步骤全部来自(14)、(18)、(21)、(22)。

## 6. 真P2恢复最后一条even坐标

现在 $T_1=0$，但原第二三次来源仍按完整定义
$$
P_2=DP(T_0)[T_2]+\tfrac12D^2P(T_0)[T_1,T_1]
$$
运输。第二项在(23)后才成为零；其未取商费用在第8节保留。

置
$$
S=F+b\ell/2.
$$
在(8)、(23)商中直接保留实际 $D$、trace和 $N_0$，得到
$$
\boxed{
\kappa P_2=-3baS+3(2b+1)N_0.}
\tag{24}
$$
一个原展开核对是
$$
\begin{aligned}
\kappa P_2
&=-3b\{2F-b(B+C)\}
+\frac{3b}{2}(B+C-2b\ell)\\
&=-3b(1-2b)(F+b\ell/2)+3(2b+1)N_0.
\end{aligned}
\tag{25}
$$
旧 $b,\kappa$ 及新(19)的 $a$ 付款后，$S$ 有J来源。由(10)–(11)因此有
$$
\boxed{
B=\frac12,\quad C=-\frac12,\quad
\ell=-\frac{2F}{b}.}
\tag{26}
$$
差的完整系数可直接写成
$$
B-\frac12=S+\frac12(\varepsilon_s+\varepsilon_d),\quad
C+\frac12=S+\frac12(\varepsilon_s-\varepsilon_d),\quad
\ell+\frac{2F}{b}=\frac{2S}{b}.
\tag{27}
$$

## 7. 最终实际五行与32F²普通终端

在全部已付恢复商中，令 $a=1-2b$。真实五行及trace明确为
$$
\begin{aligned}
T_0&=(0;1;-1),\qquad T_1=0,\\
T_2&=\left(\frac{2aF}{\kappa^2}\epsilon^2;\
 \frac{2F+2b-1/2}{\kappa};\
 \frac{2F-2b+1/2}{\kappa}\right),\\
T_B&=\left(1+\frac{2F+2b-1/2}{\kappa}\epsilon^2;\
0;-\frac{2F}{b}\right),\\
T_C&=\left(-1+\frac{2F-2b+1/2}{\kappa}\epsilon^2;\
-\frac{2F}{b};0\right).
\end{aligned}
\tag{28}
$$
实际D矩阵为
$$
\mathsf D_\sigma=
\begin{pmatrix}
0&0&0&b&-b\\
0&0&0&0&0\\
2aF/\kappa&0&0&b(2F+2b-1/2)/\kappa&b(2F-2b+1/2)/\kappa\\
1/2+2F&0&\kappa&0&-2F\\
-1/2+2F&0&-\kappa&-2F&0
\end{pmatrix}.
\tag{29}
$$
所以
$$
\boldsymbol d_\sigma=
(2F\epsilon^2/\kappa;\ 1/2;\ -1/2),
\qquad \tau_\sigma\boldsymbol d_\sigma/2=F.
\tag{30}
$$
这核对实际F与D的随动，不是把旧F独立塞回只替换了row的模型。

原第二mean准确是
$$
\boxed{\kappa E_2=8F^2+b(4b-1).}
\tag{31}
$$
例如 $\kappa e_2=2b(4b-1)$，$\kappa(\mathsf D\boldsymbol d)_2=b(4b-1)/2$，
$\kappa(\boldsymbol d^2)_2=0$，$\kappa(4F\boldsymbol d)_2=8F^2$，逐项给(31)。

两simple真实二/三矩为
$$
\begin{aligned}
\tau T_B^2&=2b+4F+4F^2/b,&
\tau T_B^3&=4b-\tfrac12+6F-8F^3/b^2,\\
\tau T_C^2&=2b-4F+4F^2/b,&
\tau T_C^3&=\tfrac12-4b+6F-8F^3/b^2.
\end{aligned}
\tag{32}
$$
由 $\tau T_B=1/2,\tau T_C=-1/2$，
$$
\begin{aligned}
P_B&=\frac{4b-1}{8}-\frac{3F^2}{b}-\frac{4F^3}{b^2},\\
P_C&=-\frac{4b-1}{8}+\frac{3F^2}{b}-\frac{4F^3}{b^2}.
\end{aligned}
\tag{33}
$$
因此最终是字面ordinary身份
$$
\boxed{
\kappa E_2-4b(P_B-P_C)=32F^2.}
\tag{34}
$$
右端只用(20)已付的 $F$，故给原J商中的1。这里没有删某个重根、选择曲率位置、假定 $b-1/4$ 为单位，亦没有忽略 $\ell$ 的贡献。

## 8. 全部原费用和单位逆的有限下降

上述各专门化都在同一个未约化环中由明确原源给出。为避免仅写约化点结论，固定以下实际返回顺序：

1. 由(3)付 $u-v$，由4136付 $u,v$，按(4)–(5)整体单位缩放。
2. 使用原完整坐标恢复，把 $m$ 作为真实mean坐标，$p=(m-b-cv)/\kappa$。先取 $m=0$，再取 $c=-b/v$；这两差分别为 $m$ 与 $(m-\kappa p)/v$。由(6)再取 $v=-1$，从而 $c=b,a=1-2b$。完整 $\tau,D,F$ 按这些坐标一起运输。
3. 用(10)–(11)取两even恢复，保 $\varepsilon_s,\varepsilon_d$ 的完整标签。原(14)给 $q$，(15)–(20)给实际 $a,F$ 的ordinary逆。
4. 用(21)–(22)取 $w=r=\nu=q=0$；所有 $T_1$ 费用在此阶段才进入J。
5. 用(24)–(27)取 $S=0$，同时恢复 $B,C,\ell$ 及由原trace决定的 $h,j,s,d_2$，得到实际(28)–(30)。

对任一原有限表达式R，令 $R^{(j)}$ 是按此顺序的第j次实际替换值，固定
$$
\mathcal E_\sigma(R)=R-R^\sigma
=\sum_j(R^{(j-1)}-R^{(j)}).
\tag{35}
$$
每项通过
$$
X^d-Y^d=(X-Y)\sum_{r=0}^{d-1}X^{d-1-r}Y^r,\qquad
AB-A_*B_*=(A-A_*)B+A_*(B-B_*)
\tag{36}
$$
返回该阶段真实差的有限普通乘子；每一逆保完整
$$
U^{-1}-U_*^{-1}=-\frac{U-U_*}{UU_*}.
\tag{37}
$$
使用的每一个逆都已由(3)、旧一般单位、(19)或(20)付款。若 $1=UV+E$ 且E已有原标签，消有限负幂用
$$
1-(UV)^d=E\sum_{r=0}^{d-1}(UV)^r.
\tag{38}
$$
所以这些是实际有限ordinary下降，不要求环约化或把单位证书仅记成名称。

特别对最终三个真实原值定义
$$
e_{E2}=E_2-E_2^\sigma,\quad e_{PB}=P_B-P_B^\sigma,\quad
e_{PC}=P_C-P_C^\sigma
$$
为(35)的完整有限费用。本文恢复保持 $b,\kappa,F$ 为同一最后坐标；原实际F在(11)式的完整坐标同构中同时决定D，而不与其脱节。于是未取最后商的终端准确为
$$
\boxed{
\kappa E_2-4b(P_B-P_C)-32F^2
=\kappa e_{E2}-4b(e_{PB}-e_{PC}),}
\tag{39}
$$
右端按(6)–(27)、(35)–(38)完整返回J。

若再退回坐标同构之前，(35)对实际 $F=\tau\mathsf D1/2$ 的同一表达式应用；可能出现的 $F-F^\sigma$ 费用还带上
$$
32(F^2-(F^\sigma)^2)=32(F-F^\sigma)(F+F^\sigma),
\tag{40}
$$
不把它漏掉。最后按(5)的真实 $\sigma^3,\sigma^2$ 逐标签返回未缩放原来源，并用(38)消所有已付旧逆，即得(2)。

本结论覆盖一般311中整个 $m_{\rm raw}=p=0$，包括所有germ、无穷远和nil厚度。准确后果仅是两头共同理想 $(m_{\rm raw},p)=(1)$：$m_{\rm raw}=0$ 面内可以付 $p$，$p=0$ 面内可以付 $m_{\rm raw}$；其余原高源、位置和各单头面继续保留。
