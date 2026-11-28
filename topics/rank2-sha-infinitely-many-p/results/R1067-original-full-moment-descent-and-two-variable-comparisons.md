# R1067续：原完整矩的下降及两变量比较

本卷从§128续接[§§121–127](R1067-original-ordinary-witt-traces-and-mixed-serre-tate.md)，沿用同一原曲线、Robert单位、全域坏条件、周期与全部真实标记。只在各节所证精度内使用，不将局部有限层自由性改写为未经证明的全域I幂包含。

## 128. 三层模 $p^2$ 与真循环下降

沿R1067 §§104、105、114、123。固定惰性大素数 $p$，$\Phi=K_p$，$\pi=-p$，$q=p^2$，并取一个已付原盘 $R\in E[2\delta]$。以原 $e_+$ 张量 $U$ 及其真实 $\pi$ 塔点 $Q_j$ 定义
$$
 u_j(w)=U(R+[w]Q_j).
$$
在原准许的盘上，可依 §114 原样换回完整 $M_\theta$。$K_j=\Phi(E[p^j])$；若需一个固定素于 $p$ 的驯标记扩域，则一切群在同一基变换下取，保留真实系数作用。以下写单位张量为加法群，使用 $K_j^\times/K_j^{\times p^k}$；需要构造乘法单位时，在 $\mathcal O/p^k$ 的 $\mathbf Z/p^k$ 基逐分量取整数代表。

原野基取 $\exp(p e_i)$，$e_1,e_2$ 为 $\mathcal O_\Phi$ 作为 $\mathbf Z_p$ 模的整基。写 $w=\omega(w)\exp(p(z_1e_1+z_2e_2))$。完整逆群环元的六行用
$$
 P_\alpha(z)=\prod_{i=1}^2\binom{-z_i}{\alpha_i},\qquad |\alpha|\le2.
$$
另一嵌入时所有逆Tate标量同时共轭。全部结论在原通常全 $\Sha[p^\infty]$ 无限所给的BU下成立；原平滑单位及实际几何尺度沿已核来源搬运。


为 $w_0\bmod p^2$ 选择与 $\Delta=\mu_{q-1}$ 相容的提升 $\widetilde w_0\bmod p^3$，$z^0=z(\widetilde w_0)$。令 $h=h_1e_1+h_2e_2$，$h_i=0,\dots,p-1$，写 $w=\widetilde w_0(1+p^2 h)$。于是 $w^{-1}=\widetilde w_0^{-1}\bmod p^2,\ z(w)=z^0+ph\bmod p^2$。原CD7给
$$
 \sum_h u_3(\widetilde w_0(1+p^2h))=u_2(w_0).
$$
$G_3$ 每坐标阶 $p^2$，模 $p^2,I^3$ 低两次的群环系数自由。真正三层源给
$$
  L+p\sum_i C_i=0\pmod {p^2}, \qquad
  L=\sum_{w_0}\widetilde w_0^{-1}P_\alpha(z^0)u_2(w_0),
$$
$$
  C_i=\sum_{w_0,h}
      \widetilde w_0^{-1}\partial_iP_\alpha(z^0)\,h_i\,
                      u_3(\widetilde w_0(1+p^2h))\pmod p .    \tag{CQ1}
$$
改变提升所引入的一阶项在两处以相反号出现，原等式不依赖提升。$L\bmod p$ 已经是已付的二层原行，故 $L\in p(K_2^\times/K_2^{\times p^2})$。$K_2$ 由 Weil 配对含 $\mu_{p^2}$，从而 $L/p\bmod p$ 在 $K_2$ 内唯一。

每个 $C_i$ 其实已由原低阶条件从 $K_2$ 下降，甚至此步不使用(CQ1)的新二位等式。记 $H=\operatorname{Gal}(K_3/K_2)$，取坐标子群 $H_1,H_2$，固定 $i$ 并以 $j\ne i$ 记另一方向。把 $\widetilde w_0^{-1}\partial_iP_\alpha(z^0)\bmod p$ 在剩余域基逐分量取整数代表 $b_{w_0}$，并在下段回到乘法记号。设
$$
  A=\prod_{w_0}u_3(\widetilde w_0)^{b_{w_0}},\qquad
  K'=K_3^{H_j},\qquad v=N_{K_3/K'}A .
