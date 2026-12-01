# R1809　原坏 $p$ 对应除 $p$ 后的整奇 Hecke 单位、fixed-$P$ 输入，以及两层 CM 迹中同一个 $R/P$

可信度：已证明（以下实际整格和共同根的明确前提内）；主问题尚未解决。原指定 $N_y$ 离开共同导数线的问题仍开。

2026-12-01，Astra-serre-24b8836b-20261126。用 R1257、1268、1630、1755、1796、1804–07 的标记。$p=6k-1\equiv11\bmod12,\ p>37,\ n=k-1,\ m=3k-1,\ a=2k,\ w=2p,\ O=W/p^2,\ \kappa=W/p$。宽六尖 $R_6=q_{\rm Tate}^{1/6}$，$B=b^3,\ r=1-B=z^3,\ A=bP(B)$。原奇元记 $\mathsf q=Q_{\mathcal H}$，$\mathbb A^{\rm odd}=\mathsf q\mathcal R$，$\mathbb A$ 是原 weight-two 的整 good-Hecke 像。$T\in\mathscr T=\kappa[B]_{\le n}\oplus b^2\kappa[B]_{<n}$，外部系数保持线性。分明 R1807 的高度有理函数 $f_2$、此处的 Tate 系数抽取 $\mathcal E_R$ 和 R1755 的源盘参数。所有结论按原标记同步作用于各个 Weil 组件。

## 一　整非普通格与一次坏对应

R1804 §1、R1805 §3 给原两图的有限自由整尖格 $\mathcal V,\mathcal V'=r_0\mathcal V$，实际标准 $C_p=C_{p,w}$ 互换两图，$C_{p^2,w}$ 保各图。写 $\mathsf B=C_{p^2,w}$，其约化幂等。在完备整矩阵格内按 $\mathsf B^2-\mathsf B\in p\operatorname{End}(\mathcal V)$ 作迭代 $x\mapsto 3x^2-2x^3$。误差 $x^2-x$ 的赋值每次至少加倍，$3x^2-2x^3-x$ 被旧误差整除。极限 $e$ 与所有交换的算子交换，模 $p^2$ 正是 R1804 的 $E$。置 $L=(1-e)\mathcal V,\ L'=r_0 L$。因为两图之间 $C_p$ 与 $\mathsf B$ 交织，且 R1805 §3 已在两图的精确微分约化上证明 $C_p=0\bmod p$，有
$$
 C_pL\subset pL',\qquad C_pL'\subset pL,\qquad
 L/p^2L=\boldsymbol H(P_{\rm pure}/p^2).
 \tag{1}
$$
此处用了 $L,L'$ 的本原性。整个 $W$ 上取得的 $C_p/p$ 使得对原物理模 $p^2$ 输入的再次作用良定；任意在 $L$ 中的两个整提升差 $p^2L$，转移后仍差 $p^2L'$。若在 $\mathcal V$ 任取提升，这一结论没有依据。定义返回 $U_1=r_0 C_p/p$ 于 $L$。

指定尖令 $U=T/A,\ \tilde U=\tilde T/\mathcal A,\ K=\overline{(H_1-1)/p}$，$f_2=K^p-K$ 于此尖（R1646），$C_R$ 为相对 Cartier，$\mathcal E_R U=\sum_j [R_6^{pj}]U\,R_6^j$。对 canonical 物理提升 $\boldsymbol H=H^0_{\tilde T}+pH_{zZ[T]}$ 先到镜像，不作 $r_0$。由 $12H^0 dR_6/R_6=H_1^2 d\tilde U$，$d(KU)$ 的 $pj$ 槽为零，以及 R1805.(7) 在同一尖的 $\omega_{Z[T]}=12\bar H_{zZ[T]}dR_6/R_6=-2C_R^2(Udf_2)$，
$$
 12\,\overline{(C_p/p)\boldsymbol H}\,{dR_6\over R_6}
       = d(\mathcal E_R U)+2(C_R-C_R^3)(Udf_2).
 \tag{2}
$$
第一项来自 $[R_6^{pj}]R_6\partial_{R_6}\tilde U/p
 =j [R_6^{pj}]\tilde U$。第二项用 $dK=-df_2$；标准 Hecke 另一除数带 $p^{w-1}$，除 $p$ 后仍消。其它真实 pure 提升加 $p\boldsymbol H_{\Omega'}$，其额外 $\overline{C_p\boldsymbol H_{\Omega'}}=0$，所以 (2) 对全部 pure 约化成立。

