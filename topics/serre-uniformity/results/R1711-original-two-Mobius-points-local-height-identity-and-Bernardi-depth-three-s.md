# R1711　原 Möbius 两点的逐位高度、泛截面精确专化和三个深度的 Bernardi 首差

2026-12-01。沿 R1336、R1696、R1697、R1709、R1710 同一有标记候选。$d=19,43,67,163$，$r,p$ 为分别充分大的原素指标与幂指数，$p$ 在原 CM 域惰，$B_r(G_d)=|Z|^p>1$。$A=A_d$、$F=F_r$ 都从原极小长式只配方平移到短式，保持原微分与判别式。固定短式 $f_A=x^3+a x+b$，变量短式 $f_F=x^3+a_F x+b_F$。令 $M=(a_M X+b_M)/(cX+e_M)$ 取原二挠排列，$x_A=M^{-1}(\infty),x_F=M(\infty)$，$U_A=(x_A,\sqrt{D_A}),U_F=(x_F,\sqrt{D_F})$，其中 $D_E=f_E(x_E)=w_E^3$ 是 R1696–97 的实际有理立方。$P_A,P_F$ 是相应二扭上的原有理点。以 $s_F$ 表 R1686 的有理数，$\Delta_F/\Delta_A=s_F^6$。$N$ 为 $|Z|$ 的素支撑，$m_i=v_i(|Z|)$。所有实高度用 $\tfrac12\lim 4^{-n}h_x(2^nP)$；它对二扭解同构不变。

## 1. 两边在每个有限位的差

记 $\lambda_{E,q}$ 为 R1615、R1684 的绝对 $\Delta$ 归一的 $(O)$ 局部高度，$v_q(q)=1$。可在两点与两组根的共同扩域计算；每个共轭只改变平方根的正负，且局部次数除全域次数的权重在每个底位上和为一。有逐位等式
$$
 \lambda_{A,q}(U_A)-\lambda_{F,q}(U_F)
 =\begin{cases}p m_q\log q/4&q\in N,\\0&q\notin N.\end{cases}                 \tag{1711.1}
$$
对 $q$ 奇且 $q\notin N$，两曲线均潜在好。取共同当地扩域上的好模型，配方后保留整的 $x^2$ 项，这在 $3$ 处也可用。三二根各自两两相距单位。把原 $M$ 同时搬到这两个好框，仍送相应三根；框变换在两端均是固定 $\infty$ 的仿射变换。三个相异剩余点唯一确定的射影变换有 $\mathrm{PGL}_2(\mathcal O)$ 代表（先送到 $0,1,\infty$）。若其分母一次元为单位，则 $M(\infty)$、$M^{-1}(\infty)$ 均整；否则两对角元均单位，两横坐标有相同负赋值。由好框公式 $\lambda=\tfrac12(-v_qx)_+\log q$ 得 (1)。特别包含 $3,d,p$。

在 $2$，原 $A,F$ 各有有理好长式。$-d\equiv5\bmod8$ 及 CM 给 $a_2(A)=0$，原三挠迹与 $|a_2(F)|\le2$ 给 $a_2(F)=0$，故两者均超奇。各长式的非零二挠在形式核内。令 $T=-x/y$，$[2]T/T$ 常项 $2$，一次、二次系数在 $2\mathbf Z_2$，三次系数为单位；令 $v_2(\varpi)=1/3$，可取 $\varpi^3=2$。以 $\varpi T'$ 代入并除 $2$，约化得到可分的 $1+c_3T'^3$，故三个 $T/\varpi$ 有互异的单位剩余。由 $x=T^{-2}(1+O(T))$，公共尺度 $\widetilde x=\varpi^2x$ 使两组三根的剩余各自互异。对这两个尺度再用上段的射影变换。若两个 $\widetilde x$ 为极，其极阶相同；否则原两个好长式横坐标的赋值至少 $-2/3$，而它们都是有理数，故均整。好超奇长式的 $a_1$ 为偶数，转到原短式的横坐标平移 $(a_1^2/4+a_2)/3$ 在 $\mathbf Z_2$；上述两端的长短框运输因此保持所需整性。这样在 $2$ 也有精确等号。

若 $i\in N$，R1696–97 的原二根计算给 $A$ 好且 $U_A$ 约化有限，$F$ 上 $U_F$ 是 $I_{6pm_i}$ 的中分量，含非分裂位在未歧二次域中的同一计算。Tate 高度的单位因子无极或零，中角 $1/2$ 给 $(6pm_i/2)B_2(1/2)\log i=-pm_i\log i/4$。由全局和得
$$
 \widehat h_A(P_A)-\widehat h_F(P_F)=\tfrac14\log B_r+
             \lambda_{A,\infty}(U_A)-\lambda_{F,\infty}(U_F).                \tag{1711.2}
