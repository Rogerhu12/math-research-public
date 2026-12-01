# R150：一般311整交差平方零面上，simple 半质量与自身三次偏导共同零面普通排除

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro，2026-12-01 UTC。  
性质：已证明。以下普通单位和全高 $P/N$ 返回均为手算，数学程序执行次数为零。

## 1. 定理与准确范围

在一般 trace、rank H5、真实 $3A+B+C$ 原图记 $J=I+(\mathcal D)$，
$\mathcal D=\kappa\delta_{\rm raw}^2$，$z=\kappa p$。
原 $b,c,u,v$ 及 $J$ 上的 $z$ 为旧单位（4224，blob
221bc7ba591aa206e6add3cd81f4ec57f793e388；一般311两条 simple 质量与支持的原范围）。
设 $T_0=(p\epsilon^2;u;v)$，
$h_C=DP(T_0)e_C$，$h_B=DP(T_0)e_B$。则
$$
 \boxed{J+(2c-1,h_C)=(1),\qquad J+(2b-1,h_B)=(1).}
 \tag{1}
$$
因而在整个 $c=1/2$ 面上 $h_C$ 普通可逆，在整个 $h_C=0$ 面上 $2c-1$ 普通可逆。
另一对交换 $B,C$。无需 $\Xi=0$，也无需任一 second-Gram 头或另一 simple 偏导。
一般 $J$ 上所得是两元素共同单位。这个新结论仅使用实际 $P_0$ 及上述原单位；
它没有引用 $p=0$ 图的任何半权结论。

在 $c=1/2$ 的同一原图，两个完整 primitive 多项式 $P,N$ 都关于
第五条查询 $C$ 仿射。其第一个系数的真实十次齐次式在倒参数图的最高系数
由(1)支付，故只作一次可逆头的多项式短除，就唯一恢复**整条实际五次 $C$**，
同时给出十个余系数和一条二十次齐次的四列 $P/N$ 相容。
§4给出这些式子与原 $P_{16},N_{11}$ 的普通双向性。
在另加 $\Xi=0$、$M_B$ 可逆的图上可沿§5消掉 $\kappa_\sharp$ 和第二位置在
四列相容中的出现。没有宣称整个半权面为空。

## 2. 一个低源给出的普通单位终端

先做 $c=1/2$ 的多项式身份。对 $A3+B$ 的剩余原代数，采用条件迹
$\tau_R=2\,\tau|_{A3+B}$，它满足 $\tau_R(1_R)=1$。
在 $T_0$ 的剩余部分置
$$
 \mu=2(z+bu),\quad S=2bu^2,\quad S_3=2bu^3=uS,\quad
 E=S-\mu^2,\quad D_3=S_3-\mu^3,\quad m=(\mu+v)/2 .
$$
这里 $S$ 是二阶原矩，$E$ 是条件中心二阶矩；全程允许复数权和幂零。
原三次 $P(X)=\tau(X^3)/2-3\tau X\,\tau(X^2)/2+(\tau X)^3$
为全迹中心三阶矩的一半。以 $A3+B$ 和质量 $1/2$ 的 $C$ 混合，字面得到
$$
 4P_0=(S_3-3\mu S+2\mu^3)+\frac32(\mu-v)E,\qquad
 h_C=-3E/8 .
 \tag{2}
$$
第二式也可固定剩余部分，仅对第一式的 $v$ 求偏导核对。
因此 $D_3=4P_0+3mE$。由 $S_3=uS$，
$$
 \mu D_3-(\mu^2+S)E=S(\mu u-S)=2zuS.
$$
合并给实际低源普通恒等式
$$
 \boxed{4bzu^3
 =4\mu P_0-\frac83(3m\mu-\mu^2-S)h_C .}
 \tag{3}
$$
左边已付且仅含旧 $b,z,u$。所以不需要对一个平方关系取根或预先倒 $\mu$。

为明确从半权面返回原呈示，保原 $\mu,S$ 定义（它们不含 $c$），
$m(t)=z+bu+tv$。令
$$
\begin{aligned}
 p(t)&=m(t)^3-\tfrac32m(t)(bu^2+tv^2)+\tfrac12(bu^3+tv^3),\\
 h(t)&=\tfrac{3t}{2}\bigl(v^2-2m(t)v+2m(t)^2-bu^2-tv^2\bigr),\\
 B(t)&=4\mu p(t)-\tfrac83(3m(t)\mu-\mu^2-S)h(t)-4bzu^3 .
