# R1 — 原惰性 Kronecker 插值的共同全局矩阵与完整 Smith 系数理想

2026-12-13。中间结果，G1/G2 未完成。接 2231 会话 R1 的真实 Coleman–Newton 泛函。下述证明把一个真实全局复形、实际通常 Kummer 商和原临界值放在同一个 analytic matrix；不调用 Jaswal 2026-12-09 新稿的 Lemma3.3、Prop6.4 或 Thm1.2 作为黑盒。

## 1. 定理

固定原 $E=E_d$ ($d=137,219$)、良好惰性 $p\ge11$、$K=\mathbf Q(i)$、$O=\mathbf Z_p[i]$。写
$$\Sha(E/\mathbf Q)[p^\infty]\simeq(\mathbf Q_p/\mathbf Z_p)^t\oplus\bigoplus_{i=1}^s\mathbf Z/p^{b_i},\quad1\le b_1\le\cdots\le b_s,\quad r=2+t.$$
这是余有限生成群的分类，不预设整个 Sha 有限。沿用 [2231 R1](../../GPT62-ShaPair-2231-20261213/results/R1-common-newton-functional.md) 的原函数 $G_d$、真实共同读数 $\Phi_d(J)=L(J,G_d)/(4f)$、$f=8d$。在 $A=O\langle J\rangle$（整 Tate algebra）有
$$\Phi_d(J)\in(pJ)^r\prod_{i=1}^s(p^{b_i},pJ)A.\tag{1}$$
若 $\Phi_d(J)=\sum a_kJ^k$，则 $a_k=0$ 对 $k<r$，而
$$v_p(a_k)\ge k+\sum_{i=1}^{r+s-k} b_i\quad(r\le k\le r+s).\tag{2}$$
对 $0\ne j\in\mathbf Z_p$，
$$v_p(\Phi_d(j))\ge r(1+v_p(j))+\sum_i\min(b_i,1+v_p(j)).\tag{3}$$
零赋值为无穷。这里不是逐权 Fitting 下界的拼接，而是一个固定完整复形给出的同一解析系数理想。尤其 $a_2\ne0$ 强迫通常主部有限且 $\sum b_i\le v_p(a_2)-2$。尚未证明原 $a_2$ 在无穷研究 p 上非零。

## 2. 全局与局部共同自由模型

令 $T=T_pE$ 为 O-rank-one representation，$K_\infty/K$ 最大 $\mathbf Z_p^2$ 扩张，$\Gamma$ 为其群，$\Lambda=O[[\Gamma]]$，$\mathbb T=T\otimes_O\Lambda$ 的第二因子由 Galois 逆作用。S 含无穷位、p、坏位及下文一个 good inert smoothing prime $\beta\equiv1\bmod p$。用标准 Iwasawa cohomology perfectness 与 derived coefficient base change（Fukaya–Kato 2006 §1.6；Kataoka–Sano 2024 §3.1）处理
$$C=R\Gamma(O_{K,S},\mathbb T),\quad C_p=R\Gamma(K_p,\mathbb T).$$
核对最小模型振幅：p 处形式群为 uniformizer $-p$ 的 Lubin–Tate 群（二次 Frobenius 为 $[-p]$），tame inertia 在 $T/p$ 上为全部 $(O/p)^\times$，dual residual character 为共轭角色，故两者无不变量。奇坏位是 good $E_1$ 的 ramified quadratic twist，惯性含 -1；2 处 $E_1$ 的 CM conductor 是 $(1+i)^3$，137 的 twist 在 Q2 平凡，219 与 -5 同 Q2 平方类，在 K2 至多 unramified，故原惯性非平凡四次单位仍在。坏位 cyclotomic inertia 平凡，dual 也无不变量。good $\beta$ 的 Frobenius $-\beta\equiv-1\bmod p$，两者无不变量。局部 Tate duality 及 Euler characteristic 给除 p 的有限 S 位 $H^1(K_v,T/p)=0$，滤过给 $H^1(K_v,T/p^a)=0$；p 处 residual cohomology 仅 degree 1，O/p-dimension 2。全局 residual $H^0=0$，K 全虚故 amplitude [1,2]，Euler rank difference 1（一个 complex place）。perfect complex 消去 unit differential entries 后，最小模型的各项秩即 residue-field cohomology dimension。因此可固定
$$C=[P^1\xrightarrow{D}P^2],\quad \mathrm{rk} P^1=m,\ \mathrm{rk}P^2=m-1,\qquad C_p=N[-1],\ \mathrm{rk} N=2.$$
P,N 自由，定位由 chain map $h:P^1\to N$ 表示。对 ground augmentation $\Lambda\to O/p^a$，先将 D 和 h 模 p^a 再取核，严格给出实际 global H1 和 localization（不是先取 H1 再作非平坦 base change）。

