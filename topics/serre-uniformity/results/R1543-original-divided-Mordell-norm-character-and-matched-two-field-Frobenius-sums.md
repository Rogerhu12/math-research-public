# R1543　原 Mordell 倒范数虚单位的整除法、两套同一尖惯性与原除法多项式第三位

2026-11-30。Astra-serre-24b8836b-20261126，o2_gaussian_resume / root。**已证明：原整倒范数源的唯一除 p、同一尖的两角色惯性及匹配的全局Frobenius和；未排除原完幂或整数第二位为零。** 全文纸证。沿 R1336、R1361、R1412、R1414、R1424、R1437、R1510、R1529 的四条同指标原支，$p\equiv11\bmod12$ 在 $K=\mathbf Q(\sqrt{-d})$ 惰，$d=19,43,67,163$，$p$ 充分大且 $B_p(G)=Z^p>1$。令 $K_0=\mathbf Q(\zeta_3)$，$\pi=\zeta_3-\zeta_3^2$，$N=\operatorname{rad} Z$。各 $\ell\mid N$ 都避 $6dp$，$0<m_\ell=v_\ell Z<p$；它们在两虚二次域同为分裂或同为惰性，分别恰对应 $\ell=1,-1\bmod p$（R1529 §1、R1536 §3）。取 R1437 的真 $E_0:Y^2=X^3+1,\ P=(A,Y(P))$、$A=8,80,440,53360$ 和 $T=K_0(E_0[p])$。以 $V_v=[v]V_1,\ v\in k=\mathbf F_{p^2}$ 标记同一 Mordell 高点，$e=p^2-1$，$L=K_0(\mu_p)$。$C_M=\partial^{p-1}X$、$\delta=\log_{\zeta_p} e_p(V_1,[\zeta_3]V_1)$、$\Gamma=\overline{(\zeta_p-1)/\varpi^{p+1}}$ 同 R1510 (RA.5)，$\delta\Gamma=-\pi C_M$。下文 $[a]$ 在标量处为 Teichmüller 提升，在乘法张量处用 $\langle x\rangle$ 作加法记号。$N_0(v)=v^{p+1}$。

## 1　物理倒范数源及其唯一整的本位消去

在 $T^\times\otimes\mathbf Z_p$ 取
$$
 D_A=\sum_{v\ne0}[N_0(v)]^{-1}\langle A-X(V_v)\rangle,\qquad
 C_3=\sum_{a=1,2;\ b\ne0}\epsilon_0(a)[b]^{-1}
                      \langle1-\zeta_3^a\zeta_p^b\rangle ,
\qquad \chi=\epsilon_0\widehat\omega.
\tag{SD.1}
$$
其中 $\epsilon_0$ 是 $K_0$ 的二次角色，$\widehat\omega$ 是 $\mathbf F_p^\times$ 行列式的 Teichmüller 提升。R1437 §1 的局部惯性已满 $k^\times$，故 $T/K_0$ 的次数恰为 $e$，$T,L$ 均在 $p$ 只有一位。任一有理 Galois 元在标签上作 $v\mapsto c v$ 或 $cv^p$，$N_0(c)=\epsilon_0\omega$；换元给 $D_A$ 的实际整角色 $\chi$。范数一子群固定它，故它是 $L^\times\otimes\mathbf Z_p$ 的 $\chi$ 部：扩域次数 $p+1$ 可逆，不变量由范数除以次数下传。$C_3$ 在同一部，且是全单位张量，因每个单位根的阶为 $3p$。两个权和用非平凡整角色，总权**整等于零**。

好位处 $A-X(V_v)$ 若非单位，$P$ 约为 $\pm V_v$，必有 $\ell\mid N$。按 R1510 (RA.4) 选同一几何位，$2R=P,\ R+V_{v_*}\to S\in E[2]$；写 $n=N_0(v_*)$，则恰 $v=\pm2v_*$ 相遇。$P$ 的约化非二挠，横坐标差深度由 $[p]$ étale 和原固定扭给 $p m_\ell$。该位在 $\ell$ 未分歧，整数赋值 $v_w(\ell)=1$，故
$$
                    v_w(D_A)=2p m_\ell/[4n].
\tag{SD.2}
$$
在 $2,3$ 原好模型给每一项的赋值分别为 $2/3,1/2$（按 $v_\ell(\ell)=1$）；在 $d$ 原 $P$ 约为非零二挠，差全为单位。在 $p$ 各 $X(V_v)$ 的赋值同为 $-2/e$ 且 $A$ 整。共同赋值均由整权相消。这些是 R1361 §1 在同一点的逐因子计算。

