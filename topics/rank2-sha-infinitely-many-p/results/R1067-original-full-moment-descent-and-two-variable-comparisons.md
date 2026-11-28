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

## 132. 原Miller全位、固定Fay张量与真实加法降层

沿§§130–131的同一原测度、物理格、完整标记和两个实际配对；所有未分歧值在同一个选定p进嵌入。以下同时固定共同Miller标量和相对项，保留完整原加权和。

### 132.1. 有限原驯标记的精确对数与整个矩形的Fay张量

取固定 $m_0=102$，任一非零 $m_0$ 挠标记 $T$，用原物理代表 $t$。记 $r_{m_0}(z)=\sigma(m_0z)/\sigma(z)^{m_0^2}$，
$$
 c_t=e^{-|t|^2/(2S_\Lambda)}\sigma(t),\qquad
 H_T=\left(\frac{m_0}{(D r_{m_0})(T)}\right)^2.
$$
在 $m_0 t\in\Lambda$ 取首导数，sigma的准周期给 $c_t^{m_0^2}=\epsilon_\Lambda(m_0 t)m_0/(Dr_{m_0})(T)$，故 $c_t^{2m_0^2}=H_T$。换代表 $t+\lambda$ 时，$c_{t+\lambda}/c_t=\epsilon_\Lambda(\lambda)\exp((\bar\lambda t-\lambda\bar t)/(2S_\Lambda))$ 阶整除 $2m_0$。$\beta^nT=T$ 对原驯标记成立，因此
$$
 \psi_{\beta^n}(T)^{-2m_0^2}=H_T^{p^n-1},\qquad
 \lim_{n\to\infty}\log_p \psi_{\beta^n}(T)^{-1}
           =-\frac{\log_p H_T}{2m_0^2}.                               \tag{CU1}
$$
所有素数除去固定有限集后，$H_T$ 为此位单位。令 $R_+=(0,1)$。$(CT3)$ 的确切固定驯点读数为
$$
 V(T)-V(R_+)=-\frac a{2m_0^2}\,
       \frac{(H_T/H_{R_+})^{p-1}-1}{p}\pmod p .
$$
由 $G=-y\sum_{i<n_0}\binom{-1/2}i x^{(p-1)/2-1-3i}$、$DV=G$，左侧也准确是 $\sum_{i<n_0}\binom{-1/2}i x_T^{(p-1)/2-3i}/(6i+1)$，其中 $n_0=(p-1)/6$。固定参数中的对数和Fermat商是两种不同精度的真实量。

(CT1)还可逐矩形收成一个完整固定张量。选取任一固定原驯标记 $T_0$，令 $H_{-T}^{\rm Kr}(U)=\Theta_{-T,0}(0,lU)$，$F_T(U)=H_{-T}^{\rm Kr}(U)/H_{-T_0}^{\rm Kr}(U)$。这是固定椭圆函数，$F_T(O)=1$。在原 $p$ 挠群上唯一取 $R=lU,S'=lV$。对每个 $T$ 有特征零等式
$$
 \frac{L_v(R-T)}{L_v(R-T_0)}
     =\frac{F_T([d](U-V))}{F_T([d]U)},\qquad
 \frac{J_{N,S'}(R-T)}{J_{N,S'}(R-T_0)}
     =\left(\frac{F_T(U-V)}{F_T(U)}\right)^N.                        \tag{CU2}