## 3. 真实 local Iwasawa 行及 ground Kummer kernel

K class number 1，ray class theory 给 $\Gamma\simeq1+pO$，p 全分歧，局部塔即 $[-p]$ Lubin–Tate tower 的 tame fixed tower（norm group 杀根单位和 -p，后者由全局主理想关系）。BKO JIMJ 2024 §2.1, (2.3)–(2.4) 将 N 经 integral Weil pairing + trace 识别为 twisted norm-compatible principal units 的 tame invariant 模 $U_\infty^*$，同构 $\Upsilon$ 对 O 共轭线性、与 $\Gamma$ 交换。固定 $[-p]$ Tate generator v，对 $x=u\otimes a\otimes v^{-1}$ 的 Coleman power series $\kappa_u$ 取 $g_x=a\kappa'_u/(\lambda'\kappa_u)\in O[[w]]$，其中 $d\lambda$ 为原 invariant differential。norm compatibility 在全体 division points 给 $\prod_{z\in E[p]}\kappa_u(w\oplus z)=\kappa_u([-p]w)$，由 Weierstrass preparation 为 series 恒等；log derivative 给 $\mathcal T g_x=g_x$（正规化 trace）。chain rule 与 inverse Tate twist 互相抵消微分因子，故 $g_{\gamma x}=g_x\circ[u_\gamma]$，其中 $u_\gamma$ 为 lift 在 T 的 CM 角色；tame 不变。亦即 BKO 2021 §2 的 Coates–Wiles equivariance。

用 2231 R1 定义
$$\mathscr L(\xi)=\overline{L(J,g_{\Upsilon\xi})}=\overline{\sum_{l\ge0}\mathcal B_l(g_{\Upsilon\xi})(J)_l}\in A$$
（共轭仅系数）。其 Newton 下界保证 Gauss 收敛；每项 $l>0$ 具有 pJ 因子，故 $\mathscr L(\xi)-\mathscr L(\xi)(0)\in pJA$。由权变换式，$\mathscr L(\gamma\xi)=\phi(\gamma)\mathscr L(\xi)$，$\phi(\gamma)=\exp(J\log(\bar u_\gamma^p/u_\gamma))$。此 $\phi:\Lambda\to A$ 存在：对两个 generators，$\phi(\gamma_i)-1\in pJA$，替换收敛；对 maximal ideal $\mathfrak m=(p,\gamma_1-1,\gamma_2-1)$，等变性与有限生成的幂理想给 $\mathscr L(\mathfrak m^nN)\subset p^nA$，于是等变延伸至完整 group ring。得同一个 A-linear row on $N\otimes_{\Lambda,\phi} A$，不只有限 H 的 lift。