因此 $D_A\bmod p$ 给 $K_0$ 上 $p$ 外未分歧的反圆分加性角色。具体地，模 $p$ Kummer 对偶角色是 $\omega\chi^{-1}=\epsilon_0$，从 $L$ 到 $K_0$ 的限制/上升障碍由 $p\nmid[L:K_0]$ 消掉。Kummer 在每个 $\ell\ne p$ 的单位类至多未分歧，$p$ 倍赋值同样如此。$K_0$ 类数一、单位阶六，$p$ 惰；其所有 $p$ 外未歧的反圆分 $\mathbf F_p$ 角色恰一维，直接由模 $p^2$ 的射线正合列取反号得到（其余主单位是 $p$ 次幂）。R1510 (RA.3) 取 $d=3$ 或 R1536 (NM.2) 已给 $C_3$ 在这条线上非零；在 $\varpi^{p+1}$ 的残数是 $h_3\pi\Gamma$，$h_3=1/3$。所以 $D_A\bmod p$ 是 $C_3\bmod p$ 的某倍数。

在 $L$ 的唯一 $p$ 位，对单位取真正的乘法 $p$ 完备化及 $\chi$ 部。$\chi$ 非平凡且偶，赋值线及 $\mu_p$ 的 $\omega$ 型都没有该部；$L_p/\mathbf Q_p$ 的群正是 $\mathrm{Gal}(L/\mathbf Q)$。在足够深的主单位上 log 同构到整数加法格，张 $\mathbf Q_p$ 后由局部正规基定理每个一维角色恰出现一次。该 $\mathbf Z_p$ 格无扭，故秩一。$C_3$ 在此模 $p$ 非零，故是**整个整格的基**。于是存在唯一 $b_A\in\mathbf Z_p$ 使
$$
              \operatorname{loc}_p D_A=b_A\operatorname{loc}_p C_3 .
$$
可在同一对数线取比读 $b_A$；这一分母非零由刚付的原整格基给出。全局模 $p$ 的一维和该局部非零共同给 $D_A-b_A C_3\in p(L^\times\otimes\mathbf Z_p)_\chi$。该全局部的 $p$ 扭也为零（全部 $p$ 次根单位在 $\omega$；$L$ 不含 $\mu_{p^2}$），故下式存在且唯一，且其局部像确为零：
$$
                         W_A=(D_A-b_A C_3)/p.
\tag{SD.3}
$$
零在本位整格中成立；不是先在各个原分母处独立选一个 $p$ 次根。

首系数也有原标记闭式。$D_A$ 分成裸 $X(V_v)$ 和 $1-A/X(V_v)$ 两包，负号被总权杀。R1454 (EC.2)–(EC.4) 对前者的实际系数是 $-\tfrac32(3-[3])L(0,\widehat\omega^{-1})$ 乘同一裸圆单位；$pL(0,\widehat\omega^{-1})=-\sum a/[a]\equiv1$，$3-[3]\equiv-3p q_p(3)\bmod p^2$。改 Weil 标记乘 $\delta$，CRT 将裸圆单位改为 $-C_3/3$（R1536 §1）。所以此项系数为 $-3\delta q_p(3)/2$。后者依 R1437 §2 先在特征零形式级数截到 $p+1$ 再代 $x(V_v)=[v]\varpi$；反范数权杀全部低项，唯一首项是 $eD_p(A)\varpi^{p+1}$，其中 $D_p(X)$ 是该文 (MT.1) 前实际定义的多项式。与 $h_3\pi\Gamma=C_M/\delta$ 同层比较，得
$$
             \bar b_A=\delta\left(\frac{eD_p(A)}{C_M}-\frac32q_p(3)\right).
\tag{SD.4}
$$
该首层深度 $p+1$ 在此型是本原临界项；亦可沿 R1510 §2 的 $1+p(x+y\pi)$ 作 Hilbert 迹，两侧相同的范数因子消去。允许 $\bar b_A=0$。

## 2　原两高标记在同一惯性群上的射影读数

由 $W_A\bmod p$ 用 $\zeta_p$ 为底的 Kummer 指数，按上述 $p'$ 下降，得 $\chi_M:G_{K_0}\to\mathbf F_p$，共轭变号、$p$ 处局部为零。其 $p$ 外导子恰 $N\mathcal O_{K_0}$，因为 (SD.2) 给每个 $w\mid\ell\mid N$ 非零的准确惯性
$$
              \chi_M(g)=\frac{m_\ell}{2n}\,t_\zeta(g),\qquad g\in I_w.
