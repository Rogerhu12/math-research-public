# 两个真实三次导子的乘积与原分母的大小

设 $E/\mathbf Q$ 非 CM，$J=j(E)=m/b$ 为既约分数，$b>0$。设原异常素数 $p>37$ 的非裂 Cartan 正规化子二次域为 $M=\mathbf Q(\sqrt{-3})$。所有渐近断言都让 $p$ 变化，同时允许 $E$ 和两个三次域变化。对两个相对角的乘积，假设 $3\parallel p+1$。最后一节关于单个野三角色的分母界不需要这个附加条件。

## 一、两个相对角色的原导子

取 $e\in\{1,-1\}$ 使 $e(p+1)/3\equiv1\bmod3$。[原旋转三商的标定](2026-12-07-the-original-cubic-rotation-inside-an-all-support-mordell-isogeny-selmer-group.md) §一给一个确定的 $\Gamma\in\mathbf Q^\times/\mathbf Q^{\times3}$。在该文的 $c(x)=\psi_{x^4}/\psi_1$ 取向中，
$$
 c(\Gamma)=\lambda^{e(p^2-1)/3},\qquad
 [\Gamma]=[4p^e\gamma],\qquad v_p\gamma\equiv v_pJ\bmod3.
$$
裸分拆为 $M(\sqrt[3]J)$。将物理三标相对于旋转标记各取一个方向，给原对角图的两个实际扭
$$
       \theta_+=c(\Gamma J),\qquad \theta_-=c(\Gamma/J).
$$
[两个取向的原点与域](2026-12-07-the-original-relative-cubic-twist-at-small-prime-to-p-conductor.md) 首段和 §四说明各自有对应的原点。替换一个角色为其逆不改变其导子。对充分大 $p$，纯立方已由 R2055 排除；若一个相对角色平凡，R2054 直接排除，故以下用谱定理时两者均可取为非平凡角色。

以下写 $s=v_pJ\bmod3$，并用赋值识别 $\mathbf Q_p^\times/\mathbf Q_p^{\times3}=\mathbf F_3$。这是由于 $p\equiv2\bmod3$，单位均为立方。限制到二次扩张 $M_p$ 在三次类上单射。于是
$$
       [\Gamma]_p=e+s,\qquad [\theta_+]_p=e-s,\qquad
       [\theta_-]_p=e.                                                \tag{1}
$$
故当 $s=0$ 两个相对角均在 $p$ 分歧；当 $s=e$ 唯有正号相对角在 $p$ 平凡；当 $s=-e$ 旋转三角在 $p$ 平凡而两个相对角仍分歧。这里非平者在 $p$ 均为温分歧。下文 $\Gamma_3,J_3$ 的等号都是有理三进立方类的等号。反圆分三次角色在 $M_3/\mathbf Q_3$ 上未歧即平凡，因为二次共轭固定剩余域 Frobenius 又将角色取逆。

令
$$
 Z=\prod_{\substack{q\ge5,\ q\ne p\\ v_qJ>0,\ 3\nmid v_qJ}}q,\qquad
 P=\prod_{\substack{q\ge5,\ q\ne p\\ v_qJ<0,\ 3\nmid v_qJ}}q .
$$
记 $f_\pm$ 为真实环类导子除去 $3,p$ 部分，$f_\pm^\circ$ 再去掉二部。则
$$
                     f_+^\circ f_-^\circ= ZP^2.                     \tag{2}
$$
确实，在 $q\mid Z$ 的好化特殊纤维上 $j=0$。原极小判别式赋值满足 $v_q\Delta\equiv-v_qJ\bmod3$，而特征至少五的势好缺陷为 $12/\gcd(12,v_q\Delta)$。所以原射影惯性有三阶；特征 $q$ 的该纤维上自同构模标量阶至多三。它在 $p$ 模上的射影作用忠实，且 $3\parallel p+1$，故旋转三商在这一组三阶惯性上非平。裸 $J$ 角色亦非平，两者在循环温惯性群上的限制相同或互逆，恰有一个相对角分歧。在 $q\mid P$ 的势乘处，Tate 幺幂不可能进入阶素于 $p$ 的原像，二次扭只改标量，故旋转三角在惯性上平凡，两相对角皆分歧。其余 $q\ge5,\ q\ne p$ 若有 $j=0$ 约化则 $3\mid v_qJ$，同一判别式等式排除三次惯性；非零有限约化的自同构模号无三阶；其余极点也由 Tate 模处理。两条三次角色在这些位置均不分歧。$q\ne3$ 处非平的三次惯性仅有导子指数一，因此 (2) 成立；$f_\pm/f_\pm^\circ$ 分别为 1 或 2。某一角在裂素 $q$ 上惯性平凡时，此处不需其整个分解群平凡。

