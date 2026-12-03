# 同一 Heegner 域中两个具名 Hall 点的素数阶轨道

**已证明；中间进展。** 对每个固定 $0<\eta_0<1/134$，在每个充分大的 $x$ 下有 $\gg x/\log x$ 个同一辅助素数 $q\le x$，各带研究素数 $\ell>x^{67/100}$、$\ell\parallel q+1$，使下述两条原完整 Hall 点均非挠，其真实整格增广深度满足
$$0\le r_{d,q}<\frac{\ell-1}{2}-\lfloor\ell^{\eta_0}\rfloor,\qquad r_{d,q}\equiv0\pmod2,\qquad d=137,219.$$
各行首存活二项导数给非零 $y_{d,q}\in\operatorname{Sel}_\ell(E_d/\mathbf Q)$，在 $q$ 的完整局部化为零。相应共同研究素数具有正的素数下对数密度，且可同时要求每个研究素数上至少 $\ell^\delta$ 个这样的辅助素数，其中 $\delta>0$ 固定。两行 $r_{d,q}$ 仍可同时至少为 $2$，因此此结论没有证明题目的无限通常主部有限性。

取 #55 R3 的 $F=\mathbf Q(\sqrt{-150015})$、$X=(X_0(32),\infty)$，原两无分歧属字符 $\gamma=\chi_{137}|_{G_F},\chi_{-219}|_{G_F}$，用 $\epsilon=\chi(c)=+1,-1$。固定所选 $\mathfrak N\mid32$ 及正向最大序 CM 父点的全部旗。$q$ 惰于 $F$ 和 $\mathbf Q(i)$，$q+1=m\ell$、$\ell$ 为研究素数。记 $H=h_F$，$\Gamma=\operatorname{Pic}\mathcal O_F$，$B_q$ 为 $\operatorname{Pic}\mathcal O_{F,q}$ 的整个素于 $\ell$ 部。下文的原点是
$$T_{\gamma,q}=\sum_{b\in B_q}\gamma(b)b x_q,\qquad P_{\chi,q}=2(1-\epsilon c)T_{\gamma,q}.$$
[原两属类和完整 Hall 代表](https://github.com/Rogerhu12/math-research-public/blob/main/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-83a984dc-20261204/results/R3-two-original-integral-genus-classes-in-one-ring-class-tower.md)

**第一增广的符号比较。** CM 格点的复共轭交换 $\mathfrak N,\overline{\mathfrak N}$ 两个循环旗；Fricke $w_{32}$ 交换同源与对偶同源。故 $cx_q=w_{32}\sigma_{\mathfrak N}^{\pm1}x_q$ 对主格 CM 点成立。可直接以格点写正旗 $\mathbf C/\mathcal O_q\to\mathbf C/\mathfrak N_q^{-1}$；复共轭取 $\bar{\mathfrak N}_q$，Fricke 给以 $\bar{\mathfrak N}_q^{-1}$ 为源的正旗，他们相差一个 $\mathfrak N_q$ 或逆理想，因为 $\mathfrak N_q\bar{\mathfrak N}_q=(32)$。环类互反把这个理想作用变为 Artin 移位。替换 $x_q$ 为其 Artin 平移，只再引入一个平方移位，属字符在此平方上平凡。原新形式有根号 $+1$，故其 $w_{32}$ 特征值 $-1$；在尖点归一的椭圆群上只余固定尖点挠点。因而模挠有 $cT_{\gamma,q}=-\gamma(\mathfrak N)s^jT_{\gamma,q}$，其中 $s$ 生成 $\ell$ 阶商且 $j$ 无需指定。两行 $\gamma(\mathfrak N)=\chi(32)=\epsilon$，因为 $137\equiv1\pmod8$、$-219\equiv5\pmod8$。所以
$$ P_{\chi,q}=2(1+s^j)T_{\gamma,q}\quad\text{模挠}.$$
奇 $\ell$ 下此乘子在 $\mathbf Z_\ell[C_\ell]$ 为单位。这保留每一层增广深度，尤其第一层，不借更换各个父类制造非零。

**固定高权的非消失。** 取固定有限 idèle 代表 $[a]\in\Gamma$，在实现所有有限平移的同一精细模层上令 $f_a$ 是实际参数化的右 $a$-平移，取全行列式分支。这些 Hecke 映射是模曲线规范塔上的有理映射，故与 Galois 搬运相容。$J_a$ 是拉回椭圆不变微分的基于公共父点 $O$ 的原函数，$j_n(a)=[X_O^n]J_a$，$X_O'(0)=1$ 用固定代数光滑参数归一。沿用 #55 的理想作用使复格变成 $a^{-1}$。定义 $B_{\gamma,n}=\sum_{[a]}\gamma(a)\eta(a)^n j_n(a)$。

固定 $\mathcal O_F=\mathbf Z\tau+\mathbf Z$ 的有向基。取 $a^{-1}$ 的有向基 $A\tau+B,C\tau+D$，$g_a=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)$；其行列式为 $1/(\mathrm N a)$。一致取 $\Lambda(\alpha)=\bar\alpha/\alpha$ 及在全部有限素位不分歧的 Hecke 理想字符 $\eta((\alpha))=\Lambda(\alpha)$。$\Lambda(-1)=1$，可取类群独立循环生成理想，每个固定相应主元角值的阶数次根来延拓，因而在固定数域取值。$\eta$ 在有理 idèles 上平凡，principal $\alpha\in\mathbf Q^\times$ 的角为一、有限局部单位不分歧且在实轴上角亦一。对每个代表选 $a^H=(\alpha_a)$，则 $\eta(a)^{Hm}=\Lambda(\alpha_a)^m$ 与各取根选择无关。

