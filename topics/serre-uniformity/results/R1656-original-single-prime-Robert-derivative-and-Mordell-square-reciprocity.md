# R1656　原负素数上的单导数、同一有理表示及 Mordell 余点的平方读取

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。取 R1649 的原分支 $s=4,\ \beta_F=0,\ h_0\in p\mathcal O,\ \mathfrak B_4\ne0$；$E=A_*$、$V=E[p]$、$D=K(E[p])$，$C=\operatorname{Gal}(D/K)$、$\Delta=\operatorname{Gal}(D/\mathbf Q)$、$k=\mathbf F_{p^2}$。原 Robert 单位的自然分量生成 $S\subset D^\times/D^{\times p}$；固定原 $\iota:S^\vee(1)\to V$ 和 $z=\lambda\delta_p W$，$W$ 为 R1649 的原始有理点，$z_p=\eta_p\ne0$。以下对原奇异支撑 $B$ 中每个实际 $\ell$ 分别构造一个有理类 $K_\ell\in H^1(\mathbf Q,V)$，给出在 $p$ 有限的可计算判据和同一 $B$ 内的交叉等式；生成全部导数共用一个平滑理想和同一个 $\iota$。

## 1. 完整 Robert 值、实际射线与一个整范数

记 $\mathfrak f=(f)$ 为 $E/K$ 的 Hecke 特征完整导子，$\mathfrak m=p\mathfrak f$；沿 R1647 的本位极小微分，$P=\xi(\Omega/\psi((p)))$、$S_f=\xi(\Omega/f)$，$P+S_f$ 为原始 $\mathfrak m$ 挠。取素于 $6\mathfrak m\prod_{\ell\in B}\ell$ 的同一个平滑理想 $\mathfrak a$。若原理想与该乘积相交，$K$ 类数一，以 CRT 取新生成元在 $6p\mathfrak f$ 模与旧生成元同余，在原 $B$ 上均为一。新旧算术 Artin 在 $C$ 相等、范数模 $p$ 相等，R1647 §1 的双平滑等式及原 $\sigma_{\mathfrak a}-N\mathfrak a$ 在本角色可逆使两模 $p$ 的 $\chi$-投影相同。于是 $v_0=e_\chi u_0$ 是原 $S$ 的同一个元素，其中
$$
 u_0=N_{K(\mathfrak m)/D}\Theta_{E,\mathfrak a}(P+S_f).
$$
记 $A_\chi=e_\chi\mathbf F_p[C]\simeq k$。$a\mapsto a v_0$ 给 $A_\chi\simeq S$，即使 $h_0$ 的剩余为零，$v_0$ 在**全域**仍非零。

对 $\ell\in B$ 写 $\mathfrak l=(\ell)$、$M=p^{v_p(\ell+1)}$、$m_0=(\ell^2-1)/M$。R1649 §2 已证 $E$ 在此好超奇，原 $\mathfrak l$ 在 $D/K$ 全裂，$D_w=K_{\mathfrak l}$ 是 $\mathbf Q_\ell$ 的未歧二次，且整算术 Frobenius 满足 $\Phi_\ell^2=[-\ell]$。$\operatorname{Gal}(K(\mathfrak l)/K)=k_{\mathfrak l}^\times/\{\pm1\}$，取其唯一 $M$ 次子域 $H$，置 $L=DH$。$H/K$ 在 $\mathfrak l$ 全驯分歧、其余有限位无歧，$L/D$ 的群 $G=\langle\sigma\rangle$ 阶 $M$。固定生成元 $\sigma$。非平凡复共轭在 $G$ 上为 $\sigma\mapsto\sigma^\ell=\sigma^{-1}$；$C$ 作用平凡。任一与 $\ell$ 不同的有理惰性素数 $q$ 在 $H/K$ 全裂，因为 $(q)$ 的射线类来自 $\mathbf F_\ell^\times$，阶素于 $p$；特别适用于 $q=p$ 和 $B\setminus\{\ell\}$。

取 $E[\mathfrak l]$ 的一个生成元 $T$，设
$$
 U=N_{K(\mathfrak m\mathfrak l)/L}\Theta_{E,\mathfrak a}(P+S_f+T).
