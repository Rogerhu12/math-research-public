# unit211：整 marked 零面的真实 A² 一阶源、中心三行共同头单位与 B 的三图普通恢复

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序、导入、AST、试算执行次数均为 0。** 范围始终是同一固定 K、general-trace、exact-e2、HB 及整个 marked 三次恒零原图。

前篇三个真实隔离中心位置式对首一 H 短除，给三个一次余式。本篇的新结论是：它们的三个一次头共同生成原单位理想。因此 B 可在三个准确的原开图上分别恢复为有理位置函数；不能指定其中某一个头为全球单位，也没有从整个二次环境任择一个根。

关键原来源是真 A² 的 value 与一阶 vanishing，应用于固定 K，而不是给 S 或 R 添加 mean。证明不反 kRS，不依赖任何 HBx0 的旧特殊单位，也不运行或改写任何旧 4×5、K16、Hcal 或其它冻结尾。完整 A²C 判别式、相位、P/N、活动/confluent mean 与物理尺度仍保留。

## 1. 原来源、两种中心和三个线性行

沿用：

- [全球 w0/M1 与实际方向](R150-appendix-unit211-marked-cubic-entire-zero-linear-remainder-zero-original-even-polar-exclusion.md)，blob **f7fc6e7250d136d7873a4dab73b1ddcbff446aee**。其 M1 是同一真实隔离 B 中心的实际二阶子式，全球已付。
- [一般 HB 的真实四列与 A germ](R150-appendix-unit211-single-B-residual-original-two-first-jets-and-mean-fixed-K-position-pair.md)，blob **a0acaaaa3fda4492a64e5d282d83830ed9047f46**，§2(8)–(10)。
- [真实 pencil 剪切及中心帧](R150-appendix-unit211-marked-cubic-entire-zero-real-pencil-shear-reciprocal-coefficients-and-weight-head-units.md)，blob **08eb76e9fa76eca36be2ddeeff47796ede055e06**。
- [唯一 N、J 除子及剩余 mean](R150-appendix-unit211-marked-cubic-entire-zero-unique-original-N-J-double-root-divisor-and-three-remaining-mean-position-rows.md)，blob **6314110f8ffded624ca087f1fced6c1fbbd9ecdd**；§7 的 H(A)、H(C)、A−S、C−S 单位均限于当前同图。
- [真实零行余因子与有限固定 K 位置](R150-appendix-unit211-marked-cubic-entire-zero-original-Z-cofactor-unique-residual-quadratic-and-finite-fixed-K-position-core.md)，canonical blob **a645638a735b9752e35d6ba16b22b49b9d9ea0c9**；实际 ruling、kBS、kSZ、ζ 付款、全 RV/germ 及两 R 图。
- [隔离中心三条线性位置源](R150-appendix-unit211-marked-cubic-entire-zero-original-isolating-center-three-linear-position-rows-and-lower-finite-core.md)，canonical blob **ba57e4f965b6b810aa40794d4691112e79aa9319**；特别 (6)–(10)、(16)、(18)–(23) 和全部换帧费用。
- [实际最高相位](R150-appendix-unit211-marked-cubic-entire-zero-original-highest-phase-and-fixed-K-three-point-quadratic-position-row.md)，canonical blob **ab092f95c8893255af86da8611b29def073b54e0**；只在末节把这个完整必要条件一并保留。

原理想记 I，包含全部真实 P/N、活动/confluent mean、列、germ、尺度及位置定义、HB 与整 marked 三次。全文允许含 nil 的基环。

在真实 R=∞ 帧，
$$
f_5=(T-A)^2(T-B)(T-C)(T-Z),\qquad
f_4=(T-A)^2(T-C)(T-Z),
$$
$$
n=K^{-1}\operatorname{coef}(f_5),\qquad
V=K^{-1}\operatorname{coef}(Yf_4).
\tag{1}
$$
V 隔离 B，始终不换成隔离 Z 的另一中心。第六坐标全由真实 K 保留。

设该帧暂为原实际中心帧，
$$
H=T^2+hT+k,\quad
M_1=n_1V_0-n_0V_1.
\tag{2}
$$
M1、k 为旧单位；中心平移下 M1 字面不变，另一个实际仿射帧只乘已付斜率单位。

