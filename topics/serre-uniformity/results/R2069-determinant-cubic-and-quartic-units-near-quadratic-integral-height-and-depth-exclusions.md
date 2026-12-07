# R2069：原行列式三色、四色单位的近二次整高度与真实第二层排除

日期：2026-12-07（台北）。会话：Astra-serre-272e3495-20261206。

设 $E/\mathbf Q$ 非 CM，$J=j(E)\in\mathbf Z$，$p>37$ 是同一原曲线的异常素数，$K$ 是其真实非裂 Cartan 二次商域，$D_K=|\operatorname{disc}K|$。下表的全部高度常数为绝对常数；最后一行保留写出的 $D_K$，不能当成对变化 $K$ 的近二次界。

| 原素数条件 | 单位所在的真实数域与类数量 | 原整数点高度 |
|---|---|---|
| $p\equiv1\pmod3$ | $\mathbf Q(\zeta_p)$ 唯一实循环三次子域 $F_3$；$R_3,h_3$ | $h(J)\ll p(1+R_3)\log(2p)\ll p\log(2p)+p^2\log^3(2p)/h_3$ |
| $p\equiv1\pmod8$ | 唯一实循环四次子域 $F_4\subset\mathbf Q(\zeta_p)$；$L=\mathbf Q(\sqrt p)$，$\mathfrak h_4=h(F_4)/h(L)$ | $1+h(J)\ll p\log^2(2p)+p^2\log^4(2p)/\mathfrak h_4$ |
| $p\equiv5\pmod8$ | 四次角色 $\chi_4\varepsilon_K$ 切出的实循环域 $F$；$L=\mathbf Q(\sqrt p)$，$f=pD_K$，$\mathfrak h=h(F)/h(L)$ | $1+h(J)\ll p\log(2p)\log(2f)\bigl(1+f\log^2(2f)/\mathfrak h\bigr)$ |

两种相对类数都是正整数。前两行对所有变化原 $K$ 同时成立；第三行对固定 $K$ 给 $O_K(p^2\log^4p)$。三色、四色的尖常数均在其真实小数域中，消去尖阶时同时消去这些常数的单位部分，因此不额外增加一个随 $p$ 变大的对数数目。四色证明还用真实整指数关系消去实二次基本单位，只付相对秩二的调节子。

以下先逐式证明两类单位估计，再给同一原曲线的深度、变化域阈值与可直接排除的素数形状。没有将变化的类数宣称为已知必趋向无穷。

## 1. 行列式三色：固定实循环三次域

若 $p>37$、$p\equiv1\bmod3$，令 $F_p^{(3)}$ 为 $\mathbf Q(\zeta_p)$ 的唯一三次子域，$R_p,h_p$ 为其调节子与普通类数。对任意非 CM $E/\mathbf Q$，只要原 $p$ 异常且 $J=j(E)\in\mathbf Z$，就有绝对有效界
$$
 h(J)\ll p(1+R_p)\log(2p)
 \ll p\log(2p)+\frac{p^2\log^3(2p)}{h_p}.
 \tag{1}
$$
原非裂正规化子商域 $K$ 可任意变化，没有判别式、局部根号或其它挠层相交假设。若 $h_K=1$，R2061 的平方下界迫 $h_p\ll\log^3(2p)$。对所有 $K$，R1838 的同一曲线周期乘积判据还给
$$
 \prod_{\ell>37}\ell^{b_\ell}\le p^{2+o(1)},\qquad
 \sum_{\ell\ge p}b_\ell\le2\quad(p\text{ 充分大}).
 \tag{2}
