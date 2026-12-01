# R1647　好本位的两个整单位坐标与原权 $p$ 代数值的单次整除排除

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume 起草，o1_theta_resume 独审 §§2–3，root 全文独立纸审。取 R1620、R1638 的同一 $B_p(G_d)=Z^p>1$ 全负支、$\beta_F=0$、$s=4$。$d=19,43,67,163$，$p\equiv11\bmod12$ 为充分大的惰素。$E=A_*=A_d^{(D_F)}$ 在 $p$ 好超奇，$V=E[p]$，$D=K(E[p])=\mathbf Q(V)$，$K=\mathbf Q(\sqrt{-d})$。$B\subset\{\ell:\ell\mid Z\}$、$\eta$、$\Lambda_B,c,t,w_*$ 都用原定义。令 $q=p^2,\ e=q-1,\ k=\mathbf F_q,\ \mathcal O=W(k)$，$\sigma$ 为 $\mathcal O$ 上的非平凡算术 Frobenius；$v(p)=1$。以下的四个数据全部属于**这条** $E$：
$$
 h_{i-1}=12f^i\big(N\mathfrak a-\psi_*(\mathfrak a)^i\big)
        \frac{L_{\mathfrak f_*}(\bar\psi_*^{\,i},i)}{\Omega_*^i},
 \qquad i=1,p,q,e+p.                                                   \tag{1647.1}
$$
$\mathfrak f_*=(f)$ 是原完整变量导子，$\Omega_*\mathcal O_K$ 是同一 $p$ 极小有理微分的周期格。$\mathfrak a$ 按 R1638 §4 选取使权一平滑因子为单位；权 $q$ 同剩余，权 $p,e+p$ 对应 $\psi_*(\mathfrak a)^p$。因 $N\mathfrak a\in\mathbf F_p$，这两个平滑因子亦为单位。原有限符号为 $\{\pm1\}$，各权均奇且保留全部导子。式 (1647.1) 在 $\sigma$ 前后都包括其**实际**平滑与周期归一。

本篇证明，在 $w_*=+1$ 时，有限整数 $v(h_{p-1})$ 等于零或至少二。若 $h_0$ 不是单位（包含精确零），此正号还迫
$$
 h_{p-1},h_{q-1}\in p^2\mathcal O,\qquad
 h_{p-1}^{\sigma}-h_{q-1}\equiv p^2 h_{e+p-1}^{\sigma}\pmod {p^3}.
                                                                         \tag{1647.2}
$$
权 $p>2$ 的复 Euler 积在这里绝对收敛且非零。另给出好本位与同一原 $Z$ 上的严格类群零支判据。

## 1. 实际好模型和自然角色

取 R1638 的 $P_*=\xi(\Omega_*/\psi_*(\mathfrak p))=\xi(-\Omega_*/p)$、$u_*=\Lambda(P_*)$。$\Lambda$ 是原 $\mathfrak f_*$ 有向挠点平移的整组乘积。按 R1639.1 在本曲线的 $p$ 极小式上取严格整坐标 $X=e^{-1}\sum_{\zeta\in\mu_e}\zeta^{-1}[\zeta](T)$、$T=-x/y$，令 $\varpi=X(P_*)$，$s_0=\varpi^e=pr$。$L=D_w$ 为唯一 $p$ 上位，$L/K_{\mathfrak p}$ 驯全分歧次数 $e$，$\varpi$ 为均匀元。以下上标 $\sigma$ 只用于 $\mathcal O$ 的系数。$C=\mathrm{Gal}(D/K)=k^\times$ 的 $d$ 作用于 $\varpi$ 为 $[d]\varpi$。$X$ 模 $p$ 系数在 $k$，$\mathrm{Fr}_p^2=[-p]$，所以 $[-p](X)=-pX+b'_{0}X^q+O(X^{2q-1})$，$\bar b'_0=1$。由实际挠点方程 $\bar r=1$。$p$ 极小微分的形式对数满足
$$
 \lambda(X)=X+b'X^q+O(X^{2q-1}),\qquad
 b'=-b'_0/\big(p(1-p^{q-1})\big),\qquad pb'\equiv-1\bmod p .
$$
次数条件来自 $\mu_e$ 整协变，系数比较取 $\lambda([-p]X)=-p\lambda(X)$。全过程未把 $\varpi$ 改为一个未指定的 $p$ 的 $e$ 次根。