## 二、同一原点同时施加的窗

不等式 $A\ge p^{c-o(1)}$ 表示对每个 $\epsilon>0$，所有充分大的原 $p$ 都满足 $A>p^{c-\epsilon}$。用到的三项输入分别是 [R2057 的密度一整性](2026-12-07-exact-character-order-trace-and-the-nearly-linear-original-cubic-conductor-window.md)、[R2064 的三处平凡角色全符号平方根窗](2026-12-07-both-root-numbers-in-the-original-relative-cubic-conductor-window.md)、以及[两个野三角色的窗口](2026-12-07-counting-noncommuting-contacts-for-the-two-wild-cubic-conductor-windows.md)。后者对“相对角在三处分歧且在 $p$ 平凡”及“裸角在三和 $p$ 都分歧”成立，对任意分母给指数 $1/3$，对已整的 $J$ 给指数 1。

* 若 $\Gamma_3=J_3=1$，两个相对角的三处均平凡。所以 $f_\pm\ge p^{1/2-o(1)}$，从而 $ZP^2\ge p^{1-o(1)}$。在 R2057 的同一密度一素数集上，若 $J$ 非整，则两个导子分别至少 $p^{1-o(1)}$，故 $ZP^2\ge p^{2-o(1)}$。这里没有 $s$ 的条件。
* 若 $s=e$ 且 $\Gamma_3=J_3\ne1$，负号真实角在三处平凡，正号真实角在三处分歧且在 $p$ 平凡。因此 $ZP^2\ge p^{5/6-o(1)}$。对整 $J$ 得 $Z\ge p^{3/2-o(1)}$；对 R2057 密度一集上的非整 $J$ 得 $ZP^2\ge p^{4/3-o(1)}$。若两非平三进类互逆，两个角在三处的地位交换，但 (1) 的地位没有交换。
* 若 $s=e$ 且 $J$ 为整数，**无条件于三进标记**，总有 $Z\ge p^{1-o(1)}$。若 $J_3\ne1$，裸三角在三和 $p$ 都分歧，裸导子至多 $2Z$。若 $J_3=1,\Gamma_3\ne1$，正号相对角在三处分歧且在 $p$ 平凡，$f_+\le2Z$。若 $J_3=\Gamma_3=1$，用第一项及 $P=1$。此结论不需 $J-1728$ 的奇赋值素支撑上界。对 $p\equiv5\bmod12$，小裸分子支撑的一部分已由 R2040 排除；此处尤其包括 $p\equiv11\bmod12$ 及大的 $J-1728$ 支撑。

上面的第三项亦可将 $s=-e$ 且 $J$ 整纳入，唯需剔出 $J_3=1,\Gamma_3\ne1$ 的行。其余两行分别用裸双分歧、两个相对角的平方根窗。不会把两个在 $p$ 分歧的真角色送入要求 $p$ 平凡的 Steinberg 论证。

## 三、野三窗口外段必须有多大的原分母

现在去掉 $3\parallel p+1$ 的假设。固定 $\eta>0$，考虑前述两个野三窗口中的任意一个真角色，实际去 $3p$ 导子为 $f\le p^{1-\eta}$。令 $L=\log^+|J|$。若此处仍有充分大的原 $p$，则存在正整数 $B$ 使
$$
 \boxed{\qquad b=B^{3p},\qquad p^{1/3}\ll\log B\ll f p^{o(1)},\qquad
          L\ll(\log B)^2,\qquad h(J)\sim 3p\log B.\qquad}             \tag{3}
$$
$o(1)$ 一致于固定的 $\eta$。特别地，若原二挠号 $\delta$ 为偶角色且其导子奇，或为奇角色且其导子偶，令 $D=\operatorname {cond}(\delta)$，$D_0=D/p^{\mathbf1_{p\mid D}}$，则
$$
                          D_0\gg p^2/(\log p)^4.                     \tag{4}
$$
[R1947 的整性定理](../results/R1947-short-integral-hecke-operators-and-near-linear-original-height.md) 对 R330 行恰有上述两个符号，而且在 $D_0\le c p^2/\log^4p$ 时给整性，故与 (3) 矛盾。对其 R1917 行也可直接使用该行的精确符号和去 $p$ 导子。此推论允许原二挠域随点变化。

证明 (3)。各分母素 $q>p+1$ 且 $p\mid v_qb$。既然 $q>f$，裸角或相对角在此未歧；对相对角，原旋转在 Tate 惯性上平凡。因此 $3\mid v_qb$，得到 $b=B^{3p}$。

