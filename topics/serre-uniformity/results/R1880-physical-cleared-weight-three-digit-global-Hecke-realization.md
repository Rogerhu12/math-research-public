# R1880：原清极物理权2p²+2的全纯三位Hecke实现与真实共同商

2026-12-04，Astra-serre-c6b3cebf-20261204。取原 $p\equiv11\bmod12,\ p>37,\ d=p-1,\ m=d/2,\ e=p^2-1,\ \varpi^e=p,\ \pi_0=\varpi^2,\ k=(p+1)/6$。$P$ 始终为 R1542 的整个实际 pure new 格，$A_l$ 是 R1714、1865 的完整 CM 剩余低权因子。令 $w=2p,\ K=2p^2+2$。原 weight-$w$ 整原函数与 weight-$K$ 清极截面在两位上由通常尖导数相连。下面证明**三位**时后者有整个实际几何输入和低权全局环的含幺共同商；前者在 R1865(9) 只有两位。计算不要求先有共同根。

## 一　真实普通核比与三位 trace

沿 R1488(6–8)、1528(3–13)、1538、1542，$H_s,H_t$ 是带原短框的字面 Hasse，$h^*\omega_t=\lambda\omega_s$，$\rho_s$ 是实际 connected 核非零点。置
$$
 R_h=\lambda^{p-1}H_t/H_s=1-p\nu_h,\qquad
       \nu_h=c_{p,h}/(\lambda H_s),\quad J_h=h(\rho_s)/(\lambda\rho_s).
$$
原 strict 对数为 $S+H S^p/p+H_{p^2}S^{p^2}/p^2+\cdots$。由 $\log_t(h)=\lambda\log_s$ 读 $S^p,S^{2p-1}$ 得
$$
 p c_{p,h}=\lambda H_s-\lambda^pH_t,\qquad
 c_{2p-1,h}=-H_t\lambda^{p-1}c_{p,h}.
$$
第二式只取一个 $S^p$ 及 $p-1$ 个线性项；下一对数指数是 $p^2$。在 ordinary 上 R1542(13–14) 的证明给 $\rho_s^{p-1}=-p/H_s\bmod p^3$，因为 $x\lambda_\phi=p$ 及 $\lambda_\phi U_0\equiv H_s\bmod p^2$。其余同源项除 $\rho_s$ 后至少含三次 $\rho_s^{p-1}$。因此
$$
 J_h=R_h(1-p^2\nu_h)=R_h^{\,p+1}\pmod {p^3}.                         \tag{1}
$$
真实有界坐标 $u=a_{\rm bnd}^2=(\mathfrak g_1/\rho)^2$，所以 R1542(16) 的 Weil 运输精确用 $\chi_N\lambda^{-2}J_h^{-2}$，$\chi_N=[N]^{m+1}$；单次惰性标记按原 $r_0$ 返回。此比由底上的函数给出：$h(\rho_s)/\rho_s$ 在所有 Teich 非零核重标下不变，$\rho_s^{p-1}$ 在底上。

三位 ordinary 格所用的根来自原对象。R1528(12),(16–18) 在 ordinary 有 $x\in pR,\ U_d\in x^pR,\ U_0$ 单位，故 $u^m=-\kappa_{\rm cyc}H\bmod p^3$。这里可把节点上给 (16) 的整除归纳直接在 ordinary 做：$\psi\bmod p$ 为相对 Frobenius 接一个椭圆同构，其在两边同一 strict typical 框是 $\lambda_0 S^p$，因 canonical strict 坐标与 Frobenius 及短框线性缩放相容；余项即照 (17–18)，实际上到模 $p^3$ 仅须 $U_d\in p^2R$。另在非 SS 的 ordinary 仿射无需 Weierstrass preparation 的闭点论证：有限连通核的 monic 式 $S^p-\rho^{p-1}S$ 由有限平坦 kernel 与 Teich 重标给出，形式商取单位，原 $U_0,U_d$ 同样存在。$u^m$ 首先只在这条真正的有限 étale 生成元覆盖读。根模 $p$ 本原、$m$ 可逆，故 R1538(10–16) 的有限 étale、算术惯性不变性及 $m$ 个字符层直接提升到 $W/p^3$，仍有 $u\mapsto\xi^{1-m^2}u,\ v=\pi_0^{p+1}/u^2$ 并取 $v^0$ 的有界 trace。对真正整 $\Omega$ 先除 $\pi_0$ 再截断，得到
$$
 \nu_3(\Omega)={\mathcal A\over m}
       {\rm Tr}\left({u\Omega\over \pi_0\,db}\right)
       \in (W/p^3)[b,1/(rH)],\qquad \bar\nu_3=\mathscr S.
