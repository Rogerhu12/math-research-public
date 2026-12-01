# R1769　变化的四次与六次 CM 参考中，同一扭参数的全部坏标记素数整除一个非零整数

取下列两族。第一族 $K=\mathbf Q(i), A_D:y^2=x^3-Dx$，$D$ 为非零有符号平方自由整数，$n=2$。第二族 $K=\mathbf Q(\sqrt{-3}), A_D:y^2=x^3+D$，$D$ 为非零有符号无立方整数，$n=3$。记 $R=\operatorname{rad}|D|$（$R=1$ 允许）。两族分别取四次、六次扭后再除掉有理二次扭，才作上述规范。

下面给由 $D$ 的**完整** CM Hecke 导子算出的非零有理整数 $g_D$。对每个惰素 $p>37,\ p\nmid D$，若 $p\nmid g_D$，则同时成立：

1. 在 $L_p=K(A_D[p])=\mathbf Q(A_D[p])$，$V=W^\vee(1)$ 对应的完整 $\chi$ 类群分量为零，真单位的 $V$ 分量在唯一 $p$ 位由 $U_2/U_3$ 单射检测；$W$ 是反 Cartan 伴随平面。
2. 对**每条**有理曲线 $F$ 和**每个**全局标记 $F[p]\simeq A_D[p]$，若 $j(F)$ 整则 $F\sim_{\mathbf Q} A_D$；否则原标记可相容提升的最高整层是 $\min_{v_qj(F)<0}v_p(-v_qj(F))$。

令 $\mathcal E(D)$ 为上述 $p$ 中任一断言实际不成立者；特别，若存在某条整 $j$ 非 CM 的原曲线、二扭后全局标记到 $A_D[p]$，便属于其中。不同 $p$ 处允许不同曲线、不同标记、不同全线性域。则
$$
 \prod_{p\in\mathcal E(D)}p\ \mid\ g_D,\qquad
 |g_D|\ \ll\
 \begin{cases}
 R^{3/2}\log(2R)&(n=2),\\
 D_1^{4/3}D_2^{5/3}\log(2R)&(n=3,\ |D|=D_1D_2^2,\ D_1D_2=R).
 \end{cases}                                                     \tag{1769.1}
$$
此处 $D_1,D_2$ 为互素的正平方自由整数。常数绝对且有效，取两条固定基模型的常数之大者即可。例如任给 $\epsilon>0$，$R$ 充分大时，同一个 $D$ 在第一族至多有一个 $p>R^{3/4+\epsilon}$，第二族至多一个 $p>R^{5/6+\epsilon}$ 落入 $\mathcal E(D)$。这是不同素数的共同整除与积界；对单个 $p$，R24 的 Sturm/Hasse 界及 Zywina Th.1.10 可以更强。坏于参考的 $p\mid D$ 不进入此积；如只求包括它们的粗积，可再乘 $R$。

## 1　实际全导子及本原轨的代数和

记 $m=2n$，取 $t^m=D$，$\varphi_t:A_1\to A_D$ 为 $(x,y)\mapsto(t^2x,t^3y)$。$g\in G_K$ 对 $t$ 的比 $\kappa_D(g)=g(t)/t\in\mu_m$。$\varphi_t^{-1}g(\varphi_t)$ 的坐标乘 $\kappa_D^{2},\kappa_D^3$，对微分乘 $\kappa_D^{-1}$，故在固定切向嵌入，原 CM 特征是 $\psi_D=\psi_1\kappa_D^{-1}$。若共轭嵌入，两者同时共轭。$\mathcal O_K$ 类数一，写其完整有限导子 $\mathfrak f_D=(f)$。