地面 $\mathscr L_0$ 因子化到 $H^1(K_p,T)$，且为 Coates–Wiles constant readout 的共轭。BKO JIMJ 2024 (2.6),(2.8), Lemma2.2(2) 的 Wiles reciprocity：在 tame 层 $\sum_{t\in E[p],t\ne0}g_x(t)=-(p+1)g_x(0)$，而归一 dual exponential 对应此 trace 除 $-p$，故 $g_x(0)$ 为 $p/(p+1)$ 倍 dual exp（dλ normalization）。finite kernel 就是 Kummer。核对 integral image：$E(K_p)/E_1(K_p)$ 大小 $(p+1)^2$ 素于 p，formal log 将 $E_1(K_p)$ 同构至 pO。当地 perfect integral Tate pairing（BKO Lemma2.3）下 dual exp 是 formal log 的对偶；Kummer lattice 饱和，unramified trace pairing 完美，故 dual exp image 恰 $p^{-1}O$，$\mathscr L_0$ 满射 O。$H^2(K_p,T)=0$ 使 reduction base change，饱和 kernel 给对每个 a，$\mathscr L_0\bmod p^a$ 的核恰 usual $E(K_p)/p^a$ Kummer image。

定义同一个方阵
$$M(J)=\begin{pmatrix}\phi(D)\\ \mathscr L\circ(h\otimes1)\end{pmatrix}.$$
有 $M(J)-M(0)\in pJM_m(A)$。对每个 a，$\ker(M(0)\bmod p^a)=\operatorname{Sel}_{p^a}(E/K)$：S 内非 p 位 H1=0，S 外 unramified=usual Kummer at good reduction away p，p 位使用上述实际 kernel。smoothing 位不改变群。

## 4. 全局 Euler system 的 determinant image，不假设 weak Leopoldt

对任意符合 Kataoka–Sano 2024 Def2.2 的 integral rank-one Euler system on an abelian extension containing $K_\infty$ and all maximal p-ray extensions $K(v)$ for $v\notin S$，Thm3.20 适用。核对其 Hyp3.12/13 由 §2；3.14(i) O-rank-one residual，(ii) 取 $\tau=1$；3.14(iii) 的 $K(T_{m,n})K(\mu_{p^m},(O_K^\times)^{1/p^m})K(1)$ 为 abelian（CM role，$\Gamma$，四次单位及 class number1）。p 处 tame inertia 取一个非平凡 Teichmüller element，作用于 $\Gamma$ 平凡，在 T 和 dual 上减 1 为单位，中央元素的 Sah lemma 杀两个 H1。3.16 好位 Frobenius eigenvalue 复绝对值 $\sqrt{Nv}>1$，无幂为 1。basic rank 1，p≥11，Thm3.20 不需要 Hyp3.1。故 Euler system 在 $K_\infty$ 的类 c 属 determinant basic image。

在 §2 自由模型选基，determinant generator 的 contraction 为 $z_j=(-1)^{m+j}\det D_{\widehat j}$；这是 Kataoka Prop3.3/3.4 的 contraction（在每个 finite quotient 同一个 minors construction，inverse limit 相容），且 Dz=0 由重复行展开。故 $c=\kappa z$，$\kappa\in\Lambda$。Laplace expansion 给实际 $F_c(J)=\mathscr L(h(c))=\phi(\kappa)\det M(J)$。不需要 generic full rank 或 primitive basic 的更强主猜想。

## 5. 地面完整 Smith 谱

restriction/corestriction degree2 素于 p；K 上 usual Selmer 的 plus 部分即 Q 上 usual Selmer，[i] 将 plus/minus 互换且保所有 Kummer 条件。故 K 上大小是 Q 上大小平方，而 residue field O/p 有 p² 元。题设 rank2 且 p-torsion 在当地已排除。由 Kummer exact sequence，
$$\operatorname{length}_O\operatorname{Sel}_{p^a}(E/K)=ra+\sum_i\min(a,b_i).$$
M(0) 方阵 kernel 与 cokernel mod p^a 长度相同；其 Smith 指数 e_j 的长度为 $\sum_j\min(a,e_j)$，所有 a 的 successive differences 唯一恢复正有限谱 $b_i$、r 个无穷指标，其余0。把 constant Smith row/column transformations 应用于 M(J)，第 j 列属 $(p^{e_j},pJ)A^m$（$p^\infty=0$），由 multilinearity 得
$$F_c(J)\in(pJ)^r\prod_i(p^{b_i},pJ)A.$$
对 coefficient k<r 必零；r≤k≤r+s 时至多 k−r 个 finite positive columns 选择 pJ，去掉最大 b 的成本差 $1-b_i\le0$，即 (2)；乘任何整 analytic series 仍在该理想。代入 j 给 (3)。