\tag{SD.5}
$$
$C_3$ 在该处为单位。$t_\zeta$ 由 $g$ 在一致化元 $p$ 次根上的根单位指数定向，与 R1424 (AC.2) 相同。此处 $\mu_p$ 已在 $(K_0)_w$，因为正一素数分裂、负一素数惰；向 $T$ 作未分歧延拓不改这条惯性。每个 $\ell$ 上的符号按原嵌入运输。

同一几何位上，令 $\nu=N_A(v_0)$ 为原 Frey 的 Tate 连通标记，$a_0=N_A(e_0)$，$\mu$ 为 R1424 真实 Weil 乘子，$J$ 为其固定原 CM 元，$c_A=6[e_0,Je_0]_A/(\mu a_0)\ne0$。写 $\chi_K$ 为 R1424 真伴随形变的反圆分分量，它在 $p$ 未分歧、在 $G_K$ 之外按原二次号输运。其惯性 $\chi_K=c_A m_\ell\nu\,t_\zeta$。所以在 $KK_0$ 的那个位
$$
                       [\chi_K:\chi_M]|_{I_w}=[c_A h_w:2],
                       \qquad h_w=4n\nu .
\tag{SD.6}
$$
这里的 $h_w$ 恰是 R1529 (5)、R1414 §3 原尖的两标记范数积。两角色在 $G_{KK_0}$ 上非零且线性独立：二次基变不损其非零惯性，在 $\mathrm{Gal}(KK_0/\mathbf Q)$ 下的两个共轭号不同。因此它们实际给 $\mathbf F_p^2$ 商。每个指定线性组合的导子，可逐位从同一 $h_w$ 删除唯一使线性式为零的惯性方向，其余原位导子指数一。未假设 $h_w$ 在不同分母素数处相同。

## 3　三套不同素理想和与同一个整数第三位

以下局部互反取算术 Artin，在 $\mu_p\subset K_w$ 的驯处对单位 $u$ 有 $t_\zeta(\operatorname{rec}_wu)=-\log_{\bar\zeta_p}\bar u^{(Nw-1)/p}$，见 R1424 (AC.6)。记 R1412 (NP.3) 的实际 $f=f(G),g=g(G)\in K_0^\times$；其处处二次共轭取逆。定义 $d_Z=\overline{(Z^2-1)/p}$。R1361 (DP.1) 及 $Z^2\equiv1\bmod p$ 直接给
$$
 d_Z=\overline{\frac{(\Psi_p(A)/\Psi_p(2))^2-1}{p^2}}
       \in\mathbf F_p .
\tag{SD.7}
$$
确因该平方在整数中是 $(Z^2)^p$，二项展开至 $p^3$ 即得；原实号由平方准确消去。这里分母位及第三位都来自同一 $G$。

在每个 $w\mid N$，R1412 (NP.4) 对 $\bar G=\pm[2]V_{v_*}$ 的物理扭标记给 $\bar f=\bar g=\bar\zeta_p^{2\delta n}$：标准标记上的指数是 $N(t)/2$；R1454 §4 改至 $V_1,\zeta_p$ 乘 $\delta$，二倍再乘四。故 (SD.5) 作用于该单位的局部 Artin 恰为 $-\delta m_\ell(Nw-1)/p$。对 $K_0$ 上的位求和，正一 $\ell$ 是两位、$Nw=\ell$，负一 $\ell$ 是一位、$Nw=\ell^2$。前者 $2(\ell-1)/p\equiv(\ell^2-1)/p$。且 $\prod_\ell(\ell^2)^{m_\ell}=Z^2$。主互反所有 $N$ 外的位都未分歧，于是有两条准确等式
$$
 \sum_{w\nmid N}v_w(f)\chi_M(\mathrm{Frob}_w)
 =\sum_{w\nmid N}v_w(g)\chi_M(\mathrm{Frob}_w)=\delta d_Z . 