$$
$\Theta$ 用含判别式首常数的原函数；因自变量的阶至少有两个不同素因子、且素于平滑，这是全域单位（Rubin Th.7.4）。$G$-范数不能先改写成一：先在 $K(\mathfrak m)$ 上乘完整相对轨道，恰为
$$
 \frac{\Theta([\ell](P+S_f))}{\Theta(P+S_f)}.
$$
这是 $\prod_{R\in E[\ell]}\Theta(P+S_f+R)=\Theta([\ell](P+S_f))$ 去掉 $R=O$。由原算术 Artin 标记，$\psi(\mathfrak l)=-\ell$，$\Theta$ 为偶函数，分子是分母的 $\mathrm{Fr}_{\mathfrak l}$ 共轭。再取至 $D$ 的范数，由真实 $\mathrm{Fr}_{\mathfrak l}|_D=1$，得到 $N_{L/D}U=1$，没有未定根单位。完整 CRT 在固定 $P$ 的有向代表中由 $\epsilon(y)=1,\ y\bmod\mathfrak f$ 和 $\gamma\in k_{\mathfrak l}^\times$ 表示；在 $L$ 上核另需 $\gamma$ 在 $M$ 次商为一。于是每个 $y$ 恰保 $m_0$ 个 $\gamma$。每个 $T$ 在 $\mathfrak l$ 的好超奇特纤维特化为 $O$，而 $P+[y]S_f$ 特化不碰零点或极点，所以在唯一的上位 $w'\mid w\mid\ell$，
$$
                    \bar U_{w'}=(\bar u_{0,w})^{m_0}.
$$
以上是原满导子 $\mathfrak m\mathfrak l$ 的精确轨道，原 $\mathfrak f$ 的二位幂一直保留。可与 [Rubin，*Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*，Th.7.4、7.6、Cor.7.7，Def.8.1、Props.8.2、8.6、8.10](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=30) 对读；作者在印 p.40 明记对实际椭圆单位局部约化无需 Prop.8.6 的额外素于 $p$ 的幂。

## 2. 下降导数及固定本位的有限计算

Hilbert 90 取 $t\in L^\times$ 使 $U=t/\sigma t$。置 $A_\ell=N_{L/D}t\bmod D^{\times p}$，以及 $\mathsf D_\sigma=\sum_{i=1}^{M-1}i\sigma^i$。换 $t$ 只将范数乘 $D$ 元的 $M$ 次幂，且在 $L^\times$ 中恰有 $U^{\mathsf D_\sigma}=N_{L/D}t/t^M$。在 $D$ 上先定义 $C$-线性箭头 $d_\ell:S\to D^\times/D^{\times p}$ 为 $d_\ell(a v_0)=a e_\chi A_\ell$。对于任一 $q\ne\ell$ 的有限位，$L/D$ 无歧，$t$ 在一条 $G$ 轨的赋值因 $U$ 是单位全相同，故范数的赋值是 $M$ 的倍数。其在 $p$ 的单位部分仍须检验。

固定任一复共轭 $c\in\Delta$，以乘法幂类的加法记号定义
$$
 d_\ell^-=\tfrac12(d_\ell-c d_\ell c),\qquad J=[\sqrt{-d}]\in\operatorname{End}_K E.
$$
这是同一个差字符的投影，$c$ 的第二个作用在原 $S$ 上。对 $a\in C$ 它 $C$-等变，对整个 $\Delta$ 有 $g d_\ell^-(v)=\varepsilon_K(g)d_\ell^-(gv)$；同时 $gJg^{-1}=\varepsilon_K(g)J$。对 $\tau\in G_D$、$v\in S$，用 $d_\ell^-(v)$ 的 $p$ 次根的 Kummer cocycle 作泛函，然后经 $J\iota$。所得真正 $\Delta$ 等变同态因 $p\nmid|\Delta|$ 唯一下降到 $K_\ell\in H^1(\mathbf Q,V)$。非 $p,\ell$ 处上述赋值结论给 $D$ 上无歧，$E/D$ 在这些位好（R1638、R1647 的原惯性论证），故由素于 $p$ 的限制次数向 $\mathbf Q_q$ 下降为有限，包含 $2,3,d$ 及扭分歧位。实位上群为零。

在唯一 $p$ 位选 $L$ 的一个上位。因这里全裂，计算 $d_\ell(v_0)$ 可用原 $e_\chi U^{\mathsf D_\sigma}$，不需要找到 $t$。$X$ 为 R1647 的实际 Teich 参数，$\varpi=X(P)$。对本位单位 $x$ 写
$$
 \partial_1(x)=\overline{(x/[\bar x]-1)/\varpi}\in k .
$$
此首系数杀 $p$ 次幂。取代表 $g\in k_{\mathfrak l}^\times$ 投到 $\sigma$，及 $G_0=\ker(k_{\mathfrak l}^\times\to G)$。每个 $\sigma^i U$ 在该盘为 $\Lambda_i(P)$，其中
$$
 \Lambda_i(X)=\prod_{\epsilon(y)=1}\ \prod_{\gamma\in G_0}
       \Theta_{E,\mathfrak a}\big(P(X)+[y]S_f+[\gamma g^i]T\big).
$$
$P(X)$ 为同一形式群上的变量。平移点全在本位未歧整环上，且其精确阶为 $\mathfrak f\mathfrak l$，故不碰 $\Theta$ 的除子；各 $\Lambda_i(0)$ 是未歧单位，除以其剩余的 Teich 提升后深度至少 $e=p^2-1$。各乘积及导数在该盘的分裂标记下取值。原 $C$ 作用使 $\partial_1$ 为自然次数一的绝对字符，取 $e_\chi$ 不改它。于是有实际有限和
$$
 D_\ell^0=\partial_1(d_\ell(v_0))
       =\sum_{i=1}^{M-1} i\,\overline{\Lambda_i'(0)/\Lambda_i(0)}.
$$
$C$ 对 $X$ 的作用固定了同构 $\phi:A_\chi\to k$（$[h]\mapsto h$）。令 $a_c v_0=cv_0$，其中 $a_c\in A_\chi^\times$ 是原全局固定的标记；取 $\xi_c=\overline{c(\varpi)/\varpi}$。在 $k$ 上 $c$ 作用为 $p$ 次幂。因此同一个反投影后的可计算本位首量为
$$
 \mathcal L_\ell:=\partial_1(d_\ell^-(v_0))
       =\tfrac12\big(D_\ell^0-\xi_c(\phi(a_c)D_\ell^0)^p\big).       \tag{1656.1}
$$
乘积的换支只平移 $i$，$\prod_i\sigma^i U=1$、$p\mid M$ 使该变化消失。$a_c$、$\xi_c$、原 $\iota$ 对全部 $\ell$ 固定。

在本位，$C\simeq k^\times$，R1647 §4 的实际单位幂类中只有深度 $1,e+p$ 两个自然型，每层一份 $k$；赋值与 $\mu_p$ 均无此型。首量零的 $C$-等变同态落在深层一份 $k$。加复共轭等变条件（同时按上式的 $J$ 扭正），允许的 $\mathbf F_p$ 空间至多一维，因为两个半线性 Frobenius 之间的交织量只成一条 $\mathbf F_p$ 线。原 $z_p$ 正是该空间中的非零有限类，$H^1_f(\mathbf Q_p,V)$ 自身维一。限制至 $D_w$ 由次数素于 $p$ 单射。因此
$$
                          (K_\ell)_p\in H^1_f\ \Longleftrightarrow\
                          \mathcal L_\ell=0.                            \tag{1656.2}
$$
这里使用的是实际生成元的有限系数，不先宣称导数本位有限。

## 3. 在原素数上的纯分歧方向

取 $w\mid\ell$，以 $\zeta_w$ 表示 $\overline{\pi_{w'}/\sigma\pi_{w'}}^{M/p}$ 的 $\mu_p$ 提升，$\pi_{w'}$ 是 $L_{w'}$ 的任一均匀元。全驯分歧给 $\zeta_w$ 阶 $p$，与均匀元无关。令 $s_w=z_D(\mathrm{Fr}_w)=-\lambda[(\ell+1)/p]\bar W_\ell$，用实际算术 Frobenius。因 $U=t/\sigma t$，第一节的剩余等式升至 $M/p$ 次给
$$
         v_w(A_\ell)=\log_{\zeta_w}(\widetilde{\bar u_{0,w}^{(\ell^2-1)/p}})
                         \pmod p .
$$
这里 $v_w(Nt)=v_{w'}(t)$；$\log_\zeta$ 表示在 $\mu_p$ 中的离散对数。对 $C$ 共轭、再取 $e_\chi$ 后，惯性在 $\mu_p$ 参数 $\theta=\tau(\ell^{1/p})/\ell^{1/p}$ 上的 $S^\vee(1)$ 值经 $\iota$ 成 $\log_{\zeta_w}\theta\,s_w$。这一步是取同一 $S$ 的完整泛函。移 $w$ 到 $gw$，有 $\zeta_{gw}=g(\zeta_w)^{\varepsilon_K(g)}$，因为 $G$ 上复共轭为反转。故此惯性本来已具有反变号，应用 $d_\ell^-$ 保留它，乘 $J$ 后得到
$$
             K_{\ell,D}(\tau)=\log_{\zeta_w}\theta\,J s_w.              \tag{1656.3}
$$
生成元的同一更换同比缩放整条导数和所有相应行。

又因 $\ell$ 是 $K$ 中的主元、$\mathfrak l$ 是它的唯一素因子，$H/K$ 外 $\mathfrak l$ 全无歧，主互反给 $\mathrm{Art}_{K_\mathfrak l}(\ell)|_H=1$。故可选范数恰等于 $\ell$ 的局部均匀元。把 $t$ 除去它的赋值幂后，所余单位的范数在剩余域是 $M$ 次幂；主单位群在剩余特征 $\ell\ne p$ 时可除以 $p$。于是本位于 $\ell$ 的 $A_\ell$ 幂类恰为 $\ell^{v_w(A_\ell)}$，具体在均匀元的 Artin 上取零（$p$ 奇时 $(\ell,\ell)_p=1$）。同结论对全部投影和 $J$ 保持。特别 (1656.3) 给完整的当地类。相比之下，对 $\ell'\in B$、$\ell'\ne\ell$，$K_\ell$ 未分歧。其 $D_{w'}$ 上的 $\mathrm{Fr}_{w'}$ 值可逐项算：在 $\ell'$ 的一个 $L$ 上位用 $U^{\mathsf D_\sigma}$ 代替 $A_\ell$，取 $e_\chi$ 和同一个 $d_\ell^-$，将每个实际单位剩余升 $((\ell')^2-1)/p$ 次再经 $J\iota$。这是因为 $H$ 在 $\mathfrak l'$ 全裂，局部真乘积和 $A_\ell$ 只差 $p$ 次幂。

## 4. 指定本位与同一分母的交叉等式

以 $\langle\ ,\ \rangle$ 表示原 Weil–Tate 局部配对。对 $K_\ell,z$ 的全局互反及其它各位的有限自正交给
$$
 \langle (K_\ell)_p,z_p\rangle_p=-\langle (K_\ell)_\ell,z_\ell\rangle_\ell .
$$
右侧限制到 $D_w$ 后乘二，以 (1656.3) 的驯参数与算术未分歧值配对，是否为零恰由 $\log_{\zeta_w}e_p(Js_w,s_w)$ 检测：均匀元与算术未分歧特征的局部不变量为其 Frobenius 值除以 $p$，整体杯积次序只给同一符号。$J^2=-d$ 在 $\mathbf F_p$ 不分裂，故只要 $s_w\ne0$，$Js_w$ 与 $s_w$ 线性无关，原交替 Weil 型的该读数非零。左侧之核是由 $z_p$ 张成的有限线。于是原点与满导子计算相联为
$$
 \boxed{\quad
   \mathcal L_\ell=0\ \Longleftrightarrow\
   [(\ell+1)/p]\bar W_\ell=O\
   \Longleftrightarrow W\in pE(\mathbf Q_\ell).
       \quad}                                                        \tag{1656.4}
$$
未将 $v_p(\ell+1)>1$ 的位替换为较低指数。$\mathcal L_\ell=0$ 时 (1656.3) 及均匀元值还说明 $K_\ell$ 在 $\ell$ 本身为零，故为真正普通类，在 $\mathbf Q$ 上属于 $\mathbf F_p z$。

另对全域差类 $\eta-z$ 和 $K_\ell$ 取互反。在 $p$ 前者全零；$B$ 外同为有限。记每个 $v\mid\ell'\in B$ 的原 Tate 线 $i_v:\mu_p\to V$，用原 Weil 配对定 $\tau_v(X)=\log_\zeta e_p(i_v(\zeta),X)$，独立于 $\zeta\in\mu_p$ 的生成元。则对任意选择的 $w'\mid\ell'$，
$$
 \boxed{\quad
 \log_{\zeta_w}e_p(Js_w,s_w)
    =\sum_{\ell'\in B\setminus\{\ell\}}3m_{\ell'}a_{\ell'}
             \tau_{w'}\!\left(K_{\ell,D}(\mathrm{Fr}_{w'})\right).
       \quad}                                                        \tag{1656.5}
