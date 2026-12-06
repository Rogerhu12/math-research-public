# R2045：全部原商域的最高深度总积与同步Tate素数筛

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。**已证明。** 本条把R2041的单一原商域乘积推进到同一曲线的所有原商域总积，保留删除三倍赋值分母素的支撑，常数有效。与R1837相比支撑严格缩小；不对大AB或D8同商宣告绝对异常界。

来源为[完整推导与原引用](../notes/2026-12-07-the-total-original-cartan-depth-product-and-the-simultaneous-tate-prime-sieve.md)（cf82f2e032c1236e24a430f7622d272807a5b3e7）；下文保留完整证明。

沿用[任意单一商域的原三挠迹稿](../notes/2026-12-07-the-original-three-division-trace-for-every-cartan-quotient-and-the-multiplicative-prime-sieve.md)。原 $E/\mathbf Q$ 无 CM，三挠四线的射影像为满 $S_4$（特别包括所有非立方有理 $J=j(E)$ 的异常输入）。设
$$ A=\prod_{\substack{q\ge5\\3\nmid v_qJ}}q,\qquad
 B=\prod_{\substack{q\ge5\\v_q(J-1728)>0\ {\rm odd}}}q,\qquad H=AB. $$
令 $\mathcal P$ 为同一 $E$ 的**所有**异常素数 $\ell>37$，$\epsilon_\ell$ 为各自真实的奇二次 Cartan 商号，$b_\ell$ 为实际最高整正规化深度。开像给 $\mathcal P$ 有限；这里不预设其基数或商域数。则每个固定 $\eta>0$ 有可有效计算、只依 $\eta$ 的常数使
$$                         P^2\ll_\eta H^{1+\eta},\qquad
              P=\prod_{\ell\in\mathcal P}\ell^{b_\ell}.          \tag{1} $$
空积取一。[R1837 §§5–7](../results/R1837-original-Rankin-separation-and-all-Cartan-depth-product.md) 的总积界对全部原像成立，但其支撑还包括**全部**分母素数；此处对全 $S_4$ 只付分母赋值不被三整除的素数，且不使用无效的伴随值下界。没有把每个商号的单独上界直接相乘。

## 1. 小合数的数量

把 $\mathcal X=\langle\epsilon_\ell:\ell\in\mathcal P\rangle$ 作为真实二次角色群，其对偶为多二次 Galois 群 $G_{\mathcal X}$。单商稿 §1 说明每个 $\epsilon_\ell$ 在所有 $q\ge5$ 仅于 $q\mid B$ 可能分歧，且真射影三惯性必双换位。故 $|\mathcal X|\le 2^{\omega(B)+O(1)}$，二、三和实处的剩余选择有限。取原三挠旋转不可约 $\rho$，$U=1\oplus\rho$。每个 $\psi\in\mathcal X$ 有 $Q(U\psi)\ll H^2$：$\psi$ 歧处的双换位在 $U$ 上特征值正负各二，乘 $\psi$ 后不变维数不变；其他 $q\ge5$ 由同一原三挠惯性计算。为控制 $2,3$，每次只需度 $\le48$ 的 $\mathbf Q(\mathbf P E[3])\mathbf Q(\psi)$，不把整个多二次域的度塞入导子。非平凡 $\psi$ 的 $L(z,U\psi)$ 均整，因为 $\psi\rho$ 仍不可约且由一维非平凡角诱导。$\psi=1$ 时正极点残数为 $L(1,\rho)\gg 1/\log(3H)$，有效且仅依原 $S_4$ 域；见[Stark 留数证明](../notes/2026-12-07-the-original-projective-three-torsion-and-the-eisenstein-quotient-support-bound.md)。