$$
为第一式，先在一般的 $R$ 除 $L_v(R)$，写 $dT=T+\lambda_T$。平移两个sigma的商后与 $H_{-T}^{\rm Kr}$ 相比，唯一余相为
$\exp((\overline{dT}S-dT\bar S)/S_\Lambda)=\exp(N(S'\bar T-T\bar S')/S_\Lambda)$。$NV\in\Lambda,\bar l T\in\Lambda$，由格对偶此相准确为一。对 $T_0$ 再除得式；第二式直接用 $J=\Theta^N$ 同算。两边是固定商的椭圆函数恒等，故延拓到 $R=S'$ 也成立，$F_T(O)=1$ 避免单独除 $J_{N,S'}(S')=0$。任意原标记 $R-T$ 和 $R-T_0$ 皆远离Miller的零极约化盘；各比值为单位。

于是每个矩形的 $\varepsilon$ 全和准确等于同一个 $L_v(R-T_0)$（在 $J$ 时为 $J_{N,S'}(R-T_0)$）乘固定有理张量
$$
    \mathcal T(A,B)=\sum_T\varepsilon_T\,\frac{F_T(A-B)}{F_T(A)}
$$
在 $(A,B)=([d]U,[d]V)$ 的值；$J$ 版本对每个比值先作 $N$ 次幂，不能对整个原和作幂。由于单位 $w^{p^n}\equiv[\bar w^{p^n}]\bmod p^{n+1}$，$J$ 版本在精度 $p^{n+1}$ 的全部驯相对项由Teich值确定，仍有统一的原 $J_{N,S'}(R-T_0)$ 首因子。$\mathcal T(A,O)=0$，但在原矩形中 $V$ 为primitive；不作零轴替换。

在 $m=n$，$e_{A_m}(Q_j,R_r)=e_{\alpha^m}(Q_j,lR_r)$，而 $L_v(P+Q_j)/L_v(P)=e_{\alpha^m}(Q_j,S_v)$。数值 $v=A_my_0\bmod p^m$ 用formal嵌入；此同一有理整标量在étale核上等于 $[\bar A_m]y_0$。故真实双离散坐标为 $R=-[x_0/\ell_m]R_m'$、$S'=N(l)[y_0/\ell_m]R_m'$。交换两个单位轴时，在两原核坐标中对应 $(R,S')\mapsto(-S'/\bar l,-lR)$。式(CU1)给固定驯点对数；全原log矩(CS5)的(CT1)、(CU2)尚保留primitive的 $R,S'$ 及原标量，未证明它们的完整总和化为仅(CU1)的线性式。

### 132.2. 共同Miller标量的所有位

在 (CU2) 中连共同 $J$ 的Witt位也能直接确定。令 $P=R-T$，在同一étale加驯的有限挠子群中取 $P'=[\beta^n]^{-1}P$。函数 $G_{S'}(Z)=\Theta_{-S',0}(0,\beta^nz(Z))$ 有除子 $[\beta^n]^*([S']-[O])$、$O$ 首项 $(\beta^nz)^{-1}$。这两样惟一确定椭圆函数，故定义于包含 $S'$ 的未分歧系数域。$G_{S'}(P')^{p^n}=J_{p^n,S'}(P)$；后者在此为单位，前者因而是未分歧单位。特别
$$
   J_{p^n,S'}(P)\equiv [\overline{J_{p^n,S'}(P)}]\pmod{p^{n+1}} .     \tag{CU3}
$$
(CT5)第一行的Miller值可逐 $T$ 直接取上述Teich值，标量的未知Witt位已消。各实际Teich值以及它们加权相加产生的进位仍在。

对任何非零未分歧étale加驯挠标记 $U$，令
$$
 g_p(U)=\lim_{j\to\infty,\,[\beta^j]U=U}\psi_{\beta^j}(U).
$$
$\psi_{\beta^j}(U)\equiv1\bmod p$；$\beta$ 在 $U$ 所在有限群是置换。在 $j\ge k$ 且返到 $U$ 的指标上，严格复合公式给 $\psi_{\beta^j}(U)\equiv\psi_{\beta^k}([\beta^{-k}]U)\bmod p^{k+1}$。故极限存在于 $1+pW$。用 $j+n$ 的两种复合再取极限，有
$$
  \psi_{\beta^n}(U)=g_p([\beta^n]U)/g_p(U)^{p^n}.
$$
取任一消去 $U$ 的整数 $M_U$；(CU1)的准周期论证无需 $M_U$ 素于 $p$。用 $j$ 返回 $U$，在特征零的 $p$ 进域中取对数再让 $j\to\infty$，得 $\log_p g_p(U)=\log_p c_u$，其中原 $c_u^{2M_U^2}= (M_U/(Dr_{M_U})(U))^2$；$c_u$ 是代数数。当 $U$ 在上述étale挠群且非零，$c_u$ 是 $p$ 单位，这也可由 $\psi_{\beta^j}(U)^{2M_U^2}=c_u^{2M_U^2(1-p^j)}$ 直接判定。换代表的有限相位对对数为零。没有在模 $p^k$ 下约掉 $M_U^2$。

