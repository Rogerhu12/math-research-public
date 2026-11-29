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

## 134. 原δ秩零参考、真正Hilbert横向商及两个当地坐标

沿 R1067 §§72、74、78、98、99、105、112.5。取 p>211 在 K=Q(√−3) 惰性，使用原 E17 到 E1 的当地 Betti/Tate 比较时取 (17/p)=1。Φ=K_p，O=O_Φ，E1:y²=x³+1，ω_E=dx/(2y)，R=(0,1)，S₀=(−1,0)，B=S₀+R=(2,−3)。ω 为原三次单位，δ=1+2ω，f₁=2δ，f=34δ，c=103。单位和在乘法群的外部 O 张量中用加法记号。π=−p；选择原相容 Q_j，连同其 Weil 配对一同固定。

### 134.1. 原 E[2δ] 的十二个标记

实际只用十二点 S∈E₁[2δ]，包括 O。取 h=(y−1)/(y+1)，H_{S,j}=h(S+Q_j)。div h=3[R]−3[−R]，dlog h=6ω_E/x，[−p]R=R。由除子和 O 处归一有 [−p]_*h=h：核中非零点 ±A 的值互逆，h(O)=1；故各 H_S 真范数相容。h([u]P)=h(P)^{u³}。平移公式为 h(P+R)=−2/(y−1)、h(P−R)=(y+1)/2，三项与 h(P) 的乘积为 −1。记 Δ=μ_{p²−1}，ϑ=τ 或 τ^p，e_ϑ=|Δ|⁻¹Σ_dϑ(d)⁻¹[d]，则

    e_ϑ H_{uS}=u³ ϑ(u)⁻¹ e_ϑ H_S,
    e_ϑ H_O=e_ϑ H_R=e_ϑ H_{−R}=0,
    e_ϑ H_{S+R}=e_ϑ H_{S−R}=−e_ϑ H_S/2   (S∈E[2]非零)。

第一式来自 H_{uS}([u]P)=H_S(P)^{u³}。中式因三次单位稳定 S，等式两侧系数不同。末式因 u=−1 同时交换 S±R、两系数商为 1，且 e_ϑ 杀掉固定常数。三个非零二阶点为同一 μ₃ 轨。Dlog h(S₀+P)|_{P=O}=−6，在真 e_τ 上仍为该值；先在各真单位上作微分，再外部共轭，给实际 e_{τ^p} 互补嵌入的相同非零。两种实际列各只有一个范数相容生成元。

每个 H_{S,j} 在 K_j^0=K(E₁[p^j]) 的 v∤p 为单位。对 v∤6p 用良约化及素 v 的 p^j 阶 Q_j 与固定阶除子不会相遇；更完整地，在 v|6 先有限延拓取得好约化，Q_j 的约化仍有精确 p^j 阶，而所有 S±R 的约化阶除 6。h 在光滑模型除子的纵向常数是零：良约化特殊纤维不可约，反演保持该纤维，h(−P)=h(P)⁻¹ 迫使两倍纵向系数为零。限制回原域保单位性。K_j^0/K 的全 Galois 像包含实际全 Lubin–Tate 惯性 (O/p^j)^×，故只有一个 p 位。Hilbert 全域互反及 v∤p 的单位–单位 tame 符号恒 1 给任意两个此类 H 的任意 Galois 平移在唯一 p 位的 Hilbert 符号均为 1。外部投影照样成立。

### 134.2. 原 §78 整个参考算子与相位

令 e_+=(1/6)Σ_{u∈μ₆}u⁻¹[u]^*。div h(S₀+P)=3[B]−3[−B]，故 div(e_+h(S₀+P))=Σ_a a[aB]。有 (O_K/f₁)^×=μ₆，ε₁(u)=u；写原 Betti 标记 T₁=[u₀]B，T_t=[t]T₁。所有单位 mod f₁ 唯一，且 [−p]≡1 mod f₁。原(AN2)的 Θ_c 有除子 12(c²−[c]^*)[O]；把全部 Θ_c(T_t+P) 乘 t 权相加，标记在 −T_t。换元 a=−tu₀，使用 c≡1 mod f₁，取得

    r_j⁰=−12 u₀⁻¹(c²−[c]^*) e_τ H_{S₀,j}.

差为与 P 无关的常数，被 e_τ 消去。e_τ e_+=e_τ，不能把整体 [c]^* 预先改标量。真 CW₁ 在 [c]^* 上取值 c。由 (AP2) 的直接 O 处导数及原 §78 的 L(E₁,1)/ϖ=(1−ω)/6 得 CW₁(r⁰)=72f₁(c²−c)(1−ω)/6。与 −6 比较，u₀⁻¹=f₁(1−ω)/6=1+ω=−ω²，u₀=−ω。于是完整算子为 12ω²(c²−[c]^*)。按原 T⁻¹ 扭后即 12ω²(c²−c[g_c])，c²−c 为本位单位。其 signed 特化是原 (r⁰)^ac=72f₁(c²−c)ξ₁。原 r_{17}^ac=(f/f₁) A_p(V)(r⁰)^ac，且 A_p(V)∈V²O[[V]]。使用整 M_θ 代 r_{17} 依(BT5)同时保留原单位算子及其对应嵌入，若用 §72 的 d_j 则还保(AN5)的 H，三者只差已明的整单位。

### 134.3. 原当地投影及完整 Hilbert 两因子

G_j=(1+pO)/(1+p^j O)，G=Γ_c×Γ_a，U=γ_c−1，V=γ_a−1，I=(U,V)。κ(g)∈1+pO 为原 Tate 标量，κbar(g) 为其系数共轭。Φ_j=Φ(E₁[p^j])。原全射线完成 F_{j,v} 含 Φ_j，[F_{j,v}:Φ_j]|288；把(BT5)全驯式在 F_{j,v} 限制，所有 M([w]Q_j) 已在 Φ_j，两个方向同时 corestrict 后消去这个 p 单位。并用 ε(p)^j、M(−P)=M(P)⁻¹ 与 Q_j 原 π 相容选择。等式于是对真实 Φ_j 的当地模成立。对 Δ 的投影只付 |Δ| 单位。§112.5(CB8)在此惰性 Φ 证明 P=H¹_Iw,loc 是 Λ₂=O[[G]] 自由秩二，交换有限系数基变换。原全域(BU1)只给系数截断像零；由此在坏 p 当地确有 x∈I³P，其中 x 为原已扭 Robert 类，也可同步乘上述可逆平滑。直接核验可在(BU3)中对原一次、混合两行与下列同一 y_j 分别配对，两行各为零，无须加强全域模。

写 x_j∈e_τ 为原真实单位代表，y_j=e_{τ^p} H_{S₀,j}。对单位的 Hilbert 符号以 ζ_{p^j}=e_{p^j}(Q_j,[ω]Q_j) 记录指数 b_{j,k}∈Z/p^k（用相容 ζ_{p^k}），再把 O 外系数按双线性延拓。定义

    P_j(x,y)=Σ_{g∈G_j}κ(g)⁻¹ b_{j,j}(g x_j,y_j)[g]⁻¹ mod p^j。

Gal(Φ_j/Φ) 在 ζ 上作用 N=κκbar。双线性及 b(gu,gv)=N(g)b(u,v) 给 P(a^tw x,b^tw y)=[a][b]⁻¹P(x,y)，其中第一和第二扭分别是 κ(a)⁻¹ a 和 κbar(b)⁻¹ b。过层时，先把指数降模，再沿一条纤维对 h 求和，κ(h)=1 mod p^j，由 Hilbert 的 norm/restriction 投影公式把一个 norm 移至另一因子；余下第二个 norm 正是 y_j。得到 P∈Λ₂ 的相容全和。模 p^k 读权取 j=k+1，避免把坐标 z_i mod p^{j−1} 当 mod p^j。第一边原平滑 c²−c[g_c]，若 y 也转回原参考平滑，对边为 c²−c[g_c]⁻¹；两者不能同向。