$$
这里在真正规化子中的最高整深度为 $b_\ell$，其它素数取零。原先 R1838 引用 Bajolet–Sha 定理1.1可取 $d=3$，给高度 $O(p^{23}\log^2p)$ 和深度上界23；(1)将尖首项的比吸收为同一三次域的普通单位。Bajolet–Sha 的主结果、Siegel 单位的变换及尖点展开见[作者全文，定理1.1及 §§3–6](https://arxiv.org/pdf/1203.1187)；整性见[Bilu–Parent，§4.1](https://arxiv.org/pdf/0907.3306)。

### 一、在原点取三个向量轨

给原 $E[p]$ 选标架，线性 Cartan 辨认为 $\mathbf F_{p^2}^\times$，其范数在标架上是各向异性二次型 $Q(x,y)$。令 $\chi$ 为 $\mathbf F_p^\times$ 的一个原始三次角色、$\zeta$ 为其一个本原值。取非零向量的三个完整集合
$$
 O_i=\{(x,y)\ne(0,0):\chi(Q(x,y))=\zeta^i\},\qquad i\in\mathbf Z/3 .
$$
下面的标架使正常 Tate 展开的第一坐标为 $x/p$；更换尖点标架只改变 $Q$ 的三个系数，不改变其各向异性。令
$$
 U_i=\prod_{(x,y)\in O_i}g_{(x/p,y/p)}(E)^{12p}.
$$
可用满标架曲线上有理的真 Siegel 单位计算原代数值。满级 $\mathrm {GL}_2$ 的半线性作用对 $g_a^{12p}$ 就是搬动 $a$；行或列约定同时换成对偶标架，范数乘子相应取逆也只将三个编号倒转。Cartan 元将范数乘以其行列式，外元的乘子是负行列式，而 $\chi(-1)=1$。因此原 $G_{\mathbf Q}$ 经 $\chi(\det)$ 循环置换 $U_i$；它们属于同一固定实循环三次域 $F=F_p^{(3)}$。取 $\sigma$ 使 $\sigma U_i=U_{i+1}$。$J$ 整使这些代数数在非 $p$ 位均为单位；这是 $g_a^{12p}$ 与其逆乘以 $(1-\zeta_p)^{12p}$ 均对 $\mathbf Z[j]$ 整的直接结果。$F$ 在 $p$ 只有一素，三个共轭的 $p$ 赋值相等，故每个 $E_i=U_i/U_{i+1}$ 是普通单位。

### 二、尖首项及误差

用原 $E$ 的标准基本域参数 $\tau$，令 $q=e^{2\pi i\tau}$，$L=-\log|q|$。当 $L$ 有绝对上界，$h(J)$ 有绝对上界；在尖邻域 $h(J)=L+O(1)$。可先假设 $L>100p\log(2p)$。置
$$
 v_i=6p\sum_{(x,y)\in O_i} B_2(\{x/p\}),\qquad B_2(x)=x^2-x+1/6 .
$$
$p v_i\in\mathbf Z$。Siegel 积的前因子在 $12p$ 次幂后对每个向量只余一个 $p$ 次根 $\zeta_p^{6xy}$。$O_i$ 在所有 $\chi^2(a)=1$ 的标量 $a$ 下不变，可选 $a^2\ne1$，故 $\sum_{O_i}xy=0\bmod p$，全部这些根相消。$Q(0,y)=Cy^2$ 且 $C\ne0$，实际首系数是
$$
 \gamma_i=\prod_{\chi(Cy^2)=\zeta^i}(1-\zeta_p^y)^{12p}>0 .
$$
各积恰有 $(p-1)/3$ 项，闭于 $y\mapsto-y$，并由 $\ker\chi$ 固定。故 $\gamma_i\in F$，三个在唯一 $p$ 位的赋值相同，$G_i=\gamma_i/\gamma_{i+1}\in\mathcal O_F^\times$。不需要 $\sigma G_i=G_{i+1}$；在上述编号下两个置换可能相反。

每个剩余 Euler 因子的首指数至少 $1/p$，逐个估计绝对对数、再加总 $<p^2$ 个向量和 $12p$ 次幂给
$$
 U_i=\gamma_i q^{v_i}\big(1+O(p^3 e^{-L/p})\big),
 \qquad \big|\log|\tau'(\gamma_i)|\big|\ll p^2\log(2p)
 \tag{3}
$$
对每个实嵌入 $\tau'$ 成立。第一式的 $q^{1/p}$ 在同一标架中固定。第二式由 $2\sin(\pi/p)\le |1-\zeta_p^y|\le2$ 得到。常数对全部 $Q$、全部原点一致。

### 三、两条独立的尖阶与恰为一的分支

写 $Q(x,y)=Ax^2+Bxy+Cy^2$。非平凡三次傅里叶系数有精确大小估计
$$
 \left|\sum_i\zeta^i v_i\right|
 =6p\left|\sum_z\chi(Q(1,z))\right|
       \left|\sum_{x\ne0}\chi^2(x) B_2(x/p)\right|
 \asymp p^2 . \tag{4}
$$
在 $x=0$ 的项为零，因为 $\chi^2$ 非平凡；在 $x\ne0$ 令 $z=y/x$。完成平方后第一个和是模一常数乘 $J(\eta,\chi)$，$\eta$ 为二次号，$\eta,\chi,\eta\chi$ 都非平凡，故绝对值 $\sqrt p$。利用 $B_2$ 的绝对收敛 Fourier 展开，第二个和是 $\tau(\chi^2)L(2,\overline{\chi}^2)/\pi^2$，因为 $\chi^2$ 是偶角色。Gauss 和的模是 $\sqrt p$，而 $\zeta(4)/\zeta(2)\le |L(2,\overline{\chi}^2)|\le\zeta(2)$。最后 $\sum_i v_i=0$ 由 $p\sum_{x\bmod p}B_2(x/p)=B_2(0)$ 恰好扣去零向量。

取整数 $a,b$ 使 $a(v_0-v_1)+b(v_1-v_2)=0$，可直接取 $a=p(v_1-v_2), b=-p(v_0-v_1)$。(4)保证 $(a,b)\ne(0,0)$ 且 $M=\max(|a|,|b|)\ll p^3$。定义单一普通单位
$$
 W=(E_0/G_0)^a(E_1/G_1)^b\in\mathcal O_F^\times .
$$
由(3)，$|W-1|\ll Mp^3 e^{-L/p}$。若 $W=1$，对其恒等式施 $\sigma^j$。三个实数
$$
 c_j=a(v_j-v_{j+1})+b(v_{j+1}-v_{j+2})
$$
的平方和 $\asymp M^2 p^4$。确实在三角循环 Fourier 基中，非平凡频率的乘子是 $(1-\zeta^{\pm1})(a+b\zeta^{\pm1})$，其模与 $M$ 相当，且(4)提供该频率的大小。选 $|c_j|\gg Mp^2$。在同一尖点对 $\sigma^j(E_0^aE_1^b)$ 应用(3)，另一边 $\sigma^j(G_0^aG_1^b)$ 的绝对对数以及所有剩余首系数的绝对对数均为 $O(Mp^2\log(2p))$。因此 $|c_j|L\ll Mp^2\log(2p)$，与所取 $L$ 的范围在充分大的 $p$ 下矛盾；即使不取此阈值，所得 $L\ll\log(2p)$ 已足。该步骤不以某个局部首余项一定非零为前提。

### 四、实单位格及原高度

若 $W\ne1$，则 $W$ 在选定实嵌入为正且接近一。取对数单位格的一个二维 Gauss 约化基，其原单位为 $\epsilon_1,\epsilon_2$。两列长度乘积 $\ll R_p$，夹角正弦有绝对正下界，且最短列由固定次数非挠单位的高度下界而 $\gg1$。故 $h(\epsilon_1)h(\epsilon_2)\ll R_p$，坐标反演的算子范数绝对有界。每一实嵌入的 $\log|W|$ 由(3)和(4)至多 $O(Mp^2(L+\log(2p)))$。因此
$$
 W^2=\epsilon_1^{2m_1}\epsilon_2^{2m_2},\qquad
 \max_i|m_i|\ll Mp^2(L+\log(2p)).
$$
改用两个正的平方基本单位来做实对数。若一个系数为零，则直接由非零基本单位的实对数或一对数特例应用；统一由 Baker–Wüstholz 的至多两对数界、次数三得到
$$
 L/p\ll \log(2p)+(1+R_p)\log\big(2+p^5(L+\log(2p))\big).
$$
循环三次域的判别式为 $p^2$，班数公式以 $L(1,\chi),L(1,\bar\chi)$ 给 $h_pR_p\ll p\log^2(2p)$，所用非主 Dirichlet 角色在1的界也可用截断至一个周期及分部求和直接得到。特别 $\log(2+R_p)\ll\log(2p)$。将上一不等式除以 $1+R_p$，解 $L/(p(1+R_p))\ll\log p+\log^+(L/(p(1+R_p)))$ 即得(1)。

代入 [R1838](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) 的实际同源图界 $P\ll d_T(h(J)+\log(2d_T)+1)$；$d_T\le2^{\omega(P)}=P^{o(1)}$，得(2)。若 $h_K=1$，用 [R2061](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md) 得所称纯 $p$ 类数条件。再对全部变化 $K$，由 [R1851](R1851-original-full-Cartan-discriminant-and-outer-elliptic-divisor-height.md) 的真实外型椭圆除子界，有 $\log|d_K|\ll p^2\log(2p)$。该上界尚允许 $|d_K|$ 超过 $p$ 的任何固定次幂；(2)也仍容一枚任意大的异常素数。

### 一个不需要估计新类数的素数输入

若 $p=n^2+3n+9$ 本身为素，可将 $n$ 换为 $-3-n$ 使 $n\ge-1$。多项式 $X^3-nX^2-(n+3)X-1$ 在 $\pm1$ 不为零，因而不可约，其判别式是 $p^2$。所生成的循环三次域的判别式只能是 $p^2$（判别式一的非平凡数域不存在），由导子判别式及 Kronecker–Weber 正是 $F_p^{(3)}$。多项式的根 $u$ 为非挠普通单位，各共轭和其逆的对数高度均 $O(\log p)$。$u,\sigma u$ 乘法独立，因为对数平面上的 $\sigma$ 是 $120$ 度旋转。它们生成的子格面积给 $R_p\ll\log^2 p$，无需它们生成全部单位。这个多项式及两共轭单位亦见[原研究，§1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E765D844CFF6445B3460B128B003E136/S0027763000007741a.pdf)。于是(1)使每个原整数点都满足 $1+h(J)\ll p\log^3p$。固定 $\epsilon>0$，由[R2065 式(2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md)，$|\operatorname{disc}(K)|\le p^{2-\epsilon}$ 时这组素数的全部充分大原整数点均排除。这里不需关于二次多项式取无穷素值的猜想。对所有 $K$，R1838 单取深二的 $p$ 或另一异常 $\ell\ge p$ 两层时，$d_T\le4$，故任一情形均迫 $1+h(J)\gg p^2$。因此上述素数形状下 $p$ 至多首层且同一曲线没有另一枚 $\ell\ge p$ 异常；对一般 $p\equiv1\bmod3$，这两种情形的任一种均迫 $h_p\ll\log^3p$。

## 2. 行列式四色：真实相对秩二与二次调节子的消去

给非 CM 原曲线 $E/\mathbf Q$、异常素数 $p>37$、整数 $J=j(E)$，设 $p\equiv1\bmod4$。置 $\varepsilon$ 为实际 Cartan 商二次号、$\chi$ 为模 $p$ 本原四次角色，令 $\theta=\chi$ 若 $p\equiv1\bmod8$、$\theta=\chi\varepsilon$ 若 $p\equiv5\bmod8$。令 $F$ 为 $\theta$ 切出的实循环四次域、$L=\mathbf Q(\sqrt p)$，取 $f=\operatorname{cond}\theta$、$\mathfrak h=h_F/h_L$。令 $R^-$ 为 $F/L$ 范数一普通单位在二维对数空间的余体积（固定欧氏测度）。则有绝对有效估计
$$
 1+h(J)\ll p(1+R^-)\log(2p)\log(2 f)
 \ll p\log(2p)\log(2f)\left(1+
                 {f\log^2(2f)\over\mathfrak h}\right).                    \tag{1}
$$
$p\equiv1\bmod8$ 时 $f=p$，覆盖全部原 $K$，而且 $\mathfrak h$ 是整数。于是原同一曲线的正规化子最高整深度满足 $\sum_{\ell\ge p}b_\ell\le2$（充分大 $p$）。若 $p$ 自深至少二或另有同一曲线的异常素数 $\ell\ge p$，则 $\mathfrak h\ll\log^4(2p)$；$h_K=1$ 时单个首层也迫此条件。$p\equiv5\bmod8$ 时实际 $f=p|\mathrm{disc}(K)|$，对固定 $K$ 仍有近二次上界。该处导子不能对变化的 $K$ 省去。

### 四个真实色与尖常数

用[三色稿](../notes/2026-12-07-the-determinant-cubic-units-and-a-near-quadratic-height-for-every-original-quotient.md)的原 $E[p]$ 标架、各向异性范数 $Q$ 与实际 Siegel 积。对 $i$ 模四令
$$
 O_i=\{v\ne0:\chi(Q(v))=i_0^i\},\qquad
 U_i=\prod_{v\in O_i}g_{v/p}(E)^{12p},\qquad i_0^2=-1 .
$$
可循环平移四个编号，使 $Q(0,1)$ 的颜色为零。谱中 $\chi^2=\eta$ 为模 $p$ 二次号。外元范数乘子是负行列式，故轮换角色恰为 $\theta$（对偶标架可统一倒转）。它为偶，且在 $p$ 的惯性上为满四次号，因为原 $K$ 在 $p$ 未歧。$F$ 的二次子域是 $L$，$F/L$ 在 $p$ 分歧。四个 $U_i$ 在 $F$ 中是循环共轭，所有非 $p$ 素处是单位，$F$ 在 $p$ 唯一素处其赋值相同。取 $\sigma U_i=U_{i+1}$ 并置
$$
 U=U_0/U_2,\quad V=U_1/U_3,\quad A=U_0U_2/(U_1U_3).
$$
前两项均在 $\ker N_{F/L}$ 的普通单位内且 $\sigma U=V,\ \sigma V=U^{-1}$。$A$ 是 $L$ 的普通单位。

记标准尖参数 $q$，$T=-\log|q|$，$v_i=6p\sum_{O_i}B_2(\{x/p\})$。仍有 $p v_i\in\mathbf Z$、$\sum v_i=0$。若 $T>100p\log(2p)$，则
$$
 U_i=\gamma_i q^{v_i}(1+O(p^3e^{-T/p})).
$$
前因子所含全部 $p$ 次单位根由 $\chi(a^2)=1,\ a^2\ne1$ 的标量作用相消。因为 $\chi(Q(0,y))/\chi(Q(0,1))=\eta(y)$，两个奇编号没有竖直向量，$\gamma_1=\gamma_3=1$，另外两项分别为 $\prod_{\eta(y)=\pm1}(1-\zeta_p^y)^{12p}$。因此
$$
 \gamma_0\gamma_2=p^{12p},\qquad G=\gamma_0/\gamma_2\in\mathcal O_L^\times .
$$
$G\ne1$。具体地，利用 $-\log|1-r e^{it}|=\sum_{n\ge1} r^n\cos(nt)/n$ 再作 Abel 极限，其绝对对数的非零性来自实 Gauss 和与 $L(1,\eta)>0$。所有 $\log|\gamma_j|$ 为 $O(p^2\log(2p))$。

令 $u=v_0-v_2,\ v=v_1-v_3,\ w=v_0+v_2-v_1-v_3$。四次角色的非平凡和为
$$
 |u+i_0v|=6p\left|\sum_z\chi(Q(1,z))\right|
                  \left|\sum_{x\ne0}\eta(x)B_2(x/p)\right|\asymp p^2 .
$$
第一个因子是单位模常数乘非退化 Jacobi 和 $J(\eta,\chi)$，第二个因子等于 $\tau(\eta)L(2,\eta)/\pi^2$。二次角色的竖直项为 $(p-1)B_2(0)$ 乘 $\eta(Q(0,1))$，非竖直项使用 $\sum_z\eta(Q(1,z))=-\eta(Q(0,1))$ 及 $\sum_{x\ne0}B_2(x/p)=-(p-1)/(6p)$。因此 $|w|=p^2-1$。这些等式对任何尖点标架成立。

### 同时消一个基本单位和尖阶

选 $L$ 的普通基本单位 $\epsilon$，写 $A=\pm\epsilon^n$、$G=\pm\epsilon^m$。上述非零性给 $m\ne0$。任一全实二次域的非挠单位对数高度都有绝对正下界，由尖公式得
$$
 |n|+|m|\ll p^2(T+\log(2p)).
$$
选非零整向量 $(a,b,c)$ 同时满足
$$
 au+bv+cw=0,\qquad cn=am.
$$
三列两行取整余子式（第一行先乘 $p$），秩不足时取一条方程的短整解，即可使 $M=\max(1,|a|,|b|,|c|)\ll p^5(T+\log(2p))$。考察
$$
 W={U^{2a}V^{2b}A^{2c}\over G^{2a}p^{24pc}}
   ={U^{2a}V^{2b}\over p^{24pc}} .
$$
第一式配合实际常数表给 $|W-1|\ll Mp^3e^{-T/p}$，只需右端小于固定常数，未满足时已得 $T\ll p\log(2p)$。第二式因两次幂除去所有符号，完全消去 $L$ 的基本单位。

若 $W=1$，$p$ 处取赋值给 $c=0$。$m\ne0$ 迫 $a=0$，继而 $b\ne0$，故 $V$ 是挠单位。$\sigma V=U^{-1}$ 也使 $U$ 为挠单位。若 $|v|\gg p^2$，由 $V$ 的首系数为一可得 $T\ll1$；若 $|u|\gg p^2$ 则 $|\log|G||\ll p^2\log(2p)$ 给 $T\ll\log(2p)$。至少一者成立。

若 $W\ne1$，对范数一单位的二维对数格选 Gauss 约化基。两列长度乘积 $\ll R^-$，最短列长度 $\gg1$（四次非挠单位），反演算子范数有绝对上界。$U^{2a}V^{2b}$ 可用两个正的平方基本单位表示，其系数大小 $\ll Mp^2(T+\log(2p))$。平方取法来自范数一格中 $U,V$ 的真分解，有限扭挠只有 $\pm1$。对这两单位与正有理数 $p$ 用 Baker–Wüstholz 至多三对数界，第三个系数为 $-24pc$。于是
$$
 {T\over p}\ll \log(2pT)+(1+R^-)\log(2p)\log(2pT).
$$
单个嵌入在 $U,V$ 的对数估计中只须循环原 $U_j$，并使用全部尖常数的上界。没有把积分指数或基本单位高度当作独立于 $T$ 的常数。

### 相对类数及深度

$\mathcal O_F^\times$ 对相对范数一格与 $\mathcal O_L^\times$ 生成的子群的指数绝对有界：范数的像含 $\mathcal O_L^{\times2}$。在对数空间两个子格分别为 $\sigma^2$ 的负与正空间，彼此正交，故 $R^-\asymp R_F/R_L$。$F/L$ 在 $p$ 分歧，和 $L$ 的普通 Hilbert 类域只交于 $L$，由 Chebotarev 每个 $L$ 理想类含一个在 $F$ 完全分裂的素理想，故类群范数满射。导子判别式公式给 $D_F=p f^2$。两个班数公式相除，并用 $|L(1,\theta)|\ll\log(2 f)$，得到
$$
 \mathfrak h R^-\ll f\log^2(2f).
$$
所以 $\log(2+R^-)\ll\log(2f)$。解上一 $T$ 不等式即得(1)，用 $h(J)=T+O(1)$ 于尖区。$p\equiv1\bmod8$ 时，(1)与[R1838](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md)的真多素深度乘积界以及[R2061](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md)给开头各结论。一般变化的 $f$ 不从本证取得绝对上界。
## 3. 同一原曲线的全深度与同域第二层

令 $b_\ell$ 为同一 $E$ 在非裂正规化子内的最高真实整深度，未异常者为零，$P_E=\prod_{\ell>37}\ell^{b_\ell}$。Serre 开像保证其有限。R1838 的真周期判据是
\[
 P_T\ll d_T\bigl(1+h(J)+\log(2d_T)\bigr),\qquad
 d_T=[\,\text{所取原二次域的合成}:\mathbf Q\,]\le2^{\omega(P_T)}.
                                                               \tag{D1}
\]
因此表中前两行在所有 $K$ 上给
\[
              P_E\le p^{2+o(1)},\qquad
              \sum_{\ell\ge p}b_\ell\le2                         \tag{D2}
\]
（$p$ 充分大）。第三行固定 $K$ 时同样成立，阈值可依赖该固定域。这里第二个不等式用的是整数性：若和至少三，则 $P_E\ge p^3$。

若只取 $p$ 的真实二层，或取 $p$ 与一枚另一异常 $\ell\ge p$，(D1) 的 $d_T\le4$，故 $1+h(J)\gg p^2$。因而三色情形任一这种原输入都迫 $h_3\ll\log^3p$；第一种四色情形则迫 $\mathfrak h_4\ll\log^4p$。这些类数条件亦对单层而 $h_K=1$ 的原点成立，由 R2061 的原整点下界。对一般 $K$、一般单层，没有无条件的平方级下界可替换它。

还可在**同一原二次域**下严格排掉第二层，而非仅留下类数条件。若有真实 $p^2$ 层，或有第二枚 $\ell\ge p$ 且其二次商也为 $K$，令 $P=p^2$ 或 $p\ell$。R2065 的同域高层 CM 比较给
\[
 1+h(J)\gg {P^2\sqrt{D_K}\over G^2h_K^2}
       \gg {P^2\over G^2\sqrt{D_K}\log^2(2D_K)},\qquad D_K\le P^2.
                                                               \tag{D3}
\]
单素二层仍只付 $G=\gcd(12,p+1)\le12$；两素只付 $G\le144$，均为绝对常数。由于 $P\ge p^2$，与前两行高度上界合并，有绝对小常数 $c>0$ 使：

- $p\equiv1\pmod3$ 且 $D_K\le c\,p^4/\log^{10}(2p)$ 时，真实 $p^2$ 层与同 $K$ 的第二枚 $\ell\ge p$ 均不存在。
- $p\equiv1\pmod8$ 且 $D_K\le c\,p^4/\log^{12}(2p)$ 时，结论相同。

证明只需 $\log(2D_K)\le C\log(2p)$：第一行的 (D3) 下界至少为常数乘 $p^2\log^3p/\sqrt c$，第二行至少为 $p^2\log^4p/\sqrt c$，取 $c$ 足够小即可。对第三行的任一固定 $K$，(D3) 也是 $h(J)\gg_K p^4$，所以真实第二层及同域的第二大素亦不可能。特别九个类数一域中的阈值可取共同绝对值。在不同二次商域的两素之间，本段不调用 (D3)。

原域判别式的另一个消费者为 R1851 的
\[
            \log D_K\ll h(J)/p+p^2\log p.
\]
故前两行对全部变化域给 $\log D_K\ll p^2\log p$；第三行对固定域当然成立。这个指数型上界远不足以对所有变化域排掉首枚异常素数。

## 4. 证明来源及仍开的原量词

三色完整源及 Shanks 输入冻结于 4ca0a3d65f98762d86d6bc9f030d450c6cd49cf5（blob 83a00f84e9a3f8b746ad4c2695b34bcd8cfa984e），[原稿](../notes/2026-12-07-the-determinant-cubic-units-and-a-near-quadratic-height-for-every-original-quotient.md)。四色源冻结于 bab26530bdb65efdd29056a747a34e2d9f8dad57（blob 2a12cbce64f732644962a5a657498079605c0e4d），[原稿](../notes/2026-12-07-the-relative-determinant-quartic-units-and-the-cancellation-of-the-quadratic-regulator.md)。root 均全文核过，height/kummer 作独立复核。特别核了半线性 $GL_2$ 作用、实三次/四次的准确字符、有限位普通单位、首常数的真实小数域、$W=1$ 分支、约化单位格和 Baker 系数对原高度的依赖。root 直接读 Bajolet–Sha 原文 Th.1.1、§§3.1–3.3 的变换与展开；其旧 $d=3$ 上界确为 $p^{23}\log^2p$。此处低次调节子估计另按正文完成。

同域第二层用 [R2065](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) 已付的真实高层主单位比较及乘积域次数；全深度使用 [R1838](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md)，域判别式使用 [R1851](R1851-original-full-Cartan-discriminant-and-outer-elliptic-divisor-height.md)。没有用积分判据去断言所有原 $J$ 自动为整数；一般有理分母和表外的变化首层继续开放。即使表内，必要类数上界也仍可能实现。