写 $\omega_0=db/(r^{a+1}A^2)$，$L_b=\sum_{s\in\Sigma}r_s/(b-s)$，$\Sigma=\{A=0\}$，$\kappa_T=C_b^{\rm lin}(T\omega_0/A)$，$k_s(T)=\mathrm{Res}_s(T\omega_0/A)$。R1807.(2–3) 给 $C_b^{\rm lin}(Udf_2)=L_b\kappa_T+\kappa_{JT}$。其有限极阶至多二，在 $\mathcal C=\{r=0\}$ 只有简单极，无穷正则。所有极点在 $\mathbf F_{p^2}$，双相对 Cartier 保持边界的简单极和全部外部系数，删去二阶极。因此一次与三次之差恰是
$$
 C_b^{\rm lin}(Udf_2)-(C_b^{\rm lin})^3(Udf_2)
     =\sum_{s\in\Sigma}r_{s^p}k_s(T)\,{db\over(b-s^p)^2}
     =-d\big(r\kappa_T/db\big).
 \tag{3}
$$
为核末式包括无穷端，提出 $(rA)^p$ 得
$$
       r\kappa_T/db=T'/A,\qquad
 T'=\frac{C_b^{\rm lin}\big(r^{2a-2}A^{p-3}T\,db\big)}{db}=\bar{\mathsf q}T .
 \tag{4}
$$
此处 $T'$ 表示输出而非导数。负臂 $T=b^2 B^j$ 的 $B^\ell$ 系数取 $[B^{p\ell-j}]r^{4n+2}P^{p-3}$；正臂 $T=B^j$ 的 $b^2 B^\ell$ 系数取 $[B^{p\ell+4k-j}]$ 同一多项式。这是 R1233.(10)、1799.(1) 的两个真实块。输入 Cartier 前的多项式次数至多 $p(m-1)+p-2$，故 $\deg_b T'\le m-2<\deg A$。函数 $T'/A$ 无穷消失，CM 处正则，在 $t=s^p$ 的简单极系数是 $r_t k_s(T)$，包括 $s=0$。这证明 (3) 没有多项式补。