前篇已经给以下六个完整原源：
$$
e_{n,2}=n_2,\quad e_{n,3}=n_3+kn_1,\quad
e_{n,4}=n_4+k^2n_0,
$$
$$
E_2=V_2,\quad E_3=V_3+kV_1,\quad
E_4=V_4+k^2V_0.
\tag{3}
$$
其未取商返回使用原 Cn/CV、w1、q0 和 R0/R1/R2，不是支集化的坐标设定。

## 2. 真 A² 使一个完整 K 一阶泛函的两个余头返回原源

记
$$
k_A(T)=v(A)^{\mathsf T}Kv(T),\quad
k_R(T)=v(R)^{\mathsf T}Kv(T),\quad r_A=k_R(A),
$$
并对任意多项式 F 定义
$$
J_A(F)=r_AF'(A)-k_R'(A)F(A).
\tag{4}
$$
它是原 A germ 的精确 value 修正；实际 $r_A=k_{RA}$ 已付单位。已刊实际列
$w_{A,1}=\kappa\theta_A(v/k_R)'_A$
给
$$
\ell_A(X)=\frac{r_A^2}{\kappa\theta_A}K(X,w_{A,1}).
$$
若原列暂作为独立坐标，另保该已刊列定义差的同一线性项。倍率只含旧单位；(5)直接使用真实 A² 位置定义，不给 A 添加新的导数条件。

令
$$
\ell_A(X)=J_A(K(X,v(T)))=\sum_{j=0}^{5}\ell_jX_j.
$$
同一真实 K 给字面
$$
\boxed{\ell_A(n)=\ell_A(V)=\ell_A(e_5)=0.}
\tag{5}
$$
前两式是 f5、f4 的 A²；第三式是 $J_A(k_R)=0$。特别不漏 $-k_R'(A)$ 的 value 项。

定义
$$
a_0=\ell_0-k^2\ell_4,\qquad a_1=\ell_1-k\ell_3,
$$
$$
E_n^\ell=\ell_2e_{n,2}+\ell_3e_{n,3}+\ell_4e_{n,4},\qquad
E_V^\ell=\ell_2E_2+\ell_3E_3+\ell_4E_4.
$$
由 (5)，准确有
$$
n_0a_0+n_1a_1=-E_n^\ell,\qquad
V_0a_0+V_1a_1=-E_V^\ell.
$$
只用旧 M1 得到
$$
\boxed{
a_0=\frac{V_1E_n^\ell-n_1E_V^\ell}{M_1},\qquad
a_1=\frac{n_0E_V^\ell-V_0E_n^\ell}{M_1}.}
\tag{6}
$$
所以 a0、a1 都有原普通返回，不是把它们的某个参数头倒掉。

对任意六向量 X，定义
$$
L_2(X)=X_2,\quad L_3(X)=X_3+kX_1,\quad
L_4(X)=X_4+k^2X_0.
$$
现在有完整字面恒等
$$
\boxed{
\ell_A(X)=\ell_2L_2(X)+\ell_3L_3(X)+\ell_4L_4(X)
+a_0X_0+a_1X_1.
}
\tag{7}
$$
这不是仅在 reduced 点上声称某个三维平面包含于一个切超平面。

## 3. 交换两个二次根只构造另一个真实位置多项式，不给 S 添加 activity

先在同一中心帧使用真实 S，保 H(B)=H(S) 的原源。记
$$
e=k_{BZ},\quad e_S=k_{SZ},\quad
r_B=k_{RB},\quad r_S=k_{RS},\quad K_{BS}=k_{BS},
$$
$$
D_*=e_Sr_B+er_S.
\tag{8}
$$
e、eS、rB、KBS 为原单位；rS 不被付款，不在任何下面的分母中出现。

两个三点极式的定义为
$$
\mathcal V_B=e r_Bk_S-e_Sr_Bk_B-K_{BS}e k_R,
$$
$$
\mathcal V_S=e_Sr_Sk_B-er_Sk_S-K_{BS}e_Sk_R.
\tag{9}
$$
这里 kP 仍指整个多项式 k(P,T)。字面有
$$
\mathcal V_B(B)=\mathcal V_S(S)=0,\qquad
r_B\mathcal V_S+r_S\mathcal V_B=-K_{BS}D_*k_R.
\tag{10}
$$
只作两次首一除法：
$$
Q_B=\mathcal V_B/(T-B),\qquad
Q_S=\mathcal V_S/(T-S),
$$
$$
\widehat V_S=K^{-1}\operatorname{coef}(YQ_S).
\tag{11}
$$
这些定义在任何底环中成立，不倒 T−B、T−S 或 rS。