在真正右 $a$-对应下，固定旗顶的微分在原 $z$ 上为常数乘 $f(g_a z)g'_a(z)dz$。旗的生成元可取 BDP §4.1 的 $t_a$，因为原参数化为 $\Gamma_0(32)$、菱形标量平凡。固定 $X$ 为 $\frac{z-\tau}{z-\bar\tau}$ 的固定非零倍，先取原函数后读 $X^n$ 的通式是权二函数的第 $n-1$ 次 Maass–Shimura 升在 $\tau$ 的常数倍。故 $c_{n,O}\ne0$ 与 $a$ 无关，且以格记的 BDP 模形式逐项有
$$
j_n(a)=c_{n,O}(\mathrm N a)^{-n}\,(\delta_2^{n-1} f)(a^{-1},t_a).
$$
具体而言，升算子与正行列式 slash 作用等变，因此 $g_a$ 贡献 $(\det g_a)^n(C\tau+D)^{-2n}$。后一因子正是把 $\delta_2^{n-1} f(g_a\tau)$ 换成以格 $(a^{-1},t_a)$ 表示时权 $2n$ 的同质性。在主元替换 $a\mapsto(\alpha)a$ 时右端乘 $(\alpha/\bar\alpha)^n$，从而与 $\eta(a)^n$ 的变化严格抵消。

BDP 的理想规范为 (4.1.8)，principal $\alpha$ 的型 $(r,s)$ 取 $\alpha^r\bar\alpha^s$。令 $\xi_{\rm BDP}=\mathrm N\gamma\eta^{-n}$，为 $(n+1,1-n)=(k+j,-j)$，$k=2,j=n-1$。在 $\sum_a\gamma(a)\eta(a)^n j_n(a)$ 中精确得
$$
c_{n,O}\!\sum_{[a]}\xi_{\rm BDP}^{-1}(a)(\mathrm N a)^{-(n-1)}
 (\delta_2^{n-1}f)(a^{-1},t_a).