设 $\chi$ 是 $C$ 上权 $1,p$ 的共轭对，$e_\chi\in\mathbf Z_p[C]$ 为其幂等元，$\mathcal O_\chi=e_\chi\mathbf Z_p[C]\simeq\mathcal O$。$\mu_p$ 的权为 $p+1$；在 $L$ 中无 $\mu_{p^2}$，因 $[L:\mathbf Q_p]=2e$。故 $e_\chi$ 杀乘法对数核的 $p$ 部。原全局完成格 $\mathcal U_\chi=e_\chi(\mathcal O_D^\times\otimes\mathbf Z_p)$ 自由秩一于 $\mathcal O_\chi$，原平滑的整投影 $u_\chi=e_\chi u_*$ 满足
$$
      \mathcal O_\chi u_\chi=p^b\mathcal U_\chi,\qquad
       b=\operatorname{length}_{\mathcal O_\chi}
                    e_\chi\mathrm{Cl}(D)[p^\infty],\qquad c=0\ \Longleftrightarrow\ b=0 .
                                                                         \tag{1647.3}
$$
R1645 §1 的整范数证明直接适用：该处 $A_g$ 取当前好曲线 $E$、$\epsilon$ 取 $\psi_*((x))/x$；权 $1,p$ 均忠实。模 $\mathfrak p\mathfrak f_*$ 的 CRT 核仍由 $(1,y)$、$\epsilon(y)=1$ 遍历，原满范数即本篇 $u_*$ 的整个有向乘积；绝不除以范数次数。$\sigma_{\mathfrak a}-N\mathfrak a$ 在本角色上为单位，原平滑生成同一全导子椭圆单位分量。为使用 R1645 的忠实有理角色求和，先可另选 Frobenius 为 $C$ 生成元的辅助平滑 $\mathfrak a_0$，按 Oukhaba–Viguié Th.3.5 与每个忠实角色的 Rubin Cor.9.6 得完整 $C_D$ 的逐角色指数等号。再用双平滑恒等及当前 $\sigma_{\mathfrak a}-N\mathfrak a$ 在本角色的可逆性，换回原 $\mathfrak a$；这一步不改变 (1647.1) 的任何实际值。Dirichlet 整格及 $\mathrm{Gal}(D/\mathbf Q)$ 的半线性下降同 R1644 §1、R1645 §§1,3。后文的 $\chi$ 指此自然角色；没有把 R1645 的深度三二次扭带到本篇。

## 2. 浅层乘法对数的完整格

$U_i=1+\varpi^i\mathcal O_L$。$\log:e_\chi U_1\to L$ 单射，在 $U_{p+2}$ 上与指数互逆，因为 $v_p(\varpi^{p+2})>1/(p-1)$。$\log(e_\chi U_1)$ 的每个元唯一写作 $\varpi x+\varpi^p y$，$x,y\in K_{\mathfrak p}$，这里不预设 $x,y$ 整。定义收敛量
$$
 A=\sum_{j\ge0}\frac{s_0^{(q^j-1)/e}}{p^{2j}}
     =1+r/p+O(p^3),\qquad
 B_0=\sum_{j\ge0}\frac{s_0^{p(q^j-1)/e}}{p^{2j+1}}
     =1/p+O(p^{p-3}) .
$$
$A$ 从 $j=2$ 起最小赋值为 $q-3$，$B_0$ 从 $j=1$ 起为 $p-3$。此处 $B_0$ 是系数，与原奇异支撑 $B$ 区别。

设 $E_p(X)=\exp(\sum_{j\ge0}X^{p^j}/p^j)$。其整性可直接由 $\prod_{(n,p)=1}(1-X^n)^{-\mu(n)/n}$ 得到：每个二项级数整，对数比较系数只留下 $p$ 的幂。在正赋值元素上代入的乘法对数与该形式级数一致，可由 $X$ 幂级数的收敛及取部分积对数逐层得到。对 $\alpha,\beta\in k$，取 $e_\chi E_p([\alpha]\varpi)$、$e_\chi E_p([\beta]\varpi^p)$。对数已全在权 $1,p$，所以此投影不改对数。偶、奇幂次分别相加，所得全部 $\mathbf Z_p$ 线性组合的 $(x,y)$ 恰为
$$
      x=A U+p(A-1)W^\sigma,\qquad y=B_0 U^\sigma+pB_0 W,
          \qquad U,W\in\mathcal O .                                    \tag{1647.4}
$$
例如第二族中 $\varpi^{p^{2j+2}}$ 的和为 $\varpi p(A-1)$，没有丢掉混合项。Teich 代表的 $\mathbf Z_p$ 张成等于 $\mathcal O$；参数 $U$、$W$ 分别来自这两族。