$$
确实在 $\ell$ 上 $\eta_D,K_{\ell,D}$ 同来自均匀元，互配为零；$\eta_D-z_D$ 的有限槽是 $-s_w$。其它 $\ell'$ 上是 (1620.3) 的驯值对上节算出的未分歧值。每处 $D_{w'}/\mathbf Q_{\ell'}$ 的限制一律乘二；交替 Weil 型联合一次上同调的 Koszul 符号使两个变量的 Tate 配对对称，故同一个局部不变量约定在等式两边消掉。原 $i_v$ 的符号与 $a_{\ell'}$ 同步。改变 $w$、$w'$ 时同一 Weil、$J$、$\zeta_w$ 的运输保持等式。

因此只要一个实际 $W$ 余点给非零 $s_w$，该 $\ell$ 的同一导数在 $B$ 的另一素数上必有非零 Tate 商读数，同时在 $p$ 有明确的非有限局部化。反之，若 $W$ 在 $B$ 的全部位置可除以 $p$，则每个 $K_\ell$ 都在全域普通线上，它在 $B$ 的所有未分歧读数也一并为零。本结果给两种分支各自的实际满导子判据，不排除后一分支。

## 5. 统一射线方向与所有本位向量

现在把每个 $\sigma_\ell$ 的模 $p$ 方向由原标记固定。在 $w\mid\ell$，令 $X_w\in V$ 是原 $\phi_*$ 运输的 Tate 商指数 $1$ 在算术 $\Phi_\ell$ 固定线上的唯一提升。两剩余特征值 $1,-1$ 不同，故该提升确实唯一。若以 $\zeta\in\mu_p$ 的生成元记号写
$$
    e_p(i_w(\zeta),X_w)=\zeta^\nu ,