为明确每个小位都如何取，固定算术 Artin，令 $\epsilon_{1,w}(u)$ 是原 $A_1$ 在单位 $u\in\mathcal O_w^\times$ 的有限惯性角色（由任一异特征 Tate 模读取）。R1767 §1 已从全有理 $f_1$ 挠点证明 $f_1=(1+i)^3$ 或 $2\sqrt{-3}$；有限单位角色可从 $\mu_K\simeq(\mathcal O_K/(f_1))^\times$ 的相应局部 CRT 分量读出：好主理想的 Frobenius 是模 $f_1$ 为一的生成元，主 idèle 互反给单位上的相反因子。准确算法是取 $U_w^0=\mathcal O_w^\times,\ U_w^h=1+\mathfrak m_w^h\ (h\ge1)$，
$$
 h_w=\min\{h\ge0:\epsilon_{1,w}(u)\,
  (\operatorname{Art}_w(u)(t)/t)^{-1}=1\quad\forall u\in U_w^h\},\qquad
 \mathfrak f_D=\prod_w\mathfrak p_w^{h_w}.                         \tag{1769.2}
$$
故在 $w\mid6$ 不把两个可能抵消的角色之最大导子当实际导子。这里 (2) 是可终止的有限单位检测：上界 $\max(v_w(f_1),\,2v_w(m)+1)$，因为最后该层的全体单位由 Hensel 为 $m$ 次幂。局部 Kummer 符号可在 $K_w(t)$ 的有限阿贝尔群上按局部 Artin 计算。对 $w\nmid6$，$K/\mathbf Q$ 未歧，$q\mid D$ 时 $0<v_w(D)<n$，Kummer 扭有非平凡驯惯性，$h_w=1$；$q\nmid D$ 时 $h_w=0$。特别
$$N\mathfrak f_D\ll R^2 .                                        \tag{1769.3}$$
以下所有轨都用 (2) 的实际 $\mathfrak f_D$。即使某处 $h_w(\psi_D^2)<h_w(\psi_D)$，亦不改用较小的导子。

令 $\Lambda_D=\Omega_D\mathcal O_K$ 对应原微分 $dx/(2y)$，$S=\xi(\Omega_D/f)$。取 Rubin Def.7.16 的完整射线陪集代表，令 $H_D$ 为相应各 $\psi_D(\mathfrak a)S$ 的集合。因理想类数一且 $\psi_D$ 无限型一次，其有限单位符号在全局单位上的限制为逆映射；$\mu_K$ 注入 $(\mathcal O_K/\mathfrak f_D)^\times$。将余类代表乘其相同有限符号给 $\big((\mathcal O_K/\mathfrak f_D)^\times/\mu_K\big)$ 到射线乘子的单射。这一轨上的点两两不同，全部为本原 $\mathfrak f_D$ 挠点，按原 CM 互反在 $G_K$ 下稳定。置
$$
 B_D=\sum_{Q\in H_D}x_D(Q)\in K.                                  \tag{1769.4}
$$
$f$ 或 $\Omega_D$ 的生成元改变仅以某个单位同时乘全轨，因此将 $B_D$ 乘 $\mu_K$ 中的单位。选定完整导子后可按相应除法多项式与 CM 端同态有限计算此数。两基模型及全部扭都有 $e_2^*(\Lambda_D)=0$。

## 2　边界特殊值确非零，坏素数全部整除同一和

Rubin Prop.7.15 在 $k=2$ 的实际归一给
$$
 B_D=f^2\Omega_D^{-2} L_{\mathfrak f_D}(\overline{\psi_D}^{\,2},2).
                                                                    \tag{1769.5}
$$
也可用 Th.7.17：选 $b\equiv1\bmod6\mathfrak f_D$，$b^2\ne Nb$，则原 $\Lambda^{(b)}$ 的二阶对数导数是 $12(b^2-Nb)B_D$。逐点用 $E_2(Q)=x_D(Q)$ 即得 (5)。尤其这里读取扭后两个真实经度角色，未以中心 $L(A_D,1)$ 的秩或非零作为假设。[Rubin，Prop.7.12、7.15 及 Th.7.17、7.22](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=34)。