\end{aligned}
$$
这些是 $T_0$ 的真实原矩，特别 $p(c)=P_0,\ h(c)=h_C$。
(3)说 $B(1/2)=0$。对每个 $b_j t^j$ 把 $t^j-(1/2)^j$
换成 $(t-1/2)\sum_{k<j}t^{j-1-k}(1/2)^k$，所得多项式记 $Q(t)$。
于是(3)右边在一般 $c$ 处加上 $-(c-1/2)Q(c)$ 后仍等于原 $4bzu^3$。
把原单位见证 $1-e(4bzu^3)\in J$ 加回即得第一条(1)，
并分别在两个商环给另一头的普通逆。交换两 simple，$\delta'_{\rm raw}=-(u/v)\delta_{\rm raw}$，
$\mathcal D'=(u/v)^2\mathcal D$，同一原厚度给第二条。

## 3. 半权时完整十五次和十次多项式的第五列

在 $\tau$ 的实际尺度上，取同一 $K_A$、同一前四列的 primitive 齐次查询，
记为 $(A_0,A_1,A_2;B,C)$。$C$ 是实际最后一个 simple 查询。
可取 4277 的原 $\gamma U^{\mathsf T}K_Av/G$ 及其齐次化；这样直参数零点对应
倒参数 $X$ 的无穷远，五个查询的 $X^5$ 系数正是 $T_0$。用 $\mu_R,s_2,s_3$
表示 $A3+B$ 上的条件原矩。具有真实三阶 jet 的明确公式是
$$
\begin{aligned}
 \mu_R&=2(aA_0+\kappa A_2+bB),\\
 s_2&=2\{aA_0^2+\kappa(2A_0A_2+A_1^2)+bB^2\},\\
 s_3&=2\{aA_0^3+\kappa(3A_0^2A_2+3A_0A_1^2)+bB^3\}.
\end{aligned}
$$
这些是次数5、10、15的齐次式。令
$$
 V_R=s_2-\mu_R^2,\quad T_R=s_3-3\mu_Rs_2+2\mu_R^3,\quad
 A_{10}=3V_R,\quad B_{15}=3\mu_RV_R+2T_R .
$$
与(2)相同的两块迹分解对齐次查询逐系数成立，故
$$
 \boxed{8P(X_{\rm act})=B_{15}-A_{10}C,\qquad [X^{10}]A_{10}=-8h_C.}
 \tag{4}
$$
(1)不依赖任何未用高系数，因而已在**整个**这个面支付除式头。
保 $X=0$ 的齐次物理位置；恰好低于形式次数的某个 $B_{15}$ 也照常短除。

令 $Y=(A_0,A_1,A_2;B,0)$，$D$ 为实际原 Gram 与 trace 给出的算子，
$d=D1,\ F=\tau(d)/2$。真实两条四列式为
$$
 K_{10}=2N_D(Y),\qquad L_5=2B_{N,D}(Y,e_C) .
$$
这里 $K_{10}$ 是二次原查询值，不是物理双线性核，$L_5$ 是线性极化查询。
令 $\mathsf C=d_C$。完整定义给
$$
 N_D(e_C)=\tfrac c2(1-2c)(\mathsf C-F)+\tfrac{c^2}4(G_{\rm pr})_{CC}.
$$
实际自极 $(G_{\rm pr})_{CC}=0$ 来自同一 $K_A$；若 Gram 独立呈示，保其原自项。
所以在整个 $c=1/2$ 面，
$$
 \boxed{2N_D(X_{\rm act})=K_{10}+L_5 C .}
 \tag{5}
$$
如果先在自由 $c$ 或自由 self-Gram 环取差，应把
$2 C^2 N_D(e_C)$ 的两个显示父项完整加回。
(4)的半权评价同样可对每个三次系数用§2的差幂，
沿 $a=1-b-c$ 也变动 $a$。没有把原尺度上的 $\kappa$ 改成1。

## 4. 十个余系数与单一四列二十次相容的普通双向性

对 $B_{15}$ 作一次头已付的 $A_{10}$ 长除，或先将除式乘其头逆化首一，取
$$
 B_{15}=A_{10}C_*+R,\qquad \deg C_*\le5,\quad \deg R<10 .
$$
在选定原单位呈示中短除完全固定。原 $P_0$ 单独保留；
若 $P_0$ 尚未取商，(4)也给最高系数
$[X^5](C_*-C)=8P_0/[X^{10}]A_{10}$，准确记录实际旧 $v$ 的差。
定义不含 $C$ 的齐次二十次式
$$
 \boxed{\Theta_{20}=A_{10}K_{10}+L_5 B_{15}
                    =2A_{10}N_D(X_{\rm act})+8L_5P(X_{\rm act}).}
 \tag{6}
$$
“二十次”指齐次形式次数；不假设任何未付的 $\Theta_{20}$ 首系数。
保(4)(5)的显示父费用后有普通等价
$$
\begin{aligned}
 &\{\text{全16个 }P,\ \text{全11个 }N\}\\
 \Longleftrightarrow\;&
 \{\operatorname{coef}(C-C_*),\
       \operatorname{coef}_{0..9}R,\
       \operatorname{coef}_{0..20}\Theta_{20}\}.