$$
则 $\nu\in\mathbf F_p^\times$ 是**同一个**全局标记 $\phi_*$ 的 Weil 乘子，含固定 Tate–Weil 槽次序的符号。更改 Tate 同构的正负，同时翻动 $i_w$ 与 $X_w$，故 $\nu$ 不变。固定
$$
                   \zeta_w=e_p(JX_w,X_w).                              \tag{1656.6}
$$
右端是原始 $p$ 次单位根，因为 $JX_w,X_w$ 独立；$JX_w$ 属于 $\Phi_\ell$ 的 $-1$ 线。局部驯参数使 $\sigma\mapsto\overline{\pi/\sigma\pi}^{M/p}$ 为 $G/G^p\to\mu_p$ 的同构，故 (1656.6) 唯一规定生成元的模 $p$ 类。换 $w$ 后 $X_{gw}=gX_w$，右端恰按 $g(\zeta_w)^{\varepsilon_K(g)}$ 运输，故不须在不同 $w$ 另作选择。原 Tate 反号的影响在 Weil 型中出现两次。如果生成元改成 $\sigma^h$，$(h,M)=1$，取 $h h'=1\bmod M$。以 $\prod_{j=0}^{h'-1}\sigma^{hj}t$ 为新 Hilbert 90 原像，可见 $A_\ell$ 变为 $h'A_\ell$；特别任何满足 (1656.6) 的提升给同一模 $p$ 导数。$\Lambda_i$ 仍取第2节同一满导子轨道。