$Z,S$ 为上述挠点、$Z,S,Z-S\ne O$ 时，规范sigma的真中心指数给
$$
 \Theta_{-S,0}(0,Z)=
      -\frac{c_{Z-S}}{c_Zc_S}\,
           \exp\left(\frac{Z\bar S-\bar Z S}{2S_\Lambda}\right).
$$
复指数在挠点为根单位。于是挠源的完整未分歧单位 $L_v(P)$ 和 $J_{N,S'}(P)$ 满足
$$
 \begin{split}
 L_v(P)&=[\bar J_{N,S'}(P)]\,
       \frac{g_p([d]P-S)}{g_p([d]P)g_p(S)},\\
 J_{N,S'}(P)&=[\bar J_{N,S'}(P)]\,
       \left(\frac{g_p(P-S')}{g_p(P)g_p(S')}\right)^{p^n}.
 \end{split}                                                          \tag{CU4}
$$
两者各自由其 $p$ 进对数和真实模 $p$ 值唯一确定，从而没有剩余的 $p$ 幂相位。(CU4)适用于(CT1)内所有 $P=R-T$；例如 $R=S'$ 时 $P-S'=-T\ne O$。因此中央对数矩(CS5)的有限读者中，全部原标记权、单个Miller标量的所有Witt位与实际Teich进位均有规范函数表达。固定对数 $L_{X,p}:=\sum_T\varepsilon_TX_T\log_pH_T$ 同样使用 $g_p(T)$，但中央读者此时仍在 $dR-T-S,dR-T,S$ 各移动点取值。

另可将原两条中央log角严格由纯代数除法jet读取。若 $R=rR'_m$ 是primitive，$D\log\psi_{\alpha^m}=\alpha^mK_{\alpha^m}$ 在 $R+z$ 的常项为 $-p^mX_R$，也为 $(D^2\psi_{\alpha^m})(R)/(2D\psi_{\alpha^m}(R))$。对于任一 $r$ 可用素于 $p$ 的有理整代表，$X_{rR'}=rX_{R'}+K_r(R')$，$K_r$ 在此整（$r$ 素于 $p$、$R'$ 的约化仍有 $p^m$ 阶）。所以 $p^mX_R/(p^mX_{R'_m})\equiv r\bmod p^m$，此处 $p^mX_{R'_m}$ 为单位。该单位性也由简单极处 $[\alpha^m]$ 的形式群与特殊纤维的自然真图给出；可直接用条件测度(CS1)与 $F_2$ 的相同条件式：取在某一primitive剩余点 $f(R)\bmod p\ne0$，比较同一球 $\int x\,d\nu\equiv x_0\int1\,d\nu\bmod p^m$，而 $U_2(R,X_R)/2=X_R f(R)+U_2(R,0)/2$，即得 $\bar A_m h X_R\equiv x_0\bmod p^m$；点的存在由固定有理函数的零点数有界、$p$ 充分大得。乘法传播至所有primitive点。于是归一除法jet比值的 $p$ 进对数在模 $p^m$ 正是 $\log\langle r\rangle$，两轴同理，不需把 $x/y$ 误读成中心导数。

### 132.3. 将原Teich振幅及每个加法球的降层一起固定

在纯étale群 $U\in E[\alpha^\infty]\setminus\{O\}$，取 $N=p^k$ 消 $U$ 和复代表 $u$，记 $e(\lambda)$ 是原sigma格half-character。定义
$$
 s(U)=\left[e(Nu)\,\bar c_u\right]g_p(U).
$$
这与代表及消去幂无关。事实上 $c_{u+\lambda}/c_u=e(\lambda)\exp((\bar\lambda u-\lambda\bar u)/(2S_\Lambda))$，在 $p$ 剩余域中相位为 $(-1)^{E(\lambda,Nu)}$，因为 $N$ 是奇 $p$ 幂，$E$ 是原格的整数交替配对。$e(Nu+N\lambda)=e(Nu)e(\lambda)(-1)^{E(\lambda,Nu)}$ 抵消这两项，且 $e(pNu)=e(Nu)$。$s(-U)=-s(U)$、$s(\beta U)$ 的Teich位为 $s(U)$ 的Teich位的 $p$ 次幂。原(CU4)的 $g_p$ 保留全部principal位。在非零 $X,Y,X-Y$ 的纯étale点，比较规范theta的对数及其约化得到
$$
 \Theta_{-Y,0}(0,X)=-\frac{s(X-Y)}{s(X)s(Y)}
$$
其中左侧以使其值在未分歧域的共同纯étale相位规范解释，或先取 $\Theta_{-Y,0}(0,dP)$ 的完整椭圆函数值 $X=dP$ 再使用。准确地，(CU4)给全部principal位；mod $p$ 的相位是 $(-1)^{E(NX,NY)}$（两点用同一 $N$），正等于 $e(N(X-Y))/(e(NX)e(NY))$。因此在(CT1)的实际未分歧点值不遗留任何未知相位。

对固定 $T$ 置 $v_T(U)=s(U)H^{\rm Kr}_{-T}(U/l)$ ($U\ne O$)，$v_T(O)=1$，其中纯étale群上可除 $l$。所有这些值均非零、$p$ 整单位。在整个原矩形中有
$$
          L_v(R-T)=-\frac{v_T([d]R-S)}{v_T([d]R)s(S)}.                \tag{CU5}
$$
当 $[d]R\ne O,S$，由前式与(CU2)证明中的未归一交叉比直接得到。当 $R=O$，有 $L_v(-T)=H_{-T}^{\rm Kr}(-S/l)$，与 $s(-S)=-s(S)$ 相合。当 $[d]R=S$，在同一sigma关系中消去 $c_0$ 的零与 $H_{-T}^{\rm Kr}$ 的极，两首系数为一；或将 $L_v(R-T)H_{-T}^{\rm Kr}(S/l)$ 的原sigma乘积直接展开（$dT=T+\lambda$ 的相位仍与(CU2)相同），得 $-1/s(S)^2$。这排除了对角上的未定常数。

保 $S\in E[\alpha^n]$、$d=\beta^n$ 固定，任取 $j\ge0$。记 $L_{S,d}(P)=\Theta_{-S,0}(0,dP)$，完整的加法迹为
$$
  \sum_{V\in E[\alpha^j]}L_{S,d}(P+V)
    =\alpha^j L_{[\beta^{-j}]S,d}([\alpha^j]P).                      \tag{CU6}
$$
两边所有极是 $[d\alpha^j]^{-1}(O)$，各仅简单。$O$ 的留数为 $1/d$。$E[\alpha^j]$ 平移不变，formal $E[d]$ 平移按同一非平凡特征作用：配对核中 $[\alpha^j]$ 的对偶为 $[\beta^j]$。故全部极的留数一致，正则差为常数，而非平凡formal特征使其为零。任一离散 $r$ 球即为相应核的陪集，故(CU6)对带完整常数权的每个球都精确降层。在 $P=-T$ 时是 $\alpha^j H_{-T}^{\rm Kr}(-[\beta^{-j}]S/l)$。含 $\log\langle r\rangle$ 的精确中央矩仍带每一级principal非零陪集的真实贡献。

## 133. 固定射线对数的非零证书及其在原heat中的精确位置

沿原普通 $E_1$、$l=34\sqrt{-3}$、$p=\alpha\beta$ 的规范，不动原 $E_{17}$ 的六次运输。令 $M=102$、$r_M=\sigma(Mz)/\sigma(z)^{M^2}$，
$$
 H_T=(M/(Dr_M)(T))^2,\qquad w_T=\varepsilon_T X_T,\qquad
  L_{X,p}=\sum_{T\ {
m primitive}}w_T\log_p H_T .
$$
全部 $w_T,H_T$ 是同一固定模型的代数数，原中央零给 $\sum w_T=0$。$w$ 为偶，$H_{-T}=H_T$。(CU1)已给原规范 $c_T$ 的无歧义 $H_T=c_T^{2M^2}$ 及 $\psi_{\beta^n}(T)^{-2M^2}=H_T^{p^n-1}$。以下给 $L_{X,p}$ 的非零，而其是否是原坏必须消失的二阶jet仍待比较。

### 133.1. 原射线组和本原字符分量

$\mathcal O_K$ 类数一，$l$ 的三个素因子是 $2,\delta=\sqrt{-3},17$。$G=(\mathcal O_K/l)^\times/\mu_6\simeq\mathbb F_{289}^\times$：$\mu_6$ 在 $\mathbb F_4^\times\times\mathbb F_3^\times$ 上为同构。$w_{uT}=w_T$，因 $\varepsilon(u)=u,X_{uT}=u^{-1}X_T$。$H_{uT}=H_T$ 来自 $\sigma(uz)=u\sigma(z)$ 及 $6\mid2M^2$。因此可在 $G$ 上用唯一代表 $T=T_s+P$，其中 $T_s$ 是原基点的固定primitive $E[2\delta]$ 分量，$P\in E[17]\setminus\{O\}$；全部原和是该和的六倍。原CM互反在primitive标记上的作用按射线理想乘法给出，可能的曲线模型扭曲单位对 $H_T$ 平凡。因此 $[g]\mapsto [H_{gT_*}]$ 是从 $\mathbb Q[G]$ 到（原射线域的乘法群张 $\mathbb Q$）的 $G$ 等变线性映射；若用逆Artin约定，同时取逆，以下所有本原性不变。也可用标准Weber函数：$H_T$ 是 $K$ 上的 $\mu_6$ 不变的有理函数在原射线标记处的值。

$\varepsilon$ 的17处局部字符在 $\mu_6\subset\mathbb F_{289}^\times$ 上为一，因为其阶整除六，$288/6=48$ 是六的倍数。故 $w(T_s+P)$ 的 $P\mapsto uP$ 的权 $-1$ Fourier投影，至 $P$ 共同非零因子，准确是
$$
     \sum_{u\in\mu_6} u^{-1} X_{T_s+uP}.
$$
由真实横截面与群律，$X_{T_s+uP}=X_{T_s}+u^{-1}X_P+m(uP,T_s)$，其中 $m$ 是规范zeta加法斜率。前两个项全消，因为 $\sum u^{-1}=\sum u^{-2}=0$。余下是底椭圆函数，在六个各异的 $-u^{-1}T_s$ 都有实际非零简单极；$T_s$ 的单位稳定子平凡。斜率在 $O$ 的全部主部由 $\sum u^{-2}=0$ 消去。故此函数次数六，不能在 $288$ 个不同的 $P$ 全零。于是 $w$ 在 $G$ 上有某字符 $\chi$ 的非零Fourier分量，其对于 $\mu_6\subset\mathbb F_{289}^\times$ 的限制是本原六次。在原乘积群中 $\chi$ 的 $2$、$\delta$ 分量分别非平凡（阶三及二），$17$ 分量亦非平凡，故 $\chi$ 的准确导子为 $l$。$\chi^{-1}$ 同样本原。

### 133.2. 本原极限和、乘性关系和p进非零

Bannai–Furusho–Kobayashi，*p-adic Eisenstein–Kronecker series for CM elliptic curves and the Kronecker limit formulas*，Nagoya Math. J. 219 (2015), 269–302，作者全文Theorem 1.1(ii)及§2证明：对 $t\ne0$，$S_\Lambda K_0^*(0,t,1)=-2\log|c_t|$ 加仅依赖格的常数。等谐格的reduced theta即此 $\sigma$。[原定理及证明](https://arxiv.org/pdf/0807.4007)。

对任何上述本原射线字符 $\chi$，在 $\Re(s)>1$ 将 $K_0^*(0,t,s)=\sum_{\lambda\ne0}\langle\lambda,t\rangle|\lambda|^{-2s}$ 作 $t$ 的完整本原加权有限和。取原 $T_*$ 及 $\Lambda=\Omega\mathcal O_K$，加性配对对 $\mathcal O_K/l$ 完美（单位及可能共轭仅重编标签）。非primitive频率为零，primitive频率给非零有限Gauss和乘 $\chi^{-1}$ 或其共轭。剩余格和即固定非零格尺度、六次单位数倍及该本原Gauss和乘相应有限阶Hecke $L(s,\chi')$。$\chi'$ 仍非平凡且原始。其 $L(1,\chi')\ne0$ 也可直接用射线类域的Dedekind zeta分解：两端在1的单极及所有非平凡因子在1全纯，故无一因子可零。延拓到1，$\chi$ 杀格常数，得到 $\sum_g\chi(g)\log|H_{gT_*}|\ne0$。因此每个本原字符线在上述乘法群表示中的像均非零。$w$ 已有一个这样的非零分量，故 $\sum_g w_g[H_{gT_*}]$ 在乘法群张 $\overline{\mathbb Q}$ 中非零。此处用所有本原线同时非零，故不依赖傅里叶取逆约定。

除掉固定有限个素数，使所有 $H_T$ 在所选 $p$ 位为单位。对有限生成的 $H_T$ 乘法群，$\log_p$ 的有理核等于乘法扭子，因在局部单位中对数核是根单位。取这些单位的适当共同幂进入小圆盘，再在其对数的 $\mathbb Q$ 张成中取基。A. Brumer, *On the units of algebraic number fields*, Mathematika 14 (1967), 121–124, Theorem 1，使该基仍 $\overline{\mathbb Q}$ 线性无关。[Brumer原论文](https://doi.org/10.1112/S0025579300003703)。因此非零乘性张量给
$$
                    L_{X,p}\ne0.                                      \tag{CV1}
$$
不需要这些数逐个独立。未将其模 $p$ 归一Fermat商断言非零。

### 133.3. 原热函数的精确负一次矩

在 $O$ 盘定义 $B_w(P)=\frac12\sum_Tw_T\log_p(1-x_T/x(P))$；实际 $\sum w=0$ 使它等于 $\frac12\sum_Tw_T\log_p(x(P)-x_T)$，首值 $B_w(O)=0$。$w$ 偶，所以 $\pm T$ 斜率相加或直接微分给
$$
 dB_w=f_w\omega,\qquad
 f_w=U_{1,\varepsilon X}=Z f_\varepsilon-\tfrac12 U_2.          \tag{CV2}
$$
最后的等式在 $E^\natural$ 全局成立。两边独立于竖坐标，$T$ 处留数同为 $\varepsilon_T X_T$，$O$ 图的 $Z f_\varepsilon$ 正则，$U_2$ 也正则。全纯差是常数，$\mu_6$ 权 $-1$ 消去。实际水平芽中 $Z=\zeta(z)$。

真实函数范数恰为
$$
 \prod_{Q\in E[\beta]}(x(P+Q)-x_T)
       =\psi_\beta(T)^2\{x([\beta]P)-x_T\}.                             \tag{CV3}
$$
因为 $[\beta]T=T$，两边除子相同；在 $O$ 比首系数，右边所需归一是 $\beta^2\prod_{Q\ne O}(x_Q-x_T)$。而 $\psi_\beta(P)=\beta\prod_{Q\ne O\,/\pm}(x(P)-x_Q)$，平方即此数。对(CV3)取半个 $w$ 对数和并到 $O$，借(CU1)得
$$
 \sum_{Q\in E[\beta]}B_w(Q)=\sum_T w_T\log_p\psi_\beta(T)
            =\frac{1-p}{2M^2}L_{X,p}.                                  \tag{CV4}
$$
公式对实际formal点取值，无边界对数误用。写 $D_X=(1+t)\partial_t$、$D_XB_w=h f_w$，$\mu_{f_w}$ 是真 $f_w$ 芽的整Amice测度。$1-\frac1p\sum_{\zeta^p=1}\tau_\zeta$ 是 $y$ 单位支撑投影。将它用在 $B_w$，导数为相同投影的 $h f_w$，而在单位支撑除以 $y$ 唯一；更严格地，该解析投影与任意积分常数的差是常数，再施此幂等算子将常数杀掉。故在 $t=0$，
$$
 h\int_{\mathbb Z_p^\times}\frac{d\mu_{f_w}(y)}{y}
    =B_w(O)-\frac1p\sum_{Q\in E[\beta]}B_w(Q)
    =\frac{p-1}{2M^2 p}L_{X,p}\ne0.                                   \tag{CV5}
$$
原坏时的准确零是两主单位方向的总次数 $<s$ 的对数矩。式(CV2)使(CV5)准确包含原 $\zeta f_\varepsilon$ 与 $U_2/2$ 两项；固定 $l$ 的(CO6)使后者的读者具有 $x/y$ 角。尚未证明其完整差是原 $a_2$，或坏时应零。

此位 $v_p(\beta)=1,v_p(\alpha)=0$，真 $E[\beta]$ 是该Igusa坐标的formal核。$\mu_{f_w}$ 是物理 $O$ 盘 $z=h\log(1+t)$ 的原芽测度。对固定 $l$ 的(CO6)在 $w$ 取一次、保 $z$，给 $U_2(P,\zeta(P))/2=(C_0/\bar l^2)\partial_1\mathcal K(0,lP)$。因而
$$
 h\int_{Y\in\mathbb Z_p^\times}Y^{-1}\,d\mu_{U_2/2}(Y)
 =\frac{C_0}{l\bar l^2}
   \int_{x\in\mathbb Z_p,\ y\in\mathbb Z_p^\times}\frac{x}{y}\,d\nu(x,y).
$$
$x$ 未删非单位球。Brumer原论文第1页的定理文本亦见[出版社原页影像](https://londmathsoc.onlinelibrary.wiley.com/cms/asset/857d90b1-6c49-42c0-bb47-f02689adbfe3/s0025579300003703.fp.png)。

### 133.4. 固定Kronecker反射的全量核证

令 $F(y)=1_{p\nmid y}/y$，$H(x)$ 是 $\sum_{j=1}^xF(j)$ 从非负整数到 $\mathbb Z_p$ 的连续延拓（也可直接按Mahler和算子定义），$A_\sigma=D_X\log(\sigma(h\log(1+t))/(ht))$ 的整Amice测度记 $\lambda_\sigma$。由 $h\zeta=(1+t)/t+A_\sigma$，有
$$
 W(x)=H(x)+\int (F(z+x)-F(z))\,d\lambda_\sigma(z),\qquad
 h\int F\,d\mu_{\zeta f}=\int W(x)\,d\mu_f(x).
$$
先对整 $x$ 展开 $((1+t)^x-1)(1+t)/t$ 作有限等比和，继而按连续性；$f(O)=0$ 用于去常数。$W(ux)=W(x)$ 对 $u\in\mu_6$ 源于 $\zeta(uP)=u^{-1}\zeta(P)$ 和 $F(uY)=u^{-1}F(Y)$。所以(CV5)的整个原核也等于 $C_0/\bar l$ 乘 $\int[W(ly)-xF(y)/(l\bar l)]d\nu$。

固定两变量theta本身的微分反射，准确为
$$
 \partial_1\mathcal K(0,w)=\partial_2\mathcal K(0,w)+\zeta(w)\mathcal K(0,w)
             -\sum_U\varepsilon_U X_U\Theta_{U,0}(0,w).
$$
代 $w=lP$、$\mathcal K(0,lP)=\bar l f(P)/C_0$ 及(CV2)，得
$$
  f_w=-K_l f/\bar l-Df/(l\bar l)
                       +(C_0/\bar l^2)\sum_U\varepsilon_U X_UH_U^{\rm Kr}(P).
$$
写 $b=\varepsilon*X$，$X_O=0$ 为有限部。由各原 $T$ 的主部，$K_l f+Df/l=f_b/l-\bar l f_w$；二次极由 $Df/l$ 抵消，全部简单留数是 $b(T)/l-\bar l w_T$（包括非primitive $T$），奇性杀全纯常数。最后一项的全部留数在 $T$ 为 $(\mathcal F_+w)(T)/l$，而 $\mathcal F_+ b=-C_0\bar l w$、$C_0^2=-l\bar l$、$w$ 偶。故完整反射恰消去 $b$ 项，并返回同一个 $f_w$ 与(CV5)。没有由该反射产生一条独立的中央零式。