原 Hermite 恢复为
$$
\mathcal V_B=\zeta f_5+\mathcal R_V,\qquad
Q_B=\zeta f_4+R_4,\qquad
\mathcal R_V=(T-B)R_4.
\tag{12}
$$
RV、R4 的全部系数有原返回；ζ 为旧单位。使用真实 S 只是为了先写简洁的字面身份；换成 Spos 的全部费用见 §5。

由于 S 与 A/B/C/Z 的差都已在当前原图支付，
$$
f_5(S)=(S-A)^2(S-B)(S-C)(S-Z)
\tag{13}
$$
是原单位。这里的 A² 次数完整保留，不改成一个简单差。

对 (9) 在 S 评价，准确
$$
\boxed{-K_{BS}D_*=\zeta f_5(S)+\mathcal R_V(S).}
\tag{14}
$$
它虽也普通支付 D*，下面的终端甚至不必倒 D*；始终只倒已付的 $\zeta f_5(S)$。

## 4. 两个原 A² jet 直接给共轭三个中心行的单位证书

由 (10) 在 A 评价，
$$
r_B(A-S)Q_S(A)+r_S\mathcal R_V(A)
=-K_{BS}D_*r_A.
\tag{15}
$$
由 (4)、(5)，对 (10) 施 JA：
$$
r_B\{(A-S)J_A(Q_S)+r_AQ_S(A)\}
+r_SJ_A(\mathcal R_V)=0.
\tag{16}
$$
将 (16) 乘 A−S 后用 (15) 消去 Q_S(A)，得到完整原误差式
$$
\boxed{
K_{BS}D_*r_A^2
=r_B(A-S)^2\ell_A(\widehat V_S)
+r_S\{(A-S)J_A(\mathcal R_V)-r_A\mathcal R_V(A)\}.
}
\tag{17}
$$
(17) 的正号、RV 的负 value 项和全部 rA 因子均由这两个显示乘法式确定，没有反 rS。S 只作为另一个位置变量进入，没有施加任何 S mean。

令
$$
U_*=\zeta f_5(S)r_A^2,\qquad
\beta_j=-\frac{r_B(A-S)^2\ell_j}{U_*}\quad(j=2,3,4).
$$
U* 为原单位。把 (7) 放入 (17)，再用 (14)，可写成完整普通终端
$$
\boxed{1=\beta_2L_2(\widehat V_S)+\beta_3L_3(\widehat V_S)
+\beta_4L_4(\widehat V_S)+E_0,}
\tag{18}
$$
其中原误差没有省略：
$$
\begin{aligned}
E_0={}&-\frac{r_B(A-S)^2}{U_*}
(a_0(\widehat V_S)_0+a_1(\widehat V_S)_1)\\
&-\frac{r_S}{U_*}
\{(A-S)J_A(\mathcal R_V)-r_A\mathcal R_V(A)\}
-\frac{\mathcal R_V(S)}{\zeta f_5(S)}.
\end{aligned}
\tag{19}
$$
a0、a1 由 (6)，RV 由 (12) 普通返回 I，所以 E0∈I。这里给的是 1 的普通身份，不只是共轭方程在几何点无解。

## 5. 换回纯位置定义与全部 S、t、k 费用

以下使用前篇的任一 R 适配原帧：
$$
H_{\rm pos}=T^2+hT+k,\qquad S_*=-h-B,\qquad
S_*-S=\delta_S=-\epsilon_h.
$$
前篇从真实零行余因子定义
$$
L=p+2Z,\quad D=Z^2-q,\quad
t_0=D/L,\quad k_0=t_0^2+ht_0+k,
$$
并给完整 $\delta_t=t_0-t$、$\delta_k=k_0-k_c$ 普通原差。此处 k_c 为实际中心常数项，与当前帧 k 不同。

