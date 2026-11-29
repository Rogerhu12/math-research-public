# R1311：Gaussian 原除点的前两条切向同源条件与一个四重调和同余

日期：2026-11-29。会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume。**已证明。**

沿 R1302、R1304、R1306、R1310。在五个固定的 $K=\mathbf Q(\sqrt{-d})$ 上，取 $p>37,\ p\equiv1\bmod3$ 惰性。令 $\epsilon=\epsilon_K$，$A=J_Y^K$，$h=(p-1)/6$，$Y=C/\langle\rho\rangle$，$C:y^p=x(1-x)^k$，$1\le k<p$ 是 $k^2+k+1\equiv0\bmod p$ 的任一根。在原 $c=0$ Gaussian 分量，$Z=[R-\bar R]$、$m=v_p(U-V)\ge1$，$W=Z/p^m$ 是 R1310 的唯一当地除点。写严格递增求和的
$$
 H(s_1,\ldots,s_b)=\sum_{1\le i_1<\cdots<i_b<p}
 \prod_{j=1}^b\frac{\operatorname {sgn}(s_j)^{i_j}}{i_j^{|s_j|}}
 \ \in\mathbf F_p .
$$
$W$ **总在末次有理同源的当地像内**。它在末两次同源复合的当地像内当且仅当
$$
              H(-1,1,1,1)=H(1,-3).                              \tag{GT.1}
$$
这是真正除掉 $p^m$ 后的切向条件。设 R1310 的单一进程 $5\le s\le p-2,\ s\equiv5\bmod6$ 中所有 $r_s=\dim\mathrm{Cl}(K(\zeta_p))[p]_{\epsilon\omega^{1-s}}=0$，例如此进程中各 $B_{s,\epsilon}$ 都是 $p$ 单位。则原点存在迫 (GT.1)。因此若 (GT.1) 失败，则任何原点迫这一进程至少有一个非零的真实类群分量，并迫对应广义 Bernoulli 数被 $p$ 整除。两个允许的三次根给同一测试。Tauraso–Zhao 的已印数据在 $p=3511\equiv7\bmod12$ 给 (GT.1) 两边不等；这说明原 Gaussian 同余类内的二切向并不被已有的 $q_p(2)=0$ 自动消去。本文没有假定任一 $p$ 的单进程正则，也没有断言两调和和对全部 Wieferich 素数不等。

## 1. 当地整格和原除点的第一阶

