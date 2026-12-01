# R1645：原两个高权判定严格类群零支，并给出同一单位的有理 Kummer 行

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume 起草，global_route 与 root 全文独立纸审。沿 R1644 的同指标全负支，$\beta_F=0,\ s=3$。对象 $K,p,A_*,F_*,\eta,D,C,\Delta,\chi,\mathcal U_\chi,u_\chi$ 及 $\Gamma_\eta$、实际坏素数集 $B\subset\{\ell:\ell\mid Z\}$ 均沿原定义。令 $q=p^2,\ e=q-1,\ a=e/2+1,\ a'=e/2+p$，$k=\mathbf F_q$、$\mathcal O=W(k)$；$c$ 为严格有理 $p$-Selmer 维数，$t=\dim_{\mathbf F_p}\operatorname{loc}_p\operatorname{Sel}_p(A_*/\mathbf Q)$，$b=\operatorname{length}_{\mathcal O_\chi}(\mathrm{Cl}(D)[p^\infty]^\chi)$。对 $i=a,a'$ 写
$$
 L_i^{\rm alg}=\frac{L_{\mathfrak f_g}(\bar\psi_g^{\,i},i)}{\Omega_g^i},
 \qquad S_i=12f^i(N\mathfrak a-\psi_g(\mathfrak a)^i).