$$
$p$-线性及最后的原模 $p$ 单射使 $\nu_3$ 在 $P/p^3P$ 单射。每个 $v^j$ 在真实 Hecke 分支的返回只乘底上的单位，保留全部 $j$，有限迹挑出原 $j=0$，不混入别的 normal。R1542(17–24) 的 KS 为整恒等。用三位 $\nu_3$ 作 R1630(3–4) 同一公式，记该 ordinary 截面为 $\Theta_{\rm ord,3}$。在实际 Hodge 框再乘字面 $H^{2p}$（在 Tate 框记 $H_1^{2p}$）得 $\mathbf C_3(\Omega)$。每条真实 $N$-同源上的 pullback 系数严格为模 $p^3$ 的
$$
 { \lambda^K\over N\chi_N}\left({J_h\over R_h^{p+1}}\right)^2
                       ={ \lambda^K\over N\chi_N}.                   \tag{2}
$$
此式在 $H_s,H_t$ 可逆的 ordinary 上先证，备好所有源、靶、六标记及定向。度一标记逐个用同一变换，因而新的 $K$-截面有真正的 graph/new 运输。并未假 $H_1^{2p}$ 在第三位等于一。归一 $\Theta_{\rm ord,3}$ 在 $b$ 框为 $12r^{2k+1}\mathcal A\nu_3$，在 Fermat 短框为 $12r\mathcal A\nu_3$。中心项亦相容，$N^{2p^2}/[N]^2=1\bmod p^3$ 对 $(N,p)=1$。

## 二　超奇异节点最大的可能极项严格消失