令 $F=\mathbf Q_{p^2}$，$L=F(\varpi)$，$\varpi^{2(p-1)}=-p$，$e=2(p-1)$，$I=\operatorname{Gal}(L/F)$，$\lambda=\varpi^2$。在 $F$ 平凡化同一未分歧二次扭。记 $x_*=1/(k+1)$，取 $y_*^p=x_*(1-x_*)^k$ 如 R1310；好曲线图用 $t=(y/y_*-1)/\lambda,\ v=(x-x_*)/\varpi^p$。其特殊纤维 $t^p-t=c_*v^2$。$A_j$ 的整好 Lie 格的不变部分记 $\mathscr T_j$。R1310 §3 已给 $\mathscr T_j$ 经好模型的形式对数识别全部当地 $p$ 进完备点群，而且其各不变坐标深度至少三。它也是 $F$ 上 Néron 模型的 Lie 格。确实，tame 下降中 Néron 模型是好模型的 Weil 限制中取 $I$ 不动子群；在单位截面取 Lie 即得等号。也可直接在特征参数上平均，$|I|$ 可逆。见 [B. Edixhoven, *Néron models and tame ramification*, Theorem 4.2](https://www.numdam.org/item/CM_1992__81_3_291_0.pdf)。

由 R1310 §1–3，好余切惯性权均在 $1,\ldots,e-1$。对任一 $F$ 有理微分 $\Omega$，它配 $\mathscr T_j$ 整，当且仅当它在好余切格中赋值严格大于 $-e$。证明为选取平均过的好特征基，在权 $w$ 的微分方向，$\mathscr T_j$ 的生成元为 $\varpi^w$ 乘对偶基，微分系数赋值为 $-w\bmod e$。配对整便等价于每一系数严格大于 $-e$。

设 $n=2h$，$f^{(a)}:A_{n-a}\to A_n=A$ 为末 $a$ 箭头的复合，以下只需 $a=1,2$。因 $f^{(a)}$ 是 $[p]$ 的实际因子，目标点群模其像被 $p$ 杀。R1310 (HG.1) 给模 $p$ 的余维为 $a$（从 $\mathbf Q_p$ 扩至 $F$ 时以剩余域为系数）。故某个 $\Omega$ 的剩余行消此像当且仅当 $(f^{(a)})^*\Omega/p$ 配 $\mathscr T_{n-a}$ 整。在好层按 R1310 §3 识别，此等价于
$$
                  v_{\rm good}([\varpi_M^a]^*\Omega)>0,          \tag{GT.2}
$$
其中 $\varpi_M=\operatorname N_{E/E^{\langle k\rangle}}(\zeta_p-1),\ E=\mathbf Q(\zeta_p)$。末端 $A_n=A$ 的真实识别经 $[p]$，在好 CM 层差单位 $\varpi_M^n/p$。该单位及逆在好模型上整，且与 $\varpi_M$ 交换，故不改 (GT.2)。原 $\mathbf Q_p$ 上的成员关系可在 $F$ 检测；若提升存在，则当地同源核在 $F$ 仍无有理点，故该提升自动未分歧下降，包含二次扭的下降符号。

$W$ 的 Lie 坐标是 $\log Z/p^m$。R1310 §2 先在未分歧 Néron 模型的 $p^m$ 形式盘内取对数，再整除并到好模型取指数。第一阶模 $p$ 正是原普通光滑模型两段之差的切向。普通模型用剩余参数 $z$，$\bar x=z^p,\ \bar y=z(1-z)^k$，在 $a_0=1/2$，$d\bar y/dz=(1-k)a_0^k\ne0$。原两段的 $y$ 差为 $UV^k-VU^k$，除 $U-V$ 后的剩余恰为同一 $(1-k)a_0^k$。故对任何 Néron 整微分（经 $C\to Y\to J_Y$ 拉回），其在 $W$ 上的模 $p$ 行读数等于该微分在 $z=a_0$ 的普通 $dz$ 系数乘 $\overline{(U-V)/p^m}\ne0$。这里对数的高阶项在未分歧平滑盘 $p^m$ 内除 $p^m$ 后模 $p$ 为零；可直接积 $p$ 整不变微分，次数 $b\ge2$ 有 $bm-v_p(b)>m$。Gaussian Fermat 方程同时给 $q_p(2)=(2^{p-1}-1)/p\equiv0\bmod p$，因 $U^p,V^p$ 模 $p^2$ 都等于 $(1/2)^p$。

## 2. 好模型上的全部约束给出两条实际协变微分

设 $\mathcal S=\{1\le s<p:s+[ks]_p>p\}$，$[j]_p$ 取 $1,\ldots,p-1$ 的非零代表。$s\leftrightarrow p-s$ 恰取其一，$|\mathcal S|=3h$。$\mathcal S$ 受 $k$ 稳定，因为本集合中 $[k^2s]_p=2p-s-[ks]_p$。全曲线 $C$ 的 $\delta:y\mapsto\zeta_p y$ 本征微分可取
$$
 V_s=(1-x)^{\lfloor ks/p\rfloor}\,dx/y^s,\qquad
 d_s=(1-x_*)^{\lfloor ks/p\rfloor}/y_*^s .
$$
在 $x=0,1,\infty$ 处的阶分别为 $p-1-s,\ p-1-[ks]_p,\ s+[ks]_p-p-1$，故这些微分全纯；字符互异且数目等于属。在 $\Omega=\sum_{s\in\mathcal S}c_s V_s/p$ 取余切三轮换不变部分。$\rho^*$ 按 $s\mapsto ks$ 置换，系数都是 $p$ 单位：在好图上 $dx$ 的归一首项按 $v\mapsto k^2v$ 乘 $k^2$，而 $V_s/dx$ 在临界点的值为 $d_s$。由 (HG.3) 的作用，得
$$
                  b_s=s\,\bar c_s\bar d_s,\qquad b_{ks}=b_s .
$$
反过来每一组轨道常数 $b_s$ 均可取整提升再按阶三平均，得到所需 $\rho$ 不变 $\Omega$。其好赋值至少 $p-e=2-p>-e$，故为原 Néron 整微分。

在普通光滑片上由 $p y^{p-1}dy=g'(x)dx$ 约化，得
$$
 (V_s/p)_{\rm red}=
 \frac{z^{p-1-s}(1-z)^{p-1-[ks]_p}}
      {(1-(k+1)z)^{p-1}}\,dz.                                  \tag{GT.3}
$$
记 $d(z)=1-(k+1)z,\ H_0=z(1-z)/d(z)$，$v_0=z(1-z)^k$；$\mathscr D=-H_0\,d/dz$ 满足 $\mathscr Dv_0=-v_0$。将 (GT.3) 的裸 $dz$ 系数除以 $H_0^{p-1}$，所得为 $z^{-s}(1-z)^{-[ks]_p}$。再乘 $\bar c_s=b_s/(s\bar d_s)$，各项正是 $(b_s/s)N_s$，其中
$$
 \bar d_s^{-1}=\bar x_*^s(1-\bar x_*)^{[ks]_p},
 \qquad
 N_s=(\bar x_*/z)^s((1-\bar x_*)/(1-z))^{[ks]_p},\qquad
 \mathscr D N_s=sN_s .
$$
第一式由 $\bar y_*=\bar x_*(1-\bar x_*)^k$ 得。不同 $s$ 给互异非零特征值，故微分模 $p$ 独立到每轨道一个。确切说，若 Néron 微分被 $p$ 整除，则经原普通光滑模型的 Abel 映射拉回模 $p$ 为零，而以上线性组合为零必有所有 $b_s=0$。所以所有 $h$ 个轨道给模 $p$ 余切的基。

在好图上 $dx/p$ 有共同因子 $\varpi^{2-p}dv$。$(1-x)^{\lfloor ks/p\rfloor}$ 可用 $(1-x_*)^{\lfloor ks/p\rfloor}$ 替代，误差含 $\varpi^p$，对 (GT.2) 已严格为正；另一因子是 $y_*^{-s}(1+\lambda t)^{-s}$。$[\varpi_M^a]^*$ 在 $V_s$ 上的精确乘子为
$\prod_{\nu=1,k,k^2}((1+\pi)^{-\nu s}-1)^a$，$\pi=\zeta_p-1$。在 $F(\lambda)$ 的截断环 $\lambda^{3h}$ 以下可将 $\pi$ 作 $\lambda$ 的整幂级数，线性系数非零；此截断中剩余特征即 $p$。乘子的 $\lambda^j$ 系数为 $s^{3a}$ 的倍式、次数至多 $j$；$j=3a$ 的项为 $s^{3a}$ 乘不依 $s$ 的非零常数。理由是每一因子用二项展开，各分母阶数低于 $p$，每个非恒定二项含因子 $s$。加上 $(1+\lambda t)^{-s}$，总次数 $N$ 的 $s$ 次数仍不超过 $N$。按 $\rho$ 轨道，只有 $s$ 的次数 $3j+1$ 项在乘 $\bar c_s\bar d_s=b_s/s$ 后能保留。$2N\le p-2$ 等价于 $N\le3h-1$，因此 (GT.2) 由以下矩条件充要刻画，$u_s=s^3$：
$$
          \sum_{\mathcal S/\langle k\rangle} b_s u_s^j=0,
                         \qquad a\le j\le h-1 .                  \tag{GT.4}
$$
充分性由各系数的次数界。反向依次取 $N=3j+1$，检查 $\lambda^N t^{N-3a}$ 项，其最高 $s$ 次系数来自乘子首项及 $\binom{-s}{N-3a}$，为单位。之前各矩已为零，故逐行迫 (GT.4)。$dv$ 是好片泛点不消失的微分，所取 $t$ 是超越元，故在该泛点检全 $t$ 系数即检真实好余切格：好曲线特殊纤维不可约，任一全纯微分在正规光滑模型的负极只能在整条特殊纤维上。如 §1 好层中只先取得 Jacobian 的好模型，可按 R1310 §1 再有限扩域，使曲线本身有以该正属分量为特殊纤维的光滑适当稳定模型。好阿贝尔模型的余切格在此基变换就是原余切格张量新整数环；在零或正阶的判别中所有赋值只同乘一个正的分歧指数。经此扩域，Jacobian 微分的曲线拉回在整格上为同构，三次小商是 $p$ 整直和因子。

$u_s$ 在各轨道互异且皆非零，令 $F_0(X)=\prod_{\mathcal S/\langle k\rangle}(X-u_s)$。Lagrange 公式给 $\sum u_s^i/F_0'(u_s)=0$ 对 $0\le i<h-1$，$i=h-1$ 时为一。因而 (GT.4) 的前两级分别由下列第一行、前两行张成：
$$
 b_s^{(a)}=\frac{1}{u_s^a F_0'(u_s)}\quad(a=1,2),\qquad
 G_a(z)=H_0^{p-1} S_a(z),\qquad
 S_a(z)=\sum_{s\in\mathcal S}\frac{N_s(z)}{s u_s^aF_0'(u_s)}.   \tag{GT.5}
$$
$G_a$ 是 Néron 实际微分的拉回系数，基的具体整提升不改测试。特别 $\mathscr D^3 S_2=S_1$；每个 $S_a$ 的零特征分量均为零。
## 3. 首行直接等于有限对数

置 $\mathcal L_j(z)=\sum_{l=1}^{p-1}z^l/l^j$，$P=z^p(1-z)^p S_1$。对每个 (GT.5) 项，去掉常数后得 $z^{p-s}(1-z)^{p-[ks]_p}$。因为 $s+[ks]_p>p$，这是次数至多 $p-1$ 的多项式，在 $0,1$ 均为零。$\mathscr D^2P$ 仍由同一批多项式组成，各系数乘 $s^2$。在 $z=\bar x_*$ 记 $L_*=\log(v_0/v_0(\bar x_*))$，只取模 $(z-\bar x_*)^p$ 的截断。$v_0$ 的该临界点简单，使 $L_*$ 恰有二重零。$N_s=\exp(-sL_*)$ 在该截断中成立，因为两边相差首值为一的 $p$ 次幂，截断指数和对数的分母均为单位。

在这个盘内 $z^p(1-z)^p$ 是非零常数模 $(z-\bar x_*)^p$。$\mathscr D^2P$ 的 $L_*^j$ 系数因而正比于
$\sum_{s\in\mathcal S}s^{j+1}/(u_sF_0'(u_s))$，比例为非零常数含 $(-1)^j/j!$。只有 $j+1=3r$ 的项可能非零，此时为三倍 $\sum u_s^{r-1}/F_0'(u_s)$。$1\le r<h$ 全零，$r=h$ 时非零。故 $\mathscr D^2P$ 恰有 $2(3h-1)=p-3$ 重临界零。结合次数界、零点 $0,1$，得 $\mathscr D^2P=Cz(1-z)d(z)^{p-3}$，$C\in\mathbf F_p^\times$。另一方面
$$
       \mathscr D\mathcal L_1=-(z-z^p)/d(z),\qquad
       \mathscr D^2\mathcal L_1=z(1-z)d(z)^{p-3}.
$$
$v_0$ 为 $\mathbf F_p(z)$ 在其 $p$ 次幂子域之上的 $p$ 基元，因 $dv_0\ne0$；在 $1,v_0,\ldots,v_0^{p-1}$ 的基上 $\mathscr D$ 可对角化。因此 $\ker\mathscr D^2=\mathbf F_p(z)^p$。$P-C\mathcal L_1$ 是次数小于 $p$ 的多项式，又在零点消失，恒为零。这证明
$$
                      S_1=\frac{C\mathcal L_1(z)}{z^p(1-z)^p}.   \tag{GT.6}
$$
无需将野分歧 Fermat 覆盖的微分与普通模型的微分混同。由整数多项式 $(1-z^p-(1-z)^p)/p$ 约化得 $\mathcal L_1(z)$，故 $\mathcal L_1(1/2)=q_p(2)=0$ 在实际点成立。把 (GT.5)、(GT.6) 送入 §1，见 $W$ 总在末次当地像。

## 4. 第二行的三次积分和端点

记 $\Pi$ 为 $\mathscr D$ 的零特征投影；余空间上的三个逆是唯一的。对次数至多 $p-1$ 的 $f\in\mathbf F_p[z]$ 写
$$
 I_0 f=\int_0^z(f(t)-f(0))\,dt/t,\qquad
 I_1 f=\int_0^z(f(t)-f(1))\,dt/(1-t),\qquad J=I_0-kI_1 .
$$
这是次数至多 $p-1$、在零点取零的多项式积分，所有分母 $p$ 可逆。两个运算均杀常数。投影为
$$
 \Pi f=\left(\frac{f(0)d\log z+kf(1)d\log(1-z)}
                       {d\log v_0}\right)^p .
$$
确实，Cartier 对 $f\,d\log v_0$ 在 $v_0$ 的 $p$ 基上仅保留零特征，其值为 $(\Pi f)^{1/p}d\log v_0$。在 $z,1-z$ 两坐标上分别计算，同一次数界使 $f(z)d\log z$ 仅保常数 $f(0)$，第二项仅保 $f(1)$。一般有
$\mathscr D Jf=-f+H_0(f(0)/z-kf(1)/(1-z))$。

令 $Q_2=J\mathcal L_1,\ Q_3=JQ_2,\ Q_4=JQ_3$。$\mathcal L_1(0)=\mathcal L_1(1)=0$。写 $\mathcal Rf=f(1-z)$，则 $\mathcal R\mathcal L_1=\mathcal L_1$、$\mathcal R I_i f=I_i f(1)-I_{1-i}\mathcal R f$。$I_0\mathcal L_1(1)=\mathcal L_2(1)=0$，对称性给 $I_1\mathcal L_1(1)=0$。所以 $\Pi Q_2=0$。依次取零特征部分为零的逆，有
$$
 \mathscr D^{-1}\mathcal L_1=-Q_2,\qquad
 \mathscr D^{-2}\mathcal L_1=Q_3-\Pi Q_3,\qquad
 \mathscr D^{-3}\mathcal L_1
 =-Q_4+\Pi Q_4+\frac{k Q_3(1)}{d(z)^p}\mathcal L_1(z).          \tag{GT.7}
$$
末式校验：$\Pi Q_3=-kQ_3(1)z^p/d(z)^p$；$\mathscr D(-Q_4)=Q_3+kQ_3(1)z/d(z)$。由 $z/d(z)-z^p/d(z)^p=(z-z^p)/(d(z)d(z)^p)$ 与 (GT.6) 前的 $\mathscr D\mathcal L_1$ 式，可逐项恢复 $Q_3-\Pi Q_3$；右端零模为零。因 (GT.6) 的其余因子都是 $p$ 次幂，(GT.7) 确定原 $S_2$ 的全部坐标，没有未定积分常数。

有 $Q_4(1)=0$，故其零投影也为零。逐项证明：从右端为 $I_0\mathcal L_1=\mathcal L_2$ 的四个词读起，$I_0^2\mathcal L_2(1)=H(4)=0$，$I_0I_1\mathcal L_2(1)=H(2,2)=0$，$I_1I_0\mathcal L_2(1)=H(3,1)=0$。后两式来自完全幂和及反序 $H(3,1)=H(1,3)$，配合两项乘积的严格和分解。最后 $I_1^2\mathcal L_2(1)=-I_0^2(\mathcal R\mathcal L_2)(1)=I_0^2 I_1\mathcal L_1(1)=H(1,3)=0$。反射公式与积分杀常数，给右端为 $I_1\mathcal L_1$ 的其余四词在一也消失，此处三个积分的端点反射符号为正。在 $z=a_0$，(GT.7) 的最后项因 $\mathcal L_1(a_0)=0$ 消失。因此 §1 的二切向测试恰为 $Q_4(1/2)=0$。

具体地，长度三各词与互换 $0,1$ 后的词在 $1/2$ 互为相反数。由 $k^3=1,\ k+k^2=-1$ 得
$$
 Q_4(1/2)=2\mathcal L_4(1/2)
   +\sum_{1\le m<l<p}2^{-l}
     \left(\frac1{m^3l}+\frac1{m^2l^2}+\frac1{ml^3}\right).     \tag{GT.8}
$$
这是两个 $k$ 完全相同的四次权读数。

## 5. 交错和、已印校验和全局量词

可再把 (GT.8) 化为 (GT.1)。作 $z=t/(t-1)$，则
$d\log v_0=d\log t+k^2 d\log(1-t)$，所以 $\mathscr D_k$ 搬为 $\mathscr D_{k^2}$，零特征投影亦搬运。有限对数满足 $\mathcal L_1(t/(t-1))=-(1-t)^{-p}\mathcal L_1(t)$，可由上一节的整数式、在三项内清分母立即得到。此 $p$ 次幂因子与三个逆交换。在 $t=-1$，$\mathcal L_1(-1)=0$ 因 $q_p(2)=0$，$d_{k^2}(-1)=2+k^2\ne0$，(GT.7) 的校正项也消失。写 $Q_{4,k}$ 指出用根 $k$，得
$$                 Q_{4,k}(1/2)=-Q_{4,k^2}(-1)/2 .              \tag{GT.9}$$

这里引用 [R. Tauraso, J. Zhao, *Congruences of alternating multiple harmonic sums*, Proposition 6.3、§6 末两行数表，作者版本 pp. 15、18](https://pure.mpg.de/pubman/item/item_3122901_1/component/file_3122902/Zhao_congruences_2010.pdf#page=15)。该原文的 $H$ 指标顺序、交错号与摘要一致。令 $T=H(-2,1,1)$。在 $t=-1$ 逐项展开三次 $I_i$；任一中途下端校正均为常数乘 $\mathcal L_1(-1)=0$ 或源自权二的零全和。无 $I_1$ 的词 $\mathcal L_4(-1)=0$ 由反序。恰一个 $I_1$ 的三词 $H(1,-3),H(2,-2),H(3,-1)$ 依次为 $-2T,4T,0$，最后一项原值是 $q_p(2)B_{p-3}/2$。恰两个 $I_1$ 有三词 $H(1,1,-2),H(1,2,-1),H(2,1,-1)$。权四一个交错号给反序负号，原表分别给 $-T,T,-2T$，也已使用 $q_p(2)=0$。三个 $I_1$ 给 $H(1,1,1,-1)=-H(-1,1,1,1)$。故对任一根 $j=k,k^2$ 都有
$$
 Q_{4,j}(-1)=-2jT-2j^2T+j^3H(-1,1,1,1)
             =H(-1,1,1,1)-H(1,-3).
$$
结合 (GT.9)、(GT.5)、§1 即得当地的充要条件。

Tauraso–Zhao 在其 §6 末直接印出 $H(1,-3),H(-1,1,1,1)$ 的值：模 $1093$ 为 $529,952$，模 $3511$ 为 $2160,540$。故障碍分别为 $423,-1620$，皆非零。$1093\equiv1\bmod4$ 只校验 Wieferich 调和算式；$3511\equiv7\bmod12$ 满足原 Gaussian 超奇所需的素数同余。这两个既有值不包含对任何 $d$ 的惰性、全类群进程或原点存在的断言。

最后，假设摘要单进程所有 $r_s=0$。R1310 §4 将同一 $W$ 的 $p^m$ 整除由当地提升至 $\mathbf Q$。由于 $W$ 已在末箭头当地像，R1310 §4 的偶指标 $a=2$ 严格连接注入相应类群，$r_{p-2}=0$ 迫 $W$ 有唯一有理末箭头提升。次末 $a=5$ 的整个有理连接又注入奇虚拟单位类群，$r_5=0$，故同一有理提升再有唯一有理前像。于是 $W$ 必属末两箭头的当地复合像。若 (GT.1) 不成立，则原点必使某 $r_s\ne0$，R1310 §5 的 Stickelberger 方向再给 $p\mid B_{s,\epsilon}$。这一反推保留类群及真正有理提升，单一当地第二行不擅自推出整个零标量分支排空。全文未运行数学程序。