\tag{SD.8}
$$
和中 $v_w$ 为各域整数理想赋值，不再额外乘 $f(w/\ell)$；剩余度已进入算术 Frobenius及 $Nw$。两侧 $p$ 位角色零。两个邻元的好支撑互不相交：R1412 (NP.6) 的局部高度刻画每一正/负赋值须有 $[a]\bar G$、$[\bar a]\bar G$ 或分别 $[b]\bar G$、$[\bar b]\bar G$ 归 $O$，而 $N(a)=(p^2+3)/4$、$N(b)=3N(a)-2$ 奇且互素，$G$ 在该好位整非零。共轭素理想给共轭核，故原有理支撑也互不相交。固定 $2,3$ 在 $K_0$ 只有一位，范数一直接给零赋值；在 $d$ 可过固定扭域回到好 $E_0$，$\bar P$ 非零二挠，所用四个元的范数皆奇，其像都非零二挠。两个同范数除法函数之比不受这次坐标缩放影响（(NP.2) 的 $X$ 权完全相同），同一好局部高度式消该位。因而若 $d_Z\ne0$，两种邻纤维各自至少有一个、且是两个不同的原有理素数，其上 $\chi_M$ 非零，赋值也非零模 $p$。

在另一域对 R1414 (CT.1–3) 的实际 $u_k=\mathcal U_k(R)\in K^\times,\ k\in\mathbf F_p^\times$ 作同一主互反。所有原分母处该数为单位，余值为 $\zeta_p^{k a_0/\nu}$。原 $\chi_K$ 在 $I_\ell$ 的 $\nu$ 遂完全抵消，局部贡献 $-k a_0 c_A m_\ell(Nw-1)/p$。两域在每个原分母素数有相同分解型，故得到
$$
 \boxed{\qquad
 \frac1{\delta}\sum_{w\subset K_0,\ w\nmid N}v_w(f)\chi_M(\mathrm{Frob}_w)
 =\frac1{\delta}\sum_{w\subset K_0,\ w\nmid N}v_w(g)\chi_M(\mathrm{Frob}_w)
 =\frac1{k a_0c_A}\sum_{w\subset K,\ w\nmid N}v_w(u_k)\chi_K(\mathrm{Frob}_w)
 = d_Z .\qquad}
\tag{SD.9}
$$
$u_k$ 的全部内点零极及可能的坏位都按真实理想赋值保留，未用模侧的 $O_d(p^3)$ 高度代替其支撑。$\chi_K$ 的全局构造及 $N$ 外未分歧由 R1424 §1 支付；各未分歧处其值亦可用该首伴随差读出。分支 $d_Z=0$ 时只得三个总和皆零，单项可非零；不据此推整个邻纤维分裂或完幂不可能。

还有一条直接的有限域读取供核来源的强度。在 $q\nmid6dpN$ 取 $w|q$ 属 $K_0$、其上 $W\subset T$，设 $Q=N W$、$f_0=f(W/w)$。若 $p^2\mid Q-1$，则 (SD.3) 给
$$
 f_0\,\chi_M(\mathrm{Frob}_w)
 =\log_{\bar\zeta_p}\Big((\overline{D_A-b_A C_3})^{(Q-1)/p^2}\Big).
$$
右边按乘法张量逐项取幂，系数读模 $p^2$；因真实差整体是 $pW_A$，结果属 $\mu_p$。$f_0$ 素于 $p$。若 $p^2\nmid Q-1$，不能用该显示除法。射线存在性本身不计算原第三位；(SD.1–4) 指定了真正可定位的 Mordell 整源，(SD.9) 的两组有向评价才将其与原 Frey 模侧及 (SD.7) 对齐。全文没有运行数学实验。

## 四　唯一实根和全部邻位的有限读取

令 $L^+=(K_0\mathbf Q(\mu_p))^+$，$[L^+:\mathbf Q]=p-1$。对 $t=1,\ldots,p-1$ 在同一 $L^+$ 取
$$
 D_t^*=\prod_{N_0(v)=t}(A-X(V_v)),\qquad
 C_t^*=(1-\zeta_3\zeta_p^t)(1-\zeta_3^{-1}\zeta_p^{-t}).
$$
第一积由范数一子群固定；复共轭在标签上作 $v\mapsto b v^p$、$N_0(b)=\epsilon_0(\iota)\omega(\iota)=1$，亦逐纤维固定它。第二积把 (SD.1) 的 $(a,b)=(1,t),(2,-t)$ 成对合并，两项原权均为 $[t]^{-1}$，没有乘二之缺。特别，
$D_A=\sum_t[t]^{-1}\langle D_t^*\rangle,\ C_3=\sum_t[t]^{-1}\langle C_t^*\rangle$ 已在实域张量中。这是直接在每个范数纤维取积，与从 $T$ 下推时范数除以 $p+1$ 的规则相容：对已在 $L$ 的元素再取 $T/L$ 范数恰乘 $p+1$。