$$
两权均为奇数，用去掉同一圆分二次扭的 $A_g$、本位好极小微分及其完整变量导子 $\mathfrak f_g=(f)$，不换曲线和微分。R1639 选 $\mathfrak a$ 的 Frobenius 在 $C$ 为生成元，$a,a'$ 均不同于圆分指数 $p+1$，故两 $S_i$ 均为本位单位。证明以下精确判据：
$$
     \boxed{\ c=0\quad\Longleftrightarrow\quad
             \overline{L_a^{\rm alg}}\ne0\ \text{或}\ \overline{L_{a'}^{\rm alg}}\ne0.\ }       \tag{1645.1}
$$
在 $c=0$ 时，普通 Selmer 群为零当且仅当首个值为单位；若仅第二个为单位，普通群为一维，存在唯一 $z_p=\eta_p$ 的有理普通类。下面构造这个类，并给其在每个实际 $\ell\in B$ 的坐标。

## 1. 变量完整射线导子与单一平滑的整指数

设 $\mathfrak m=\mathfrak p\mathfrak f_g$。$K$ 类数一、单位 $\{\pm1\}$。由 $\psi_g((x))=\epsilon(x)x$，其有限字符 $\epsilon$ 是导子恰为 $\mathfrak f_g$ 的二次符号，$\epsilon(-1)=-1$。设 $U_{\mathfrak n}=(\mathcal O_K/\mathfrak n)^\times$。沿算术 Artin 作用在原好 $p$ 挠的乘法标记，CRT 给
$$
 \operatorname{Gal}(K(\mathfrak m)/K)
       =(U_{\mathfrak p}\times U_{\mathfrak f_g})/\{(1,1),(-1,-1)\},
 \qquad  (x,y)\longmapsto x\epsilon(y)\in C .
$$
这个商切出 $D$。$a=e/2+1$ 与 $e$ 互素（$4\mid e$），$a'$ 是其 $p$ 次共轭，也互素。因此 $\chi$ 的每个绝对分量都忠实，在 $\mathfrak p$ 的全驯角色与在 $\mathfrak f_g$ 的完整 $\epsilon$ 均保留。导子正是 $\mathfrak m$，含原 $\mathfrak f_g$ 的全部二位幂。核有不重复代表 $(1,y)$，$y\in U_{\mathfrak f_g}$、$\epsilon(y)=1$；每个 $U_{\mathfrak f_g}/\{\pm1\}$ 元恰有一个这种代表。

取原 $p$ 挠 $P_g=\xi(\Omega_g/\psi_g(\mathfrak p))=\xi(-\Omega_g/p)$，原 $\mathfrak f_g$ 挠 $S=\xi(\Omega_g/f)$。$P_g+S$ 为 $\mathfrak m$ 挠生成元，因为相应分子 $p-f$ 与 $pf$ 互素。对任意平滑理想 $\mathfrak l=(\alpha)$ 素于 $6\mathfrak m$，核的完整乘积恰为
$$
 N_{K(\mathfrak m)/D}\big(\Theta_{E_g,\mathfrak l}(P_g+S)\big)
   =\prod_{\epsilon(y)=1}\Theta_{E_g,\mathfrak l}(P_g+[y]S)
   =u_g^{(\mathfrak l)} .
$$
核固定 $P_g$，对 $S$ 的作用即上述 $y$。最后是 Rubin Prop.7.8、Def.7.16、8.1 的 $\eta_1^{(\mathfrak l)}(\mathcal O_K)$，因 $\psi_g(\mathfrak b)S$ 跑过同一有向标记集。比较原公式：若 $L=\Omega_g\mathcal O_K,L'=\alpha^{-1}L$，Robert 乘积 $\Psi(z;L,L')$ 的十二次幂首常数为 $\Delta(L)^{N\mathfrak l}/\Delta(L')=\alpha^{-12}\Delta(L)^{N\mathfrak l-1}$，每个非零 $\{\pm v\}$ 对的 $\wp(z)-\wp(v)$ 指数为 $-12$，正是 Rubin §7.4 的 $\Theta_{L,\mathfrak l}$。复格同伸缩把生成元 $P_g+S$ 的上述值送到模 $\mathfrak m$ 的 $\Psi(1;\mathfrak m,\mathfrak l^{-1}\mathfrak m)$ 的某一实际射线共轭的十二次幂。该共轭对 $\chi$ 是单位，$12$ 亦可逆。这里使用完整乘积，没有除以 $[K(\mathfrak m):D]$；该次数可以含 $p$。[Rubin，§§7.3–7.4、Def.8.1](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=32)；[Johnson–Leung，博士论文 §3.2，印 pp.30–32 的 $\delta$ 与 $\Psi$ 乘积](https://www.jenjohnsonleung.com/thesis.pdf#page=37)。

令 $C_D$ 为完整椭圆单位群。复核 R1443 对固定导子的论证在这里需要的射线次数：Oukhaba–Viguié §4、Remark 4.3 给 $C_D$ 由各模的原 Robert 范数再取 $\sigma-1$ 和根单位生成。在 $\chi$ 上根单位部分零，某 $\sigma-1$ 为单位。若 $\mathfrak m\nmid\mathfrak n$，$\chi$ 的忠实性与完整导子使 $D\cap K(\mathfrak n)$ 中的投影为零。若 $\mathfrak m\mid\mathfrak n$，$D\subset K(\mathfrak m)$；由原范数分布从 $\mathfrak n$ 降至 $\mathfrak m$ 再至 $D$，每步只乘 $1$ 或 $1-\mathrm{Fr}_{\mathfrak q}^{-1}$，从不除去这些因子。模数全含奇素 $\mathfrak p$，所以 $\ker(\mu_K\to U_\mathfrak n)$ 的阶皆为一。模 $\mathfrak m$ 的所有平滑已经生成 $C_D^\chi$，即使射线域有额外 $p$ 次单位根，在上述十二次幂比较和 $\chi$ 投影后也没有饱和指数损失。取 $\mathfrak a$ 为原平滑；Rubin Prop.11.6 证明中的双平滑恒等在 $n=1$ 给
$$
   (\sigma_{\mathfrak l}-N\mathfrak l)u_g^{(\mathfrak a)}
       =(\sigma_{\mathfrak a}-N\mathfrak a)u_g^{(\mathfrak l)}
$$
（完成模加法记号）。$\sigma_{\mathfrak a}-N\mathfrak a$ 在 $\mathcal O_\chi$ 可逆，故原单个 $u_\chi=e_\chi u_g^{(\mathfrak a)}$ 已生成 $C_D^\chi$。使用的是该原交换恒等与当前 $\chi$ 的单位判别，不把 Prop.11.6 关于另一角色的无穷层结论代入本角色。

现在直接由已核的有理角色指数公式和逐角色上界证明所需等号。令 $\Psi$ 为循环群 $C$ 的忠实不可约有理角色，即所有绝对忠实角色之和。对每个不可约 $\mathbf Z_p$ 角色 $\chi'\mid\Psi$，刚才的完整导子、范数及单平滑生成论证均相同；原 $\sigma_{\mathfrak a}$ 为生成元时，$\chi'(\sigma_{\mathfrak a})$ 的剩余阶是 $e$，而 $N\mathfrak a$ 在剩余域中的阶至多 $p-1$，所以双平滑因子同时对所有这些 $\chi'$ 可逆。记 $u_{\chi'}=\operatorname{length}_{\mathcal O_{\chi'}}(\mathcal U_{\chi'}/C_D^{\chi'})$、$b_{\chi'}=\operatorname{length}_{\mathcal O_{\chi'}}A^{\chi'}$。Rubin Cor.9.6 给每项 $b_{\chi'}\le u_{\chi'}$。

Oukhaba–Viguié 的 **Theorem 3.5** 对任一非平凡有理 $\Psi$ 给单位指数与普通类群 $\Psi$ 部分的等号，取 $p$ 部分仅需 $p\nmid [D:K]=e$。其 Remark 4.3 说明所用 $E_D$ 与 Rubin 的完整 $C_D$ 满足 $E_D^e\subset C_D\subset E_D$，故 $p$ 完成后相同。因而
$$
 \sum_{\chi'\mid\Psi}\operatorname{rank}_{\mathbf Z_p}(\mathcal O_{\chi'})\,u_{\chi'}
 =\sum_{\chi'\mid\Psi}\operatorname{rank}_{\mathbf Z_p}(\mathcal O_{\chi'})\,b_{\chi'} .
$$
每项差非负，故逐项为零。此处各剩余次数均为二；这不把 $\mathcal O_\chi$ 长度乘错一个二。对原 $\chi$ 遂在 R1644 §1 的秩一格中得到
$$
                    \mathcal O_\chi u_\chi=p^b\mathcal U_\chi .       \tag{1645.2}
$$
这给出有限层 Gras 等号在本角色所需的完整论证链；不借用仅针对 $p\mid\#\mu_K$ 的 Oukhaba–Viguié Th.1.1，也不以单独上界冒充等号。[Rubin，Cor.9.6、Remark 9.7、Prop.11.6 的原交换式](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=47)；[Oukhaba–Viguié，Theorem 3.5 及式(9)–(15)、§4、Remark 4.3](https://arxiv.org/pdf/1102.0903#page=6)。这里的准确范数没有反除可能含 $p$ 的完整射线次数。

## 2. 本位两个整坐标

沿 R1644 的 $\varpi=X(P_g)$。对本位 pro-$p$ 单位群取 $e_\chi$ 后全落在 $U_a$，对数等距，且恰给
$$
 \log(e_\chi U_1)=\varpi^a\mathcal O\ \oplus\ \varpi^{a'}\mathcal O .
                                                                        \tag{1645.3}
$$
确实 $\mathcal O_{D_w}$ 可以用 $1,\varpi,\ldots,\varpi^{e-1}$ 作 $\mathcal O$ 基，$\sigma_d$ 的各权恰为次数。对 $U_a$ 的对数像 $\varpi^a\mathcal O_{D_w}$ 取本底幂等元只留这两项。反过来在两项中的任意整数对取当地指数，因 $a>p+1$ 收敛且与 $C$ 等变，故确实来自 $e_\chi U_a\subset e_\chi U_1$。$e_\chi$ 杀 $\mu_p$，取完备乘法的模 $p$ 幂类对应于 (1645.3) 中的两个系数各自约模 $p$。两个槽来自同一二维有理不可约型在本位出现两份，不能以系数 Frobenius 把它们认成一个读数。

记 $\log(\mathrm{loc}\,u_\chi)=\varpi^a x+\varpi^{a'}y$。有
$$
          \bar x=S_a\,\overline{L_a^{\rm alg}}/a,\qquad
          \bar y=S_{a'}\,\overline{L_{a'}^{\rm alg}}/a'.               \tag{1645.4}
$$
理由如下。两有限乘法算子 $D_i(v)=[X^i]XU'(X)/U(X)$，$i=a,a'$，在真实 $\mathcal O_{D_w}/\varpi^{i+1}=k[X]/X^{i+1}$ 定义，对 $\sigma_d$ 有权 $d^i$，故取 $e_\chi$ 不改其值。$\operatorname{loc}u_\chi\in U_a$，$2a> a'$。在等距区内对数与单位减一在深 $a'+1$ 前相同：对数第 $n\ge2$ 项赋值至少 $na-e v_p(n)>a'$，$n<p$ 自明，$n\ge p$ 用 $na-e v_p(n)\ge na-e n/(p-1)>a'$。所以 $D_a=a\bar x,\ D_{a'}=a'\bar y$。对实际 $u_g$ 则 $i<p^2$，$\lambda(X)=X+O(X^{p^2})$，Rubin Th.7.17,7.22 同 R1639.4 先在特征零消除 $(i-1)!$，得到 $D_i=\overline{S_iL_i^{\rm alg}}$。特别这两个绝对收敛的高值均本位整。

## 3. 全局自对偶与严格类群的双向判别

令 $\widetilde u=p^{-b}u_\chi\in\mathcal U_\chi$。由 (1645.2) 它是完成格生成元。其模 $p$ 类有真全局单位代表；取其 $C$ 轨的 $\mathbf F_p$ 张成空间 $S$。$S=e_\chi(\mathcal O_D^\times/(\cdot)^p)$，维二，且在 $\Delta$ 下稳定。全域单位到 $D^\times/D^{\times p}$ 单射（全域 $p$ 次根的全部有限赋值必零），故 $S$ 在全域幂类中非零。$S$ 与 $V$ 为同一 $\Delta$ 模：$C$ 上同一不可约型，复共轭在一维 $k$ 空间上均由 Frobenius 乘一个范数一常数作用；有限域 Hilbert 90 给同构。$\mu_p\subset D$，故 $D(\sqrt[p]S)/D$ 的群为 $S^\vee(1)$。原 Weil 配对给 $V^\vee(1)\simeq V$；在绝对特征上 $p+1-a\equiv a'\bmod e$，共轭恰仍在原二元轨。选一次 $\Delta$ 模同构 $\iota:S^\vee(1)\to V$，其余选择差一个 $\mathbf F_p^\times$ 标量。$H^1(\Delta,V)=H^2(\Delta,V)=0$，等变 Kummer 同态对应一个非零有理类 $z\in H^1(\mathbf Q,V)$。得到的有理直线与选择无关。每个 $q\ne p$，真单位的 $p$ 次根在 $D_w$ 给未分歧扩张，$A_*/D_w$ 好约化；有限局部条件以素于 $p$ 的限制次数下降到 $\mathbf Q_q$，包括 $2,3,d$ 和全部变量扭坏位。于是 $z$ 在所有非 $p$ 位有限。

若 $c=0$，由 R1644.3 有 $b=0$。若此时两高值的剩余全零，(1645.3–4) 给 $u_\chi$ 及其全轨在 $D_w^\times$ 的幂类全零，故 $D(\sqrt[p]S)/D$ 在唯一 $p$ 位全裂、在其余各处未分歧。这给 $\mathrm{Cl}(D)/p$ 到 $V$ 的非零 $\Delta$ 等变商，矛盾。反之若 $c>0$，则 $b>0$，(1645.2) 使原 $u_\chi$ 整体被 $p$ 除尽；(1645.4) 两读数皆零。证 (1645.1)。这里双零判定的是 $c>0$，不指定 $c$ 或 $b$ 的精确数值。

## 4. 原单位行在 $p$ 与各个分母素数的实际取值

更一般地写 $\log(\mathrm{loc}\,\widetilde u)=\varpi^a x_0+\varpi^{a'}y_0$，$x_0=x/p^b,\ y_0=y/p^b$ 整。若 $\bar x_0,\bar y_0$ 都为零，则这条非零 $z$ 在 $p$ 严格。若至少一个非零，令 $d_0=a$ 当 $\bar x_0\ne0$，否则令 $d_0=a'$。当地各非零 $S$ 幂类的首深度皆为 $d_0$：$C$ 在 $S\setminus0$ 上传递，并且每个非零首坐标给 $k$ 的一个自同构。过余 $p$ 次幂可在对数基中去掉 $p$ 的倍数，$a'<a+e$，故若 $\bar x_0=0$ 首层确在 $a'$；$p\nmid d_0$。每个循环 $p$ 次子扩张的唯一上跳是 $p(p+1)-d_0$。直接验证：取当地单位 $v$ 首深度 $d_0<p(p+1)$，则 $Y^p=v$ 的 $\delta=Y-1$ 在当地底估值为 $d_0/p$，比较 $p\delta$ 与 $\delta^p$ 可知后者严格最小（在 $d_0/p<p+1$）。因此扩张全分歧，扩张整估值下 $v(\delta)=d_0,\ v(\varpi)=p$。选 $l d_0+mp=1$，$\delta^l\varpi^m$ 是均匀元，$p\nmid l$。非平凡 $\sigma$ 使 $\sigma\delta-\delta=(\zeta_p^i-1)Y$ 估值 $p(p+1)$，故均匀元相对变化的估值为 $p(p+1)-d_0$。循环 $p$ 群首下跳即首上跳；上编号与商相容，整个二维 Kummer 群也只有此上跳。

若 $\bar x_0=0,\bar y_0\ne0$，上跳为 $a$。在同一 $H^1(\mathbf Q_p,V)$，导子上跳至多 $a$ 的非零有理类仅有 R1639 的 $\mathbf F_p$ 直线：限制到 $D_w$，其单位滤过在 $i\le a$ 只有 $i=a$ 一份 $C$ 型，未分歧部分无到 $V$ 的映射；这个顶层到 $V$ 的非零 $\Delta_w=\Delta$ 映射由 $\Gamma_\eta$ 给，绝对不可约故有理标量维一。于是 $z_p$ 为 $\eta_p$ 的非零标量倍，可唯一归一至 $z_p=\eta_p$，得到有理普通类。若 $\bar x_0\ne0$，则上跳为 $a'>a$，$z_p$ 不在普通有限直线内。该线在原局部 Tate 配对中自正交，故 $\langle\eta_p,z_p\rangle_p\ne0$。$z$ 在 $p$ 放宽、其余处有限，此时不能把它当作普通类。

当 $c=0$ 时 $b=0$，以上两坐标由 (1645.4) 直接给出。若 $L_a^{\rm alg}$ 是单位，由 R1643 有 $t=0$，$z$ 提供奇异对偶行。若 $L_a^{\rm alg}$ 不是单位、$L_{a'}^{\rm alg}$ 是单位，则 $z$ 属普通群且 $t=1$，R1638.3 给普通群一维，正规到 $\eta_p$ 的类唯一，$w_*=-1$。反过来 $c=0,t=1$ 时同两高值必这样取值。此时 $L_a^{\rm alg}$ 的赋值可高于一；若其赋值恰为一，R1644 的另一种 $(c,t)=(1,0)$ 也由 $L_{a'}^{\rm alg}$ 的消失精确区别。

固定同一 $\iota$ 和相容的 $w\mid\ell\in B$，$z|_{D_w}$ 的算术 Frobenius 读取是下列实际 $\mu_p$ 值线性泛函：
$$
       z_D(\mathrm{Fr}_w)=\iota\bigl(u\longmapsto r_w(u)\bigr),
       \qquad u\in S,\quad r_w(u)=\widetilde{\bar u_w^{(\ell^2-1)/p}} .
$$
$u$ 取真全局单位代表。$D_w/\mathbf Q_\ell$ 未分歧二次，$\rho(\mathrm{Fr}_\ell)$ 的特征值为 $1,-1$。以 $+1$ 线代表未分歧有限坐标，则
$$
         z_\ell(\mathrm{Fr}_\ell)^{+}
                 =\tfrac12\,\iota\bigl(u\longmapsto r_w(u)\bigr),        \tag{1645.5}
$$
因为 $\mathrm{Fr}_w=\mathrm{Fr}_\ell^2$，交叉同态平方给 $1+\rho(\mathrm{Fr}_\ell)$。换 $w$ 同时运输 $S$ 与 $V$。在 $c=0,t=1$ 时，可由全部 (1645.5) 精确判定 $t_B$：全部泛函零当且仅当 $t_B=1$；若有一个非零，则 $t_B=0$，原 R1620.6 迫至少两个实际 $\ell$ 的坐标非零。在 $\bar x_0\ne0$ 时，$p$ 位配对非零，其余 $B$ 外的两有限类配对皆零，故同一 $B$ 至少有一个 (1645.5) 非零，且其原加权总配对与本位相反。没有将任意辅助素数当作分母因子。当 $b>0$ 时须读除去 $p^b$ 后的真实单位，两高值的共同消失不能替代这次整除。本篇限 $s=3$，未断 $(1645.5)$ 在普通支总有非零项。

## 独立复核与范围

global_route 与 root 均亲读 Oukhaba–Viguié Theorem 3.5、§4 的范数分布和 Remark 4.3，以及 Rubin Cor.9.6 与 Prop.11.6 的实际交换式；root 另核 Johnson 论文 §3.2 的十二次幂乘积。全角色指数等号由忠实有理角色求和逐项推出，未依赖未取得正文的 1991 扫描。两位复核者分别核对原局部两整坐标、原 $V$ 的自对偶下降、全部非 $p$ 位有限条件、两个互换分歧跳及算术 Frobenius 平方的一半因子。原唯一普通类在 $B$ 是否至少有一项非零仍由 (1645.5) 的实际值决定；两高值同时消失的正类群支亦未排。无数学程序或新探针，O0–O6 全 OPEN。