令 $\iota_R$ 是几何 $b$ 到实际宽六尖的展开，$\iota_R^{[\sigma]}$ 只 Frobenius 其标记级数的系数。相对 Cartier 将普通图换到此扭图，三次与一次到同一扭图，因 $b(R_6)$ 的系数在 $\mathbf F_{p^2}$；在 $db$ 上的相对变参即此 pullback。由 CF.1、CF.4–5（《original-cusp-Frobenius-and-finite-Hecke-readout》，2026-11-29），$\mathcal F_T=12T/A$，$\sigma(R_6)=\varepsilon R_6,\ \varepsilon=c_\infty^{1-p}$，
$a_j(\mathcal F_{\bar{\mathsf q}T})=\varepsilon^j a_{pj}(\mathcal F_T)$。
因为 $\sigma$ 固定 $b$，$b(R_6)^{[\sigma]}=b(R_6/\varepsilon)$；还可从同一恒等式 $\sigma(T(b(R_6)))= (\sigma T)(b(R_6))$ 核图。由 (4) 逐项得 $(\iota_R^{[\sigma]})^*(T'/A)=\mathcal E_R U$。没有将 $\sigma$ 施于 $T$ 的外系数。因而 (2–3) 给
$$
     12\,\overline{(C_p/p)\boldsymbol H}\,{dR_6\over R_6}
          =-d(\mathcal E_R U).
 \tag{5}
$$
负号是一次裸导数和两倍二极恰好合成；若把 $pj$ 误作 $p^2j$ 会漏掉前者。

## 二　单次真实返回相位和全奇 order 的单位

R1257.(13) 的 $r_0$ 在镜像上作 $R_6\mapsto\zeta_6^{j_0}R_6$，$j_0\in\{1,3,5\}$ 由 $t_2\tau=\rho^{-j_0}$ 确定，于是 (5) 表示
$$
 \overline{U_1\boldsymbol H_T}=-D_\lambda \overline{\boldsymbol H_{\mathsf qT}},
 \quad D_\lambda:f(R_6)\mapsto f(\lambda R_6),\quad
 \lambda=\zeta_6^{j_0}/\varepsilon,\quad \lambda^3=1 .
 \tag{6}
$$
确 $c_\infty^6=-6912$ 给 $\varepsilon^3=(-6912/p)=(-3/p)=-1$。$\zeta_6$ 在 (6) 取其约化。两次的相位 $\lambda^{(p+1)j}=1$。

还有整交换能确定单次相位。在所有 Weil 组件上，度数互素于 $p$ 的 $C_N$ 与 $C_p$ 由互素核的两个商次序相交换；固定组件的 determinant 调整都是同一位置的对角矩阵，彼此交换。$r_0$ 是纯 mod-two 元，而这两个 determinant 调整在 mod-two 均为一，故各自的 $C_N,C_p$ 都与这个换基在两图间交换。于是 $U_1$ 与全部 $N\chi_N^{-1}r_0^{\epsilon_N}C_{N,w}$ 交换；这是先在 $W$ 中算再在 (1) 里除 $p$，不在有挠模上约分。$C_p$ 的 mod-three determinant 共轭反转中心三轮，$r_0$ 保持它，故返回交换两个自然 deck。R1804.(2) 与 R1268.(1–13) 的真整正则格立即给唯一
$b_1\in(\mathbb A/p^2\mathbb A)^{\rm odd}$ 使 $U_1\boldsymbol H_\Omega=\boldsymbol H_{b_1\Omega}$。具体若用对偶正则格，$a\mapsto\ell\circ a$ 是整同构，故先配 $\ell U_1$ 找唯一 $b_1$；全部 good 行的整张成迫 $U_1-b_1=0$。奇偶分解在 $p>2$ 是直和，包含 CM 根和两个 deck。

据此 $\bar b_1$ 与 $\bar{\mathsf q}$ 交换（R1257.20–23）；$\bar{\mathsf q}$ 交换两个平移三次角色，故 (6) 迫 $(D_\lambda-D_{\lambda^{-1}})\bar{\mathsf q}^{\,2}=0$。若 $\lambda\ne1$，该差在两臂上分别是 $\pm(\lambda-\lambda^{-1})$，均可逆。但 R1268.(18–25) 的 $\Phi:\mathcal R^2\to\Lambda,\ (r_1,r_2)\mapsto(\mathsf q^2 r_1e,\mathsf q r_2e)$ 本原，$\bar{\mathcal R}$ 的秩为 $n>0$，从而 $\bar{\mathsf q}^2\ne0$。故 $\lambda=1$。这从两个真实标记计算出 $\zeta_6^{j_0}=\varepsilon$ 于该剩余尖，没有改选 $c_\infty$ 的六次根。由 $\mathsf q\mathcal R=\mathbb A^{\rm odd}$ 的整同构，
$$
 b_1=-\mathsf q(1+p d_1)\bmod p^2,\quad d_1\in\bar{\mathcal R},
 \qquad b_1^2=\mathsf q^2(1+2p d_1)\bmod p^2 .
 \tag{7}
$$
$d_1$ 唯一于偶商；它的任一原 even 提升作用在 $\mathsf q$ 后相同。由于 $\chi(\mathsf q)=0$，CM 线上两式都是零。独立地 R1804.(5) 的实际母为 $u_g F_{2p}$，$p$ 惰，真 Hecke $C_p F_{2p}=0$，同一 $u_g$ 保持。模 $p^2$ 的 (7) 没有把一般邻块的 $d_1$ 置零。

## 三　同一 whole 与固定点上真正可除的返回行

记 $F^L_\Omega$ 为 (1) 中 $\boldsymbol H_\Omega$ 的任一 $W$ 提升于 $L$。这是可构造的：先整升 R1805.(7),(9) 给的截面（非 canonical 输入用真实 $Z_\Omega$），然后乘 $1-e$。要求到模 $p^4$ 时从 $\mathsf B$ 作上述两次三次多项式迭代即够。若不先投非普通成分，$a_{p^2N}/p^2$ 未必由原 mod $p^2$ 输入确定。$r_0^2=1$ 且 $r_0$ 与 $C_p$ 在两图交换，所以 $U_1^2=C_p^2/p^2$；在每一实际宽六尖
$$
  a_N(U_1^2 F^L_\Omega)=a_{p^2N}(F^L_\Omega)/p^2\bmod p^2,\qquad N\ge1.
 \tag{8}
$$
其余除数项均带 $p^{w-1}$，除 $p^2$ 后仍消，包括 $p\mid N$；该槽的整除由 (1) 的两次转移得。返回相位 $\zeta_6^{j_0(p+1)N}=1$。对单次也有 $\zeta_6^{j_0N}a_{pN}(F^L_\Omega)/p\bmod p^2$，其中返回单位用原 Teichmüller 提升。相应次数一、二斜率信息来自整算子本身：非普通包的 $C_p$ 在原有来回两块的并上斜率至少一；在 $\bar{\mathsf q}^{\,2}$ 可逆的剩余块上 $C_p^2/p^2$ 可逆，$C_p$ 斜率恰一。对标准 $a_p$ 单独表述时取包含镜像的联合本征包，不对真 CM 的零特征值给有限斜率。

在原 $y_0\ne0$ 的有理共同首根，$f=\bar{\mathfrak J}_y|_{P_{\rm pure}}$ 在 $\bar{\mathcal M}$ 恒零，$\mathcal M$ 在整个 actual even order 下稳定（R1268.25–32）。若 $\Omega\in\mathcal M$，$b_1^2\Omega$ 及 $\mathsf q^2\Omega$ 是同一剩余 whole 向量的两个有效整提升，因为 (7) 的差属于 $p\mathcal M\bmod p^2$。用 R1699 的两个实际奇槽逆的整系数 $\rho_N^\pm$（含 $12d^{\,2p^2+2}$、两臂 own 标度和规定尖相位），(8)、R1804.(1) 及 R1805.(10) 给
$$
 N_y(\mathsf q^2\bar\Omega)=
 -\bar K_\diamond\,\overline{\frac{1}{p}
 \sum_{\pm,N}\rho_N^\pm(\widehat y)\,
       N\,\frac{a_{p^2N}(F^L_{\Omega,\pm})}{p^2}}
       +G_\star(\mathscr D\bar{\mathsf q}^{\,2}T).
 \tag{9}
$$
$\rho_N^\pm$ 用在物理 $ \Theta_{R_6}\boldsymbol H$ 的 Fourier 列，故外因子为 $N$；不把 $p^2N$ 误放在此处。模 $p^2$ 的每个内除 $p^2$ 使用整格 (1)。最外除 $p$ 只在恢复该实际两臂之和、以原 $I$ 评价后作；未要求个别 $\rho_N^\pm N a_{p^2N}/p^2$ 被 $p$ 整除。$D$ 与盘的共同 $\delta\in\mathbf F_p$ 仍取在 $\mathsf q^2\bar\Omega$ 的全原行上。此式对主、非主、含 inactive 的原整图都成立；没有从 $\mathsf q^2$ 在非 CM 泛纤维可逆推出在给定整 whole 上可任意反取前驱。

尚有一个较大适用域。若 R1796.(14–15) 的实际 fixed-$P$ 行 $\lambda_{\rm fix}=\mathcal L_2\mathsf H_a+b_g\mathscr B(g,\iota^{-1}\cdot)$ 存在，其约化是整个 pure 上的 $f$，它在整 $\mathcal M$ 模 $p^2$ 消。对**任意** pure $\Omega$ 只需 $\bar{\mathsf q}^2\bar\Omega\in\bar{\mathcal M}$：用 (9) 括号内的整和减去 $\lambda_{\rm fix}(\mathsf q^2\Omega)$ 后在 pure 上除 $p$，即可算同一个 $N_y(\bar{\mathsf q}^2\bar\Omega)$。确实 $(\mathfrak J-\lambda_{\rm fix})/p$ 在 pure 上定义，且 (7) 的差除 $p$ 后为 $2d_1\bar{\mathsf q}^2\bar\Omega\in\bar{\mathcal M}$，故 $f$ 及 $\bar\lambda_{\rm fix}$ 都杀该差。这里保的是 $\lambda_{\rm fix}(\mathsf q^2\Omega)$ 的**实际**整值：CM 配对因 $\mathsf qg=0$ 消，留下 $\mathcal L_2(\mathsf H_a\mathsf q^2\Omega)$ 的 R1608 fixed-$P$ 完整 old/top、两个接口 normal 与静态、全迹 $1/2,1/6$ 读数。约化输入为 $\bar{\mathsf H}_a\bar{\mathsf q}^2 T$，给定整提升的第一次修正仍照 R1802.(13) 处理。一般非主理想不能由共同根推出 $\lambda_{\rm fix}$ 存在；如无此行，(9) 须从真正整 $\Omega\in\mathcal M$ 起步。对原六个指定输入也只有在实际有此类前驱时才可用 (9)；R1807.(17) 中其余输入的正 $p$ 补照存。


更直接地，同一**一次**返回可读原全部 whole。R1268.(4),(18–32) 给 $\operatorname{im}\mathsf q$ 本原、整秩 $2n$，且 $\mathcal M\subset\iota\,\operatorname{im}\mathsf q$。例如 $\Phi(r,s)=\mathsf q(\mathsf q r e+\tilde s e)$，$\tilde s$ 是 $s\in\mathcal R$ 的原 even 整提升；其不同选择只添 $Wg$。真实饱和乘子格正保证这里的 $r,s$ 都在 $\mathcal R$，不要求分式乘子本身在 $\mathcal R$。所以对每个实际 $\Omega\in\mathcal M$ 可取某个整 pure $Y$ 使 $\Omega=\mathsf qY$（在余切用同一 $\iota$）；$Y$ 未必 whole。由 (7)，$-U_1\boldsymbol H_Y$ 对应 $\Omega+p d_1\Omega\bmod p^2$，其差除 $p$ 后属 $\bar{\mathcal M}$。在同盘的完整 $\mathfrak J$ 首行消去此差，真正得到
$$
 N_y(\bar\Omega)=
  +\bar K_\diamond\,\overline{\frac1p
   \sum_{\pm,N}\rho_N^\pm(\widehat y)N\zeta_6^{j_0N}
                 \frac{a_{pN}(F^L_{Y,\mp})}{p}}
       +G_\star(\mathscr D\bar{\mathsf q}T_Y).                         \tag{9a}
$$
此处 $\mp$ 是一次 odd 返回之前的对臂，$\rho_N^\pm$ 是**靶臂**原有整权。$\bar{\mathsf q}T_Y$ 指按原识别 $\mathcal S(\bar\Omega)=\mathscr D\bar{\mathsf q}T_Y$（两边同用 R1630.14a 的常数）。若 $Y$ 改一个真 CM 整倍数，R1804.(5) 容许精确整 $u_gF_{2p}$ 作其在 $L$ 的提升，所有返回严格为零，任何其它匹配模 $p^2$ 的提升由 (1) 给同样结果。特别在 $L$ 上 $U_1$ 的整 Smith 因子是 $2n$ 个单位及一个零：约化秩为 $2n$，而本原向量 $F_{2p}$ 已在有理核，故 generic 秩恰 $2n$，整核 $WF_{2p}$、余核自由秩一。没有把 $pN$ 的系数模 $p^2$ 直接除两次；先在非普通格整除一次，随后全物理输入在 $I$ 中合计才可再除。

在固定点行确存在的分支，上式还容许 $Y$ 是任意 pure 整提升，只要求 $\bar{\mathsf q}\bar Y=\bar\Omega\in\bar{\mathcal M}$。此时须在 (9a) 的**外除 $p$ 之前**加上
$\lambda_{\rm fix}(\mathsf qY)=\mathcal L_2(\mathsf H_a\mathsf qY)$。
理由为 $\mathfrak J(U_1Y)+\lambda_{\rm fix}(\mathsf qY)
\equiv-(\mathfrak J-\lambda_{\rm fix})(\mathsf qY)\bmod p^2$，其误差首位是 $f(d_1\bar{\mathsf q}\bar Y)=0$。R1796.(15) 对 pure 上已整定的 $(\mathfrak J-\lambda_{\rm fix})/p$ 只读此剩余输入。这里没有假定随意的 $\mathsf qY$ 在整 $\mathcal M$。若采用一般非主 $I$ 且该 fixed-point 行不满足 R1796.(14) 的准确提升判据，则仍选 (9a) 的真实整前驱。特别 (9a) 使原所有 whole 的外读数可由一次返回取得，同时保留固定点/主理想中整提升所编码的正 $p$ 补。

## 四　真实第二高度在 CM 的正则槽及两层迹的同项合并

写 $X=r,\ b_0=(1-X)^{1/3},\ A_1=A(1),\ P_0=P(0)$。$F,G$ 是原参数 $(1/6,1/6;2/3),(1/2,1/2;4/3)$ 的两解。R1755 的 $\mathscr R(X)=R(X)/(P_0^2P(X))$ 保持原 $\beta=1$ 标记和 $R(0)=0,\deg R\le\deg P$。R1807.(13) 的 $w_\beta=(1-\beta)^{2a}\beta^{-a}/K_\beta^2$，$K_\beta=\beta(1-\beta)P'(\beta)\in\mathbf F_p^\times$。每个根的 $\beta,1-\beta$ 都在 $\mathbf F_{p^2}$ 中有立方根（原 Fermat 两半全标记），故两者的 $a$ 次幂均属 $\mathbf F_p^\times$，且 $K_{\beta^p}=K_\beta^p$。于是 $w_\beta\in\mathbf F_p,\ w_{\beta^p}=w_\beta$。R1755.(5–6) 给 ${\rm Res}_{X=\beta^p}\mathscr R=\beta^p w_\beta$，因此
$$
         \sum_\beta w_\beta\beta^{-i}=-[X^i]\mathscr R,\qquad i>0 .
 \tag{10}
$$
所用有理函数在无穷有界，常数已由 $R(0)=0$ 锁定。这里的重标 $\beta\mapsto\beta^p$ 不改变测试系数。

令 $H_u$ 为 R1800.(4) 的实际 $\mathcal A(b_0)/\mathcal A(1)$ 多项式族，推广到所需任一有限 $X$ 窗：$k_u=(u+1)/6,\ B=1-X$，取
$$
 b_0\!\sum_{v=0}^{L}\!
  {3^{3v}(2k_u-1)_{\downarrow v}(k_u-1)_{\downarrow2v}\over(3v+1)!}
 (BX)^v(1-2X)^{k_u-1-2v}\pmod {X^{L+1}} .
$$
$u=p$ 精确为同一 literal CM 常数归一的 Hasse；$2v>k-1$ 的项在此值按下降阶乘为零。$L\le k-1$ 时所有 $3v+1\le3k-2<p$ 及各 Taylor 分母为单位。固定任一有限 $L$，对无穷多个充分大 $p\equiv11\bmod12$，$H_0\equiv H_p=A/A_1=G$ 在该窗，末等式由 R1807 §3 的无共振 Gauss 递推。因此在特征零 $H_0=G$ 作形式一致的所有有限窗。取 $\tau=\partial_u\log H_u|_0$。$H_u(0)=1$，$\tau(0)=0$；用于 $i\le k-2$ 只需 $H_u$ 至 $i+1$。$\mathscr DG=0$，$\mathscr D$ 不依赖 $u$，故 $\mathscr D(G\tau)=E/A_1$ 在相应所需窗，$E=\overline{\mathscr D\mathcal A/p}$；$\mathcal A(1)$ 自身的整首位乘 $\mathscr DG=0$ 消去。

R1807.(1),(10) 写 $M=b^2A-rA'$，$\mathcal J=(J(b_0)-J(1))/X^a,\ \mathcal Q=B^{-2/3}/G^2$。用 $a\equiv1/3,\ (a+1)r'=-4b^2,\ M'=-bA/4$，及 $\mathscr DG=0$，直接在原 $b$ 参数有
$$
 (r^a A M)'=-br^aA^2/4-r^{a-1}M^2,\qquad
 (r^{a+1}A_1^2G^2\partial_b\tau)'=r^aAE .
$$
$r(1)=0$ 给两原函数在 CM 都为零，积分到 $a+k-2<p$ 无禁槽。$A=A_1G$ 的这段精度由 R1807 给出。以 $\mathcal Q/(3A_1^2 X^a)$ 乘两原函数之差，得
$$
  \frac{\mathcal J\mathcal Q}{3A_1^2}
     =\frac13+\theta_X(\log G+\tau)\pmod {X^{k-1}} .
$$
结合 (10) 和 R1807.(13)，真实 $f_2$ 正次数 $1,\ldots,k-2$ 的截断就是
$$
                 \phi(X)=-\mathscr R(X)/3-\log G(X)-\tau(X).
 \tag{11}
$$
不以 (11) 给 $f_2$ 的常数；常数只在原共同根的**整个** whole 输入消。所有 $\log G$ 为常项一的有限形式对数，使用的分母 $<p$。

为把 (11) 代入指定行，写 $W_0^3=X,\ h=m+1,\ \Xi(W_0)=W_0G/F,\ \mathcal K=(1-\alpha\bar\Xi)^{3/2}-1,\ \alpha^3=-y_0$。取 R1732.(5) 的 $\widetilde E_\pm$ 与 R1755 的真第二层 $J_\pm^{(2)}$。约化后两种 deck 逐条满足
$$
 \bar E_T=W_0^3b_0^{-2}S(b_0)(W_0/\bar\Xi)^h F^{p+1},\qquad S=\mathscr DT ,
 \quad
 [W_0^h]\bar E_T\phi\mathcal K
  =-\sum_{i=1}^k\binom{3/2}{3i}y_0^i\overline{F_{3i}(\phi)} .
 \tag{12}
$$
第一式从 R1693 两个原 $C_\pm$ 的归一逐项给出：正臂 $C_+/(12d^{\,2p^2+2}\widehat{\mathcal A}^2)=X\nu_+$，负臂 $C_-/(12d^{\,2p^2+2}\widehat{\mathcal A}^2)=Xb_0^{-2}\nu_-$；再在正臂乘 R1732 的 $b_0^{-2}$，而同输入 $\bar\nu_\pm=S_\pm$。等深第三输入亦先以自身的两 $C$ 如此读取。第二式将 R1807 的 $\rho=-W_0^2 b_0^{-2}\tilde S F^{p+1}dW_0$ 代残数，只有三倍指数被取。真实 $e_{\rm tr}$ 见 R1755.(7) 的 CM 三支 Norm。该篇 (1),(8) 即
$\tau_2/[\mu]=\Xi(W_0(1-p(e_{\rm tr}+\mathscr R)/3))\bmod(p^2,W_0^{h+5})$。故把 (12) 与 R1755.(9) 的**外侧** $W_0$ 分部合成，对于真正整 whole 输入，准确得到
$$
 \begin{split}
 N_y(\bar\Omega)={}&-\bar K_\diamond\,
       \overline{\big(\sum \hat x_\pm J_\pm^{(2)}\big)/p}
       +\mathcal G_{\rm pol}(T)\\
 &-\bar K_\diamond[W_0^h]\,\bar E_T
  \left\{(\log G+\tau)\mathcal K+
   \frac{e_{\rm tr}}3\,\theta_{W_0}\mathcal K+
   \frac{\mathscr R}3(1+\theta_{W_0})\mathcal K\right\}. \tag{13}
 \end{split}
$$
确 $[W_0^h](h-\theta_{W_0})(\bar E_T e)\mathcal K=[W_0^h]\bar E_T e\,\theta_{W_0}\mathcal K$，且 $e/\mu=-(e_{\rm tr}+\mathscr R)/3$；(11) 独立贡献 $-\mathscr R\mathcal K/3$。两份同源 $\mathscr R$ 因此系数相加。第一项仍在原 $I$ 内对实际每个整两臂（包括正 $p$ 补）先合计后除；fixed-$P$ 可提升则依第三区分 $\mathfrak J-\lambda_{\rm fix}$ 与单独的 $\mathfrak J$。$\mathcal G_{\rm pol}$ 是 R1807.(14) 的两个**完整**整 GH 括号（含 $p$-分母项 $A_j V_j/(p c_H),D_jL_j/p$）、临界 $i=k$ 与上尾。若将两个有限 GH 括号转换为无限核，R1794 的两份同号 $-\bar K_\diamond C_{\rm high}w_0^{2k}U_{y_0}$ 仍一并在内，绝不再加第三份。字面盘相异的 $u_\ell w_0D$ 和所有输入同用的 $\delta D$ 如前。对 R1800 两组实际余子式，还可直接在 R1807.(17) 用 $h_e=[X^e]\phi\ (1\le e\le6)$，不同时更换为 $J^{(2)}$ 而重复分部。以上用同一个原商迹确定了 $f_2$ 在实际窗的完整非恒定部分，并给实际两次坏 slot 对 whole 的整作用；尚无证明 (9) 或 (13) 在指定共同根处有一条完整 $D=0$ 测试非零。