$$

## 2. 变量点本身的精确高度系数

在 R1710 的固定 $X=X_A(6)$ 上，记 $\Lambda$ 为十二个 $\lambda=\lambda_A$ 的好位，$C$ 为十二尖（这里两个符号均指约化有效除子）。原扭截面的 Tate 高度除子为
$$ D(P)=\tfrac12\Lambda-\tfrac14 C. $$
事实上在原二次去扭盖上，各分歧好位的深度为一，返回底除以二；所有尖上 $I_6$ 的真实中角给 $6B_2(1/2)/2=-1/4$。其余好位均不与零节相交。$\Lambda\sim\lambda^*(\infty)$，后者为四个尖各取三重；每个尖的二标记宽二、六标记宽六。由 R1704 §1，十二尖是同一固定尖 $B_0$ 加 $\ker\phi$ 的轨道，$\phi:X\longrightarrow M_d$ 平移原点后为度十二同源。故在 $\mathrm{Pic}(X)\otimes\mathbf Q$ 中 $D(P)=3(B_0)$。Tate 高度除子的专化高度和原截面的专化规范高度相差 $O_d(1)$；这里变量为同一个固定有理族的底点，常数不依 $r,p$。由 $\phi(Q-B_0)=\pm rG_d$ 以及同源的二次高度，得
$$
 \widehat h_F(P_F)=\tfrac14 r^2\widehat h(G_d)+O_d(1),\qquad
 \widehat h_A(P_A)=\tfrac12 r^2\widehat h(G_d)+O_d(1).                     \tag{1711.3}
