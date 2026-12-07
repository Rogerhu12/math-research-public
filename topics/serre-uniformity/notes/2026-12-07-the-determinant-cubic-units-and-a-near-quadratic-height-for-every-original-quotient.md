# 行列式三色的整首项与所有原商域的近二次整数点高度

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

## 一、在原点取三个向量轨

给原 $E[p]$ 选标架，线性 Cartan 辨认为 $\mathbf F_{p^2}^\times$，其范数在标架上是各向异性二次型 $Q(x,y)$。令 $\chi$ 为 $\mathbf F_p^\times$ 的一个原始三次角色、$\zeta$ 为其一个本原值。取非零向量的三个完整集合
$$
 O_i=\{(x,y)\ne(0,0):\chi(Q(x,y))=\zeta^i\},\qquad i\in\mathbf Z/3 .
$$
下面的标架使正常 Tate 展开的第一坐标为 $x/p$；更换尖点标架只改变 $Q$ 的三个系数，不改变其各向异性。令
$$
 U_i=\prod_{(x,y)\in O_i}g_{(x/p,y/p)}(E)^{12p}.
$$
可用满标架曲线上有理的真 Siegel 单位计算原代数值。满级 $\mathrm {GL}_2$ 的半线性作用对 $g_a^{12p}$ 就是搬动 $a$；行或列约定同时换成对偶标架，范数乘子相应取逆也只将三个编号倒转。Cartan 元将范数乘以其行列式，外元的乘子是负行列式，而 $\chi(-1)=1$。因此原 $G_{\mathbf Q}$ 经 $\chi(\det)$ 循环置换 $U_i$；它们属于同一固定实循环三次域 $F=F_p^{(3)}$。取 $\sigma$ 使 $\sigma U_i=U_{i+1}$。$J$ 整使这些代数数在非 $p$ 位均为单位；这是 $g_a^{12p}$ 与其逆乘以 $(1-\zeta_p)^{12p}$ 均对 $\mathbf Z[j]$ 整的直接结果。$F$ 在 $p$ 只有一素，三个共轭的 $p$ 赋值相等，故每个 $E_i=U_i/U_{i+1}$ 是普通单位。

## 二、尖首项及误差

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

## 三、两条独立的尖阶与恰为一的分支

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

## 四、实单位格及原高度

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

代入 [R1838](../results/R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) 的实际同源图界 $P\ll d_T(h(J)+\log(2d_T)+1)$；$d_T\le2^{\omega(P)}=P^{o(1)}$，得(2)。若 $h_K=1$，用 [R2061](../results/R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md) 得所称纯 $p$ 类数条件。再对全部变化 $K$，由 [R1851](../results/R1851-original-full-Cartan-discriminant-and-outer-elliptic-divisor-height.md) 的真实外型椭圆除子界，有 $\log|d_K|\ll p^2\log(2p)$。该上界尚允许 $|d_K|$ 超过 $p$ 的任何固定次幂；(2)也仍容一枚任意大的异常素数。

## 一个不需要估计新类数的素数输入

若 $p=n^2+3n+9$ 本身为素，可将 $n$ 换为 $-3-n$ 使 $n\ge-1$。多项式 $X^3-nX^2-(n+3)X-1$ 在 $\pm1$ 不为零，因而不可约，其判别式是 $p^2$。所生成的循环三次域的判别式只能是 $p^2$（判别式一的非平凡数域不存在），由导子判别式及 Kronecker–Weber 正是 $F_p^{(3)}$。多项式的根 $u$ 为非挠普通单位，各共轭和其逆的对数高度均 $O(\log p)$。$u,\sigma u$ 乘法独立，因为对数平面上的 $\sigma$ 是 $120$ 度旋转。它们生成的子格面积给 $R_p\ll\log^2 p$，无需它们生成全部单位。这个多项式及两共轭单位亦见[原研究，§1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E765D844CFF6445B3460B128B003E136/S0027763000007741a.pdf)。于是(1)使每个原整数点都满足 $1+h(J)\ll p\log^3p$。固定 $\epsilon>0$，由[R2065 式(2)](../results/R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md)，$|\operatorname{disc}(K)|\le p^{2-\epsilon}$ 时这组素数的全部充分大原整数点均排除。这里不需关于二次多项式取无穷素值的猜想。对所有 $K$，R1838 单取深二的 $p$ 或另一异常 $\ell\ge p$ 两层时，$d_T\le4$，故任一情形均迫 $1+h(J)\gg p^2$。因此上述素数形状下 $p$ 至多首层且同一曲线没有另一枚 $\ell\ge p$ 异常；对一般 $p\equiv1\bmod3$，这两种情形的任一种均迫 $h_p\ll\log^3p$。