Vostokov, *Explicit formulas for the Hilbert symbol*, Invitation to Higher Local Fields, Part I, §§8.1.1, 8.3，印刷页 81–82、85–86，尤其 p.86 的 θ_i 公式。对每个实际标量 A,B 取原 Witt/Laurent 提升，以 s_j 作统一元。φ 是物理未分歧系数算术 Frobenius 和 X↦X^p 的合成，L(A)=p⁻¹ log(A^p/A^φ)。取原文 Hilbert 取向，指数为

    Tr_{W(k₀)/Zp} res_X { L(B)dlog A − p⁻¹ L(A)dlog(B^φ) } /(ζ̃_{p^k}(X)^{p^k}−1) mod p^k。

此处 ζ̃(X) 是在 X=s_j 代表真 ζ 的提升，不是常数 ζ。取 Vostokov 的高局部 Laurent 环的留数。先计算实际 A=M_θ([g]P(X))（或原各真 Θ 贡献）及 B=h(S₀+P(X)) 的标量式，再作完整 e 角、G 置换及外部系数张量。外系数不能当物理 φ 提前共轭，分子两个 Φ/导数项亦不可删一。[原文](https://ivanfesenko.org/wp-content/uploads/2021/10/m3-partI.pdf)。

### 134.4. 真正两个横向坐标

因为所有参考–参考的平移配对已逐项为零，及 (AP1) 在反圆轴给完整倍数关系，P(0,V)=0。置 D(V)=∂_U P(0,V)。若通常全 Sha[p∞] 无限，(CB8) 给 P∈I³，故 D∈V²O[[V]]。写 g=γ_c^{z_c(g)}γ_a^{z_a(g)}，则在 j=k+1，以下每式对所有 k 读同一规范的整 p 进数：

    D(0) ≡ −Σ_g z_c(g)κ(g)⁻¹ b_{j,k}(g x_j,y_j),
    [V]D ≡ Σ_g z_c(g)z_a(g)κ(g)⁻¹ b_{j,k}(g x_j,y_j) mod p^k。

原 BU3 给同样两个必要零。任一原平滑算子的横向导数乘已恒零的反圆轴，不能凭它另造横项。辅助算子在反圆轴为固定 c²−c。

在以下 Tate 配对中取上述相容 Weil 基和 Hilbert 取向，并用只在 G 而非 ΔG 求和的 Shapiro 归一。若双方均采用不除 |Δ| 的基域 corestr，则有限层投影公式在 Δ 的每项相同，基域 pairing 是上述归一的 |Δ| 倍。所有特征零坐标的核及线均不受此固定单位影响。

因为 Z₀=0，系数列 0→W₀⊗I/I²→W_{I²}→W₀→0 和 H⁰(K,W₀)=0 给真实一阶唯一提升 Uz_c+Vz_a。这里 z_a 是 §99 的原全域一次，loc z_a=0。§105 的全域互反给 loc z_c∈H¹_f(Φ,W)。常项为零使参考因子的导数不入 D(0)，故 D(0)=〈loc z_c,y₀〉。y₀ 的 dual exp 非零：对原参考 CW₁ 的非零真实值使用系数共轭及对偶 Tate 基，再用 SV Cor 8.8 的非零 Euler 因子。于是 D(0)=0 当且仅当 loc z_c=0。

若 D(0)=0，取 S=Φ[U,V]/(U²,V²)，S₁=S/(UV)。两条全域一次均 strict，各非 p 位有理 H¹=0，各处 H⁰=0，故 Z_{S₁} 有唯一紧支撑提升 U z_c^c+V z_a^c。真实 Z_S 的当地类等于 UV C_ca，(CB8)的分次基变换（或当地系数 H⁰=H²=0）唯一确定 C_ca∈H¹(Φ,W)。混合项前的全部当地系数均为零，故 [V]D=〈C_ca,y₀〉，没有漏掉 y 在 V 或 U 上的一阶导数。

以(UV)给顶系数对偶。仿(BO2)的 cone，∂^c Z_{S₁}^c=δloc(C_ca)。在对偶 S 上，(1+U)^{s_c}(1+V)^{s_a} 的线性部是 s_c U+s_a V。将原全域 κP 配上紧支撑连接，顶系数准确为

    〈C_ca,κP〉= ±(〈z_c^c,s_a∪κP〉_PT + 〈z_a^c,s_c∪κP〉_PT)。

同一 cone 符号作用两项，s_cs_aUV 项乘 Z₀=0。κP 的当地像为对偶有限线的非零生成，y₀ 的 dual exp 非零，所以这两条配对共同给出完整当地 C_ca 的两个独立坐标。前一个 PT 和检测 singular 商；若这个和为零，C_ca 位于有限线，在该线上 [V]D 与 log_BK(C_ca) 相差由原 rank0 dual exp 和所取基确定的非零标量。当前尚无一个固定非零代数量与原 [V]D 或 D(0) 在无穷 p 的恒等式。

### 134.5. 同一参考的真商模及有限坐标

这两个坐标可在一个固定分解中同时使用。记 r=e_τ H_{S₀}，y=e_{τ^p}H_{S₀}，保持各自的上述 Tate 扭。CW₁(r)=−6，且 CW₁ 在第一已扭模中的 Γ 作用上为增广；因此 r 在 P/(p,I)P 中非零。对物理单位作外部系数共轭给互补嵌入同理，y 在对偶 P' 的剩余模中也非零。P 和 P' 两边都满足(CB8)的系数基变换（其 residual 角色互为 Tate 对偶）。剩余的全 Hilbert 卷积正是有限局部 Tate 完全配对乘 |Δ|⁻¹ 及固定 Weil 基单位。故 x↦P(x,y) 模 (p,I) 满射，Nakayama 给 Λ₂ 上满射。其核为一个秩一自由直因子；所有参考–参考平移符号已证为零，故 r 在核内且 mod (p,I) 非零，必单独生成核。得到实整正合列

    0→Λ₂ r→P→Λ₂→0，  末箭头 x↦P(x,y)。

特别在增广特化处 r₀ 横截 H¹_f(Φ,W)，y₀ 的零化子恰为 Φ r₀。以 π_f 记沿 Φr₀ 向 H¹_f 的投影。任选一个原 E17 全域有理非挠点的 Kummer 类，在固定 W 一边作 §100 的 Weil/CM 运输，记当地有限非零类 P_f。即使 〈C_ca,κP〉 非零，混合项的有限坐标仍有准确归一

    π_f C_ca = ([V]D / 〈P_f,y₀〉) P_f，
    C_ca−π_f C_ca = (〈C_ca,κP〉 / 〈r₀,κP〉) r₀。

只在前述 D(0)=0 使整张混合 C_ca 定义的范围使用。两分母均非零，所有配对用同一归一。第一分母也等于 log_BK P_f 乘真 e_{τ^p}h 参考的 dual-exp 及其固定 dR 基评估。此坐标来自整商模的实际 Hilbert 求和，不要求先有 singular 坐标零。取得两个分量的分解本身尚未排除二者在无穷 p 同时为零。

## 135. 真横向 Hilbert 核、野群角与首层四个原始系数

衔接上节 §134。这里保留原源与原参考的乘积、两边驯投影、不同 Bockstein 权、Witt Frobenius 及其整精度。由特征零 [V]D 的非零可结论所选 p 的通常 Sha[p∞] 有限；下式读取其模 p，并不证明它非零。

### 135.1. 任意精度的一个显式核

在 Φ_j 的 s_j 统一元处任选合法 Witt 提升 Φ 的真实标量单位 A、B 以及实际 ζ_{p^k}。物理 φ 同时在系数施 σ、在统一元上施 X↦X^p。H=ζ̃(X)^{p^k}−1，L(F)=p⁻¹ log(F^p/F^φ)。A、B 在 O 盘正规可逆。以常数的 Teichmüller 部分规范 log，形式/解析 log 在开单位盘收敛；Teichmüller 因子对 L 贡献零。F^p/F^φ∈1+p O[[X]]，故 L(F)∈O[[X]]，包括任意实 σ 作用的未分歧有限系数层。在多个变量上同样成立。用 H 的外 Laurent 展开，它在足够靠近开单位盘外缘的共同 annulus 上给等价的留数计算。原整 BV 定式见 Vostokov §8.3，印刷 p.86。

令 Ψ(Σ a_i X^i)=Σ σ⁻¹(a_{pi}) X^i。若 ξ=Σ b_i X^i dX/X，则 φ(ξ)=pΣσ(b_i)X^{pi}dX/X；故

    Tr res φ(ξ) H⁻¹ = p Tr res ξ Ψ(H⁻¹)。

若写 ξ=Σb_iX^i dX，φ(dX)=pX^{p−1}dX，匹配的 H⁻¹ 下标是 −p(i+1)，与上一式一致。对 L(B)dlog A/H 积分分部，再在 L(A)dlog B^φ/(pH) 里把 φ(log A)dlog B^φ 作为 φ(log A dlog B)，得完整原两项准确合成

    b_{j,k}(A,B)=Tr res (log A) ((Ψ(H⁻¹)/p−H⁻¹) dlog B + L(B)dH/H²) mod p^k。

系数可出现分母，只对完整式取模；不能逐项预先约化 log A。原参考 B(P)=h(S₀+P)=(3y+(x+1)²)/(3y−(x+1)²)，并有 dlog B=6(x+1)/(2−x) ω_E，因 x(P+S₀)=(2−x)/(x+1)、y(P+S₀)=−3y/(x+1)²。真实 e 角按原单位的双线性扩展取。

### 135.2. 首精度的 Weil 分母

取 j=2、k=1、X=s₂；严格 Lubin–Tate [π](X)=−pX+X^q，q=p²，s₁=[π]s₂，s₁^{q−1}=p。因 [d]X=dX (d∈Δ) 及 Weil 的 Norm 作用，ζ_p=e_p(Q₁,[ω]Q₁) 属于 Φ(v)，v=s₁^{p+1}。确实 v 的不动群就是 μ_{p+1}=ker Norm，且 v^{p−1}=p。v 为这个完全分歧域的整统一元，ζ_p=Z(v)，Z∈O[X]，Zbar=1+aX+O(X²)，a=red((ζ_p−1)/v) 非零。由 p=∏_{i=1}^{p−1}(1−ζ_p^i) 及 Wilson 得 a^{p−1}=−1，因此 a^p=−a；归一取原 ζ_p，不擅改 a 的相位。

BV 取真实提升 Z((−pX+X^q)^{p+1})。记 N=pq(p+1)，则 Hbar=a^p X^N(1+O(X^N))。对任何原正规真单位 A(X), B(X)，记 f_A=dlog(Abar)/dX，b=dlog(Bbar)/dX，L₁(A)=red L(A)。原 BV 分子 mod p 各项正规：L₁∈k[[X]]，f_A,b∈k[[X]]，且 p⁻¹dlog B^φ/dX≡X^{p−1}b(X)^p。故系数 [X^{N−1}] 以后 Hbar⁻¹ 的所有校正至多从 X⁰ 起乘正规分子，绝无留数。原双线性实际符号为

    b_{2,1}(A,B)=Tr_{k/Fp} a^{−p} [X^{N−1}]{ L₁(B) f_A − X^{p−1} b^p L₁(A) }。   (CX1)

所有平移、[c] 原平滑及正负整数单位乘积都在 O 盘正规可逆，外系数只在物理两个真单位使用(CX1)之后取，故正规性并未在取差处丢失。

### 135.3. 整数 lift 的真实野群及单一 Fq 系数过滤

取 γ_c=1+p，令 h=red((γ_a−1)/p)，h∈k×、h^p=−h。各野群元 G₂ 唯一写为 g=1+p[t] mod p²，t=i+hj∈k，[t] 为 Teich 提升，i,j∈Fp。于是 z_c=i=(t+t^p)/2，z_a=j=(t−t^p)/(2h)，κ(g)⁻¹=1 mod p。任一 1+p[t] 正是合法的完整 Tate 端代表。它在原形式群的解析实现为

    [1+p[t]]X=F(X,[t](pX−X^q))，

其中 F 是真正的严格 LT 加法，使用 [−[t]]X=−[t]X 及 [π]X。令 J(X,Z)=A(F(X,Z))，J 为两变量正规单位。在特征 p，ω=ds 全盘：不变微分 w(X)dX 的等式 w([π]X)(1−pX^{q−1})=w(X) 给 w(X^q)=w(X)，w(0)=1。故 ∂_X Fbar=∂_Z Fbar=1，并记

    f(X,Z)=(∂_X Jbar)/Jbar=(∂_Z Jbar)/Jbar=f_A(Fbar(X,Z)),
    f_l(X)=[Z^l]f(X,Z)。

写 Z_t=[t](pX−X^q)，有 (Z_t^p−Z_t^φ)/p≡−t^p X^p。将 J^σ(X^p,Z_t^p) 与 J^σ(X^p,Z_t^φ) 的 log 差保留完整一阶，得

    L₁(J(X,Z_t))=L₁^{(CX2)}(J)(X,−tX^q)−t^p X^p f(X,−tX^q)^p，
    L₁^{(CX2)}(J)=red p⁻¹log(J(X,Z)^p/J^σ(X^p,Z^p))。

其原 dlog/dX 模 p 等于 f(X,−tX^q)，因为导数 d(−tX^q)/dX=0。最后一个 Witt 补偿在(CX1)分子带 t^p X^{2p−1}b^p，其每项 t 次数为 p(1+l)，在 X^{N−1} 之前 l≤p。当 r∈{1,p,2,2p}，p(1+l)+r<2(q−1)，又不等于 q−1（模 p 右为 −1，左的可能余数为 0,1,2）。故在 Σ_t t^r 物理求和中该补偿严格消失。其余项若带 t^l，所用级数只有 (−tX^q)^l，所以 l≤q+p−1。Σ_t t^{r+l} 仅 l=m=q−1−r 留下，值 −1。这里是在物理 k 中先筛出加权核；单个 t^r 不可擅自移进已经做完的 Fp-迹。

m 不被 p 整除；对 L₁^{(CX2)}(J) 作 Z 导，其约化为 f−Z^{p−1}f^p，故 [Z^m]L₁^{(CX2)}(J)=f_{m−1}/m。并有 f'_{m−1}=m f_m，来自 ∂_X f=∂_Z f。原 X 指数余下 n=N−1−qm=q(p+1+r)−1。因为 n≡−1 mod p，任一正规级数的导数在 X^n 处系数为零。对 L₁(B)f_m 分部，使用 L₁(B)'=b−X^{p−1}b^p，与 BV 的第二原项精确抵消。结果是

    J_r(A,B)=((−1)^m/m)[X^{q(p+1+r)−1} Z^{q−2−r}] b(X) f_A(Fbar(X,Z))。  (CX2)

(CX2) 是两原 BV 项整个野权和的物理单系数，没有用模 p 含分母的 log。

### 135.4. 两个真配对和外部迹

先对真正的每个物理标量 A,B 计算。两个完整权 −z_c 和 z_c z_a 在 Fp 中，因此它们整体能移进 Tr_{k/Fp}。上述筛选与 (CX2) 直接给两个数

    S_c(A,B)=Tr_{k/Fp}( −a^{−p}(J_1(A,B)+J_p(A,B))/2 ),
    S_ca(A,B)=Tr_{k/Fp}( a^{−p}(J_2(A,B)−J_{2p}(A,B))/(4h) )。                 (CX3)

再作真正的两边 Δ 角及原完整源的外系数。具体若 x=e_τ A、y=e_{τ^p}B，就对 A_d(X)=A(dX)、B_e(X)=B(eX) 的 (CX3) 各值以 d⁻¹e^{−p}/(q−1)² 在 k 中外加。x 有其它原驯标记或外系数时也在此等式外线性扩展；不能对其先取算术 Frobenius。由此两行即原 D(0), [V]D mod p。若分别列出两个 k 嵌入，任意标量原核 K_{d,e} 的结果是

    Σ c_{d,e} K_{d,e} + (Σ c_{d,e}^p K_{d,e})^p，

k=Fq，c_{d,e}=d⁻¹e^{−p}/(q−1)² 及可能额外的 k 外系数。这保全第一嵌入的 (τ,τ^p) 和第二嵌入的 (τ^p,τ)；真实标记域另作先降 Φ 的 CB8 处理。若沿用不同的反圆生成元，相应 h 也一同改变。对真实 E17 可在原源含整个 c 前后改变归一，但须使用原算子与原 h 的配对，不把 103 换到反方向。

(CX2) 还给全印证的 Hasse 平移解释。f_l(X) 是原椭圆真平移 s^l 系数。对未经额外 Δ 旋转的物理 A=M_θ，其对数微分有且仅有真除子标记的简单极；若 A 含原平滑，亦取实际平滑后完整除子。对 mixed 的 m=q−3,q−1−2p 均为偶数。用原 §118.1(CH4) 的简单极平移式，在 E 上有

    h_{m−1}^{ell}f_A(P)=(−1)^{m−1}Σ_T ord_T(A) L_m(P−T)。

等式两边同主部。原 M_θ(−P)=M_θ(P)⁻¹，因而 f_A 偶，左侧为奇函数；右边以偶 L_m 和反对称除子也为奇，唯一可能的常数为零。此真全曲线表示可在 (CX2) 的物理 m 阶上先用再作真 Δ 旋转与系数选择，不能把 Δ 的一般 Teich endomorphism 当作特征零原椭圆的代数自同源。

## 136. 原混合首格的八项式与完整六权的范数伴随

沿 §135 的 (CX1)–(CX3)，q=p²,b=q−1,p>211。以下手证在形式恒等层只需 p≥11。原全域六行必要零及其有限局部 Tate 读数仍只用于原物理 E17。

### 136.1. 源、旧零及全部相位

令 A=M_θ，是(BT1),(BT5),(CB8)在 E₁ 原坐标下的完整物理函数，含原17标记的全部整数 I_t。B=h(S₀+P) 是§134 的原秩零参考。定义 A_{a,k}=[s^{a−1+k b}](dlog A/ds)，B_{a,k} 同理，a=1,p。特征 p 下 dlog 对 Cartier 固定，因此两序列各自满足 S_{p,pk}=S_{1,k}^p、S_{p,k}^p=S_{1,1+pk}。B_{1,0}=b₀=−6，B_{1,1}=b₀^q=b₀，B_{p,0}=B_{p,p}=b₀^p。

原§123(CM19)逐物理标记核过 dlog M_θ=ω_K ν+barω_K Cν，故 A_{1,k}=ω_K B'_k，A_{p,k}^p=ω_K B'_{1+pk}。用(BV3)及其前一段 A_{1,k}=0 对 k=0,1,2,3,p+1,p+2,2p+1；独立使用§117.7及§123原两项比较所得 B'_{q+p+1}=0，给 A_{p,p+1}=0。未把其余高槽预设零。若改变 θ、Betti或Tate基，必须按106的[θ]_LT和完整野指数一起运输。

下式对未平滑原 M_θ 写精确归一。原( BT5 )是同一源乘 ε(p)^j(1+ω_K)(103²−103[g₁₀₃])/6，ε(p)^j由真 π=−p 规范及 M(−P)=M(P)⁻¹ 处理；Φ_j 向 F_{j,v} 的整限制依 (CB8)。两变量的[103]在圆分方向，且 P(0,V)=0，因此对 UV 读者整个辅助算子恰乘 103²−103。若双边皆按原 Θ 平滑，则另一边取反演算子，也同乘其非零常数。未将 BW 的两个 Tate 标量交换。其它已选单位乘子如真有V线性项，只在本节已付的 D(0)=0 时可完全只取其常数；最高混合项的结论使用相同基或同步保留该项。

### 136.2. 无额外未知的真 LT 加法

设 F 是 [π](s)=−ps+s^q 的积分 LT 法则。全盘 ω=ds mod p，所以 F_X=F_Z=1 mod p，Fbar(X,Z)≡X+Z mod Z^p。模(p²,Z^q)取

    F(X^q−pX,Z^q−pZ)=F(X,Z)^q−p F(X,Z)。

左侧为 F(X^q,Z^q)−p(X+Z)≡X^q−p(X+Z)。右侧 F^p≡X^p+Z^p mod(p,Z^q)，再升 p 次得 F^q≡(X^p+Z^p)^p mod(p²,Z^q)。系数逐个除 p，准确得到

    Fbar(X,Z)≡X+Z+Σ_{i=1}^{p−1} (binom(p,i)/p) X^{p(p−i)} Z^{pi} mod Z^q。

这对所有 X 次数成立。置 L(Z)=Σ_{i=1}^{p−1}(binom(p,i)/p)Z^i。换 Z=Xz，上式为 X(1+z+X^b L(z^p))。对 (CX2) 的 m=q−1−r、ell=m−1，角 a 的实际输入和另一角 o=p+1−a 的参考给

    J_r^{(a,o)} = (−1)^m/m Σ_{i+k+j=p+r+2} B_{o,i} A_{a,k} C(a,k,j,r),
    C=binom(u,j) [z^ell] (1+z)^{u−j} L(z^p)^j， u=a−1+kb。

若 j>u 其项为零。j≤ell/p<p。n+ell=p−1+(p+r+2)b，给出上述准确下标。Δ 外系数首先在物理 k 过滤角 a,o，第二嵌入对两个角色同步共轭；原 (q−1)⁻² 正好被两个完整 Δ 和抵消。

写 u₀=u mod p，u₁=⌊u/p⌋ mod p，ell=l₀+p l₁，0≤l₀,l₁<p。对每个可能项，Lucas 给 j≤u₀−l₀；当此前提成立，

    C=binom(u₀,j) binom(u₀−j,l₀) (d/dt)^j binom(t,l₁)|_{t=u₁}。

因为 L(z)=log(1+z) mod (p,z^p)，在 z^{l₁} 范围可用普通特征 p 多项式 binom(t,l₁) 及其导数。r=2 时 (l₀,l₁)=(p−4,p−1)，r=2p 时 (p−2,p−3)，分别只需 j≤3 或 j≤1。

### 136.3. 全部幸存项的手核表

表中 C 尚未乘前因子 −1/3 或 −1。每行列出 (a,r,k,j,i;C)。

| a | r | k | j | i | C |
|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 4 | 0 | p | 1 |
| 1 | 2 | p+3 | 1 | 0 | 3 |
| 1 | 2p | 2p+2 | 0 | p | 1 |
| 1 | 2p | 3p+1 | 1 | 0 | 1/3 |
| p | 2 | p+2 | 0 | 2 | −3 |
| p | 2 | p+3 | 0 | 1 | 1 |
| p | 2p | 2p+1 | 0 | p+1 | −2 |
| p | 2p | 3p+1 | 0 | 1 | 1 |

逐项排除如下。

* a=1，r=2。只有 k=Ap+e,1≤e≤4,A=0,1；e=0 的 u₀=0 不够。u₀=p−e,u₁=p−A−1；j≤4−e。A=0 时 binom(t,p−1)=1−(t+1)^{p−1} 在 t=p−1 只有 j=0 才不消；旧 k=1,2,3 已零。A=1 时 j=0 消，旧 p+1,p+2 已零，故仅 (e,j)=(3,1)。此时 binom(p−3,1)·∂binom(t,p−1)|_{−2}=(−3)(−1)=3。
* a=1，r=2p。e=1,2，j≤2−e，且 A≤3。e=1 的 A=0,1,2 是旧零；A=3 时 u₁=p−4，故 j=0 消，而 ∂binom(t,p−3)|_{p−4}=1/(p−3)=−1/3，再乘 u₀=−1 得 1/3。e=2 只有 j=0，A=0,1 已零，A=3 的上数 p−4 小于 p−3，A=2 给 1。
* a=p，r=2。写 k=Ap+e，0≤e≤3，u₀=p−1−e，u₁=−A mod p。A=0 的 k=0,1,2 已由原命题及 Cartier 消去，e=3 只许 j=0 而 binom(0,p−1)=0。A=1 时 u₁=p−1 只留 j=0；e=0,1 为 A_{p,p}=A_{1,1}^p 和 CM19/§117.7 已零。e=2,3 给 binom(p−3,p−4)=−3 与 1。
* a=p，r=2p。e=0,1。e=0 全由 A_{p,Ap}=A_{1,A}^p=0 消去（A=0,1,2,3）。e=1 只许 j=0，A=0,1 是已有零，A=2,3 的高位 binom(p−2,p−3)=−2 及 binom(p−3,p−3)=1。此四段已包含上界 i≥0。

令

    F=b₀^p (−A_{1,4}/3−A_{1,p+3}+A_{1,2p+2}+A_{1,3p+1}/3)，
    E=A_{p,p+2} B_{1,2}−(b₀/3) A_{p,p+3}−2 A_{p,2p+1} B_{1,p+1}+b₀ A_{p,3p+1}。

则真实 mixed Hilbert 首精度等于 a_Weil^{−p}(F+E^p)/(4h)；a_Weil 与 h 的 p-Frobenius 均为负自身，故外部公共因子在 Fp。此式完整地保留任一真实 (17/p)=1 惰性位的原固定两序列；无一条单列的非零足以代替整个式子。

### 136.4. 允许真 BU 六行测试后的三个参考自由度

仅在 usual Sha[p∞] 无限的假设下使用。有限层 BU3 给六原 Kummer 权全零，故可直接与任一 Φ₂ 真单位配对；此时参考无需跨层范数相容。上表仍适用于任意在 O 盘正则可逆的 B，因 C dlog B=dlog B；只有 b₀=−6 换成 B 自身的 b₀。这使三项 b₀,B_{1,2},B_{1,p+1} 可各自隔离。用 E_p(X^d) 为真 Artin–Hasse 指数，dlog mod p= d Σ_{i≥0}X^{dp^i−1}dX。分别取 d=1,2q−1,q+p−1，三个互异且均与 p 互素；(p+1)b+1=p(q+p−1)，故三列正好是三个对角单位。于是原全六坏强迫

    A_{p,p+2}=A_{p,2p+1}=0，
    −A_{1,4}/3−A_{1,p+3}+A_{1,2p+2}+A_{1,3p+1}/3−A_{p,p+3}^p/3+A_{p,3p+1}^p=0。

更精确地，t²与t^{2p}分别是 i,j 两坐标的外部 k-二次多项式，均可由六原权取线性组合。设 K_t 为(CX1)在做迹以前的物理核，则 Σ_t t² Tr K_t=Σ_t t² K_t+(Σ_t t^{2p}K_t)^p。两个 Δ 角和 a_Weil^p=−a_Weil 给 J₂^{(1,p)}−(J₂p^{(p,1)})^p=0，以及 J₂p^{(1,p)}−(J₂^{(p,1)})^p=0。在上述两个已隔离的零槽后取 d=1，得到

    A_{1,4}+3A_{1,p+3}−3A_{1,3q+p+1}=0，
    3A_{1,2p+2}+A_{1,3p+1}−A_{1,q+3p+1}=0。

两个之前隔离的零等价 A_{1,q+2p+1}=A_{1,2q+p+1}=0。各式狭义只陈述由原完整 BU 的必要条件；这里尚未证明这些格独立于全部已登记热方程或给出无穷 p 的非零。与固定 b₀ 的实际 transversal 母量区分使用。

### 136.6. 完整六权的线性与范数伴随行

沿本节物理 Fq 内积与外 Δ 迹。t,t^p 的两权与二次 t²,t^{p+1},t^{2p} 分别是 BU3 的实际一次、二次权在外 k 上的线性组合。在两个角 a,o 之间，物理核的 r 与 rt=p Frobenius 槽交换；ζ 的系数满足 a_Weil^p=−a_Weil。故每次均读 J_r^{(1,p)}−(J_{pr}^{(p,1)})^p（指数在非零 k 元上 mod q−1，t=0 权为零）。

线性 r=1,p。r=1 的 ell 低高位 (p−3,p−1)，r=p 为 (p−2,p−2)。本节的同一 Lucas 表给 J₁^{(1,p)}=J_p^{(1,p)}=0。另一角 J₁^{(p,1)}=(1/2)b₀ A_{p,p+2}、J_p^{(p,1)}=b₀ A_{p,2p+1}。确切地 r=1,m=q−2 奇，前因子 +1/2；r=p,m=q−1−p 奇，前因子 +1。各只留 k=p+2 或 2p+1，j=0,i=1，C=1。取 b₀ 非零的同一真 h，BU3 两个线性角已经逼 A_{1,q+2p+1}=A_{1,2q+p+1}=0。由混合与三个 AH 参考得到相同两零只是交叉核验。

r=p+1 是真范数 t^{p+1}=z_c²−h² z_a²。此时 (l₀,l₁)=(p−3,p−2)，前因子 −1/2。用上述两个原一次必要零：a=1 只留 k=p+3,j=0,i=p (C=1)，k=2p+2,j=1,i=0 (C=1)，后者的两个因子为 −2 与 ∂binom(t,p−2)|_{p−3}=−1/2。a=p 只留 k=2p+2,j=0,i=1 (C=1)。因此在原全坏假设下还准确有

    A_{1,p+3}+A_{1,2p+2}=A_{1,2q+2p+1}。

这里 b₀=B_{1,0}≠0 即可，原 h 的 −6 满足。三条二次源关系的右边因此依次是 A_{1,3q+p+1}、A_{1,2q+2p+1}、A_{1,q+3p+1}，外 δ 与实两参考均保留原归一。


### 136.7. 独立形式核验及其边界

上述八项的四条双线性行另用公开 Actions 在 p=11,17,23 作了独立全枚举，并同时核了两个 Fp² 嵌入与物理 Frobenius。第三次真实作业 run 46206747647/job 141171077530 成功，源和全部返回哈希见[核验记录](../notes/2026-11-29-original-transverse-hilbert-coefficient-check.md)。前两次入口错误没有执行数学。这个有限检验支持本节全 p 手证的实现，没有计算原 M 的高位非零，也没有增加跨 p 结论。

## 137. 首精度六个真实当地 Kummer 行的完整充要检测

保持 §§134–136 的规范，k=Fq，U=e_τ M_θ(Q₂)；此处 j=2、Kummer 模数 p 固定。写 t=(g−1)/p mod p 遍历 k，按外部 k 系数延拓。六个权的 k 包为 1,t,t^p,t²,t^{p+1},t^{2p}。真实原单位对整个 span 在 Φ₂ 局部为零，等价用选择的 Q₂ 及 BT5 撤除固定可逆群环转移后 Σ_t t^r[1+p[t]]U 各自为零；因为任一固定群平移对总次数≤2的多项式权做可逆上三角变换，常数/一次权一并保留。原 f 及 c 的完整算子仍按此理论对应。

A_{1,0}=A_{1,1}=0 是固定原秩条件。全六当地零推出 BV3 的五个零，§106 的证明只使用降到实际 Φ₂ 的群环恒等、循环中间域限制单射及真实不同/微分，不需从再次全域提升。以下在这五个已证必要零的范围陈述。记 A*=A_{p,p+1}。常数 r=0 时 m=q−1，ell=q−2，即 (l₀,l₁)=(p−2,p−1)，前因子−1。由同一 Lucas 公式，a=1 只可能 k=1,2,p+1,p+2，均已零；a=p 的 k=0,p 用A_{1,0},A_{1,1}，k=1用 A_{p,1}^p=A_{1,p+1}，余下仅 k=p+1,j=0,i=1，系数1。完整常数配对所以只剩 −A* b₀ 在第二物理角；真实外迹用原 a_Weil^p=−a_Weil，取 b₀≠0 即迫 A*=0。这也与旧§123(CM19)/§117.7 同读。

在此后，原 t,t^p 两行由 §136.6 准确各读 A_{p,2p+1} b₀ 或 A_{p,p+2} b₀/2。在两者为零后，三个原二次角都只依参考 b₀，公式见§136.3–6。于是完整当地六行零的充要条件，是 BV3 五低零与下列三单槽、三关系同时成立：

    A_{p,p+1}=A_{p,p+2}=A_{p,2p+1}=0；
    A_{1,4}+3A_{1,p+3}−3A_{1,3q+p+1}=0；
    A_{1,p+3}+A_{1,2p+2}−A_{1,2q+2p+1}=0；
    3A_{1,2p+2}+A_{1,3p+1}−A_{1,q+3p+1}=0。

为核充分方向，对任一标量 B∈O_{Φ₂}^× 以其 s₂ 的整多项式提升，常数非零模 p，因而在 O[[X]] 可逆，前述 BV 计算适用。所有 tame 常数均为 p 次幂。对 Φ₂ 的乘法群还需 s₂ 的整数次幂；[d]s₂=d s₂，所以其模 p Kummer 类有平凡 Δ 型，不能与 e_τ 配出 Norm 型，因 τ^p 非平凡。故所有必要对偶均可由这些单位 B 表示。三单槽、三二次关系给每个 B 的所有六个 Hilbert 配对为零；真正有限 Hilbert 配对及两外嵌入完全性遂给六个当地 Kummer 元全零。反向只在每一步取一个 b₀ 非零的原 h，即已足验证各相应式。是否 BV3 五个低零仍需先验检查，不能由这个单参考无条件省掉。

这是实际局部 j=2,k=1 的完整检测。任一列违背即排除 usual 全 Sha[p∞] 无限；全部成立本身不能证明全 Sha 无限、不能断言全域六行零，也不能决定更高 p^k 的原 BU。

## 138. 原两个高槽的纯 KL、L² 迹与固定特征零序列

沿 R1067 (CC0)、(CH4)–(CH7)、(CG15)–(CG16)、§117.7 与§§135–137 的真实横向比较。U_j=Σ_T I_T τ_{−T̃}^* F_j，所有表达在实际e处评价，H,J,K,L 为原§113实际的交换算子。F₁=Z，F₂=Z²−x，F₃=Z³−3Zx−2y，F₄=Z⁴−6xZ²−8yZ−3x²。I_T 为真实整数。一切 p 次幂都在原标记和之后。写 A_{a,k}=[s^{a−1+k(q−1)}]f，其中 f=(dlog M_θ)/ω_E。

### 138.1. 由实际椭圆核送到两个真 Kronecker 迹

令 c=DG∈Fp×。ι(P′)=(Fr_p P′,G(P′))。由 (CC0)，ι^*F₂=2c L_{p−1}，ι^*F₃=3c² L_{p−2}，ι^*F₁=L_p。另有 ι^*F₄=4c³ L_{p−3}：G=s^{−p}+cs+O(s^{5p})，x^p=s^{−2p}+O(s^{4p})，y^p=−s^{−3p}+O(s^{3p})，F₄ 组合的 −4p,1−3p,2−2p 三阶完全相消，3−p 项系数4c³，其余正规。全局只有 O 可有极；权 −4 非平凡杀常。

对 n>0，h_n Z 的极由 (CH4) 给 (−1)^n s^{−n−1}，且 h_n Z 是底函数。唯一可能的常数在乘 ΣI_T=0 后自动消去。真公式 dlog M_θ/ω_E=−Σ I_T κ_T/ω_E 与 κ_T/ω_E=Z(P)−Z(P−T̃) 给 f=Σ I_T Z(P−T̃)（容许任一改变Z基导致的常数，对这里正次系数无影响）。据此 A_{a,k}=(−1)^nΣ I_T L_{n+1}(−T)，n=a−1+k(q−1)，这里均 n 偶。

(CC0) 的平移正次输入对 vert degree j≤4<p 都适用；对 jr=0 的同余类有 (h_v F_j)(ιP′)=[s^{pv}] ι^*F_j(P′+Q(s))。由(CH5)：

    (h_{q+2p−1}F₃)(ιP′)= 3c² L_{(p+2)q−2}(P′)，
    (h_{2q+p−2}F₂)(ιP′)=−2c  L_{(2p+1)q−p−1}(P′)，
    (h_p F₂)(ιP′)=−2c L_{q+p−1}(P′)。

三式 p v 分别为偶、奇、奇，所需 Lucas 系数均为1（从上数最后一位取 p−3 或 p−2）。纯源 L_n 的次数在各式不被6整除，常数也无歧义。取 P′=(-T)^{1/p} 后完成 I_T 迹再作 p 次幂，所列右边依次读 A_{p,p+2}, A_{p,2p+1}, A_{p,1}。故原坏时上述三条完整 h 迹均在 e 为零。

### 138.2. 完整 Artin–Hasse 列及两条纯迹

E(sH)E(s^pK)E(s^q L) 的 (CC2) 乘积在特征 p 对本稿所用 n≤2q+p−2 全部适用。除原窗外唯一需补的 LT 对数系数为 λ_{2q−1}= q λ_q π^{q−1}/(π−π^{2q−1})，v_p=q−1；取整 Hasse 系数时它只另乘 1+λ_{2q−1}s^{2q−1}H，mod p 全消。J³U₃=J²U₂=0，JU₃=3U₂，H^p=−cJ，K^p=−H。e_j 为 §113 原 Artin–Hasse 系数；e_{p−1}=−1，e_{p−2}=1。

把 (i,j,k) 中的 i+p j+q k 逐项相加，得

    h_{q+2p−1}U₃ = (−H^{p−1} KL−c e_{2p−1}H^{p−1}JL
                     −c e_{p+1}JK−c² e_{2p−1}e_p J²
                     −c² e_{3p−1}H^{p−1} K^{p−1}J²) U₃，
    h_{2q+p−2}U₂ = (H^{p−2}L²/2−e_p H^{p−1}L
                     + c e_{2p−2}H^{p−2}K^{p−1}LJ
                     −c e_{2p}J+c e_{2p−2}e_{2p−1}H^{p−1}K^{p−1}J) U₂。

首式 i=p−1,p+(p−1),2p+(p−1)。有一个 L 的 j 依次为1,0；无 L 的 j 为 p+1,p,p−1。次式 i=p−2,2p−2；两个L时只第一个 i 且 j=0，一个L时 j=p,p−1，无L时 j=2p,2p−1。

§117.7 已付 (H^{p−1}LU₂)(e)=(JU₂)(e)=(H^{p−1}K^{p−1}JU₂)(e)=0。h_pU₂=(K−c e_pJ)U₂，前段真原 A_{p,1}=0 因此还给 (KU₂)(e)=0。另 JU₂=2U₁，U₁ 为底 f 加常数；在底函数 H^p=0。故

    h_{q−1} f=H^{p−1}K^{p−1} f，
    h_{2q−2} f=−e_{2p−1}H^{p−1}K^{p−1} f−H^{p−2}K^{p−1}L f。

原 A_{1,1}=A_{1,2}=0 遂给 (H^{p−2}K^{p−1}LJU₂)(e)=0。以上每一步都只在已知相应整函数或真实 e 处使用，未对已知为零的单一数任取导数。两式最后准确化为

    (H^{p−1} K L U₃)(e)=0，     (H^{p−2} L² U₂)(e)=0。

### 138.3. 固定有理输入及确切的两条整除精度

取 σ=(p+1)/6，μ₀=−binom(−1/2,σ) = −b_σ。原(BF1)给 μ₀≡μ mod p，可写 μ₀=μ+pu。取 K₀=(-μ₀J−H^p)/p，L₀=λ_q H−H^q/q−K₀^p/p。U₂ 上 J²=0，故 K₀=K−uJ、L₀=L+u K^{p−1}J 精确成立；H^{p−2}(L₀²−L²) 的 e 处特征 p 值由刚证 H^{p−2}LK^{p−1}JU₂=0 消去。在 U₃ 上 J³=0，有

    K₀L₀−KL=−u JL+u K^pJ−((p+1)/2)u²K^{p−1}J²。

乘 H^{p−1} 用上段三条 §117.7 真迹（及 H^p=−cJ,K^p=−H），e 处仍为零。因此两项均可按这个显式有理 μ₀ 提升，不取未知高位 p-adic 周期。

设 a=λ_q=(p^q−p)⁻¹，b=(1−p^{p−1})/p^{p+1}，d=μ₀/p^p，e₂=binom(p,2)μ₀²/p^{p+1}，A=a/b，D=d/b，E=e₂/b。S_i[n]=(H^nU_i)(e)，T[n]=(H^n J U₂)(e)。这里是**固定特征零曲线通用向量扩张**及其真固定素于 p 标记的整提升：H=D−xJ，J=∂_Z，U_i 是固定的完整标记和，所以这些代数数序列的定义不随 p 改变，所用 n 随 p。有限坏位照原模型排除。

在 U₂ 上精确 L₀=aH+bH^q+dH^{q−p}J，在 U₃ 上多 e₂ H^{q−2p}J²。清 b² 或 b/p 两个真实分母，原通常全坏便迫

    S₂[2q+p−2]+2A S₂[q+p−1]+A² S₂[p]+2D T[2q−2]+2AD T[q−1] ∈ p^{2p+3}O，
    S₃[q+2p−1]+A S₃[2p]+3(D+μ₀)S₂[q+p−1]+3μ₀ A S₂[p]
                           +3(E+μ₀D)T[q−1] ∈ p^{p+3}O。

因 v_p(b)=−p−1，除评分前整性本身给的阈值分别为 2p+2、p+2；坏的纯迹各额外增加一位。每列原 Tate/CM 归一沿 §§135–137，未将这额外一位全部误作新增 2p 位。此为实际固定特征零输入，尚待跨 p 排除两者的同时过深整除。

### 138.4. 三个二次关系的完整原 F₁ 至 F₄ 实现

写 h_v U_i 代 (h_vU_i)(e)。§136 的四个低槽 A_{1,4},A_{1,p+3},A_{1,2p+2},A_{1,3p+1} 依次等于

    −(h_{4p−1}U₄)^p/(4c³),  (h_{q+3p−2}U₃)^p/(3c²),
    −(h_{2q+2p−3}U₂)^p/(2c), (h_{3q+p−4}U₁)^p。

三个高槽 A_{1,3q+p+1},A_{1,2q+2p+1},A_{1,q+3p+1} 依次等于

    −h_{3q+p−3}U₂/(2c),   h_{2q+2p−2}U₃/(3c²),   −h_{q+3p−1}U₄/(4c³)。

一般低槽 k=n p+d，n+d=4，(CC0)取 F_d、v=k p−n−1，因 k(q−1)+1=pv+(p+1−d)；高槽经一次 Cartier 先取 A_{p,np+d}^p，(CC0)取 F_{d+1}、v=(np+d)p−n，因 p+(np+d)(q−1)=pv+(p−d)。各(CH5)系数都为1，符号从 (−1)^{pv}。只有在**已经完整求迹**后，相应的 p²-Frobenius 可以消去：相应高槽在原 Φ 的 k 中，而 L_m 系数在 Fp。单个 T 不要求在 Fq。由此可直接在三条原二次关系代入，均仍是整个混合等式。

## 139. 同一完整标记代数中的原首行与三条倒数曲率

取 R1073 §§35、41、42 的原 E₁：y²=x³+1，ω=dx/(2y)。取物理奇参数 t=1/√x（y=−t⁻³√(1+t⁶)），故 ω=dt/√(1+t⁶)。严格 LT 参数 s 有 t=t(s)=s+O(s⁷)，u(t)=s 为逆。惰性 p>211，π=−p，q=p²，b=q−1，d=b/6，p=6n−1，h=(p−1)/2。严格对数满足 ℓ([π]s)=πℓ(s)，模 p 的不变微分是 ds（[π](s)=πs+s^q，取导数并约化得 ℓ′(s)=ℓ′(s^q)，于是恒为 1）。因此 u′(t)=(1+t⁶)^−1/2 在整个模 p 盘成立。

### 139.1. 原固定线性泛函

取真原 1728 个 f=34δ 本原标记 T，按六单位后有288个 V_T=x_T³。x_T y_T≠0，V_T≠−1；好素且 p 不除 f 时不同单位轨的 V_T 仍不同，因同 x³ 的两曲线点在同一 μ₆ 轨道。w_T=ρ_T y_T/x_T 在单位轨上恒定（ρ_u=u，x_{uT}=u⁻²x_T，y_{uT}=u⁻³ y_T）。置
L(P)=Σ_{T/μ₆} w_T P(V_T)，A_f=k[V]/Π(V−V_T)，
取含完整原有限射线坐标、平方根及相位的域，随后选好位约化。若 x(P)=t⁻²，六单位求和给
Σ_Tρ_T y_T/(x(P)−x_T)=6 L(Vt⁶/(1−Vt⁶))。
原 dlog M 的第1嵌入 B′_k 行于是 A_{1,k}=6ω_K L(P_k)，
P_k(V)=[s^{kb}] V t(s)⁶/(1−V t(s)⁶)。
这里 f_ρ(O)=0 的常项已由完整原轨的 Σρ_T X_T=0 支付。每个 P_k 为次数 kd 的首一多项式。

### 139.2. 原首纤维多项式

记 d_j=binom(−1/2,j)，S_j(V)=Σ_{i≤j} d_i V^i。对 1≤i≤d，整逆级数的 Lagrange 公式（可先用特征零再约化，b为单位）给
[s^b]t(s)^{6i}=(6i/b)[t^{b−6i}](t/u)^b
=−6i[t^{q−6i}]u=[t^{b−6i}]u′=d_{d−i}。
第二步使用 (t/u)^q=1+O(t^{6q}) 及 b≡−1；p∣i 时两边同为零。因此
P₁(V)=V^d S_{d−1}(V⁻¹)。
d=p(n−1)+(p−n)。每个 0≤j<d 的两位 Lucas 系数逐项为 binom(h,j₀)binom(h,j₁)；最末高位 j₁=n−1 时可用低位截止 p−n−1≥h，正好包含其完整支持。故
S_{d−1}(V)=(1+V)^h S_{n−1}(V)^p mod p。
还原
P₁(V)=V^{(p−1)(p−2)/6}(1+V)^h S_{n−1}(V⁻¹)^p。
其最低次为 2n（该项的 d_{n−1}≠0），最高次为 d。对 1≤k≤6 同一证明用 (t/u)^{kq}=1+O(t^{6q}) 得
P_k(V)=Σ_{1≤i≤kd} V^i [t^{kq−1−6i}]u(t)^{k−1}(1+t⁶)^{−1/2}。
这里 (-6i/k)[t^{kq−6i}]u^k=[t^{kq−6i−1}]u^{k−1}u′，所以没有删去整根的 p 次幂部分。

### 139.3. 三条真正倒数母量

令 D(V_T)=(barρ_T/ρ_T)X_T² x_T，六单位相位相消。R1073 §§35、41、42 的原标记和 AR7、AX7、AY3 在取 p 次幂后，逐点因 y_T^p=y_T(1+V_T)^h，ρ^q=ρ 而同为
N′^p=−6 L(T_p)，N5^p=−6 L(V^q T_p)，N^p=−6 L(D^q T_p)，
T_p=V^{−b/3}(1+V)^h S_{n−1}(V)^p
=V^{−d}P₁(1/V)。
前三式由实际三条相同核的标记权 v=ρ/λ、ρλ⁵、barρ X² λ 给出：后两条相对第一条的权方比正是 V^q,D^q。无逐点有理性假设。另将 AR7 的倒数点 Q=(1/x,y/λ³) 反回 P，得到物理 G(P)=−y x^{(p−3)/2} S_{n−1}(1/V)，遂在整函数域有 P₁(V)=−(x/y)G(P)^p。对真正原 f 标记 §85 给 G(T)=X_T^p，故 X_T^q=−(y_T/x_T)P₁(V_T)；这保留第三母量中同一点的原 X²。若单独写 D^q，就要保留 x_T^q 和 (barρ_T/ρ_T)^q；不能仅将全读数改成两个独立求和的乘积。

对子列的 q-Frobenius σ，在选定素位的任意点上有 V_T^d=λ_T^{q−1}=σ(λ_T)/λ_T，V_T^q=σV_T,D_T^q=σD_T。λ_T 改号不改该比；替换单位轨代表时可有 ±u⁻¹ 阶6根，因 q≡1(6) 仍不改。对 B=1,V,D，定义固定同一源标记的有理函数
W_{σ,B}(P)=Σ_{T/μ₆} w_T(λ_T/σλ_T)(σ B_T)/(V_T x(P)^3−1)。
则三个真正母量统一为 N_B^p=−6[s^b] W_{σ,B}(P(s))。每个分母是在真实倒数曲线点处取极；没有替为附近驯标记。在固定域的不同素位需分别使用其实际 Frobenius，不能无证只留 σ=1 的素位。

源线性必要行与目标的区别可在函数环精确看到：T_p 在 V=0 有阶 2d 极，V^q T_p=V^{4d+1}S_{d−1}(V) 的次数 5d+1−2n 不是 d 的倍数。原 P_k 在互异的次数 kd 上首一，故两个母量均无全函数域标量线性组合表达。有限代数 A_f 中则仍可有源相关关系；共同域、相同提取阶或 L(P₁)=0 各自不足以推出 L(T_p)=0。正面需付原坏条件在这个有限标记商中的实际约束及其跨 p 传递。

## 140. 两种真实素型的倒数中间原函数及完整补偿

### 140.1 惰性原中间区

沿§139的同一有限标记代数，p=6n−1，h=3n−1，q=p²，d=(q−1)/6，a=(p−1)(p−2)/6。写 d_j=binom(h,j) mod p，σ 为实际 q-Frobenius。定义
J_mid(V)=V^a(1+V)^h (Σ_{j=n}^{2n−1}d_j V^(−j))^p，
K_mid(P)=−y(P)Σ_{i=0}^{n−1} d_{n+i}x(P)^{−2−3i}。
两者不同于固定103平滑算子或除法多项式的通常 K_p，以下采用带 mid 的下标。

由二项系数 d_j=d_{h−j} 及 p h−2d=a，有全变量恒等
T_p(V)+P₁(V)+J_mid(V)=V^{−2d}(1+V)^{(q−1)/2}。
在真正标记处右边是 σ(y_T/x_T)/(y_T/x_T)。再由 h−1−3n=−2 得
J_mid(x³)=−(x/y)K_mid(P)^p。
在 fρ(R)=fρ(−R)=0 处，R=(0,1)，原δ分布 fρ+τ_R^*fρ+τ_−R^*fρ=0 及 fρ(O)=0 使真实 ℓ(1)=0。ℓ(P₁)=0 是原秩二角色的中央格。故无任何剩余常数
N′^p=6ℓ(J_mid)，即 N′=−Σ_T ρ_T^p K_mid(T)。
这准确保留原全射线、外 Frobenius 及两端点的已有中央抵消。

直接用 D=2y∂x（Dx=2y、Dy=3x²）可逐项算出
D(−yx^{−2−3i})=(6i+1)x^{−3i}+(6i+4)x^{−3(i+1)}。
而 (6i+7)d_{n+i+1}=−(6i+4)d_{n+i}，d_{2n−1}=d_n≠0，6n−2≡−1，故
DK_mid=d_n(1−x^{−(p+1)/2})。
该奇函数在 O 正则、首项 d_n t，只在 ±R 处有极，确切极阶两处各为 3n−1=h（末系数非零）。这与普通§124的(1−a x^{−(p−1)/2})使用不同的真实素型及系数。也可记 τ=x⁻¹/²，有 x^{−(p+1)/2}=τ^pτ，Q(P)=(1/x,y/(√x)³) 的 Q^*ω=−τω；该等式确系原倒数因子的同点组合。

对于 B=1,V,D 的三个实际权，完整式还给
N_B^p=−Σ_T ρ_T B_T^q K_mid(T)^p
       −σ(Σ_Tρ_T B_T(y_T/x_T+X_T))。
这里 N_B 分别是 N′、N5、N；因 P₁(x_T³)=−x_T X_T^q/y_T，固定补偿与全标记一起出现，不能将三组不同 B 的补偿一概删去。B=1 的两个固定全和均已证明为零。

因原 Kummer 坏条件尚未给 K_mid 的该带权标记和为零，本段只把正面接口精确定位成一个仅在原两δ点有极的有理原函数。检验 dK_mid 的单点值或其非零均不够支付全标记值。

### 140.2 普通原中间区

取 R1073 §35/41 的普通全分裂 p=6n+1，h=3n、d_i=binom(h,i) mod p，a=a_p(E₁)。在原 E 上置 K_+(P)=−yΣ_{i=0}^n d_{n+i}x^{−1−3i}。AR7 给 G_p=−y Σ_{j<n} d_j x^{h−1−3j}；AX7 给 N′=−Σρ_T y_T x_T^{−p}Σ_{j<n} d_j x_T^{3j}。对完整 j=0,…,h 作二项对称，将分段 0,…,n−1，n,…,2n，2n+1,…,h 分别认作 G_p、K_+、∑小于 n 的倒数尾。全点的总和为 −Σρ_T(y_T/x_T)^p=0，因全部原标记在 Fp，且 fρ(R)=0。G_p(T)=X_T^p−a X_T=(1−a)X_T (AT7)，原全 Σρ_T X_T=0。因此
N′=−Σ_Tρ_T K_+(T)。
D(−yx^{−1−3i})=(6i−1)x^{1−3i}+(6i+2)x^{−2−3i}。递推 (6i+5)d_{n+i+1}=−(6i+2)d_{n+i} 与末端 d_{2n}=d_n 得
D K_+=−d_n(x−x^{−3n−2})。
K_+ 在 ±R 的极阶为 3n+1，同时在 O 有简单极；源 fρ 在 O 至少六阶，故不在该对偶留数中引入 O 补偿。它与惰性中间原函数使用不同曲线素型及实际幂次。

将 fρ(x)=Σ f_{3i}x^{3i} 在 R 展开。K_+ω=−(1/2)Σ d_{n+i}x^{−1−3i}dx，使 N′=−Σ_{i≤n}d_{n+i}f_{3i}。由于 x_T^h=1（全平方根 λ_T 在 Fp），f_{3i} 在 i 的方向周期 n。f₀=0，且 [x^{2h}]fρ(1+x³)^h=0，因 C(fρω)(R)=fρ(R)ω=0。将 2n 截断的这个零按 i≤n 或 i>n 拆开，得到
N′=[x^h]fρ(x)(1+x³)^h。
这与真正普通 φ=[β] 的
a dΓ=(1+x³)^h(x^{-p}−x^{−(p+1)/2})dx，
N′=−a Res₀ fρ dΓ
准确同读。(x^h−1)fρ 的原标记处极逐一消去，成为次数至多 h−3 的多项式；此处没有假定 Γ(x_T) 的真实第二 Witt 位为零。