$$
第二式为 R1709 的固定度六映射的高度计算。第一式与 R1704 四个 flex 点的各自高度有相同的主系数。泛纤维及本节专化均取原相同的 $\Delta$ 归一。[DeMarco–Mavraki, *Variation of canonical height and equidistribution*, Theorem 1.1, §2.2 (2.1), §4.3](https://arxiv.org/pdf/1701.07947#page=6)。

## 3. 同一 Bernardi 规范的有理差

两端都固定上述短式、$\omega_E=dx/(2y)$ 以及 $x\omega_E$。设 $z=\int\omega_E$ 为切向首导为一的形式对数。R1684 §2 的 $\sigma_E$ 取 $(\log\sigma_E)''=-x(z)$、$\sigma_E(z)/z=1+O(z^4)$；特别没有可调的 $z^2$ 项。$\log_p$ 取 Iwasawa 支。$\mathcal L_E(W)=\log_p\sigma_E(z(W))$ 在深度 $\ge1/2$ 的形式核收敛。对其余的原点取 $n$ 使 $nW$ 进入此盘，以
$$ \mathcal L_E(W)=n^{-2}\{\mathcal L_E(nW)-\log_p\psi_{n,E}(W)\} $$
延拓。这两点均非挠；在本位各自次数至多二。除法函数组成公式及 R1684 的同一 $\sigma$ 乘法公式在共同倍数处证明延拓不依 $n$。偶指标可能引入的反号对对数无影响，$\psi_n(W)^2$ 为有理数。取
$$
 \mathcal H_E(W)=-\mathcal L_E(W)-\tfrac1{12}\log_p\Delta_E
             +\sum_{q\ne p}\lambda_{E,q}(W)\frac{\log_p q}{\log q}.
$$
R1684 §3 的 Néron 乘法式与 $\sum_{q\ne p}v_q(v)\log_p q=\log_p v$ 给二次倍乘律（对反迹点应用于 $\psi_n(W)^2$ 后除二）。此为原模型上 Stein–Wuthrich 的 Bernardi 高度的一半；用的是去扭原点和同一 R1684 规范，两端各自采用已固定短式确定的上述同一规范；不声称两个 Hodge splitting 经剩余模同构互相识别。由 (1) 得所有 $s$ 的准确等式
$$
 \mathcal H_A(U_A)-\mathcal H_F(U_F)
  =\tfrac14\log_p B_r+\mathcal L_F(U_F)-\mathcal L_A(U_A)+\tfrac12\log_p s_F . \tag{1711.4}
$$
[Stein–Wuthrich, *Algorithms for the arithmetic of elliptic curves using Iwasawa theory*, §4, 印 p.14](https://wstein.org/papers/shark/shark.pdf#page=14)。

## 4. 本位有极时的第一非零项

在 $p$ 选整可逆代表，$s=v_p(c)>0$，于是 $v_p(x_A)=v_p(x_F)=-s$。$e_j,e'_j$ 为 $A,F$ 对应的三短式根，$v_M=\det(M)/c^2$。由 $M$ 的分式及两端零根和，
$$
 e'_j=x_F+\frac{v_M}{x_A-e_j},\quad
 x_F=-\frac{v_M f'_A(x_A)}{3D_A},\qquad
 v_M^6/D_A^4=s_F^6 .
$$
最后式由三根差相乘平方，故 $v_M=\pm s_F w_A^2$。置 $u=1/x_A,\ C_u=1+a u^2+b u^3$，得
$$
 (s_F x_A/x_F)^3=\pm C_u/(1+a u^2/3)^3,\qquad
 e'_j/x_F=1-\frac{C_u}{(1+a u^2/3)(1-e_ju)} .
$$
以 $\sum e_j^2=-2a,\sum e_j^3=-3b$ 展开，$e'_j/x_F=-e_ju-(e_j^2+2a/3)u^2+O(u^3)$，并得
$$
 a_F/x_F^2=a u^2+3b u^3+O(p^{4s}),\qquad b_F/x_F^3=-b u^3+O(p^{4s}).
$$
好短式 $y^2=x^3+A x+B$ 中取 $v=x^{-1/2}$ 的号与 $z=v+O(v^5)$ 相容。以 $\Phi=(1+Av^4+Bv^6)^{-1/2}=\sum_j\Phi_jv^j=dz/dv$，逐项积分 $(\log\sigma)''=-v^{-2}$，奇的第一原函数没有积分常数，给
$$
 \log_p\sigma(z(v))=\log_p v+\sum_{j\ge4}l_jv^j,\quad
 l_j=\frac1j\left(\Phi_j-\sum_{i=4}^j\frac{\Phi_{j-i}\Phi_i}{i-1}\right).
$$
所有奇项为零，$l_4=-A/12,\ l_6=-B/15$，$l_8$ 整。$\Phi_j\in\mathbf Z_p$ 及 $v_p(n)\le(n-1)/(p-1)$ 给 $v_p(l_j)\ge-2j/(p-1)$。对 $j\ge10,\ p>37,\ s\ge1$ 有 $js/2-2j/(p-1)>4s$，从而高尾即使在 $s=1$ 也为 $O(p^{4s})$。平方根符号不改 $\log_p v=-\tfrac12\log_p x$ 及任何偶项。于是 (4) 的对数项 $\tfrac12\log_p(s_F x_A/x_F)$ 给 $b u^3/6$，两边 $l_4,l_6$ 的差分别给 $-3bu^3/12,\ 2bu^3/15$，三项合为
$$
 \boxed{\mathcal H_A(U_A)-\mathcal H_F(U_F)
      =\tfrac14\log_p B_r+\frac{b}{20x_A^3}+O(p^{4s}\mathbf Z_p).}        \tag{1711.5}
$$
固定 $j(A)\ne1728$，排除固定有限多个 $p$ 后 $b$ 为单位，故减去真实分母项后的差恰为深度 $3s$。若两高度相等，则必须同时有
$$
 v_p(\log_p|Z|)=3s-1,\qquad
 \log_p|Z|\equiv-\frac{b}{5p x_A^3}\pmod{p^{4s-1}\mathbf Z_p}.
$$
特别至少一个实际 $i\mid Z$ 满足 $v_p(m_i)+v_p(i-\epsilon_i)\le3s-1$，其中 $\epsilon_i=\pm1$ 取该位真实模 $p$ 余数，此时 $v_p(\log_p i)=v_p(i-\epsilon_i)$。这些必要式失败即迫两高度差非零。成功分支仍可有更深相消，$s=0$ 只用 (4)。全文纸证。


## 审核记录

冻结原稿 1455b8e81998133d6c7df09dcb4e2c9b620328de；global 独审 §§1–2，O1 独审全文并逐核好2及 §§3–4，root 全文、DeMarco–Mavraki 的实际高度除子与 Stein–Wuthrich 的 Bernardi 规范终核。补明两进长短横坐标平移整性及各自固定 splitting 的准确范围。精确首差不排其与真实 log_p B_r 等深相消，亦不从某一 p 高度非零推出 Selmer 群矛盾。O0–O6 全 OPEN。
