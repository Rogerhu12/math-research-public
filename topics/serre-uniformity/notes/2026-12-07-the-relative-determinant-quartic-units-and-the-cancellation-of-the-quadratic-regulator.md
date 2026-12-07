# 原行列式四次域的相对单位与近二次高度

给非 CM 原曲线 $E/\mathbf Q$、异常素数 $p>37$、整数 $J=j(E)$，设 $p\equiv1\bmod4$。置 $\varepsilon$ 为实际 Cartan 商二次号、$\chi$ 为模 $p$ 本原四次角色，令 $\theta=\chi$ 若 $p\equiv1\bmod8$、$\theta=\chi\varepsilon$ 若 $p\equiv5\bmod8$。令 $F$ 为 $\theta$ 切出的实循环四次域、$L=\mathbf Q(\sqrt p)$，取 $f=\operatorname{cond}\theta$、$\mathfrak h=h_F/h_L$。令 $R^-$ 为 $F/L$ 范数一普通单位在二维对数空间的余体积（固定欧氏测度）。则有绝对有效估计
$$
 1+h(J)\ll p(1+R^-)\log(2p)\log(2 f)
 \ll p\log(2p)\log(2f)\left(1+
                 {f\log^2(2f)\over\mathfrak h}\right).                    \tag{1}
$$
$p\equiv1\bmod8$ 时 $f=p$，覆盖全部原 $K$，而且 $\mathfrak h$ 是整数。于是原同一曲线的正规化子最高整深度满足 $\sum_{\ell\ge p}b_\ell\le2$（充分大 $p$）。若 $p$ 自深至少二或另有同一曲线的异常素数 $\ell\ge p$，则 $\mathfrak h\ll\log^4(2p)$；$h_K=1$ 时单个首层也迫此条件。$p\equiv5\bmod8$ 时实际 $f=p|\mathrm{disc}(K)|$，对固定 $K$ 仍有近二次上界。该处导子不能对变化的 $K$ 省去。

## 四个真实色与尖常数

用[三色稿](2026-12-07-the-determinant-cubic-units-and-a-near-quadratic-height-for-every-original-quotient.md)的原 $E[p]$ 标架、各向异性范数 $Q$ 与实际 Siegel 积。对 $i$ 模四令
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

## 同时消一个基本单位和尖阶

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

## 相对类数及深度

$\mathcal O_F^\times$ 对相对范数一格与 $\mathcal O_L^\times$ 生成的子群的指数绝对有界：范数的像含 $\mathcal O_L^{\times2}$。在对数空间两个子格分别为 $\sigma^2$ 的负与正空间，彼此正交，故 $R^-\asymp R_F/R_L$。$F/L$ 在 $p$ 分歧，和 $L$ 的普通 Hilbert 类域只交于 $L$，由 Chebotarev 每个 $L$ 理想类含一个在 $F$ 完全分裂的素理想，故类群范数满射。导子判别式公式给 $D_F=p f^2$。两个班数公式相除，并用 $|L(1,\theta)|\ll\log(2 f)$，得到
$$
 \mathfrak h R^-\ll f\log^2(2f).
$$
所以 $\log(2+R^-)\ll\log(2f)$。解上一 $T$ 不等式即得(1)，用 $h(J)=T+O(1)$ 于尖区。$p\equiv1\bmod8$ 时，(1)与[R1838](../results/R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md)的真多素深度乘积界以及[R2061](../results/R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md)给开头各结论。一般变化的 $f$ 不从本证取得绝对上界。