$$
$K'/K_2$ 是循环 $p$ 次扩张，设 $\sigma$ 是对应第 $i$ 个单位基向量的生成元。低层范数
$$
 N_{K'/K_2}v=\prod_{w_0}u_2(w_0)^{b_{w_0}}=b^p
$$
确有 $b\in K_2^\times$，因为 $\partial_iP_\alpha$ 是已付原 $j=2,k=1$ 的至多一次行的线性组合。这里仅使用真实Kummer $p$ 次幂，不假定已知点点的代数函数根。置
$$
 W=\prod_{a=0}^{p-1}(\sigma^a v)^a .
$$
其在 $K_3$ 的限制就是 $C_i$ 的该分量。直接换标给 $\sigma W/W=(v/b)^p$。因 $N(v/b)=1$，循环Hilbert 90给 $k\in K'^\times$ 满足 $\sigma k/k=v/b$。于是
$$
 c_i=W/k^p\in K_2^\times,\qquad
 c_i\equiv (N_{K'/K_2}k)^{-1}\pmod {K_2^{\times p}}.        \tag{CQ2}
$$
末式来自 $W=b^{p(p-1)/2}k^p/Nk$。若需不依赖存在性的场内表达，取任一 $\xi\in K'$ 使下式非零，设置
$$
 k=\sum_{a=0}^{p-1}
 \left(\prod_{t=0}^{a-1}\sigma^t(v/b)\right)^{-1}\sigma^a(\xi).
$$
Dedekind 域自同构线性无关保证可在任一 $K_2$-基中找到这样的 $\xi$。该配方以 $b$ 为输入；它本身没有计算原物理 $p$ 次根。

由(CQ2)，所有 $C_i$ 与 $\ker N^F_{K_3/K_2}$ 中的真形式点的Tate/Wiles配对都为零，包括非挠积分代表。其原因是完整单位已下降，而不只是对若干单项test的截断。真正新二位内容是在 $K_2$ 内读取
$$
                 L/p+\sum_i e_\vartheta c_i=0\pmod p,        \tag{CQ3}
$$
其中 $c_i$ 重新合成原系数张量，$\vartheta=\omega$ 或共轭 $\omega^p$ 为原Teich源角。实际上(CQ1)先给(CQ3)的限制为零。通胀限制识别该限制核为 $\operatorname{Hom}(H,\mu_p)$；$\Delta$ 在 $H$ 上共轭平凡，在 $\mu_p$ 上由 $\omega^{p+1}$ 作用，这与上述两角均异。故原角中的限制单射。选择根 $b$、Hilbert 90 的 $k$、整数lift等使同一 $C_i\bmod p$ 得到的两个下层代表相差限制核或 $p$ 次幂，原投影后没有歧义。变更 $\widetilde w_0$ 时应同时运输 $L/p$ 与 $C_i$，而不能对其中一个单独宣称不变。

此结论给原三层首次矩的真正下层类，不改变原 $\omega,\omega^p$ 等型。它没有将该类识别为 R1073 §43 的权三Miller张量，也不由形式范数核上的全部配对为零推出下层类为零。主目标所需的完整原源比较继续保留。

## 129. 四层模 $p^3$ 的真实双项

在 $j=3$ 的原群环内 $(1+U_i)^{p^2}-1$ 模 $I^3$ 先给 $p^2 U_iU_j=0$，再给 $p^2U_i=0$。因此正次数行不能在该层读出 $p^3$ 精度。真正可用的是原 $j=4,k=3$。对 $w_0\bmod p^2$ 选相容 $\widetilde w_0\bmod p^4$，写
$w=\widetilde w_0(1+p^2h+p^3h')$；$h,h'$ 各含两个整数数字。则
$$
 w^{-1}=\widetilde w_0^{-1}(1-p^2h),\qquad
 z(w)=z^0+ph+p^2h'\pmod{p^3}.
$$
简记对应的实际单位为 $u_4(w_0,h,h')$、$u_3(w_0,h)$、$u_2(w_0)$，保留 $\sum_{h'}u_4=u_3,\ \sum_h u_3=u_2$。令
$$
 D=\sum_{w_0}\widetilde w_0^{-1}
 \left(Pu_2+p\sum_{h,i}\partial_iP\,h_i u_3\right).
$$
这里 $P=P_\alpha(z^0)$，偏导同处取值。$D\bmod p^2$ 已为(CQ1)的完整已消行，故 $D$ 在 $K_3$ 是 $p^2$ 倍；$K_3\supset\mu_{p^3}$ 使 $D/p^2\bmod p$ 唯一。不能把第一个零阶项及一次修正分开各除 $p^2$。$j=4$ 群环的两坐标关系在模 $p^3,I^3$ 不影响这些系数。完整三位等式为
$$
 \operatorname{res}_{4/3}
 \left(\frac{D}{p^2}+
 \sum_{w_0,h}\widetilde w_0^{-1}
 \left(\tfrac12\sum_{i,j}\partial_{ij}P\,h_i h_j-P h\right)u_3\right)
 =
 -\sum_{w_0,h,h',i}\widetilde w_0^{-1}\partial_iP\,h_i' u_4
 \pmod p.                                                    \tag{CR1}
$$
$h$ 在 $-Ph$ 中是 $\mathcal O$ 值；共轭逆Tate嵌入使用相应的共轭值。原始混二次行必须保留 $h_1h_2$ 全项。对右边各第三数字首次矩再用同一循环Hilbert 90下降，所需总范数是 $\sum_{w_0}\widetilde w_0^{-1}\partial_i P\,u_2\bmod p$ 的已消原行。因此右边也可投原角下降到 $K_3$，限制核同样只有 $\omega^{p+1}$ 角。若单取 $K_4/K_3$ 的真范数核作test，(CR1)左边的合并项与 Hessian 同时不可见。要读取双项，须保留其真正下层配对。

这给同一原单位在真 $j=4,k=3$ 层的必要等式。$D/p^2$、全部Hessian、逆Tate补偿及第三数字首次矩必须同时保留；本节不把其中任何单项认作 R1073 的完整曲率。

## 130. 原两变量普通Coleman来源及带真实框的Kh平方整除

设 $p>211$ 为R1067 §122的普通全分裂素数，$E_{17}$、$\theta^6=17$ 的完整运输、$E_1$、$l=34\sqrt{-3}$、$\alpha\beta=p$、$a=\alpha\bmod p\ne0,1$ 及原 $\varepsilon$ 不变。$\beta$ 是真实坐标Frobenius，$h,c$ 是(CL7–8)固定的实际Igusa单位。记 $D_X=(1+t)\partial_t=hH$、$H=D-x\partial_Z$，$\langle x\rangle=x/[x\bmod p]$。$[r]$ 为实际Teich数。以下全部积分在完备最大不分歧整环 $W$ 中。仅略去上次实际Miller比较中为 $K\equiv c$ 所略去的有限素数；平方整除自身并不需要该同余。

### 130.1. 同一个整两变量核

用(CO6)的等面积规范（$S_\Lambda=\operatorname{area}(\mathbb C/\Lambda)/\pi$），固定原物理格，令
$$
 \mathcal K(t,s)=\sum_U\varepsilon_U
      \Theta_{U,0}(h\log(1+t),h\log(1+s))
       =\int_{\mathbb Z_p^2}(1+t)^x(1+s)^y\,d\nu(x,y).
$$
这里是整形式同构后的代入，不将普通指数在全开盘视为逐点复合。整性有两个相容的原典核验。B. Mazur、J. Tate，*The p-adic sigma function*，Duke Math. J. 62 (1991), 663–688，及B. Mazur、W. Stein、J. Tate，*Computation of p-adic heights and log convergence*，Doc. Math. Extra Volume Coates (2006), Theorem 1.3，给好普通短模型唯一的奇整 $\Sigma(t_0)\sim t_0$ 与常数 $c_p$ 满足 $D^2\log\Sigma=-x-c_p$。$t_0=-x/y$；三次CM单位 $u$ 使 $u^{-1}\Sigma(ut_0)$ 仍为同规范的奇整级数，常数变 $u^2c_p$，所以 $c_p=0$。特征零的初值与奇性遂给**全级数** $\Sigma(t_0)=\sigma(z(t_0))$。这也校准短模型的 $E_2$ 修正为零。参见[原论文](https://doi.org/10.1215/S0012-7094-91-06229-0)与[原定理1.3](https://ems.press/content/book-chapter-files/27479?nt=1)。

K. Bannai、S. Kobayashi，*Algebraic theta functions and the p-adic interpolation of Eisenstein–Kronecker numbers*，Duke Math. J. 153 (2010), 229–295，作者arXiv版Th. 2 / Cor. 2.17，直接给素于 $p$ 的一对中心移位后，扣去两轴指定首极，**全部**双Laurent系数整。此处 $z_0=U\ne O,w_0=O$，只有与 $U$ 无关的第二轴首极，$\sum\varepsilon=0$ 将它消掉；再经导数 $h$ 单位的Igusa整同构，得到 $\mathcal K\in W[[t,s]]$。[作者全文，Cor. 2.17](https://arxiv.org/pdf/math/0610163)。几何上也可取 $V_U(z)=H_U(z/l)\sigma(z)=\sigma(U+z)e^{-z\bar U/S_\Lambda}/\sigma(U)$，这里 $H_U(P)=\Theta_{U,0}(0,lP)$ 是固定椭圆函数，$H_U(z/l)\Sigma(z)$ 在原点为整单位。$\Theta_{U,0}(z,w)=V_U(z+w)/(V_U(z)\sigma(w))$ 再给同一共同首极。Amice定理给上述唯一整测度。

### 130.2. 所有真实étale深度的条件测度等式

固定 $m\ge1$，$A_m=l\alpha^m$、$\bar A_m=\bar l\beta^m$。取实际生成元 $R_m'\in E[\alpha^m]$、$R_r=[r]R_m'$（这里群乘用 $r\bmod p^m$），$P_i$ 是 $1+t=\zeta_{p^m}^i$ 的连通点。定义 $\ell_m\in(\mathbb Z/p^m)^\times$ 由 $e_{A_m}(P_i,R_r)=\zeta_{p^m}^{\ell_m ir}$ 给出，$C_m=\sum\varepsilon_t e_{A_m}(T_1,-T_t)$ 是 $p$ 单位。$f_\varepsilon=\sum\varepsilon_t F_1((P,Z)-\widetilde T_t)$ 不依赖 $Z$。以 $\mu_r^{(m)}$ 表其正式芽 $f_\varepsilon(R_r+\operatorname{formal}(1+t))$ 的Amice分布，则
$$
 \mu_r^{(m)}
   ={C_m p^m\over\bar A_m}
     (y\mapsto A_m y)_*
         \big(\nu\big|_{x\equiv-\ell_m r\ (p^m)}\big).             \tag{CS1}
$$
(CO6)用 $Q=R_r-T_t$，先对全部 $t$ 求和，再取第二变量零次、保住第一变量 $z$。右侧 $V=U+P_i$；交叉配对因阶互素为一，原驯Gauss和是 $C_m\varepsilon_U$；对 $i$ 的正交为 $p^m1_{x\equiv-\ell_m r}$，第二变量恰 $A_m z$。在整形式群上移第一个变量时，Bannai–Kobayashi §2.4、Cor. 2.21 给中心平移的准确相位。按CRT取 $e\equiv1\pmod{l\beta^m}$（同时固定二挠）、$e\equiv0\pmod{\alpha^m}$，则 $eU=U,eP_i=P_i$；第二中心和第二次平移均为零，故该式右边的配对因子 $\langle eP_i,0\rangle=1$。因此第一轴的整形式平移准确等于规范中心 $U+P_i$，没有把边界的 $p$ 进形式对数代入复平移式。[原文 Cor. 2.21](https://arxiv.org/pdf/math/0610163)。非primitive $U$ 的Gauss谱先为零，所以不在 $U=O$ 取奇值。$C_m p^m/\bar A_m$ 始终是单位，用到了完整未归一正交，绝不除未分歧次数。(CS1)是精确的测度等式。

### 130.3. 原局部四次理想到真正的两个主单位矩

设 $s=2+\operatorname{corank}_{\mathbb Z_p}\Sha[p^\infty]$，坏时 $s\ge4$。§112.7(CB15)在 $\mathfrak p$ 完成的原两变量自由模中给 $\operatorname{loc}\boldsymbol Z\in I^sP$。我们把它用于下列整有限读者。取实际对角层 $j\ge m$ 的 formal/étale 分量 $P_j,R_j$，满足 $pP_{j+1}=P_j,pR_{j+1}=R_j$。置 $Q_j=\alpha^jP_j$、$R_m'=\beta^m R_m$。固定 $r\in(\mathbb Z/p^m)^\times$，将所有高étale代表向这一陪集作完整核范数。$\alpha^{j-m}R_j=\beta^{-j}R_m'$，原(BT6)的实际范数给
$$
 M\bigl(\alpha^{-m}Q_j+\beta^{-j}[r]R_m'\bigr).
$$
这里 $\beta Q_{j+1}=Q_j$，未分歧算术Frobenius在 $R_m'$ 上是 $\beta$。故在这个固定 $r$ 因子，系统的半线性Coleman函数是 $M(\alpha^{-m}\operatorname{formal}(1+t)+[r]R_m')$，在第 $j$ 层用系数Frobenius的 $-j$ 次代入；$N_\beta F=\phi F$ 正是上述真范数关系。在有限未分歧系数环上，这是通常的Coleman识别：亦可把所有共轭因子保作半局部直积，逐次轮转指标使范数方块交换。其整映射及严格LT与乘法座标比较沿§112.5、112.7（Schneider–Venjakob Theorem 2.2、de Shalit I.3.9）；**不平均含 $p$ 的未分歧次数**。原formal驯Tate分量非平凡，单位外的赋值因子在其上为零，所以整单位泛函用于这个全分量。若有多个原completion，群环操作和限制先在全部因子上作。

记 $\Lambda_d(V)=\int_{y\in\mathbb Z_p^\times}\langle y\rangle^d d\mu_{D_X\log V}$，并对上面实际各陪集用模 $p^m$ 的权 $\langle r\rangle^b$ 求全和。$b,d\ge0$，$\langle r\rangle^b\bmod p^m$ 与代表无关。这是任意原半局部Kummer类上的整读者：formal的真 $[v]^*$ 使 $D_X\log$ 的测度变为 $v$ 倍的乘 $v$ 推前，而逆Tate因子 $v^{-1}$ 正好相消；étale 方向则只对 $r$ 作乘法重标。因此两个源生成子在该泛函上的特征分别为 $\langle v\rangle^d$、$\langle v\rangle^{\pm b}$（逆命名只改逆数）。每个增广因子给 $p$，在 $I^s P$ 上全和属于 $p^s\bmod p^m$，可取 $m\ge s$。完整平滑 $103^2-103[g_{103}]$ 及物理运输、有限驯投影仍在原单位分量内；先取实 $I^s$，不称全域 $I^s H^1$。对 $M$ 的 $D_X\log$ 取两个主单位平凡驯角后，$\mu_6$ 同时重标 $r$ 与formal变量，只保 $f_\varepsilon$ 支，另一支的权为 $-2$。$\alpha^{-m}$ 在正式芽的导子及积分中给共同实际单位；它在各 $r$ 上相同。故代(CS1)后是同一个原读者，除这类单位外还有 $C_m p^m\langle-\ell_m\rangle^{-b}\langle A_m\rangle^d/\bar A_m$，仍是单位。得
$$
    I_{b,d}:=\int_{(\mathbb Z_p^\times)^2}
         \langle x\rangle^b\langle y\rangle^d d\nu\in p^sW .
                                                                  \tag{CS2}
$$
$\ell_m$ 任取整单位提升只用其模 $p^m$ 值，不将其跨层先设一。当两指数为零还可使用任意精度原增广消失。本证明所需(CS2)只到 $s$ 次。

### 130.4. Kh的两谱与真实框精确合一

取 $A=A_1$、$C=C_1,\ell=\ell_1$，$R_r=rR_0\in E[\alpha]^\times$，
$K=-[\ell]p/(h\bar A)$。用特征零算子
$$
 \mathscr K_h=(H^p+(p-1)!h^{1-p}H)/p
$$
及真正水平点 $\widetilde R^{\rm hor}_r=(R_r,X_{R_r}-c[r]/p)$。定义
$$
 \mathcal D_h=\sum_{r,t}[r]^{-1}\varepsilon_t\,
    \mathscr K_h H^{p-2}F_2(\widetilde R^{\rm hor}_r-\widetilde T_t).
$$
如要使用外权 $[u_r]^{-1}$ 只另乘同一 $[u_0]^{-1}$。这个输入的原意义还可独立由(CL5)复原：$j=2,r'=p-3$，在 $S^{2p}$ 格取 $s_0$ 一次项，$q$ 导数带 $(A'/B')(S^p-S^{2p}/2)$；后项由 $\sum A'^{p-2}=0$。$S^p$ 读者为 $\binom{[A']D_X}p$；Teich全和只留 $D_X^p+(p-1)!D_X$ 两项，除 $p!$ 是原系数整算子。用(CG13)、(CL7)在实际水平原点给 $D_q f_B=hA'(0)H U_2/12$，便是上述 $\mathcal D_h\bmod p$。不要将两个分数分别约化。

为取得更高精度，对 $n=p-1,2p-2$ 在(CO6)取 $F_2$ 与空间 $H^n$。未竖移时出现的谱分别为 $\mathscr B_p,\mathscr B_{2p-1}$：确切系数是 $2A^n/((n+1)\bar A^2)$ 倍 $\sum_V e_A(V,Q)H\mathscr B_{n+1}(V)$。$\nu$ 中 $y^n$ 读 $h^n\mathscr B_{n+1}/(n+1)$，而空间 $H$ 对应 $x/h$。$r$ 的 $[r]^{-1}$ 和真formal $p$ 挠全和给 $-p[\ell]1_{x\in\mathbb Z_p^\times}/[x\bmod p]$。竖移的常数项被 $H^n$ 杀掉，余项是 $-2c[r]H^n F_1/p$；它在 $r$ 求和时恰抵消 $[r]^{-1}$。相同的 $F_1$ Fourier仅有 $A^n/((n+1)\bar A)$ 倍 $\mathscr B_{n+1}$，所以同一个 $C$ 和 $(x,y)$ 再给 $\langle x\rangle-c/K$。合并特征零两谱得
$$
 \boxed{\displaystyle
 \mathcal D_h=-{2C[\ell] A^{2p-2}\over\bar A^2h^{2p-1}}
  \int_{x\in\mathbb Z_p^\times}
   (\langle x\rangle-c/K)y^{p-1}
    \{y^{p-1}+(p-1)!A^{1-p}\}\,d\nu(x,y).}                   \tag{CS3}
$$
这保留真实 $h,c,K$，与实际 $\mathscr B_{2p-1}+(L/p)\mathscr B_p$ 的相对系数 $L=(2p-1)(p-1)!h^{1-p}A^{1-p}$ 一致。前因子赋值准确 $-2$。$y\in p\mathbb Z_p$ 部分的赋值至少 $p-1$，对所需 $p^4$ 自动消失；当 $s$ 很大时统一取下界 $\min(s,p-1)$。在两个单位方向使用(CS2)的四个真实整矩即可得
$$
        \mathcal D_h\in p^{\min(s,p-1)-2}W\subset p^2W
                    \quad(\text{通常全Sha坏}).                 \tag{CS4}
$$
在 $K\equiv c$ 的充分大素数，还可把两个自然整括号各除一次 $p$。写 $q_v=(\langle v\rangle-1)/p$、$\kappa_x=(1-c/K)/p$、$b=p-1,\ L_0=b!A^{-b},\ \kappa_y=(1+L_0)/p$，则前者为 $q_x+\kappa_x$，后者到模 $p^2$ 为
$$
 \kappa_y+(2+L_0)b q_y
      +p\big((2+L_0)\tbinom b2+b^2\big)q_y^2 .
$$
这是在真实两个角上的混合二次Bockstein及其下一位条件。模 $p$ 所有 $\kappa$ 仍是固定Igusa、Witt和Wilson/Fermat数。尚未证明这一额外整除强迫R1073的完整固定曲率在同一素数消失。

### 130.5. 固定驯层的全剩余类归一自检

令 $C_0=\sum_t\varepsilon_t e_l(T_1,-T_t)$，$d=l\bar l$。$H_U(P)=\Theta_{U,0}(0,lP)$ 在 $T\in E[l]$ 的留数是 $e_l(U,+T)/l$，这可直接平移 $lT\in\Lambda$ 的sigma拟周期得到。故 $\mathcal K(0,lP)$ 在 $T$ 的留数为 $(\mathcal F_+\varepsilon)(T)/l=-C_0\varepsilon_T/l$。$l$ 纯虚使配对对称且 $\mathcal F_+^2g(s)=d g(-s)$；$\varepsilon$ 奇，故 $C_0^2=-d$，上述留数正是 $\bar l\varepsilon_T/C_0$。这里第一参数 $0$ 和 $lP$ 是Kronecker的物理变量。$f$ 与此全和的 $O$ 有限部均为零（$\sum\varepsilon X=0$），相同的所有简单主部遂给
$$
   \mathcal K(0,lP)=\frac{\bar l}{C_0}f(P),
   \qquad \mathcal K(P,0)^{\rm fin}=-f(P).
$$
$\beta$ 固定 $E[l]$，所以 $e_{A_m}(U,T)=e_l(\beta^m U,T)=e_l(U,T)$，$C_m=C_0$。于是(CS1)全部 $r$ 的和在芽上恰为 $(C_m p^m/\bar A_m)\mathcal K(0,A_m P)=\alpha^m f([\alpha^m]P)$。另直接按 $f$ 的真主部或(CO6)原平移求迹也给 $\sum_{r\bmod p^m}f(R_r+P)=\alpha^m f([\alpha^m]P)$。这个检验独立保住了两轴及Gauss的正负号。

### 130.6. 所有精度的主单位矩

有限未分歧底 $F$ 的全范数单位Coleman识别也可直接用D. Loeffler、S. Zerbes，*Iwasawa theory and p-adic L-functions over $\mathbb Z_p^2$-extensions*，arXiv:1108.5954，Theorem 6.9：对任意有限未分歧 $F/\mathbb Q_p$ 及高度一Lubin–Tate形式群，原相容单位系数在第 $j$ 层的取值准确为 $g^{\sigma^{-j}}(v_j)$。Proposition 6.10、Theorem 6.11 的对应有限未分歧约化是对全部 $\sigma$ 取和。此处只需其单条单位Coleman识别与整等变性，保留全部半局部因子。[原文 §§6.4.2–3](https://arxiv.org/pdf/1108.5954)。

(CS2)可在固定同一素数得到精确的低阶对数零。令原指数 $b=Bp^k,d=Dp^k$，$B,D$ 非负整数。§130.3的每个源增广因子都给 $p^{k+1}$，有限层取 $m\ge s(k+1)$；故 $I_{Bp^k,Dp^k}\in p^{s(k+1)}W$。定义
$$
 \Phi(u,v)=\int_{(\mathbb Z_p^\times)^2}
             \exp(u\log\langle x\rangle+v\log\langle y\rangle)\,d\nu .
$$
整测度及主单位对数给 $u,v\in\mathbb Z_p$ 的收敛Taylor展开。沿 $(u,v)=p^k(B,D)$ 让 $k$ 趋无穷，则 $\Phi(tB,tD)$ 的首个非零Taylor次数至少 $s$。令 $B,D$ 取所有非负整数，按每次的齐次多项式系数比较，得
$$
    \int(\log\langle x\rangle)^i(\log\langle y\rangle)^j\,d\nu=0
                    \qquad (i+j<s),                                 \tag{CS5}
$$
其中全积分域仍为两个单位方向。右方是特征零的零。对真实有限球用全加权和、再令深度趋无穷，即计算这一准确零；后续Miller比较仍须保留每一有限层的真实相位。由固定 $l$ 的(CO6)对 $Q=-T$ 作全原和，还有
$$
 \mathcal K(z,w)=-\frac{C_0}{\bar l}\mathcal K(w/\bar l,lz).
$$
几何变量在此为物理 $z,w$；故测度两轴由 $(x,y)\mapsto(ly,x/\bar l)$ 作真正交换并带同一符号 $-C_0/\bar l=\pm1$。

## 131. 原双变量Kh平方整除的有限Miller–Fay读数

沿§130的同一物理格、全分裂普通位、$A_m=l\alpha^m$、$\bar A_m=\bar l\beta^m$、$h,c,C_m,\ell_m,\nu$。用(CS1)及(CS3)作特征零出发点。$\beta$ 的约化是坐标Frobenius，$a=\alpha\bmod p$，$D=\omega^{-1}d$。所有标记均从原同配对取。

### 131.1. 两个球的真椭圆函数值

取 $x_0\bmod p^m$、$y_0\bmod p^n$ 为单位球，$r=-\ell_m^{-1}x_0$、$R=R_r^{(m)}\in E[\alpha^m]$；置 $N=p^n,d=\beta^n$，$Q_j\in E[d]$ 是 $1+t=\zeta_N^j$ 的formal点。令 $v=A_m y_0\bmod N$。$A_m$ 在选定 $p$ 进嵌入是 $\mathbb Z_p$ 单位。取唯一 $S=S_v\in E[\bar d]$，使
$$
 L_v(P)=\Theta_{-S,0}(0,dz(P)),\qquad
 L_v(P+Q_j)=\zeta_N^{jv}L_v(P).
$$
这个选择保留真实第二配对，因格乘子限制在 $E[d]$ 的配对完美。中心 $S\in E[\bar d]$ 使 $L_v$ 对原格周期。由精确条件测度(CS1)和第二变量全部加性Fourier，
$$
 \mathcal M_{mn}(x_0,y_0):=\nu(x\equiv x_0\ (p^m),y\equiv y_0\ (p^n))
   ={\bar A_m\over C_m p^m\alpha^n}\sum_T\varepsilon_T L_v(R-T).       \tag{CT1}
$$
具体地，$\sum_{j\bmod N}\zeta_N^{-jv}f(P+Q_j)$ 与 $d\sum_T\varepsilon_T L_v(P-T)$ 在 $P=T+Q_i$ 的留数都为 $\varepsilon_T\zeta_N^{iv}$。仅有这些简单极，且同具非平凡 $Q_j$ 特征，全纯差为零。第二根单位投影的分母为 $N$，给剩余比例 $d/N=\alpha^{-n}$。这是保两个实际有限Fourier的等式。

### 131.2. 特征零Miller–Fay因子

取 $S'=[d]^{-1}S\in E[\bar d]$，其中 $[d]$ 在此étale核是自同构。$J_{N,S'}(P)=\Theta_{-S',0}(0,z(P))^N$ 是原规范Miller函数，除子 $N([S']-[O])$，$O$ 主系数一。记
$$
 \psi_d(P)=\frac{\sigma(dz(P))}{\sigma(z(P))^N}.
$$
$d\equiv1\pmod2$、$N$ 奇，sigma的所有符号拟周期相消，$\psi_d$ 是偶椭圆函数；它的除子为 $[d]^*[O]-N[O]$，主系数 $d$。在非极处有完整的特征零恒等式
$$
 L_v(P)^N=J_{N,S}([d]P),\qquad
 \frac{L_v(P)}{J_{N,S'}(P)}
     =\frac{\psi_d(P-S')}{\psi_d(P)\psi_d(S')}.                       \tag{CT2}
$$
为第二式可选择复代表 $S=d S'$。中心指数分子分母均为 $\exp(Nz\bar S'/S_\Lambda)$，余下三个sigma商正是所列三项。$\psi_d(-S')=\psi_d(S')$。故(CT2)是原椭圆函数的Fay差，未选任意Miller根。

真étale截面 $S'$ 和 $O$ 在好模型上分离，Miller函数的整个除子在光滑模型上只有这两条水平截面及可能的整条特殊纤维；在 $O$ 的整单位首系数使竖次数为零（也可用两截面相离后在 $O$ 局部取规范方程）。故 $J_{N,S'}$ 的规范约化保除子和首项一。$[d]$ 约化为坐标 $p^n$ 次幂且 $S=[d]S'$，所以 $J_{N,S}\circ[d]\equiv J_{N,S'}^N$。第一式保证 $L_v\equiv J_{N,S'}$。$\psi_d$ 的水平零全约化到 $O$，故在特殊纤维函数域中去掉可能的统一竖次数后为非零常数。第二式的赋值为零，右侧的次数为 $-v(\psi_d)$，故 $v(\psi_d)=0$；约化第二式又得该常数恰为一。下面的商全有整意义。在(CT1)的 $P=R-T$，$T$ 非零驯标记，所有需要的 $P,P-S',S'$ 均避开 $O$ 残盘。

### 131.3. 首位除法函数与真正的Fay Bockstein

设 $V=D^{p-3}x$、$G=DV=D^{p-2}x$，$K_\beta=\zeta(\beta z)-\alpha\zeta(z)$。由原(CL11)的自然Frobenius，$K_\beta\bmod p=G$。记 $k(P)=(\psi_\beta(P)^{-1}-1)/p\bmod p$。因为
$$
 p^{-1}d\log\psi_\beta^{-1}=-\alpha^{-1}K_\beta(P)\omega,
 \qquad dk=-a^{-1}G\omega=-a^{-1}dV ,
$$
$k+a^{-1}V$ 是特殊纤维函数域的 $p$ 次幂。$k$ 仅可在 $O$ 有极，至多 $p-1$ 阶：$\psi_\beta^{-1}$ 的全部极恰是 $E[\beta]\setminus\{O\}$ 共 $p-1$ 个；好模型上减一或除一次竖因子不增加任何水平极。更严格地，可取这些水平极的闭包和为有效Cartier除子 $D_0$，$\psi_\beta^{-1}-1$ 是 $\mathcal O(D_0)$ 的整截面；其一般特殊纤维约化为零，故除以 $p$ 后仍是整截面（基扩到分裂点用整除子下降亦同）。$D_0$ 在特殊纤维的次数是 $p-1$。$V$ 的极至多 $p-1$ 阶。因此该 $p$ 次幂为常数，并有
$$
      k(P)=\gamma-a^{-1}V(P).                                         \tag{CT3}
$$
$\gamma$ 是原实际 $\psi_\beta$ 的单一标量，可在任一固定好驯标记 $T$ 按 $k(T)+a^{-1}V(T)$ 定义。规范主项和除子使 $\psi_\beta$ 定义于原 $K$，所取分裂位给 $\gamma\in\mathbb F_p$。严格复合公式 $\psi_{\beta^n}(P)=\psi_\beta([\beta^{n-1}]P)\psi_{\beta^{n-1}}(P)^p$；后一因子模 $p^2$ 为一。由(CT2–CT3)得到
$$
 \boxed{\quad L_v(P)=J_{N,S'}(P)
 \left[1+p\left\{\gamma-a^{-1}[V(P)+V(S')-V(P-S')]\right\}^{p^{n-1}}\right]
                       \pmod {p^2}.\quad}                             \tag{CT4}
$$
以原整点读取模 $p$ 修正即可，无须选择其第二位。$V(P)+V(S')-V(P-S')$ 三项和来自特征零恒等式(CT2)，故点位和相号全部固定。也可核对其导数，$D^{p-2}m_{S'}(P)=V(P)-V(P-S')$，同一差由真实斜率给出。

### 131.4. 坏时两轴第三位与全公式

写 $b=p-1, L_0=b!A^{-b}, k_x=(1-c/K)/p, k_y=(1+L_0)/p$，$B=(2+L_0)b$、$D_2=(2+L_0)\binom b2+b^2$。在两个单位方向 $q_z=(\langle z\rangle-1)/p$。对每个深度二球 $i$，定义 $Q_i=[q_z\bmod p]$；在其深度三子球 $i'$，置 $q'_{i'}=(q_z-Q_i)/p\bmod p$。这些量用同一Igusa的真实根单位及实际Teich数。记 $A_i=Q_i+k_x$、$B_j=k_y+B Q_j+pD_2Q_j^2$。以 $\mathcal J_{mn}$ 表(CT1)中用 $J_{N,S'}$ 替 $L_v$ 的完整特征零和，以 $\mathcal F_{22}$ 表(CT1)中换成 $J_{p^2,S'}(P)(-a^{-1}[V(P)+V(S')-V(P-S')])^p$ 后的模 $p$ 和（$P=R-T$）。所有这些和保留(CT1)相同的实际 $\bar A_m/(C_mp^m\alpha^n)$ 和完整原 $\varepsilon$ 权。坏时有
$$
\begin{aligned}
0\equiv{}&
  \sum_{i,j\bmod p^2}^{\times} A_i B_j\,\mathcal J_{22}(i,j)\\
 &+p\sum_{i,j\bmod p^2}^{\times}\bar A_i\bar B_j\,\mathcal F_{22}(i,j)\\
 &+p\sum_{i'\bmod p^3,j\bmod p^2}^{\times}q'_{i'}\bar B_j\,\overline{\mathcal J}_{32}(i',j)
 +pB\sum_{i\bmod p^2,j'\bmod p^3}^{\times}\bar A_i q'_{j'}\,\overline{\mathcal J}_{23}(i,j')
 \pmod {p^2}.                                                       \tag{CT5}
\end{aligned}
$$
确实，(CS3)的前因子乘 $p^2$ 为单位，$y$ 非单位的贡献到此精度为零；两个整括号在深度二球分别为 $A_i+p q'_{i'}$、$B_j+pB q'_{j'}$ 模 $p^2$。两者相乘，用(CT1)在各层完整求和，首行按(CT4)取下一位，其余两条进位仅需(CT2)的约化。$p\gamma^p$ 乘 $\sum\bar A_i\bar B_j\overline{\mathcal J}_{22}$ 由相同原条件的模 $p$ 约化为零；因此(CT5)已消去这个真正的统一标量，所有依赖 $S'$ 的项仍在。两条进位分开用深度 $(3,2)$、$(2,3)$ 的原标记，不在 $m=n=2$ 人为弃去。实际 $\mathcal J_{22}$ 的进位也仍留在首行。

(CT5)是原坏类对完整Miller值和显式Fay Bockstein的必要条件。由此到原固定曲率 $\mathcal N'_p$ 的强迫消失尚未证明。