用[净标签计数](2026-12-07-counting-noncommuting-contacts-for-the-two-wild-cubic-conductor-windows.md)的 $a=3^{c-1}f\le3f$。其坏标签占比是 $aR^2p^{-1+o(1)}$，所用除数界在 $a,R\le p$ 一致。对任意充分小的固定 $\nu>0$（$\nu<\eta/8$），取 $R=\lfloor(p/a)^{1/2}p^{-\nu}\rfloor$，则 $R\gg p^{\eta/2-\nu}$，可取到 $k\gg R/\log p$ 个不同的独立标签。所有标签同时适用于每个分母素，故原两篇的同一个圆分整数的范数界给
$$
 \log b\ll p^2\log p/(Rk)\ll p f\,p^{2\nu}(\log p)^2 .               \tag{5}
$$

为取得反向的高度控制，需要一个不预设 $L\gg p^2$ 的复估计。两篇来源的标量系数 $S(n)$ 都非零，且 $\sum_{n=1}^{p-1}\log^-|S(n)|\ll p\log p$，所有角、仿射频率改变及规范因子均由同一尖选定。我们证明
$$
            L\ll (p^2/k+pR)\log p.                                  \tag{6}
$$
若其反面成立并使绝对常数充分大，则原实际尖的宽至多 $3p$，故 $-\log |t|\gg L/p$。对任一仍未检测且含至少 $k/4$ 个嵌入的共轭封闭好谱集，短整对应满足 $\log(2+\|T\|)\ll(p/k)\log p$。由 $18T(1-u^j)[x-c]=0$、最短周期 $\gg p^{-C}$ 及 $\|\int_c^x\|\ll p^C|t|$，真周期必是零。逐次删去该对应支撑的共轭完整谱，至多剩 $k/4$ 个未检测嵌入。因此至少 $3k/4$ 个不同首新行仍独立。对全部 $p-1$ 个频率的同一范数界说明，$-\log|S(n)|>C p\log p/k$ 的频率至多 $k/4$ 个。选一个其余的独立新行，旧 Gram 行列式至多 $\exp(CR\log p)$ 而新 Gram 行列式为正整数。故有一个此前各系数消失的单位线性组合，其第 $n\le R$ 项模至少 $\exp(-C(R+p/k)\log p)$。积分所除的 $n$ 和归一化的至多次幂均可吸收。原固定半径的 Cauchy 尾界至多给 $\exp(CR)p^C |t|^{n+1}$。由假设首项严格支配尾项，但该组合的整条路径积分已是零，得到 (6)。这些步骤对单 Steinberg 型的 $\kappa$ 和有向尖点型的三投影首槽分别使用各自已证的物理微分。

由 (5)、(6)，对固定 $\eta$ 选 $\nu<\eta/8$ 得 $\log b=o(p^2)$ 与 $L=o(p^2)$。原[三维混合周期](2026-12-07-two-independent-original-periods-and-a-height-lower-bound-for-arbitrary-denominators.md)给 $h(J)\gg p^{4/3}$；同一真正有界次 CM 比较的二维式给 $p\sqrt{1+L}\ll h(J)+\log p+1$。精确恒等式 $h(J)=L+\log b$ 遂给
$$
 p\sqrt{1+L}\ll\log b+\log p+1 ,
$$
因为 $L=o(p^2)$ 时 $L=o(p\sqrt{1+L})$（对 $L$ 有界也成立）。于是 $L\ll(\log b+\log p+1)^2/p^2$。又 $\log b=o(p^2)$，所以 $L=o(\log b)$：若 $\log b$ 仍有界，前式先迫 $h(J)$ 有界，违三维下界；若 $\log b\to\infty$，将二次界除以 $\log b$ 即得。三维下界再给 $\log b\gg p^{4/3}$，结合 $b=B^{3p}$ 和各任意小固定 $\nu$ 的 (5)，即得 (3)。

若另外记 $P_E$ 为同一曲线的全部异常正规化子整层深度乘积，R1838 的实际乘积周期给 $P_E\ll 2^{\omega(P_E)}(1+\omega(P_E)+h(J))$。由 (3)、$2^{\omega(P_E)}=P_E^{o(1)}$ 先得 $P_E=p^{O(1)}$，再得 $P_E/p\le f p^{o(1)}$。当 $f\le p^{1-\eta}$ 时，这个 $p$ 只有第一层，且不存在第二枚至少 $p$ 的异常素数。该推论与 (3) 同允许存在一枚较大的异常素数；要排除原点还须进一步控制原导子或原分母。