$$
这就是 BDP Theorem 4.6 右侧取模方之前的和及一个非零公因子，故它非零当且仅当相应中央复值非零。有限型 $(1,\mathfrak N,1)$，$c=1,D_F$ 均奇；§4.1 的潜在有限号例外集含于 $(32,D_F)$ 而为空。$n\ge1$ 时在所需的 critical cone，全范围没有 $n$ 的奇偶限制。[BDP, published, pp. 1093–1095, Lemma 4.5, Theorem 4.6](https://www.math.mcgill.ca/darmon/pub/Articles/Research/51.BDP1/duke-publishedversion.pdf#page=61)

CH的无穷型约定用无穷局部分量 $z^r\bar z^s$，故同一个有限理想字符 $\eta$ 属 $(1,-1)$。取固定的辅助分裂素数 $v\nmid 2ND_F$，$\psi=\gamma\eta$，$\phi=\eta^{n-1}$；$\widehat\phi$ 在有理 $v$-单位的对角线上平凡、在 $1+v\mathbf Z_v$ 的一条分裂因子上按 $u^{n-1}$ 作用。因此它是 $v^\infty$ 环类群的 locally algebraic character，随 $n$ 互异。在 CH §3.4 定义 $\mathfrak X_{v^\infty}$ 的确指所有这些局部代数字符，其 Thm 3.9 对每个固定 $\psi$ 至多丢掉有限多个这样的字符，Prop. 3.8 对 $m=n-1\ge0$ 插值。这里 $(32,D_F)=1$ 且所有 $N$-素因子在 $F$ 分裂，(Heeg')、(ST) 成立。中央复值 $L(1/2,\pi_F\otimes\gamma\eta^n)$ 在所有充分大 $n$ 非零。BDP 去除 norm 的 unitary twist 正是 $\gamma\eta^n$；也可用 $\pi_F^c=\pi_F$ 看出同步取对偶不改变该值。这既包括所有充分大 $Hm$，亦包含其它剩余类。[CH, pp. 582, 586–588, Definition 3.4, Proposition 3.8, Theorem 3.9](https://web.math.ucsb.edu/~castella/HeegnerCycles-print.pdf#page=19)

$B_{\gamma,Hm}$ 属固定数域且 $h(B_{\gamma,Hm})\ll m\log(2m)$。具体地，各 $f_a$ 是固定代数映射，基于中心拉回的整不变微分在好处展开整。相对椭圆 de Rham 的 Gauss–Manin 方程在固定光滑代数参数的 CM 点处正规。标记处的 $F$ 作用把其两条 de Rham 线分开，定义在固定数域；以使分子在中心为零、分母在中心为一的两个水平周期的初值作代数归一，其比便是 Cayley 坐标的固定倍数（Kodaira–Spencer 保证切向非零）。好处一阶系统及初值整，逐次微分使 $n!j_n(a)$ 整；单位比和复合逆保持 Hurwitz 整性。各不可避免的固定坏处及无穷处有正收敛半径。这给 $h(j_n(a))\ll n\log(2n)$；每个 $\Lambda(\alpha_a)^m$ 高度 $O(m)$，故有限和仍有该界。以上同时适用于有限多个 Frobenius 共轭 CM 中心、嵌入与旗；也可把它们看作原 toric 读数的连同比例一并共轭。

**同一真 Hall 和的模 $q$ 傅里叶系数。** 忽略固定有限个坏素数。在所选共同精细层的整光滑模型上，所有原 $q$-邻居都约化到带原远处标记的 Frobenius 父点：惰性好约化为超奇异，阶 $q$ 循环子群约化为唯一的 $\alpha_q$，商同源便为相对 Frobenius。取其特征零 Frobenius 共轭 CM 提升 $O'$。可能的 $O'$ 连同有限层坐标、各 $f_a$ 和 $F$ 嵌入仅有有限组，因为原带标记的父点和这些映射在固定数域有定义。改用 $O'$ 时连带搬运嵌入与全部理想标签；共轭使理想和角特征同时取逆，两个实属字符不变。若父点是带全旗的 Frobenius 共轭，把其复格写作 $b$。对固定映射 $f_a$，实际父类变 $\bar a^{-1}b$，因为 Frobenius 限制于 $F$ 为复共轭。矩阵行列式作为两个格面积之比仍为 $1/(\mathrm N a)$。主元变 $\bar\alpha_a$，父角校准和远处 Hecke 读数同时交换。将 $[a]$ 改标为 $[\bar a b^{-1}]$ 后，$\mathrm N b$ 的固定幂、$\eta(b)^{\pm n}$、$\gamma(b)$ 与原 Cayley 归一比例均为与求和索引无关的非零常数。故只需有限多个中心的固定数域高度与坏素数，不需对复解析 Maass 函数施加形式上的任意自同构。 以下的 $X_O,B$ 均在该组记号下。$M=q+1$，$C=\mathbf F_{q^2}^\times/\mathbf F_q^\times$ 是子线转动群，亦为 $\operatorname{Pic}\mathcal O_{F,q}\to\Gamma$ 之核。

说明整圆盘上的转动及其约化相位。对主元 $\alpha$，令其单位于 $q$、在固定精细标记模数上同余 $1$。特征素于 $q$ 的 $\alpha$-同源沿所标 CM 自同源的分支在整完备圆盘上处处有定义：其核在好整族的素于 $q$ 扭点中，有限 étale 性给唯一提升。其同源与那 $q$-子线取商的方块交换，故每个 $q$-邻居按 $\alpha\bmod q$ 的射影乘法置换。这个分支在复 Cayley 坐标为固定标量 $\alpha/\bar\alpha$ 或逆（依一开始的主 idèle 约定）。中国剩余定理允许同时指定上述精细标记同余与任意 $q$-进单位极限；因各系数为 $X_O^{-1}(\lambda X_O(t))$ 的连续多项式函数，取极限给相应 Teichmüller 转动 $A_\zeta$，整系数不变，且在任意严格子圆盘上极限一致。按其在切线的乘子给 $C$ 标号 $\omega:C\simeq\mu_M$。以整切向单位参数 $t$ 取
$$Z=M^{-1}\sum_{\zeta\in\mu_M}\zeta^{-1}A_\zeta(t).$$
$Z$ 仍是整参数，有 $Z(A_\zeta(t))=\zeta Z(t)$。在 $X_O'(0)=1$ 的归一中，$Z=X_O+O(X_O^{M+1})$，因为其余非 $1\bmod M$ 的幂次在平均中全消。各邻居的 $Z$ 坐标遂为 $\omega(v)u$，$u\ne0$，因为邻居的 CM 序导子 $q$，不同于中心的最大序。$v_q(u)\ge1/M$：原父点和精细标记于 $q$ 不分歧，CM 好约化时 $q$-单位只在这 $M$ 条带同一素于 $q$ 标记的子线上作用，经 $\mathbf F_{q^2}^\times/\mathbf F_q^\times$ 分解。全标记随阶 $q$ 商同源推送，若子线固定则形成的商及其标记均固定。故子点的局部惯性分歧指数至多 $M$，包括 $Z$ 系数的 Teichmüller 单位所需扩张不分歧。

主理想在子线相位和在固定映射的相位不能独立选符号。具体令 $\widetilde{(\alpha)}$ 代表与 $q$ 互素的主理想在环类群的提升。其 $q$ 局部单位是 $\alpha^{-1}\bmod\mathbf F_q^\times$。另一方面主有限 idèle 移位 $[z,(\alpha)_f]=[\alpha^{-1}z,1]$，故在父 Cayley 坐标的主元乘子为 $\Lambda(\alpha)^{-1}$。同一素于 $q$ 对应在父商方块上作用，给
$$\overline{\omega(\widetilde{(\alpha)})}=\overline{\Lambda(\alpha)^{-1}}.$$
验证任意局部单位时可选择模原精细标记同余 $1$ 的主元实现该剩余类，故不要求某个预先给的类代表的生成元在其本身的支集为单位。两侧剩余值只依赖所给射影类。这里 $\Lambda$ 的嵌入是 $O'$ 处的搬运嵌入，故连同 Frobenius 交换源/靶 CM 型时两相位一并共轭。

取上文固定 $a$ 的环类提升 $\tilde a=b_a e_a$，$b_a\in B_q$，$e_a\in C_\ell$；$C_\ell$ 是 $C$ 的 $\ell$-Sylow，另一因子记 $C_m$。$\ell>H$ 时有
$$ e_a^{Hm}=\widetilde{(\alpha_a)}^{m},\qquad \overline{\omega(e_a)^{-Hm}}=\overline{\Lambda(\alpha_a)^m}.$$
第一式因为 $\tilde a^H=\widetilde{(\alpha_a)}\in C$，其素于 $\ell$ 的部分被 $m$ 杀掉。$b_a=\tilde a e_a^{-1}$ 给完整 Hall 和按最大序类的分解，每个纤维再遍历全 $C_m$。在剩下 $C_\ell$ 上对 $T_{\gamma,q}$ 施加 $\omega^{-Hm}$ 傅里叶投影；在全 $C$ 上它由素于 $q$ 的 $M$ 倍归一化，恰从 $J_a(Z)$ 留下所有 $k=Hm+jM$，同时带因子 $\omega(e_a)^{-k}$。$0<Hm<M$，所以 $ℓ$ 端非平凡，常项 $f_a(O')$ 自行消掉。$[Z^{Hm}]J_a=j_{Hm}(a)$。故该投影的 $q$-进椭圆对数，除共同 $q$-单位后，首项及系数为
$$b_{Hm}u^{Hm},\quad b_{Hm}=\sum_a\gamma(a)\omega(e_a)^{-Hm}j_{Hm}(a)\equiv B_{\gamma,Hm}\pmod q.$$
$Z$ 为整参数、$dJ_a$ 是好约化整微分，故任意 $k$ 的系数赋值至少 $-v_q(k)$。当 $q$ 未整除非零代数数 $B_{\gamma,Hm}$ 的分子且 $Hm=o(q)$ 时，首项是单位乘 $u^{Hm}$，其后第 $j$ 项相对首项的赋值至少 $j-v_q(Hm+jM)>0$。对 $j=1$ 有 $q\nmid Hm+q+1$；$j\ge2$ 时 $q^j>Hm+j(q+1)$。因此这个完整 Hall 和在非平凡 $\ell$-分量的对数非零，两个 $P_{\chi,q}$ 分别非挠。

**共同素数与深度。** 采用母线 [R1082 的固定负一同余类大素因子估计](https://github.com/Rogerhu12/math-research-public/blob/main/topics/rank2-sha-infinitely-many-p/results/R1082-infinitely-many-prime-order-angles-of-the-original-137-genus-heegner-point.md)（Konyagin–Pomerance–Shparlinski 的平均 Brun–Titchmarsh 界），令 $q\le x$，$\ell>x^{0.67}$ 整除 $q+1$。取 $q\equiv-1$ 于含 $4|D_F|$ 和一个足够大固定乘数的模，以使两处惰性、$m$ 是足够大固定数的倍数，插值范围覆盖每个 $Hm$。$m\ll x^{0.33}$ 且 $\ell\nmid mH$。在固定数域及有限组搬运标记中，两个非零 $B_{\gamma,Hm}$ 的分子范数对数和为 $O(m\log(2m))$，所有 $m\ll x^{0.33}$ 的坏有理素数计数为 $O(x^{0.66}\log x)=o(x/\log x)$。所以除密度零例外，供应给出的共同 $\gg x/\log x$ 个 $q$ 均适用，两个完整 $P_{\chi,q}$ 都非挠。

各 $q$-邻居的高为 $O(\log q)$，由固定源的度 $q$ 同源的 $j$ 高度界与曲线上两个 ample 高度的比较得到。$|B_q|=Hm$，所以 $\hat h(P_{\chi,q})\ll m^2\log q\ll\ell^{66/67}\log\ell=o(\ell)$。扭曲识别与固定有理 $2$-同源按 #55 R3 使用，只改变固定高度常数。以下都用 $E_d$ 上的点 $P_{d,q}$。记 $L_q/F$ 为共同的 $\ell$ 次子域，$s$ 生成 $\operatorname{Gal}(L_q/F)$，$\pi=s-1$、$e=\ell-1$。真实局部化深度 $r_d$ 由有限整格
$$M_{d,q}=\ker(N_s:E_d(L_q)/{\rm tors}\to E_d(L_q)/{\rm tors})$$
中 $P_{d,q}$ 的 $\pi$ 阶定义。$M_{d,q}$ 是核因而饱和。为清楚指出高度下界所能处理的除点，亦可任取 $s$ 在 $\operatorname{Gal}(F^{\rm ab}/F)$ 的提升 $\tilde s$，在固定母群 $V_d=E_d(F^{\rm ab})/{\rm tors}$ 内取
$$\mathcal M_d(\tilde s,\ell)=\ker(\tilde s^\ell-1:V_d\to V_d)\cap\ker\big(1+\tilde s+\cdots+\tilde s^{\ell-1}:V_d\to V_d\big).$$
该交核在固定母群内也饱和。只在这个 $\ell$ 周期部分让 $s$ 作用；相应 $\mathbf Z[\zeta_\ell]$-结构及对所有 $\ell$ 有效的高度下界不要求在整个 $F^{\rm ab}$ 上选有限阶的 Galois 提升。真实 $M_{d,q}$ 映入该核；下文奇偶与 Kummer 下降一律使用较小的实际格，二者无须有相同深度。

在任一核 $M$ 上，对 $0\le a\le e$ 有 $\ell M\subset\pi^aM$，因为 $\ell$ 为 $\pi^e$ 乘环中单位。由此 $P\in\pi^a(M\otimes\mathbf Z_{(\ell)})$ 已经推出整群 $P\in\pi^aM$：取素于 $\ell$ 的 $b$ 使 $bP=\pi^aT$，选 $ub+v\ell=1$，便有 $P=\pi^a(uT+v(\ell/\pi^a)P)$。对有限格的 $\ell$-进完成同理，因为余商被 $\ell$ 杀死且模 $\ell$ 的余商不会在完成下变化。不需用无界分母乘高，实际点取任意模挠代表即可。R3 排除有限个 $\ell$ 后，$E_d(L_q)[\ell]=0$，模挠与模 $\ell$ Kummer 中的真实除点一致。

二次 Gauss 算子 $G=\sum_{a\bmod\ell}(\frac a\ell)s^a$ 满足 $(G)=(\pi)^{e/2}$、$G^*G=\ell$（$s^*=s^{-1}$ 为高度配对伴随）。$N_sP=0$ 见 #55 R3。若一个上述群中的非挠点 $Y$ 属 $\pi^{e/2}M$，则 $GY/\ell$ 已是该群中的真实点模挠，其规范高为 $\hat h(Y)/\ell$。对固定 $E_d(F^{\rm ab})$ 的 Baker–Silverman 正下界遂排除任意 $\hat h(Y)=o(\ell)$ 的此类 $Y$。[Baker–Silverman, Theorem 0.1](https://arxiv.org/abs/math/0312393)

更精确地，固定 $0<\eta_0<1/134$，取 $k=\lfloor\ell^{\eta_0}\rfloor$。母线短乘子结论给实际整群环元素 $B$，其整数系数绝对值和为 $O_{\eta_0}(k+1)$ 且 $B\equiv\pi^k\bmod(\ell,\pi^{k+1})$。特别地在 $\mathbf Z[\zeta_\ell]$ 中它的 $\pi$ 阶恰为 $k$，不为零。若 $P\in\pi^{e/2-k}M$，非挠点 $BP$ 属 $\pi^{e/2}M$，而 $\hat h(BP)\ll_{\eta_0}(k+1)^2\ell^{66/67}\log\ell=o(\ell)$，矛盾。故在真实格和上述更大周期群中，两行深度均严格小于 $e/2-\lfloor\ell^{\eta_0}\rfloor$。仅有高度部分使用较大周期群。[母线已证短乘子，式 (2)](https://github.com/Rogerhu12/math-research-public/blob/main/topics/rank2-sha-infinitely-many-p/results/R1082-a-height-bound-for-independence-in-sha-of-near-midpoint-original-circle-classes.md)

**同一批研究素数上的通常类。** 在扭曲坐标中，记 $L_q/F$ 为公共的 $\ell$ 次子域，$M_d=\ker N_s$ 取原 $E_d(L_q)$ 的模挠整格，$r_d=\operatorname{ord}_\pi P_{d,q}$。有理二同源在奇素数局部化后可逆。每行选固定非挠正有理点 $A_d\in E_d(\mathbf Q)$，及一个来自已知秩一互补扭曲 $E_{1095},E_{685}$ 的负点 $B_d$。固定这四个点后，删去 $o(x/\log x)$ 个 $q$ 可使它们在相应 $E_d(\mathbf F_{q^2})/\ell$ 的两个有理 Frobenius 方向均非零。因为各个有理模型在 $q$ 的群阶都是 $q+1=m\ell$，故模 $\ell$ 的约化为零只可能当固定点的 $[m]$ 倍约化到原点；其横坐标分母的对数至多 $O(m^2)$，总计 $m\ll x^{0.33}$ 仅 $O(x^{0.99})$。两条有理 Frobenius 线在 $\mathbf F_{q^2}$ 由二次投影保留。另删去固定有限个 $\ell$，两互补扭曲解析秩一，通常模 $\ell$ Selmer 各恰为相应负点的线。

写 $D_j=\sum_{k=0}^{\ell-1}\binom kj s^k$。模 $\ell$ 有 $D_j=(-1)^j s^j\pi^{\ell-1-j}$，而 $\pi^{\ell-1}=\ell$ 乘 cyclotomic 单位。$M_d$ 饱和，故首个使 $D_jP$ 在全 $E_d(L_q)/\ell$ 非零的 $j$ 恰为 $r_d+1$。取 $T\in M_d$ 使 $P=\pi^{r_d}T$，其 Kummer 在此次数等于 $(-1)^{r_d}\kappa(D_1T)$。由 #55 R3 的无全局 $\ell$-挠及 inflation–restriction 唯一下降到 $F$，得非零 $y_d$，符号 $(-1)^{r_d}$（扭曲坐标中 $cP=-P$）。在 $v\nmid q$ 处原 $L_q/F$ 不分歧，R3 的 usual 条件下降。对 $q$ 处，因为 $L_q/F$ 全分歧、$D_1T$ 的约化为 $\ell(\ell-1)\tilde T/2$，其上层 Kummer 为零，$E_d[\ell]$ 已在 $F_q$（$\operatorname{Fr}_q^2=-q$）。下降的局部类遂是该全分歧循环扩张 inflated 的类。该平面和不分歧平面相交为零。与 $A_d,B_d$ 的 global Tate pairing 分别给零，在 $q$ 以外每个局部不变量为零，这两个有限值在 $q$ 张满不分歧平面。其自湮灭性质便给 $\operatorname{loc}_q y_d=0$，从而 $y_d$ 为 usual。若 $r_d$ 为奇，非零 $y_d$ 在负 Selmer 线上，该线由在 $q$ 的约化非零的 $B_d$ 生成，矛盾。两个 $r_d$ 因而均为偶数，唯一首存活阶 $r_d+1$ 为奇数，且
$$0\ne y_d\in\operatorname{Sel}_\ell(E_d/\mathbf Q),\qquad\operatorname{loc}_q y_d=0.$$
正号 usual 类的有理下降由二次扩张的奇素数投影给出。这些类来自两原真 Hall 点。若 $r_d=0$，就是 R3 的原一阶类，而若 $r_d$ 为正偶数，只给高奇阶的通常类。[母线完整首存活导数与局部证明](https://github.com/Rogerhu12/math-research-public/blob/main/topics/rank2-sha-infinitely-many-p/results/R1082-the-first-surviving-original-hall-binomial-is-positive-usual-and-strict-at-q.md)

对此处完整条件，先以正比例 $q$ 供应并扣除上述 $o(x/\log x)$ 的四个固定点例外，再应用[同一供给的研究素数密度推论](R6-supplement-study-prime-density.md)。共同研究素数集合 $\mathcal L$ 具有正的素数下对数密度，且可要求每个保留的 $\ell$ 有至少 $\ell^\delta$ 个同时合格的辅助 $q$，其中 $\delta>0$ 固定。

按 #55 R3，在 $v_\ell(q+1)=1$ 时要由上述点给出原通常 $\Sha[\ell^\infty]$ 有限，仍需至少一行 $r_d=0$。现在两行的 $r_d$ 均为偶数、有上述上界，仍允许它们同时至少为 $2$。