写 $b_\ell=b_{\ell,z}$ 为 R1620 原有理未分歧商值。则 $s_w=2 b_\ell X_w$，且 $JX_w=\nu^{-1}i_w(\zeta_w)$，后者由与 $X_w$ 作 Weil 配对及 $-1$ 线一维得到。现在 (1656.3) 的**规范**奇异坐标就是 $2b_\ell i_w/\nu$，(1656.5) 的左端成为 $4b_\ell^2$。给定 $i$ 与另一个实际 $j$，用 $b_{j,K_i}$ 表示 $K_i$ 在 $\mathbf Q_j$ 的未分歧 Tate 商值；规定 $b_{i,K_i}=0$（指定均匀元值）。于是 (1656.5) 等价于
$$
               2 b_i^2=\nu\sum_{j\ne i}3m_j a_j b_{j,K_i}.
$$

在 $\mathbf Q_p$，$H^1(\mathbf Q_p,V)$ 维二，原有限線 $H_f$ 一維，且在原 Weil–Tate 非退化**对称**型下为自身正交补。奇 $p$ 下该平面有恰好两条各向同性线：以 $H_f$ 的非零元为首基，对独立的第二基减去适量首基即可置其自配对为零，随后范数的二次式为单位乘两坐标的积。对全域类 $K_i$ 与自己配对，$p,i$ 外均有限；在 $i$ 它纯在同一 Tate 子群的均匀元线，故也自配为零。全局互反给 $K_{i,p}$ 的自配为零。因此 $b_i\ne0$ 时，由 (1656.4)，$K_{i,p}$ 必在唯一的另一条各向同性线 $L'$。