这就是整个格。对数在 $e_\chi U_{p+2}$ 的像在 $(x,y)$ 中恰为 $p\mathcal O\oplus p\mathcal O$，因为 $\mathcal O_L$ 的幂基和 $C$ 的作用把允许的两类次数 $1,p$ 都推进一次 $e$。从 $U_1$ 到 $U_{p+2}$ 的滤过中，$e_\chi$ 只取 $i=1,p$，各一份 $k$，所以全对数格相对该子格的指数为 $q^2$。式 (1647.4) 对 $(U,W^\sigma)\mapsto(x,y^\sigma)$ 的 $\mathcal O$ 行列式为 $p B_0^\sigma$，是单位。故其共体积等于全格；既是子格就相等。特别当地模 $p$ 次幂等价于两个**参数** $U,W$ 同时属于 $p\mathcal O$，并且
$$
 H:=y^\sigma/B_0^\sigma=U+pW^\sigma,\qquad
           W^\sigma=(AH-x)/p .                                         \tag{1647.5}
$$
$\bar U$ 为深度一导数，即除去常数项后的单位在 $\varpi$ 的首系数；第一族给 $\alpha$，第二族给零。投影 $e_\chi$ 在该深度恒等，故这里的 $\bar U$ 正是原 Wiles 乘法微分 $D_1$ 的规范。

## 3. 实物 Robert 值的两个系数

写 $\log(\Lambda(T(X))/\Lambda(0))=\sum_{n\ge1}\ell_n X^n$。实际级数 $\Lambda(T(X))/\Lambda(0)\in1+X\mathcal O[[X]]$，故 $d_n=n\ell_n\in\mathcal O$。$\Lambda(0)$ 由 $C$ 固定，求值时投影只保 $n\equiv1,p\bmod e$。真实的两个原系数为
$$
 x=\ell_1+s_0\ell_q+O(p^2),\qquad
 y=\ell_p+s_0\ell_{p+e}+O(p^2).                                      \tag{1647.6}
$$
精确全和为 $\sum_{i\ge0}s_0^i\ell_{1+ie}$ 与 $\sum_{i\ge0}s_0^i\ell_{p+ie}$。当 $i=2,3$ 相应 $n$ 均为 $p$ 单位；$i\ge4$ 有 $n<(i+1)p^2<p^{i-1}$，故每项 $v_p\ge2$，且 $v_p\ge i-2-\log_p(i+1)\to\infty$。以不变参量 $z$ 作 Rubin Th.7.17、7.22 的特征零 Taylor，$\partial_z\log\Lambda=\sum h_j z^j$，原阶乘与 Taylor 阶乘精确抵消。代入 $\lambda(X)$ 除以次数后，四项为
$$
 \ell_1=h_0,\quad p\ell_p=h_{p-1},\quad
 \ell_q=h_{q-1}/q+b'h_0,\quad
 \ell_{p+e}=h_{e+p-1}/(e+p)+b'h_{p-1}.                              \tag{1647.7}
$$
次数 $e+p<2q-1$，末式的第二项来自 $\lambda(X)^p/p$ 的一次 $b'X^q$ 插入；这里没有可忽略的单位比例。原初始 $D_1$ 恰给 $\bar U=\bar h_0$。[Rubin §§6–8、Th.7.17、7.22](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=35)。

先将乘法级数按次数递归分解为 $\prod_{n\ge1}(1-x_nX^n)^{-1}$，$x_n\in\mathcal O$。比较对数得 $d_n=\sum_{j\mid n}j x_j^{n/j}$，尤其
$$
 h_{p-1}=d_p\equiv h_0^p\bmod p,\qquad
              d_q=h_{q-1}+q b'h_0\equiv d_p^\sigma\bmod p^2.
$$
后一式的两差分别来自 $x_1^{p^2}-(x_1^\sigma)^p\in p^2\mathcal O$、$p(x_p^p-x_p^\sigma)\in p^2\mathcal O$。现在若 $h_0$ 非单位，R1643.1–2 使 $h_0\in p^2\mathcal O$（包含中心值等于零）。于是 $d_p\in p\mathcal O$、$d_p^\sigma-h_{q-1}\in p^2\mathcal O$；$\ell_{p+e}$ 本身整，因为 $p\nmid e+p$，且 $b'd_p$ 此时整，故 $h_{e+p-1}$ 也整。所有下述约化均在 $\mathcal O$ 中。