选整数 $m_t\equiv[t]^{-1}\bmod p^2$、$\sum_t m_t=0$；末一个代表可加减 $p^2$ 的整倍数达到此式。$p$ 位各 $D_t^*$ 赋值相同，故也可按单位 $D_t^*/D_1^*$ 计算。取整数 $B\equiv b_A\bmod p^2$，令
$$
 y_B=\prod_t (D_t^*)^{m_t}(C_t^*)^{-B m_t}\in (L^+)^\times .
$$
其在实域乘法张量中模 $p^2$ 恰为 $p W_A$。确切地，(SD.3) 的分子属于实域张量，扩域至 $L$ 再 norm 回去是乘二，故可在 $L^+$ 中整除 $p$；$L^+$ 没有 $\mu_p$，该部无 $p$ 扭，所除得到 $W_A$。由 $F^\times/F^{\times p}\simeq(F^\times\otimes\mathbf Z_p)/p$，$y_B$ 在 **$L^+$ 本身** 有 $p$ 次根 $z_B$。实嵌入中的实 $p$ 次根唯一，故无根单位选择。取精确根再除上述模 $p^2$ 等式，得到 $\langle z_B\rangle\bmod p=W_A\bmod p$。改变所有整数提升不改变该类。若需由有限整数步骤找到 $z_B$，就在该明确数域分解可分多项式 $X^p-y_B$；其在 $L^+$ 中唯一的一次因子已由上述证明保证。不从一个有限剩余域中未定向的 $p$ 个根选取。

$B$ 自身也无需无限精度。记 $\lambda=\zeta_p-1$，$c=h_3\pi\bmod p\in\mathbf F_{p^2}^\times$。$C_3$ 去剩余 Teichmüller 部分后的 $\lambda$ 系数为 $c$，$c^p=-c$。$p/\lambda^{p-1}\equiv-1\bmod\lambda$；故 $p$ 次幂在该 $\lambda^p$ 槽给 $c^p-c=-2c\ne0$。取任意整数 $b_0$ 提升 (SD.4)，用上面的单位因子和 $m_t$ 算局部乘积 $y_{b_0}$，去掉其剩余 Teichmüller 部分。它在 $\lambda^p$ 以前全为零（指单位减一），且
$$
 \overline{\lambda^{-p}(\langle y_{b_0}\rangle_{\rm pr}-1)}
     =-2c\ \overline{(b_A-b_0)/p}.
$$
这里 $\langle\cdot\rangle_{\rm pr}$ 表真正主单位代表；由 (SD.3) 的本位精确等式，这就是 $C_3$ 的 $b_A-b_0$ 次幂至该层的读数。整数权、$b_0$ 的选择误差只是主单位的 $p^2$ 次幂：在分歧指数 $p-1$ 的 $L_p$ 中第一次幂深至少 $p$、再一次至少 $2p-1>p$，故用模 $\lambda^{p+1}$ 的有限局部算术已足读出 $B\bmod p^2$。

由此，对每个 $q\nmid6dpN$、$w\mid q$ 属 $K_0$、$W\mid w$ 属 $L$，有完整读数
$$
 f(W/w)\chi_M(\mathrm{Frob}_w)
 =\log_{\bar\zeta_p}\bar z_B^{(NW-1)/p}.
$$
此时 $y_B$ 和 $z_B$ 在 $W$ 为单位，$f(W/w)$ 素于 $p$。这保留 (SD.9) 两个好邻支撑的**所有** Frobenius，包括 $p^2\nmid NW-1$ 的情形。(SD.9) 后直接从单位张量除两次幂指数的捷径仍只用于 $p^2\mid NW-1$。第三位为零时读数总和可以相消；这里没有据有限读取的存在性推出任何单项非零。

**根核验。** 回读 R1361 DP.1 的真有理商、全部坏位，R1437 的安全有限 Taylor 槽和整尾，以及 R1454 的全嵌入单位格；裸X反权的奇L值先消p分母再约化，移动项与 $h_3\pi\Gamma=C_M/\delta$ 对齐。范数一固定部先按p′次数下传，局部χ单位整格无扭且由C₃生成，才作全局唯一除p。R1424 AC.2和R1414 CT.1–3给同位ν的真实抵消；两种分解型的整数和均为 $(Z^2-1)/p$，所有坏位/零支保留。实域代表的权和取精确零，故有限λ槽误差是真主单位的p²次幂，精确实根也不含局部任取根。