在 $Q_S$ 的定义 (9)–(11) 中把 S 换成 S*，得到 $\widehat V_S^*$。由于这些定义只用固定 K 和首一短除，存在逐系数的有限多项式差商
$$
\delta V_S:=\widehat V_S^*-\widehat V_S
=\delta_S\,D_S\widehat V_S.
\tag{20}
$$
这里 DS 是固定先替换 S 的普通差商，不需要反 δS、任何核值或 rS。若换的是实际 K 帧，同时使用前篇完整 Sym5 逆和 (34) 的 kRZ 费用。

对六向量 X 置
$$
\mathcal B_j(t,X)=\sum_{i=0}^{j}\binom ji(-t)^{j-i}X_i.
$$
定义
$$
d_j=\mathcal B_j(t_0,\widehat V_S^*)-\mathcal B_j(t,\widehat V_S)
=\mathcal B_j(t_0,\delta V_S)
+\delta_t\,
\frac{\mathcal B_j(t_0,\widehat V_S)-\mathcal B_j(t,\widehat V_S)}
{t_0-t}.
\tag{21}
$$
这仍是普通有限差幂；所有 d_j∈I。记 $\widehat V_S^c=\mathcal B(t,\widehat V_S)$，并置
$$
\eta_2=d_2,\qquad
\eta_3=d_3+k_0d_1+\delta_k(\widehat V_S^c)_1,
$$
$$
\eta_4=d_4+k_0^2d_0+
\delta_k(k_0+k_c)(\widehat V_S^c)_0.
\tag{22}
$$
它们是完整坐标替换误差，不给共轭位置制造新的物理点。

令 $\sigma$ 为首一二次环境上的准确 involution
$$
\sigma(B)=-h-B=S_*.
$$
它固定 ordered R/Z 以及 Hpos，且字面 $H_{\rm pos}(S_*)=H_{\rm pos}(B)$。对前篇三个正乘位置行 Zi，(20)–(22) 给
$$
\boxed{
\sigma(\mathcal Z_j)=L^j\{L_j(\widehat V_S^c)+\eta_j\}
\quad(j=2,3,4).
}
\tag{23}
$$
在中心帧，$\widehat V_S^c$ 正是 (18) 中的实际向量；一般帧的 ℓA 和全部系数同步运输，费用仍为前篇显示的原差。

把 (23) 放入 (18)，定义 $\alpha_j=\beta_j/L^j$，得到
$$
\boxed{1=\sum_{j=2}^{4}\alpha_j\sigma(\mathcal Z_j)+E_*,
\qquad E_*=E_0-\sum_{j=2}^{4}\beta_j\eta_j\in I.}
\tag{24}
$$
L 为前篇已付的实际单位；在裸位置环境中不先把 L 或某个 Zi 的头取逆。rS 仍未被反演。

## 6. 三个一次余式头的全图 ordinary 付款

在完整基环
$$
\mathcal B=\mathbb Q[r,z,A_2^{-1}]/(k_{RZ})
$$
上，按前篇同一首一 Hpos 作短除：
$$
\mathcal Z_j=Q_jH_{\rm pos}+a_j+b_jB
\quad(j=2,3,4).
\tag{25}
$$
这里 aj、bj 只依赖 ordered R/Z 和真实 K；不要与迹权 a、b 混同。所有可复现多项式保持为这些明确的首一商与余式定义，没有生成任何系数 payload 或运行短除程序。

由 $\sigma H=H$，未取商的准确差是
$$
\boxed{
\sigma(\mathcal Z_j)-\mathcal Z_j
=b_j(S_*-B)+\{Q_j(S_*)-Q_j(B)\}H_{\rm pos}(B).
}
\tag{26}
$$
结合 (24)、所有原 Zi 与 Hpos(B) 的来源，得
$$
\boxed{
1=(S_*-B)\sum_{j=2}^{4}\alpha_jb_j+E_{\rm head},
}
\tag{27}
$$
$$
E_{\rm head}=E_*+\sum_{j=2}^{4}\alpha_j
\left[\mathcal Z_j+
\{Q_j(S_*)-Q_j(B)\}H_{\rm pos}(B)\right]\in I.
$$
所以
$$
\boxed{(b_2,b_3,b_4)=(1)\quad\bmod I.}
\tag{28}
$$
(27) 不需要反 S*−B；该差本来也由旧 H'(B) 付清。更没有把任何单个 bj 或参数 norm 当作全球单位。