在每个有标记非 CM SS 取 R1546(6–11) 的 full 节点 $q w_0=\varpi,\ t=\vartheta q^d+q^L b_*(q,w_0),\ L=p^2d$，$\vartheta$ 为整单位。此处 $q$ 是节点参数，区别于原奇 Hecke 元。$b=\mathcal B_s(t)$，$\mathcal B_s'(0)$ 单位。令 $Q=q(1+q^{L-d}b_*/\vartheta)^{1/d},\ V=\varpi/Q$；这是保持两支的整坐标变换，$t=\vartheta Q^d$。单位根由 $d$ 可逆的完备 Hensel 唯一给出。把原微分写为 $\Omega=F(q,w_0)dq/q,\ F\in(w_0^2)$，沿 annulus 的导数保持 $\varpi$ 不动。$dq/q$ 与 $dQ/Q$ 之比为整单位，在 $Q=0$ 为一，因为 $q\partial_q-w_0\partial_{w_0}$ 保 $(q^{L-d})$。原支的三位 trace 被积函数
$$
 U={\mathcal A u\Omega\over \pi_0\,db}
 ={\mathcal A\over d\,\vartheta Q^d\mathcal B'_s(t)}
   {u\over Q^2}\,{F(q,w_0)\over V^2}\,{dq/q\over dQ/Q}
$$
是整节点元素。第一因子整且在 $Q=0$ 是非零常数：$\mathcal A(\mathcal B_s(0))\in pW,\ p=(QV)^e,\ e>d$，剩余一阶零简单。第二因子在 $Q=0$ 也是非零常数。确 R1528(19) 的精确比较误差在 $q^{N_*},N_*=p(p-1)^2>d$，且 $u^m=a_{\rm bnd}^d$；$H(\mathcal B_s(t))/Q^d\bmod Q$ 为同一物理常数，$u/Q^2$ 是单位，取 $m$-根而特征 $p\nmid m$ 使此根在 $k[[V]]$ 仍为常数。这里用每个原 connected-line 分支的 $q/z_{\rm node}$ 单位条件，正是 R1528 §6 最后两段及 R1546 §2。故 $U|_{Q=0}=c F(0,V)/V^2,\ c\ne0$。

说明这些节点事实如何控制底上的极而非只控 blowup。在 $V=\varpi/Q$ 的环带上，一个整节点单项 $Q^a V^b$ 变成 $\varpi^b Q^{a-b}$；因此 $\varpi^j$ 数字的最低 $Q$-指数至少 $-j$，等号只来自 $Q^0V^j$。用 $\varpi$-整系数选择剩余代表时的进位同时增加 $j$，不能改变这条等号边界。原有限 étale trace 是生成元各支的平均；全部真支可在同一 tame 扩张用 $Q^d=t/\vartheta$ 比较，不同选择乘 $d$-次单位根。各支满足同一极界，若端项逐支零，取迹后仍零。所得 $\nu_3$ 已下降至 $W/p^3$，故真正的 $p^i$ 位在 $t$ 的极阶至多 $i e/d=i(p+1)$，边界项由上述 $U|_{Q=0}$ 的 $V^{ie}$ 给出。亦可逐 Laurent 系数看：若 $t^{-j}$ 的首非零整位为 $p^i$，则 $dj\le ie$。这是对有限环带系数的逐项界，未把整节点本身当作 $t$-底环的整性。

在 $i=2$ 须排去 $j=2p+2$。由原实际 pure 的 $N=0$ normal R1546(17–20)，每个所选 Moore 分支上的 $\Omega|_{\rm tail}$ 是 $F_r\eta$ 的一个标量倍，$r=m-1$，其 Laurent 式为
$$
 \sum_{\ell=0}^{m-1} c_\ell\alpha^{-3-2\ell(p+1)}
          \mathcal H(\alpha^{-e})^{2\ell}d\alpha,\qquad \alpha=1/V .
$$
$F(0,V)$ 是以 $d\alpha/\alpha$ 为标架的同一尾系数。$V^{2e+2}$ 项须 $2\ell(p+1)+je=2e$，即 $\ell=(2-j)m$。唯有 $\ell=0,j=2$ 在范围，而 $\mathcal H^0=1$，故此项严格零。若 normal 自身零，结论同样成立。于是 $\nu_3$ 的第二个 $p$-数字有效极界为 $2p+1$。取真 $H\in t W[[t]]^\times+pW[[t]]$，意义为 $H=t h(t)+p h'(t)$ 且 $h(0)$ 单位；$\mathbf C_3$ 在此为单位乘 $H^{2p+1}\nu_3$。模 $p^3$ 展开，该乘子首层提供 $t^{2p+1}$，对 $p$ 层另可能少一个 $t$，对常层另可能少两个。因此 $2p+1,p+1,0$ 三层极界已经全部消去。

对三个支持 CM 先用 R1555(7–12) 的平滑 good $z$-框、étale fine 图及同 full-$p$ 节点，$H_F=z\mathcal A$ 为简单零，$b(0)$ 单位。R1555 §3 已核这里的同一个 $M_N$ 和 pure normal。把 $b,\mathcal A,d b$ 替换为 $z,H_F,dz$ 后，上述节点证明照用，完整物理形式为 $-12b^2 H_F^{2p+1}\nu_{3,F}$，由 $\nu_{3,F}=-z^2b^{-2}\nu_{3,b}$ 的整有界 trace 恒等；未在退化 $b$-框误数极。cusp 的 $m$ 个完整有向 Tate 分支有限 étale，$t_\infty^2u_{\rm bnd}, t_\infty^{m-1}\mathcal A$ 均为单位且 $\Omega/\pi_0$ 正则的证明为整几何事实，见 R1555(17)、R1630 §2。故原 cusp 消失阶照存，乘 $H_1^{2p}$ 为整单位。所有 fine cusp 与图、镜图同步。由此 $\mathbf C_3$ 在原完整 fine 模型上是全纯尖截面。(2) 由 ordinary 开延到全局，因为在每个 $p$ 数字特殊纤维的稠密普通开检测线束截面；好同源的全局 pull–trace 亦全纯。未将普通 trace 本身冒称整个忘层的 dualizing trace。

## 三　原 entire low 环的三位共同商，以及 $2p$ 原函数的实际差

按 R1865 §1 取奇指标、固定相位对角和 $z\mapsto6z$ 后得到通常 level $36$ 平凡字符图。这里模 $p$ 的原 $\mathbf C_3$ 除真单位 $H_1^{2p}$ 后仍为 $\Theta_R\mathbf H$。原 proper 两个 odd 指标的检测可直接用 R1630(8–11)：$a_1$ 的所有 odd good translates 模 $p$ 检测整个 $P/p$，故本原单射，经 $p$-线性升到模 $p^3$。graph 运输的固定对角按目标重量取原相位；底层 $p$-无关的奇投影 $F(R)\mapsto(F(R)-F(-R))/2$ 及 $r_0$ 在两余角的真实系数 $\zeta_6^{\pm j_0}$ 来自 R1257(13)、R1630(8)，与更换权且同步标记相容。此处只需 good 作用，未将 weight-$K$ 的 $T_p$ 整除 $p$。完整 cusp 模的 lift 可由 fine genus-one $H^1(\mathcal L^K(-C))=0$ 和 tame 阶单位投影取得；通常整 cusp 格亦含此像的这些 lift。由 (2) 所得通常 $T_N$ 作用是 $\chi_N\mathsf H_N$（先还原同一对角），对所有 good primes 成立。置 $\Delta_K=\widetilde\omega^m\varepsilon^{p^2}$，则 $\Delta_K(\ell)=[\ell]^{m+1}\bmod p^3$，行列式为 $\varepsilon^{K-1}$。在原 CM 余块局部化，真正通常 weight-$K$ 好 Hecke 环对这一本原子模作用给含幺满映射
$$
 T_{K,\chi}\twoheadrightarrow A_l/p^3 .
$$
满性来自原良迹生成；没有在从大格局部化时假它与小格秩相同。该通常环可直接取上述所有通常 level $36$ cusp forms 的 good 像局部化；系数整、特征零约化，绝对不可约剩余及 Chebotarev 给同一 Hecke 环值表示，三位比较由迹和 determinant 确定其严格同构类。特征零点在 $p$ 为 trivial type HT $(0,K-1)$ crystalline，$2,3$ 的公共最小条件沿 R1865 §3 同一个 $\operatorname{Ad}\overline{\rm Fr}$ 论证。故相应 fixed-det 全局晶体变形环确有
$$
 R_K^{\rm gl}\longrightarrow T_{K,\chi}\twoheadrightarrow
                    (A_l\otimes\Delta_K)/p^3 .                       \tag{3}
$$
右式的扭记号作用于表示，底层环仍为 $A_l/p^3$。未声称 $R_K^{\rm gl}$ 为光滑或有秩七的特殊纤维，也未声称 (3) 的所有共同商只到三位。

CM 截面可独立核最大精度。令 $a=[\bar a](1+p z)$ 是 $p$ 外主理想生成元，保持 R1687 的 $\epsilon_3$ 和原 CM 角。高 $f_{2p^2+1}$ 与低权 $\Psi_m\Delta_K$ 的 tame Teich 值逐个相同（在 $\mu_{p^2-1}$ 上指数均为三）；两角主单位的高/低比为 $((1+pz)/(1+pz^\sigma))^{p^2}$及倒数。因此相同模 $p^3$。取 Teich 角 $A_0\ne B_0\bmod p$ 及真 LT 主单位 $z-z^\sigma$ 单位，两诱导迹之差除 $p^3$ 等于 $(\bar A_0-\bar B_0)(\bar z-\bar z^\sigma)\ne0\bmod p$。这给两个指定 CM 截面的精确三位相合。

权 $w=2p$ 的原函数则有实际可读的相反边界。用 R1687(12a) 同标记 $F_j=f_{j-1}(R)-\zeta_H2^j f_{j-1}(R^4)$，$D_R=R\,d/dR$。R1804(4) 给全尖 $D_RF_w-F_K\in p^2W[[R]]$，在 $p\mid n$ 由真惰性递推，$3\mid n$ 同为零。在 $4\mid n$ 仍须保留
$$
 a_n(D_RF_w-F_K)=n a_n(f_{w-1})-a_n(f_{K-1})
       -\zeta_H\left(n2^w a_{n/4}(f_{w-1})-2^K a_{n/4}(f_{K-1})\right).
$$
其 $4\cdot2^w-2^K$ 的第三位不能删除。给定任意 $L\ge3$，取 $\bar a\in\mu_{p+1}$ 使 $\bar a^3\ne\bar a^{-3}$，取迹零 $\bar z=1/\{2(\bar a^{-3}-\bar a^3)\}$ 及其 $p$-整迹零提升。用类数一及射线 Chebotarev 取两次数一素理想，主元均在 $6$ 处为一，模 $p^L$ 分别为 $[\bar a]$、$[\bar a]\exp(pz)$。范数 $\ell_1,\ell_2\equiv1\bmod 6p^L$，两者可取不同；选择指定上位同步保角。事实上对 $\alpha=[\bar a](1+p z_\alpha)$ 的任一分裂主元，
$$
 {N(\alpha^c)^{2p-1}-\alpha^{2p^2+1}\over p^2}
            =2\bar a^3\bar z_\alpha^\sigma\pmod p .
$$
再加共轭理想并取 $\epsilon_3=1$，得到实际原 graph Fourier 槽
$$
 a_{\ell_1}\left((D_RF_w-F_K)/p^2\right)=0,\qquad
 a_{\ell_2}\left((D_RF_w-F_K)/p^2\right)=1\quad\bmod p .           \tag{4}
$$
所用两个素数的 cyclotomic 返回相同到任意预定 $L$。这是规范 $a_1=1$ 形式；实际 $\Omega_g$ 带原 $u_g$，第三位 normalization 的未定共同单位只可同步运输。另在所有真正 Tate 尖，把 $H_1=1+p h_{\rm T}$ 写入同一整框，有
$$
 \mathbf C_3=(1+2p^2h_{\rm T})\Theta_{\rm ord,3}\pmod {p^3}.       \tag{5}
$$
$h_{\rm T}$ 的常项及其它 Fourier 槽都保留，不能在第三位按只取 $H_1=1$ 将 (4) 从一个权搬到另一个权。因 (3) 的整低 CM 特征与 $F_K$ 模 $p^3$ 相同，真实 good Fourier 槽在 $g$ 上为同一新 $a_1$ 单位乘该特征；这里只在已经用到的 odd good 槽作此断言，未用 good 系数导出第三位全部坏槽。

## 四　原 whole 与完整 $N_{y_0}$ 的范围

(3) 在整个低 CM 环成立，故对原 $\Lambda=qP_\chi$、真实饱和 $\mathcal M\subset\Lambda$ 及 $S_{\rm act}$ 的所有**合法含幺低权商**自动可拉回 (3) 到模 $p^3$。尤其浅三次 $d_{\rm per}=v_\pi(M-(x/z)^2)\ge7$ 且全部原 $N_{y_0}+\delta D=0$ 时，R1878由真实完整两位行 $\ell_2$ 得任意 $W/p^3$ 提升 $\ell_3$ 均可通过 $S_{\rm act}$，其 faithful quotient $S_{\ell_3}$ 中 $p^2\ne0$。由 (3)，此共同商确实支持低权和 **physical $K$** 两个真正全局表示到三位。此处可取 $\ell_2$ 的原 $U_\pm=\Gamma_\pm-p\widetilde K_\diamond^{-1}(\widetilde G_\pm+[\delta]\widetilde D_\pm)$：两整 GH 括号、临界与同号两上尾、正 $p$ 补及其它因子的同一 $\delta$ 全部原样进入，未要求这个线性行成为代数字符。无条件的 (3) 本身说明这项三位类型相容不能推出两位 Hensel 总行不合。

相对地 R1865 的比较对象是 $w$，先共同整扭到所需 determinant（将 $w$ 的表示扭 $\Delta_K/\Delta_w=\varepsilon^{p^2-p+1}$），其与低权的全局交仍仅容 $p^2$。R1878的高盘迹关系 $F_g$ 在同一个低环为 $p^2u$，某个真实 $W_2=[\mathfrak i w_2]$ 有 $\ell_3(F_gW_2)=p^2\bar u(0)F_3\ne0$；同步扭换行列式只改坐标与共同单位。改用 (3) 的 $K$ 高环时，其 **$K$ 型定义理想** 在整低块模 $p^3$ 消，不能把原 $w$ 关系仍当作 $K$ 理想。另一方面，对 R1809(9a) 真一次 $p$ 返回的任何 $Y$ 使 $qY\in\mathcal M$，上述 even 单位 $u$ 有 $quY=u(qY)\in\mathcal M$，在共同首根上 $f(quY)=0$。故直接从这个已算第三位除 $p$ 再作原一次返回，得不到 $F_3$ 作为任一 whole 的第二位矛盾。R1809(9a),(13) 的真有源剩余问题仍是同一个 $N_{y_0}+\delta D$；本文未证明其在指定根的完整不合。