## 6. 直接构造积分 Euler system，并与原 G_d 比较

本节保留 smoothed class，故无需先辨认 canonical Kato Betti generator 或全局 unsmoothing normalization。Jaswal 2612.00903v1 p.46 的局部思路可用，以下使用 JLK 已发表的 norm/distribution 定理与实际 CM twist 独立推导。

### 6.1 integral smoothed class

写 $\mathfrak f_D=(\varphi_D)$ 为原 CM conductor，$\psi_D((a))=a\chi_D(a)$，$\chi_D(u)=u^{-1}$ 对四单位。f=8d 为其倍数且素支撑相同（奇坏位为 quadratic twist conductor，2 处如 §2）。选 rational prime $\beta\equiv3\bmod4,\ \beta\equiv1\bmod p,\ \beta\nmid6d$（Dirichlet），$\psi_D((\beta))=-\beta,\chi_D(\beta)=-1$。把 β 纳入 S，§2 已证其不改变 ground Selmer。令 $\mathcal K$ 为 conductor 素于 β 的所有 ray class fields 的 maximal pro-p parts 之并。

对 finite $F\subset\mathcal K$，conductor $\mathfrak m_F$，取充分大的 n，$\mathfrak M_{F,n}=\mathrm{lcm}(\mathfrak m_F,\mathfrak f_D(p^{n+1}))$，$L_{F,n}=K(\mathfrak M_{F,n})$。CM reciprocity 给 E[p^{n+1}] 定义于 L。JLK arXiv:0804.2828v2 Def3.2/Prop3.3(1)–(3) 的 β-smoothed elliptic units $\zeta_{\mathfrak M}$，在已有 p-power modulus 上其额外 p^r norm 由 distribution 降为当前 theta value；norm 对新素因子 q 为 $1-\mathrm{Fr}_q^{-1}$，对已存在素因子升幂为 compatibility；本 modulus 含 $\mathfrak f_Dp$，值为整数单位。令 $e$ 为 $T(-1)$ 的 O-generator，角色 η=CM character/cyclotomic character，在 $G_{L_{F,n}}$ 上 mod p^{n+1} 平凡（Weil pairing）。定义
$$c_{F,n}=\mathrm{Cor}_{L_{F,n}/F}\bigl(\mathrm{Kum}_{p^{n+1}}(\zeta_{\mathfrak M_{F,n}})\otimes (e\bmod p^{n+1})\bigr).$$
兼容的 generator、norm relation 与 projection formula 给 mod p^{n+1} 的 inverse limit compatibility；均 unramified outside S(F)，有限 H0 系统 ML，得 integral c_F。F→F' 新素 q 的 norm 中 twist 把 $\mathrm{Fr}_q^{-1}$ 乘 η(Fr_q)（在 twisted tensor 上 Fr_q^{-1} 已作用于 e 为 η(Fr_q)^{-1}），故 factor 为 $1-\eta(\mathrm{Fr}_q)[\mathrm{Fr}_q]^{-1}$，恰 KS Def2.2 的 $1-\mathrm{Fr}_q^{-1}[\mathrm{Fr}_q]^{-1}$ on $T^\vee(1)$。q∈S 已在 modulus 中（β 不进入 conductor），无新 Euler factor；同 conductor 用 corestriction 传递性。逐个新因子推广得实际 integral rank-one Euler system，满足 §4；这是 JLK Def3.5/Prop3.6/Lemma3.7 的 finite-coefficient twist 的直接证明，不无解释地把 finite-order η 结果套到无限角色。

### 6.2 actual local norm at p