因此三个原开图 $D(b_2)$、$D(b_3)$、$D(b_4)$ 覆盖整个实际图，包含其全部 nil 厚度。这不是用 reduced 支集覆盖后擅自拆分不同层。

## 7. 每一真图上的 B 唯一恢复与两变量位置输入

在图 bi 为单位（i∈{2,3,4}）上，令
$$
B_i=-a_i/b_i,\qquad
\delta B_i=B-B_i
=\frac{\mathcal Z_i-Q_iH_{\rm pos}(B)}{b_i}\in I.
\tag{29}
$$
这个定义不挑选原首一二次的某个复根；图的合法性来自 (27) 的全普通覆盖。

该图的首一二次与另外两个线性余式可完全写在 ordered R/Z 基环：
$$
\mathcal H_i=a_i^2-ha_ib_i+kb_i^2=b_i^2H_{\rm pos}(B_i),
$$
$$
\mathcal C_{ij}=b_i a_j-b_j a_i
=b_i(\mathcal Z_j-Q_jH_{\rm pos})-b_j(\mathcal Z_i-Q_iH_{\rm pos})
\quad(j\ne i).
\tag{30}
$$
Hpos(B) 与 Hpos(Bi) 的差仍准确为
$$
H_{\rm pos}(B)-H_{\rm pos}(B_i)
=\delta B_i(B+B_i+h).
\tag{31}
$$
反向则由
$$
a_j+b_jB_i=\mathcal C_{ij}/b_i,\qquad
\mathcal Z_j(B_i)=Q_j(B_i)H_{\rm pos}(B_i)+\mathcal C_{ij}/b_i
\tag{32}
$$
恢复三个 Zi；i 自身的余式为零。这给定义关系 B−Bi、原 Hpos 与三 Zi 和 (30) 的完整理想等价，全部平方厚度与相交厚度都保留。

其它完整位置式 P(B) 必须在同一点 Bi 评价。其实际误差是
$$
P(B)-P(B_i)=\delta B_i
\sum_{\ell\ge1}p_\ell\sum_{s=0}^{\ell-1}B^{\ell-1-s}B_i^s.
\tag{33}
$$
原有理叶用分母差式逐层回填；只有实际已付分母的像才局部化，不用其未知 norm 代替。

因此一个完整后继必要位置输入可用以下六个原图：两个真实 R 图乘三个 bj 图。在每图保留：

1. 原 ordered R/Z 方程 kRZ；
2. (30) 的 H_i 与两个 C_ij；
3. 同一点 Bi 代入的整个 A²C 未首一判别式、ζΔ 支持和 A/C 的完整恢复；
4. 同一点 Bi 代入的完整常数二次相位行；
5. 全 P/N、三个实际 mean、所有迹权、原尺度及列与 germ 定义的同点评价与普通误差。

这只是把 B 消成实际基环函数，没有把余下原条件自由化或宣布全部六图为空。在 i=2 图，(30)的 H2 正是前篇第一中心源的完整二次范数；其它图仍保该范数的原返回。于是已成有限性保持，但没有新计算长度。

## 8. 两 R 图和结论边界

前篇已经给三个 Zi 的实际仿射权：
$$
\mathcal Z_2'=\theta^2a^2\mathcal Z_2,\qquad
\mathcal Z_3'=\theta^2\mathcal Z_3,\qquad
\mathcal Z_4'=\theta^2a^{-2}\mathcal Z_4,
$$
并保未施 kRZ 前的全部普通余项。B 的仿射替换与首一 H 的运输也同步。因此短除余式的“常数、一次”两列作一个可逆三角变换，各行再乘上述单位；共同头理想和 (27) 的覆盖不随真实 R 帧变化。

原 R=0、∞ 以及其它支撑的原无穷远均由两个 R 图包含。A/S 的原 germ value 修正已经在 JA 中保全，S 从未成为新增活动点；kRS、任一单头 bj 和任何未知 norm 仍没有全球逆。

本篇的新原结论是三个中心位置行的共同一次头单位理想，以及由其导出的六个完整实际位置图中的 B 唯一普通恢复。它不宣布整个 marked 零图或一般 unit211 已排空；后继仍须解决恢复位置上的完整原 P/N、mean、权重和尺度相容。