置 $S=\{q:q\mid6H\}$，对 $c\in G_{\mathcal X}$ 取任何复共轭的限制。对 $\psi$ 按 $\psi(c)/|\mathcal X|$ 加权，平均删去 $S$ 的 $L^{(S)}(z,U\psi)$。固定非零光滑 $0\le w\le1$ 支于 $(1/2,1)$。取
$$ y=\log(3H),\qquad v=\log(3y),\qquad X=C\,H\exp(C_0 y/v) . $$
这里 $C,C_0$ 为可计算的充分大绝对常数。移至 $\Re z=-1/(100y)$。完整函数方程和固定 Gamma 型给每个 $\psi$ 的 $O(H y^4(1+|\Im z|)^8)$；在这条线上每个删除的 Euler 逆因子至多 $(1+q^{1/(100y)})^4\ll1$，故总删除至多 $\exp(O(y/v))$。所用 $\omega(H)\ll y/v$ 有有效绝对常数，由不同素数之积至少为 $\omega(H)!$ 得。实点一处删因子为正且至少 $\prod_{q\mid6H}(1-1/q)^4\ge\exp(-O(y/v))$。加上群阶，平均主项 $\gg X\exp(-C_1 y/v)$，平均误差 $\ll H\exp(C_2 y/v)$；误差没有额外乘 $|\mathcal X|$。取 $C_0>C_1+C_2+1$，吸收固定小 $H$，得到正的加权和 $\gg X\exp(-C_1' y/v)$。

记 $a_U(m)$ 为 $L(z,U)$ 的 Dirichlet 系数。未删素的各次幂系数扭法乘 $\psi(q)^\nu$。真实正交关系表明仅
$$
 (m,6H)=1,\quad m\in[X/2,X],\quad
 \epsilon_\ell(m)=-1\ \ (\ell\in\mathcal P),\quad a_U(m)\ne0        \tag{2}
$$
可贡献。$\epsilon_\ell(c)=-1$ 来自真实复共轭；若有角色依赖也同时成立。由 $|a_U(m)|\le d_4(m)\le\exp(C_3\log X/\log\log X)$ 可知，(2) 中的整数至少
$$                X\exp(-C_4\log X/\log\log X) .                \tag{3} $$
为核最大阶的有效性，$d_4(m)=\prod_{r^a\parallel m}\binom{a+3}{3}$。对 $r\le(\log X)^{1/2}$ 用每项对数 $O(\log\log X)$；其余用 $\binom{a+3}{3}\le4^a$ 及 $\sum a\le2\log X/\log\log X$ 即得。各常数均独立于原曲线与下节的矩参数。以下对绝对小 $X$ 可直接扩大常数。

## 2. 一个共同合数先给无先验的粗界

对任一 (2) 中的 $m$，若 $q^e\parallel m$ 且 $e$ 奇，则 $U$ 在该 $q$ 的非零 $e$ 次系数迫使原三射影 Frobenius 阶非二。因为对于每个射影对合，$U$ 特征值是 $1,1,-1,-1$，其 Euler 级数 $(1-T^2)^{-2}$ 只有偶项。故真实模三迹非零。$q\nmid6H$ 保证未歧；实际的势好 $E$ 可在同剩余域取真好化模型，整数迹 $a_q$ 计算同一提升；或 $E$ 潜乘而真 Tate 半单化迹为 $\pm(q+1)$。$q$ 不会是任何原异常 $\ell$，因其潜好超奇异时在 $\mathbf F_q$ 上的迹为零，与模三矛盾。

各 $\ell\in\mathcal P$ 至少在 $m$ 的一个**奇指数**素因子 $q$ 上有 $\epsilon_\ell(q)=-1$。最高整 Cartan 外迹给 $\ell^{b_\ell}\mid a_q$ 或 $\ell^{b_\ell}\mid(q+1)$。在同一个 $q$ 所分配的不同 $\ell$ 之幂互素，可以相乘。因此对每个 (2) 中的 $m$，
$$                 P\le 2^{\omega(m)}m\le X^2 .                 \tag{4} $$
这个粗界在矩估计前取得，不使用 (1)。若要让所有商号同时只支付真正 Hasse 尺度，(4) 单独不够：潜乘因子 $q+1$ 的量级为 $q$。

## 3. 同时控制所有潜乘见证

对任意 $m\le X$ 定义
$$ W(m)=\prod_{\substack{\ell^{b_\ell}\parallel P\\
          \exists q\mid m\ \mathrm{prime}:\ q\equiv-1\bmod\ell^{b_\ell}}}
                     \ell^{b_\ell}. $$
在此处故意把所有这类素因子都计入，连势好的 $q$ 也可计入，故这是所有必须用 Tate 读数的层的上界。对每个固定 $M>0$，取 $\theta=M/\log\log X$。当 $X$ 足够大时 $0<\theta\le1/2$。逐个 $\ell^{b_\ell}$ 指定一个含它的 $q+1$ 可知
$$                  W(m)^\theta\le
                 \prod_{q\mid m}\gcd(P,q+1)^\theta.              \tag{5} $$
对非负局部量 $u_q=\gcd(P,q+1)^\theta-1$，展开 $\prod_{q\mid m}(1+u_q)$ 并上和到所有平方自由数，给
$$ \frac1X\sum_{m\le X}W(m)^\theta
       \le\prod_{q\le X}(1+u_q/q)
       \le \exp\!\left(\sum_{q\le X}\frac{u_q}{q}\right).        \tag{6} $$
对 $d\ge2$，有一致的有效上界
$$ \sum_{\substack{q\le X\\q\equiv-1(d)}}\frac1q
             \ll \frac{\log\log(3X)}{\varphi(d)}.                 \tag{7} $$
首段 $q\le2d$ 只需 $q=d-1,2d-1$。在 $[2^j d,2^{j+1}d]$，$j\ge1$，用 [Montgomery–Vaughan, The large sieve, Mathematika 20 (1973), Theorem 2](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)，该段的倒数和 $\ll1/(j\varphi(d))$；求和得式 (7)。

用 $u_q\le\sum_{1<d\mid(P,q+1)}d^\theta$ 展开。由 (4) 和 (7)，
$$
 \sum_{q\le X}u_q/q\ll\log\log(3X)\sum_{d\mid P}d^\theta/\varphi(d)
                         \le(\log\log X)^{C_M}.                  \tag{8}
$$
事实上每个素数 $\ell\mid P$ 的非平凡局部和至多 $C\ell^{\theta-1}$，因 $\theta\le1/2$ 可对全部正幂作几何求和。$\ell\le(\log X)^2$ 时 $\ell^\theta\le e^{2M}$，又 $\sum_{\ell\le(\log X)^2}1/\ell\le\log\log\log X+O(1)$。较大的 $\ell$ 个数至多 $2\log X/\log2$，每个 $\ell^{\theta-1}\le e^{2M}/(\log X)^2$。对 Euler 乘积取对数即得 (8)；$C_M$ 只依固定 $M$，可有效取。

于是对固定 $\delta>0$，
$$
 \#\{m\le X:W(m)>X^\delta\}
 \le X\exp\!\left(-\delta M\frac{\log X}{\log\log X}
                         +(\log\log X)^{C_M}\right).
$$
先选 $\delta M>C_4+2$，再令 $X$ 充分大，固定幂 $(\log\log X)^{C_M}=o(\log X/\log\log X)$。与 (3) 比较，(2) 中确有同一个 $m$ 使 $W(m)\le X^\delta$。对其中每个未计入 $W(m)$ 的 $\ell$，前节的负号奇指数素因子必为势好，因为潜乘必有 $\ell^{b_\ell}\mid q+1$。将这些两两互素的素数幂按所选 $q$ 相乘，得到
$$                       P/W(m)\le 2^{\omega(m)}\sqrt m .
$$
$\omega(m)=O(\log X/\log\log X)$，故 $P\le X^{1/2+\delta+o(1)}$。$X=H^{1+o(1)}$，给定 $\eta$ 后取足够小的固定 $\delta$ 即证 (1)。足够大阈值及有界剩余的常数可由上述显式不等式与 (4) 有效控制。这里没有按单个 $p$ 重复使用不同的原曲线或 Markov 整数。

对有理立方的真 $D_8$ 共商支，非平凡角色扭可能有额外极点，三投射对合的正检测也失效；本文不在该支主张 (1)。当 $H$ 任意大时 (1) 仍不等于绝对的 Serre 一致界。