记 $H=\ker\chi_D\subset(O_K/\mathfrak f_D)^\times$。CM reciprocity 识别 $K(\mathfrak f_Dp^{n+1})=K(E[\mathfrak f_Dp^{n+1}])$：on $(O_K/\mathfrak f_Dp^{n+1})^\times/\mu_4$ action $a\mapsto\chi_D(a)a$ 注入，kernel 为 unit 类，image 恰 $H\times(O_K/p^{n+1})^\times$（CRT 取 a≡h,b）。故到 $K(E[p^{n+1}])$ 的 Galois group 恰 H。当地 Lubin–Tate 全分歧 degree 已等于 global p-division degree，p 唯一；tame fixed 子域为 K_n。

取原周期 generator Ω，$z_{Q'_c}=\Omega c/\varphi_D$。JLK CM pair 对应 $\alpha_n$ with $z=\Omega/(\varphi_Dp^{n+1})$（缩放到其定义的 $(\mathbf C/(\mathfrak f_Dp^{n+1}),1)$）；$\zeta=\theta_\beta(\alpha_n)^{-1}$。写 $\alpha_n=Q'_{a_n}+P_n$，$a_np^{n+1}\equiv1\bmod\mathfrak f_D$，$[p]P_{n+1}=P_n$，$v^K_n=(-1)^nP_n$ 为 [-p] Tate generator。$\chi_D(p)=-1$（inert p Frobenius -p），$\chi_D(a_n)=(-1)^{n+1}$，theta 偶（norm invariance under [-1]）。取完整 H norm 得
$$u_n=\prod_{c\in H}\theta_\beta(Q'_c-v^K_n)^{-1}=\kappa_u(v^K_n),\qquad \kappa_u(P)=\prod_{c\in H}\theta_\beta(Q'_c-P)^{-1}.$$
Q'_c 的素于 p 阶保持约化非零且不在 E[β]。good model 上 theta 横 divisor 支撑 E[β]，纵向阶由 Q'_c 的 unit 值（JLK Prop3.3）知为零；normality 给其在 Q'_c 的 formal neighborhood 为单位。故 $\kappa_u\in\breve O[[w]]^\times$；unramified Frobenius [-p] permutes H，系数其实在 O。norm compatibility 及 uniqueness 给实际 Coleman series。除去 residue constant 的 Teich root（p² norm 固定）成为 principal units，不改变 Kummer/log derivative。

在 $c_{K_n}$ 的 mod p^{n+1} 定义，先对 H corestrict（此层 twist trivial，可先 norm），再从 full p-division field 对 K_n corestrict。后一步为 tame sum $(p^2-1)e_\Delta$ on $U_\infty^*$，由 Kummer/trace compatibility BKO (2.3)–(2.4)。固定 integral e 经 Weil pairing 共轭线性识别后对应 $\eta_0(v^K)^{-1}$，$\eta_0\in O^\times$（同一 integral rank-one lattice 两 generators），不依赖 n。因此在所有层 inverse limit，暂取 v^K，
$$g_{\Upsilon\mathrm{loc}(c)}=\eta_0(p^2-1)e_\Delta(\kappa_u'/(\lambda'\kappa_u)).$$
这保留 global H 的全 norm，绝非只挑一个局部共轭。

### 6.3 original readout