对每个 $i$，$\langle K_{i,p},z_p\rangle_p$ 等于 $b_i^2$ 乘**同一个**非零 $\mathbf F_p$ 系数，以 $p^{-1}\mathbf Z/\mathbf Z\simeq\mathbf F_p$ 解释。确实在 $D_w$，限制乘二，而配对是均匀元/算术未分歧值的标准同一符号乘 $4b_i^2$；局部域虽不同，尺度只用 $v_w(\ell)=1$、算术 Frobenius 及同一 Weil 次序。$\langle -,z_p\rangle_p|_{L'}$ 为同构，于是存在固定的非零 $\mathcal U_p\in L'$，使得
$$
          K_{i,p}=b_i^2\mathcal U_p\quad (b_i\ne0),\qquad
          \mathcal L_i=b_i^2\Omega_p\quad(i\in B),                     \tag{1656.7}
$$
其中 $\Omega_p\in k^\times$ 是 $\mathcal U_p$ 经第2节同一局部首系数映射的值。该映射对任一局部类先限制到 $D_w$，以 $J\iota$ 的逆及当地 Kummer 识别转成 $S$ 的反等变映射，再对 $v_0$ 取 $\partial_1$；自然型的赋值为零，换去赋值的 $p$ 次幂后所得单位首系数与选择无关。按第2节其核是 $H_f$。若 $b_i=0$，(1656.7) 只给其首系数零；$K_{i,p}$ 本身可为非零有限类。$\mathcal U_p,\Omega_p$ 取决于原本位及原 $z$，对 $B$ 则完全相同。

这是可在两实际位之间消去未知尺度的检验：按 (1656.6) 算的任意两个非零 (1656.1) 之比须属 $\mathbf F_p^{\times2}\subset k^\times$。在 $p\equiv 3\bmod4$ 时尤其不能互为相反数。若有 $i_0$ 非零，还须有一组 $\mathbf F_p$ 平方根 $x_i^2=\mathcal L_i/\mathcal L_{i_0}$，$x_{i_0}=1$，满足 $\sum_{i\in B}3m_i a_i x_i=0$；原 $b_i/b_{i_0}$ 给同一选择。全读数零时不作除法。

## 6. 原严格差类的导数表示

令 $I=\{i\in B:b_i\ne0\}$、$I_0=B\setminus I$。对不同 $i,j\in I$，两个类在 $p$ 同在 $L'$，故互配为零。他处只在 $i,j$ 有贡献，完整全局互反给
$$
                      b_i b_{i,K_j}+b_j b_{j,K_i}=0.                   \tag{1656.8}
$$
两项的符号相同，依然因为次数一的 Weil–Tate 型对称；$2/\nu$ 和两处共同的 Weil 乘子相消。更有全域类
$$
                   b_j^2 K_i-b_i^2 K_j\in\mathcal F_{1,\{i,j\}}
$$
在 $p$ 严格，在 $i,j$ 的原惯性均非零。R1654 的 $S$-放宽、$p$-严格真群 $\mathcal F_{1,S}$ 及其同一实根式域 $T_{1,S}=D(\sqrt[p]{\prod_{i\in S} i^{m_i}})$ 的自然类群商现取 $S=\{i,j\}$；由 R1654 的秩一公式该空间维数恰一。因此上式用两条明确 Robert 导数生成这个类群对偶空间。$H$ 的射线子域只用于**构造**导数；此处的根式域由 R1654 实际反下降给出，两者没有作域相等识别。

对原指定类有更精确的式子。约定空指标和为零，令
$$
          \Theta_B=\frac{\nu}{2}\sum_{i\in I}\frac{3m_i a_i}{b_i}K_i.
$$
(1656.7) 与 R1620.6 的原行 $\sum_{i\in B}3m_i a_i b_i=0$ 给 $\Theta_{B,p}=0$。其在各 $i\in I$ 的惯性为 $3m_i a_i i_w$，在 $I$ 外有限。因此
$$
 \boxed{\qquad \Theta_B\in\mathcal F_{1,I},\qquad
                   \eta-z-\Theta_B\in\mathcal F_{1,I_0}.\qquad}       \tag{1656.9}
$$
特别若 $I=B$，原差类 $\eta-z$ **在全域恰等于** $\Theta_B$，因为处处有限且在 $p$ 严格的全域群为零。一般 $\mathcal F_{1,I}\cap\mathcal F_{1,I_0}=0$ 也是同一严格零群；R1654 秩一公式给 $\dim\mathcal F_{1,I}=\max(0,|I|-1)$、$\dim\mathcal F_{1,I_0}=|I_0|$，若 $I\ne\varnothing$ 则其和为 $\dim\mathcal F_{1,B}=|B|-1$。$I=\varnothing$ 时全群为 $\mathcal F_{1,I_0}$。$I_0$ 上由各单素的一维空间作直和，每个单素空间到指定惯性线为单射，故残项是各处惯性等于 $3m_i a_i i_w$ 的唯一单素类之和。对 $I$，以任一 $i_0\in I$ 和其余 $i$ 的上述双素类即给全 $\mathcal F_{1,I}$ 的一组基，由逐素惯性及维数核验。

式 (1656.9) 经 R1654 的同一等变类群识别及其真实理想范数兼容，可代进 R1652 的指定提升判据；这里没有把任一 $p$ 层导数当成保留原支撑的自动整塔提升。$I=\varnothing$ 与有混合零读数的情形均保留。

## root 独立核验

主会话与 global_route 分别全文纸核。主会话亲读上述 Rubin 原文 Th.7.4/7.6、Cor.7.7、Def.8.1、Props.8.2/8.6/8.10 及 Def.8.9 的实际式 (10)，并回读 R1647 的完整有向导子核与两层自然单位型、R1620.3/.6 的原惯性方向。固定 $P$ 的有向 CRT 代表已经消去公共 $\pm1$；此后每个 $\epsilon(y)=1$ 恰有 $m_0$ 个 $\gamma$，不能再除二。先乘完整相对轨道，再按实际算术 Frobenius 降到 $D$，才得到整范数一与精确剩余式；平滑改变由同一角色上的单位算子校回原 $v_0$。

Hilbert 90 的恒等式 $U^{\mathsf D_\sigma}=Nt/t^M$、所有非目标素的范数赋值及 $p$ 全裂计算均分别核验。第2节的反共轭首量保 $a_c,\xi_c$ 与真实 $p$ 次系数作用；$J$ 的同一反变号才恢复整个有理表示。深层自然型的复共轭下降至多一维，原非零 $z_p$ 已占满有限线，因此 (2) 不把导数有限当作先验。

在 $\ell$，主互反确给 $\ell$ 是当地范数，单位范数的剩余为 $M$ 次幂，故所得类的均匀元 Artin 值为零；这一步保证第3节描述完整当地类，而非只读惯性。全局差类在该处的有限槽是 $-s_w$，与其它原位置的正惯性 $3ma$ 配合；交替 Weil 型与次数一杯积的两负号使配对对称，逐项给 (5) 的正号。未歧二次限制在所有这些位置都乘二，没有跨位置的可变比例。

规范 (6) 后 $JX_w=\nu^{-1}i_w(\zeta_w)$，因此惯性为 $2b_\ell i_w/\nu$，平方首量为 $4b_\ell^2$。局部有限线自正交，另一个各向同性线由完整自杯积确实固定；这才给统一的 $\mathcal U_p,\Omega_p$。原加权行使 (9) 在 $p$ 精确为零，其惯性在每个非零指标均等于原指定值。剩余单素类和双素基用 R1654 的真严格群而非辅助射线域识别，全部零指标保留。全文没有将任一模 $p$ 导数先送到未经证明的相容高层，也没有从导数表示推出不存在。