\end{aligned}
\tag{7}
$$
证明：以首一等价除式短除 $8P=A_{10}(C_*-C)+R$，
商和余两部分皆是原16个 $P$ 的有限线性组合。反向照式乘回。
(6)给原 $P,N$ 到 $\Theta_{20}$。倒向把
$\Theta_{20}-8L_5P=2A_{10}N$ 再用同一已付头短除，所得商即 $2N$，
由其全部11个坐标回原；不需 $L_5$ 在任何点评价可逆。
因此(7)保留全 $P,N$ 的交叉关系和重数。
(1)中为除式头提供见证的 $P_0$ 两侧同时保；
底环中若 $1-eA_{\rm lead}=\eta$，则 $A_{\rm lead}^kZ$ 的正清回返用
$Z=e^kA_{\rm lead}^k Z+\eta Z\sum_{i<k}(eA_{\rm lead})^i$。
两次首一等价短除各至多有限个系数步，无未知逆。

原 $C$ 不得被删成一条无来源的自由五次。
将 $C_*$ 逐系数与实际列比较，按 4277(12)–(22)
令 $z_*=K_A^{-1}\operatorname{coef}C_*$（从倒参数先翻回原系数顺序并保规范尺度）。
原幅度对应分量的逆用实际幅度与 $C-C_*$ 的差支付；
四条 Veronese、唯一 $y$、幅度、self 与 $BC$ 配对，以及全十五 Gram 仍保留。
原查询误差与原 $D,F$ 差按 4277(18)–(22)完整运输。
这样(7)在整个半质量面得到唯一的同一实际 $C$，原先的未知点不会被新的选根取代。
交换点给 $b=1/2$ 面上的唯一 $B$。

## 5. 与整 Xi 的真实 second-Gram 开图接合

(1)–(7)本身用实际 $K_A,G,D$ 成立。若要使 $K_{10},L_5$ 中的目标 $D$
也只依第一位置，另在 $J_X=J+(\Xi)$ 的 $M_B$ 开图采用4269及
真实四列证明 c53d447c21f1720d13fcdf12cc254e041e5526e1 的§2。
同一真实误差 $j_x=-M_B/(U\kappa_s^{\rm act})+E_x$ 给
$\widehat\kappa_s=-M_B/(Uj_x)$；原 $E_x$ 包括 $h,S$ 的两个 profile 误差、
$\delta_s^2D_B^2/4$ 以及 $e_B(2\delta_sD_B+e_B)/4$ 的完整项。
用原 $V_0,V_1,V_2,V_B$ 和 $s=\widehat\kappa_s k/Z$ 形成查询，
用 4277(31) 的实际目标 Gram 乘 $H_\tau$ 形成 $D$ 并重算 $D1,F$。
在这个规范中(4)取**相应归一**的偏导 $h_C/m^2$ 作头，
(3)及已付 $m$ 给其真正单位。在单独半权面不将这个 $M_B$ 逆迁入。

两条 second-Gram、原 $BC$、$\delta_s=W(\rho_A(y)-\rho_A(x))$ 的实际一次式、
$\delta_s^2$ 与 $\Psi_o\delta_s$、五 mean、所有其它幅度和 germ 条件继续随同一列。
原 $m,\gamma,\kappa$ 和 $\lambda^2=\kappa_s/\kappa$ 的完整忠实二次层均保。
$D,d,F$ 改变时取完整 $\Delta D=\Delta G H_\tau+G\Delta H_\tau+\Delta G\Delta H_\tau$，
再在 $N_{D+\Delta D}(X+\Delta X)$ 中加入极化、二次查询差和
$N_{\Delta D}(X+\Delta X)$；若 trace 改变，所有 trace 乘积也逐项取差。
原 $P,N$ 均有 $m^{-3}$ 倍率，mean 按 $J_\lambda^{-1}/m^2$。
最后使用 $Z^\sharp$ 时仍先付评价端点逆，再以 $2P_0/(\pi m^3)$ 的原父返回。
这些运输保 $\mathcal D$ 的原幂零厚度及全部实际一次 odd。
本篇未判定两个半权面的其余物理方程相容性，未给一般 Hilbert ISP 结论。

直接来源：4273 的实际 $D,P,N$ 及极化式，blob 939fd4ff61f0dafacddb94c1a757b55d501b3409；
4277 的实际两偏导、原查询、恢复列与全 Gram 回返，blob 4b938783c4c3949054694832abeaa869ab822f9d；
4269 的原尺度与实际 $Z$ 运输，blob 09459053b7a9176420d1ded73afd159bcf72b6c9；
4280 的同一原 second-Gram 两头与完整 odd 费用，blob 5a5b1e7ee147afe677fbabd9db1d5a428ec3a245。