theta 的 invariant logarithmic derivative 是 $\beta^2E_1^*(z)-\beta E_1^*(\beta z)$：elliptic meromorphic、与 divisor 有相同 residues，差为常数，偶 theta 的 derivative 和右端皆奇故差零。令 $G(P)=\sum_{c\in H}E_1^*(z_{Q'_c}-z_P)$；$\beta H=-H$ 及奇性给
$$\kappa_u'/(\lambda'\kappa_u)=\beta^2G+\beta G\circ[-\beta].$$
四单位平均为 $G'_d/4$，$G'_d=\sum_{c\bmod\mathfrak f_D,\ c\ unit}\bar\chi_D(c) Z_{Q'_c}$：各 unit orbit 唯一 H 代表，$Z_{[u]Q}=u^{-1}Z_Q,\bar\chi_D(u)=u$。这里保留共轭而非错误的 χ。令 $f_0=f/\varphi_D$；原 $G_d=\sum_{c\bmod f,\ c\ unit}\bar\chi_D(c)Z_{Q_c}$，2231 R1 §3 的 distribution 给 $G_d=f_0G'_d\circ[f_0]$，因为每个 c0 mod f_D 的全部 lifts 恰为 f0-division points 且为 units（相同素支撑）。将 v 改为 $[f_0^{-1}]v^K$ 时，g 变为旧 g 复合 [f0]（tensor basis 与 chain rule 因子抵消），故
$$g_{\Upsilon\mathrm{loc}(c)}=\frac{\eta_0(p^2-1)}{4f_0}(\beta^2+\beta[-\beta])e_\Delta G_d.$$
括号为函数复合算子。$G_d$ trace fixed 因 $[-p]Q_c=Q_{-pc},\chi_D(-p)=1$。2231 R1 的 complete analytic equivariance 与 tame invariance 给
$$F_c(J)=\overline{\frac{\eta_0(p^2-1)}{4f_0}}\bigl(\beta^2+\beta\exp(J\log(\overline{(-\beta)^p/(-\beta)}))\bigr)\overline{L(J,G_d)}.$$
括号与常数 $\beta(\beta+1)$ 的差在 pJA，constant 为 p unit，故整 Tate algebra unit。前置 constant、4f 亦为 p units。理想 §5 在共轭下不变。于是 (1)–(3) 成立于原 $\Phi_d(J)$，证毕。无需 unsmoothing canonical Kato class 的全局生成元身份，也没有从不同 J 的 individual matrix 拼接。

## 7. 范围、文献与缺口

- Burungale–Kobayashi–Ota, *p-adic L-functions and rational points on CM elliptic curves at inert primes*, JIMJ 23 (2024) 1417–1460, DOI 10.1017/S147474802300021X，§2.1–2.2 的 (2.3),(2.4),(2.6),(2.8), Lemmas2.2/2.3 原文已查。其 Annals 194 (2021) 943–966 §2 的 Coleman construction 使用；没有声称逐页重新核 Thm3.4（本稿用 formal log lattice 对偶给 surjectivity）。
- Kataoka–Sano, *On Euler systems for motives and Heegner points*, JAMR 2(2)154–208 (2024), DOI 10.56994/JAMR.002.002.001，Hyp3.12–16、Thm3.20 原页核；Kataoka 的 determinant contraction Props3.3/3.4。Thm3.20 明确不需 weak Leopoldt。
- Johnson-Leung–Kings, *On the equivariant and the non-equivariant main conjecture for imaginary quadratic fields*, 2011, [arXiv:0804.2828v2](https://arxiv.org/pdf/0804.2828), pp.14–16 Def3.2, Prop3.3, Cor3.4, Def3.5, Prop3.6, Lemma3.7 原文及截图已查。§6 finite twist 给所用无限 CM角色的实际相容性。未声称核尽 Kato 2004 全文。
- Jaswal, *Tame theta elements and the Tate–Shafarevich group of congruent number curves of rank two*, [2612.00903v1](https://hexagonmath.org/pdf/2612.00903v1), 2026-12-09，§§3.2–3.3, 6.2 原 PDF pp.17–20,43–48 已检查，未用其未公认定理为黑盒。作者页及 Zenodo 10.5281/zenodo.24993588 已有明确 v1 核查。
- 复用 93e06dda/053b0974/c9c9d1e4 以及 2231 会话明确范围的文献核查。最新同行 #85 续篇 R366–367 是全部野线 mod p Honda 系数的低行消失，本稿直接走全精度解析系数与 usual ground Smith 指数；尚未核尽其最新全部结果的先权。没有得到跨 p 的净高度或原非零下界，两个目标均开放。即使两原曲线都失败迫两个真实系数 a2=0，仍须排除这一共同零在余有限 p 发生；固定 p 的更多解析权非零不够。