由 $1/B_0^\sigma=p+O(p^{p-1})$ 和 (1647.6)，
$$ H=d_p^\sigma+p s_0^\sigma\ell_{p+e}^\sigma+O(p^3). $$
式 (1647.5) 中的 $A$ 可降低一次精度，故保留上式至 $p^3$ 才作最后除以 $p$。逐项代回得到
$$
 W^\sigma\equiv
 d_p^\sigma/p+r(d_p^\sigma-h_{q-1})/p^2-(1+s_0b')h_0/p
 +r r^\sigma\{h_{e+p-1}^\sigma/(e+p)+(b'd_p)^\sigma\}\pmod p .
$$
$\bar r=1$，$p b'\equiv-1$，故首尾两个 $d_p^\sigma/p$ 相消。$(e+p)^{-1}\equiv-1$，最后得到原补系数
$$
    \boxed{\quad \bar W^\sigma=\mathfrak B_4
       :=\overline{(h_{p-1}^\sigma-h_{q-1})/p^2-h_{e+p-1}^\sigma}.\quad}      \tag{1647.8}
$$
$\sigma$ 作用于式 (1647.1) 整个有理 $p$ 进值；没有仅作用于剩余域角色或只作用于平滑因子。
## 4. 同一分母的严格类群与深度一检测

在 $h_0$ 非单位时，
$$
                 c=0\quad\Longleftrightarrow\quad \mathfrak B_4\ne0.        \tag{1647.9}
$$
若 $c>0$，(1647.3) 使原 $u_\chi$ 全局属于 $p\mathcal U_\chi$，故 (1647.4) 两参数的剩余都为零。反过来若 $c=0$，$u_\chi$ 是整全局格生成元；若两个剩余又全零，它的所有 $C$ 共轭都在唯一 $p$ 位成为 $p$ 次幂。其模 $p$ 轨张成二维 $S\subset D^\times/D^{\times p}$，全域单位到全域幂类仍单射。这个 $\Delta=\mathrm{Gal}(D/\mathbf Q)$ 模为 $V$：以 $C$ 看是自然型，两侧复共轭的半线性范数一比例由有限域 Hilbert 90 去掉。$\mathrm{Gal}(D(\sqrt[p]S)/D)=S^\vee(1)\simeq V$，最后由原 Weil 配对。该扩张在 $p$ 全裂，在其余有限位因单位而无歧，矛盾于 $c=0$。证明同 R1645 §3 的真正下降，不从局部满推出全局满。

这里还能识别一条原普通类。记 $N_0=p(p+1)$。当地 $U_j/U_{j+1}$ 在 $C$ 上有型 $j$。对 $j<N_0$ 且 $p\mid j$，$(1+a\varpi^{j/p})^p$ 在首 $j$ 层为 $\bar a^p$，故该层在幂类商消失；$U_{N_0+1}$ 中每元为 $p$ 次幂，由等距对数先除 $p$ 后指数仍收敛。$1\le j\le N_0$ 中只有 $1,p,q,e+p$ 有 $\chi$ 型，$j=p,q$ 消失；$N_0\equiv p+1\bmod e$ 是圆分型。因 (1647.4) 的模 $p$ 总维数为四，在 $j=1,e+p$ 各保完整的 $k$。故 $\bar U=0,\bar W\ne0$ 时各非零 $S$ 幂类在乘去适当 $p$ 次幂后的首深度都为 $e+p$。在 $D_w$ 上这些循环 Kummer 商的唯一上跳是 $N_0-(e+p)=1$，由 R1645 §4 的均匀元计算，因 $p\nmid e+p$；上编号与商相容。

另一方面原 $\eta_p$ 在同一良好 $E$ 是非零有限 Kummer 类。先以素于 $p$ 的剩余群阶将其点送到形式核，其对数深度恰为一（R1638 §4、Rubin Lemma 6.6）。分点的形式参数在 $D_w$ 规范深度 $e/q$，因 $[p]$ 的首单位为次数 $q$，且目标点 $p$ 进深度一。过 $L'=D_w(Q)$ 后全分歧 $q$ 次，规范化得 $v_{L'}(X(Q))=e$，非零平移改变参数之差的赋值为 $q$。取 $u e+v q=1$，$p\nmid u$，均匀元 $X(Q)^u\varpi^v$ 的相对变化赋值 $q-e=1$；于是原类亦只有上跳一。在有理 $H^1(\mathbf Q_p,V)$ 中，上跳至多一的子空间为这一条线：限制至 $D_w$ 单射，$C$ 无不变量因而均匀元赋值商不给类型，$U_1/U_2\simeq k$ 仅一份 $V$，再对完整 $\Delta$ 等变取 $\mathbf F_p$ 仅一维。实际 $\Gamma_\eta:\bar a\mapsto\eta_D(\mathrm{Art}_w(1+\tilde a\varpi))$ 因此为同构；任一当地单位的高层不影响此式。

所以 (1647.9) 的非零支中，$S^\vee(1)$ 由 $H^1(\Delta,V)=H^2(\Delta,V)=0$ 给原有理类 $z$。所有非 $p$ 位在素于 $p$ 的 $D_w/\mathbf Q_\ell$ 后好约化、未分歧，故有限，含 $2,3,d$ 及所有变量坏位。$z_p$ 为 $\eta_p$ 非零标量倍，可唯一正规化至 $z_p=\eta_p$；因 $c=0$，这是唯一相应有理普通类。于是 $t=1,w_*=-1$，并且 $L(E/\mathbf Q,1)=0$ 精确成立（也可直接用函数方程）。其在实际 $\ell\in B$ 的 $+1$ 线坐标恰为 R1645.5 的 $\frac12\iota(v\mapsto\widetilde{\bar v_w^{(\ell^2-1)/p}})$，$v$ 为 $S$ 中全域单位代表，$\iota$ 服从同一本位正规化。若这些坐标有非零项，R1620.6 迫至少两项。逐项全零的 $t_B=1$ 支留存。$h_0$ 是单位时，R1638、R1643 已给 $c=t=0$，同一单位在至少一个实际 $B$ 处非 $p$ 次幂。

## 5. 正根数排除权 $p$ 的单次整除

只余 $w_*=+$、$h_0$ 非单位。R1643.1 与 R1638.4 给 $c+t>0$ 且为偶数；$t\le1$，故 $c\ge1$。由 (1647.3)，$u_\chi\in p\mathcal U_\chi$，$U,W\in p\mathcal O$。在**同一全局完成格**中取 $p^{-1}u_\chi$；其模 $p$ 像有真全域单位代表。本位可真除 $p$，因为 (1647.4) 是整个整对数格而且此型无 $\mu_p$。由 $H=U+pW^\sigma$，及 §3 的 $H$ 式，得
$$
              D_1(p^{-1}u_\chi)=\overline{U/p}
                               =\overline{h_{p-1}^\sigma/p}.
$$
若 $v(h_{p-1})=1$，此代表由原 $\Gamma_\eta$ 给非零 $\eta_D(\mathrm{Art}_w)$。R1638.1–2 的全域主互反和 Poitou–Tate 遂给同一 $\Lambda_B$ 的一个非零全域单位值、$t=0$。同时此全局除过一次 $p$ 的元不再属于 $p\mathcal U_\chi$，故 $b=1$，$c=1$。这时 $c+t=1$ 与正根数矛盾。因此 $h_{p-1}\in p^2\mathcal O$，§3 的整数 ghost 同余给 $h_{q-1}\in p^2\mathcal O$。又 $c>0$，(1647.8–9) 给 (1647.2) 的第三级同余。在 $w_*=+$、$h_0$ 单位时，$h_{p-1}\equiv h_0^p$ 为单位。这证明开头对全部 $s=4$ 正号分支的单次赋值排除。权 $p$ 之前的平滑因子为单位，故排除也直接施于 $L_{\mathfrak f_*}(\bar\psi_*^p,p)/\Omega_*^p$。

在 $w_*=-$、$v(h_{p-1})=1$ 时，中心精确零；若 $\mathfrak B_4\ne0$，上面已给 $(c,t)=(0,1)$。若 $\mathfrak B_4=0$，则 $c>0$、$u_\chi\in p\mathcal U_\chi$，同一个 $D_1$ 计算给 $(c,t)=(1,0),b=1$，并使除过 $p$ 的真实单位在某个 $\ell\mid Z$ 的 $B$ 位被检出。正号高权赋值至少二、负号更深整除、中心精确零和分母逐项抵消仍均可能。本文不论 $s\ge5$ 的 $\eta_p=0$ 支。


## 独立复核及范围

O1 独立核对 §§2–3 的全部浅层 Artin–Hasse 两族、混合 Frobenius 项、整格行列式和完整对数尾；root 全文复核后，再逐式确认两整数 ghost 同余、$h_0\in p^2$ 的 BSD 输入、除法前后精度及 (1647.8) 的两项抵消。root 另核 $e+p$ 的幂类深度与原有限线的跳一、同 $V$ 全局下降及正根数的排支逻辑。这里浅对数的两个值 $x,y$ 可以不整；真正检测局部 $p$ 次幂的是整参数 $U,W$。全局除 $p$ 只在原秩一单位格已可除时进行，并取其模 $p$ 的真单位代表。全部更深整除、负根数、$t_B=1$ 及 $s\ge5$ 分支保持；无数学程序或新探针，O0–O6 全 OPEN。