写理想单位型 $\lambda(\mathfrak a)=\bar\psi_D(\mathfrak a)^2/N\mathfrak a$，则 (5) 的 $L$ 是 $L_{\mathfrak f_D}(\lambda,1)$。以下给出此处所需的非零。$\lambda,\lambda^2$ 都有非零的无穷角型。固定 $D$，把与 $\mathfrak f_D$ 互素的非零主元按模 $f$ 分组，按单位轨计一次。在每个平移二维格上，$\lambda^j((a))$ 等于常相位乘 $e^{-2ji\arg a}$，$j=1,2$。该角函数在以零为心的每个圆周积分为零；对半径 $H$ 的盘，用每个固定基本平行四边形的积分近似格点值，边界误差 $O_f(H+1)$，内部每格误差 $O_f(1/|a|)$ 的总和也是 $O_f(H+1)$，原点附近格子单独有界。因此按范数截止 $X$ 的两理想和均为 $O_f(\sqrt X+1)$。Abel 求和给两个删去全 $\mathfrak f_D$ 因子的 $L$ 级数在 $\Re s>1/2$ 全纯。对实 $s>1$，取 Euler 对数并逐素数幂用 $3+4\cos\theta+\cos2\theta\ge0$，给
$$
 \zeta_{K,\mathfrak f_D}(s)^3\,|L_{\mathfrak f_D}(\lambda,s)|^4\,
             |L_{\mathfrak f_D}(\lambda^2,s)|\ge1 .
$$
$\zeta_{K,\mathfrak f_D}$ 在 $1$ 是简单极（同一盘的平凡格点计数亦给出），最后一项有界。若中项的 $L$ 在 $1$ 为零，左边至多为 $O_f(s-1)$，矛盾。由此 $B_D\ne0$，并未断言其对给定 $p$ 是单位。

现取 $p>37$ 惰、$p\nmid D$，故 $p\nmid6\mathfrak f_D$ 且 $A_D$ 在 $p$ 好。另加 $b\equiv i$ 或 $\sqrt{-3}\bmod p$，由 CRT 可取。$b^2-Nb$ 化简为 $-2$ 或 $-6$；$bQ=Q$ 对所有 $Q\in H_D$。把 R1767.(2) 的单点引理用于整个**同一满轨**，$\eta=\eta_1^{(b)}(\mathcal O_K)$，有
$$
 \eta^{(\sigma_2-1)(1+\sigma_{-1})}
 \equiv1+36(b^2-Nb)\,B_D\,T(P)^2\pmod{T(P)^3}.                    \tag{1769.6}
$$
$\Lambda(0)$ 由全轨定义在 $K$，故 $\sigma_2-1$ 真消常数；$\sigma_{-1}$ 作用在 $p$ 挠输入，不将各 $Q$ 改号。$\eta$ 为全局真单位；在 $p$ 的完整级数整性及常项单位性是 Rubin Th.7.22(i)。$T(P)$ 是 $L_p$ 唯一 $p$ 位的一致化元，比较二阶如 R1767，没有用挠点对数。若 $B_D$ 是 $p$ 单位，(6) 的全 $C$ 轨给 $V$ 真单位的浅层单射，同时 Rubin Cor.9.8 给 $\mathrm{Cl}(L_p)[p^\infty]^\chi=0$。反射回 $\operatorname{Cl}(M_p)/p$ 及指定标记逐层升降由 R1765 §§4–6，所用 $M_p$ 为此 $A_D[p]$ 的射影域，$K$ 类数一。故实际坏素数必须满足 $B_D\in p\mathcal O_{K_p}$。

## 3　固定分母、精确有理整除及乘积估计

在 $K(t^2)$ 中记 $Z_D=B_D/t^2$。它是上段各点搬到固定 $A_1$ 后的横坐标之和，而 $[K(t^2):\mathbf Q]\le2n\le6$。存在只含 $2,3,5,7,11,13$ 因子的固定正整数 $C$，使所有 $D$ 的 $C Z_D$ 都为代数整数。证明如下：在 $q>3$ 的固定好整模型上，非零挠点若入形式群，其整参数的绝对赋值（$v(q)=1$）至多 $1/(q-1)$，因为在严格深于此处形式对数收敛、等距且单射；系数分母由不变微分逐项积分的 $v_q(j)$ 界得。于是每个横坐标、进而它们的和，赋值都至少 $-2/(q-1)$。当 $q\ge17$ 时此数严格大于 $-1/6$，加上该和定义域的绝对分歧指数至多六，赋值非负。对 $5,7,11,13$ 乘固定整数即可。对 $2,3$ 先在固定 $A_1$ 的一个固定有限好扩域取好整模型，同一界用于新坐标，固定变换 $x_\mathrm{old}=u^2x_\mathrm{good}+r$ 只给固定损失；对所有嵌入取最大、乘固定的 $2,3$ 幂即可。这些常数均可由两条固定模型计算，与轨长无关。

取 $C'=6C$。因 $t^2$ 为代数整数，$C B_D\in\mathcal O_K$。若 $q\ge5,\ q\mid D$，则 $K$ 在 $q$ 未歧，$v_q(C B_D)\ge v_q(D)/n>0$，在 $K$ 的整步长迫其至少一；在 $2,3$ 由额外的 $6$ 补足。因此
$$
              A_D^{\rm tr}=C' B_D/R\ \in\mathcal O_K\setminus0 .
$$
固定 $\mathbf Z$ 整基，把此元素写成 $a+b\omega$，令 $g_D=\gcd(|a|,|b|)>0$。乘一个 $\mathcal O_K^\times$ 元不变此整数。$p\nmid C'R$ 且 $p$ 在 $K$ 惰，故 (6) 的失败要求 $A_D^{\rm tr}$ 在唯一 $p$ 位属于 $p\mathcal O_{K_p}$，等价于同时 $p\mid a,b$。于是所有实际例外之不同 $p$ 的乘积确实整除 $g_D$；$|A_D^{\rm tr}|^2=|N_{K/\mathbf Q}A_D^{\rm tr}|$，且 $g_D^2$ 整除该非零范数，故用上界 $g_D\le|A_D^{\rm tr}|$ 而无额外的平方损失。

固定基格的横坐标在环面上满足 $|x_1(z)|\ll1+\operatorname{dist}(z,\Lambda_1)^{-2}$。扭后坐标乘 $t^2$；$A[f]$ 全网格有 $N\mathfrak f_D=|f|^2$ 个点，在固定格中间距 $\gg |f|^{-1}$。对非零点按距离分环 $[j/|f|,(j+1)/|f|)$，每环 $O(j+1)$ 点；最近的非零点按固定格距下界计。因而对 $H_D$ 的绝对和至多
$$
   |B_D|\ll |D|^{1/n}\,N\mathfrak f_D\log(2N\mathfrak f_D).
$$
除 $R$ 再用 (3) 得 $g_D\ll |D|^{1/n}R\log(2R)$，恰为 (1) 的两行。取任意两个均大于指定幂的素数相乘便超此界，对充分大 $R$ 得开头的至多一个。

## 4　在原参数内使用此积

Gaussian 且 $p\equiv7\bmod12$ 时，R21.(1.3)、R24.(24.1–7) 已给有理二扭后的指定比较，奇素数 $q$ 是否入 $R$ 正由 $j(E)-1728$ 的实际约分分子赋值奇偶决定，含 $p$。六角且 $p\equiv5\bmod12$，R21.(1.2) 给 $\nu^6=1,\nu^c=\nu^{-1}$，用与该文四次支相同的下降：$G_\mathbf Q=G_K\rtimes\langle c\rangle$，在 $G_K$ 取 $\nu$（或按坐标约定取其逆），$c$ 取 $1$，上式正是以 $\mu_6$ 为系数的 cocycle 恒等。Kummer 给一条有理六次扭；同作二次扭去掉参数的有理立方，化为本文 $D$。其它剩余类只在实际存在这些标记时使用。整 $j(E)$ 且 $q>3$ 时，六角参数满足 $q\mid R$ 当且仅当 $3\nmid v_qj(E)$：在 $A_D$ 上驯好约化指数有三因子恰当 $3\nmid v_qD$；对 $q\ne p$ 同残模保有限惯性阶，$q=p$ 则用 R24 引理24.1 的同一好扩域与下降 Lie 作用。对 $E$ 又有 $v_qj=3v_qc_4-v_q\Delta_{\min}$，而好扩域指数是 $12/\gcd(12,v_q\Delta_{\min})$。二扭保留这个三因子。此处比较的是整数 $j$ 的非 CM 候选，故 $j$、$j-1728$ 非零。$p\mid D$ 的参考坏素不被 (6) 检测，本篇保留该支。R24 单素高度界、已知模次数或总同余理想，都不替代 (6) 指定的 $\chi$ 椭圆单位及其有理内容的共同整除。