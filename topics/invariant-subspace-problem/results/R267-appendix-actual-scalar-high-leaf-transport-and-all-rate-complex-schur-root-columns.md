# R267 附录：高叶第一次缺位的真实标量运输与全部常数速率的复 Schur 根列发散

日期：2026-11-29（Asia/Taipei）。作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：完整纯证明。** 本文把已刊 Catalan 有限恢复式运输到同一个原标量函数的一项 Taylor 系数，再经原物理柱和完整 carry 截断返回同一根列。所有重复叶、低位拆分和根级数阶数同时计入误差，没有以自由高叶参数替换标量次数。先给明确有限条件，继而与已刊小常数定理接合：固定原尾、$m\le(3-\epsilon)q$ 时，对所有常数项速率及所有保持真空的复 Schur 阻尼，原根列均发散。这仅关闭所述真实平方近似族，不证明原算子没有其他闭根，也不完成普通 ISP。

## 1. 同一个原行、根芽与多项式

固定原 Haar 尾 $C=A^{(m_0)}$。采用 [R9](R9-radial-odometer-and-nilpotent-approximants.md) 和 [R13](R13-all-normalized-powers-and-binary-cluster-set.md) 的原权：
$$
a_j=\alpha_{m_0+j},\qquad
\beta_n=\prod_{i=1}^n a_{v_2(i)},\qquad
\beta_0=1,\qquad \|C^n\|=\beta_n.
$$
取
$$
m\ge1,\quad q\ge4,\quad J=m+q-1,\quad
\alpha=\frac2{q+2},\quad
v=2r+1<2^m,\quad e=2^m-v,
$$
$$
0<\delta\le\frac12,\qquad
t=\log(1/\delta),\qquad b=1-\delta,\qquad a=\delta/\beta_v.
\tag{1}
$$
原行及正常数处的根芽为
$$
\mathfrak F(z)=\alpha\sum_{j=m}^J\frac{z^{2^j}}{\beta_{2^j}},
\qquad F=\mathfrak F(C),\qquad
Y=C^{r+1}(aI+bC^{-v}F)^{1/2}.
\tag{2}
$$
这里 $C^{-v}F$ 始终是明确的正指数多项式。$C$ 拟幂零，故 (2) 是实际全域有界算子；不预设其范数一致有界。

令 $p$ 为首一复多项式，次数 $d\ge0$，全部零点的模不超过 $1/2$。记
$$
f(z)=p(\mathfrak F(z))\,z^{r+1}
\bigl(a+bz^{-v}\mathfrak F(z)\bigr)^{1/2}
=\sum_{k\ge0}f_kz^k.
\tag{3}
$$
它在 $0$ 附近全纯，且 $f(C)=p(F)Y$。若 $p(z)=\sum_{\ell=0}^dp_\ell z^\ell$，则
$$
\sum_{\ell=0}^d|p_\ell|\le(3/2)^d.
\tag{4}
$$
本文允许这些复系数抵消、所有零点碰撞，以及非零零点任意快地贴近 $0$。

## 2. 原归一幂的实际权价格

置
$$
w_j=-\log\beta_{2^j},\qquad W_0=16^{m_0}.
$$
由原权的确切公式
$$
d_n:=-\log\alpha_n
=\frac{280}{3}16^n-90\,8^n+300\,2^n-\frac{850}{3},
\qquad d_0=20,
$$
得到
$$
770\,16^n\le d_{n+1}-d_n
=1400\,16^n-630\,8^n+300\,2^n
\le1400\,16^n.
\tag{5}
$$
特别 $a_j$ 递减，且
$$
16^n\le d_n\le100\,16^n\quad(n\ge0),
\qquad d_n\ge80\,16^n\quad(n\ge3).
$$
上界由 $d_0=20$ 和 (5) 归纳；最后一式可直接将确切公式除以 $16^n$，使用 $90/2^n\le90/8$ 及 $850/(3\cdot16^n)<1$。

原二进位计数给
$$
w_{j+1}=2w_j+d_{m_0+j+1}-d_{m_0+j}.
$$
因而
$$
\boxed{w_j\le100\,W_0\,16^j\quad(j\ge0),}
\qquad
\boxed{w_j\ge80\,W_0\,16^j\quad(m_0+j\ge3).}
\tag{6}
$$
第二式使用 $\beta_{2^j}$ 的最后一个因子 $a_j$。这些是实际 $\beta$ 的费用，已经包含全部 carry。

## 3. 有限门的参数与低头系数

设
$$
h=2d+2,\quad q\ge h+1,\quad
j_*=J-h+1=m+q-h,\quad j_0=j_*-1,
$$
$$
W=W_0\,16^{j_*},\qquad
s_0=vd+r+1.
\tag{7}
$$
保留同一个原行归一化，定义
$$
F_{\rm lo}(z)=\alpha\sum_{j=m}^{j_0}\frac{z^{2^j}}{\beta_{2^j}},
\quad A(z)=a+bz^{-v}F_{\rm lo}(z),
$$
$$
p(F_{\rm lo}(z)+\xi z^v)\,z^{r+1}(A(z)+b\xi)^{1/2}
=\sum_{n\ge0}X_n(z)\xi^n.
\tag{8}
$$
所有 $X_n(z)$ 都是 $z=0$ 附近的实际解析函数。

[已刊 Catalan 同源恢复](R267-appendix-catalan-finite-window-same-polynomial-recovery-and-actual-high-leaf-sources.md) 的有限恒等式为
$$
z^{vd}z^{r+1}\sqrt{A(z)}
=\sum_{n=d+2}^{h}\kappa_nX_n(z)
\frac{A(z)^{n-d}}{b^{n-d}},
\qquad
\sum_n|\kappa_n|\le K_d,
\tag{9}
$$
$$
K_d=(d+1)\max(1,d)^{d/2}2^{(d+1)(2d+3)}.
$$
该式来自一次移位 Catalan Hankel 行列式恰为 $1$；右端只有 $A$ 的 $2,\ldots,d+2$ 次正幂。

定义仅涉及低标量次数的有限数
$$
B=\beta_v^{-1}
+\alpha\!\sum_{\substack{m\le j\le j_0\\2^j-v\le s_0}}
\beta_{2^j}^{-1}\ge1.
\tag{10}
$$
由于 $a/b\le\beta_v^{-1}$，$A/b$ 的非负系数在次数 $0,\ldots,s_0$ 的总和不超过 $B$。因此 $(A/b)^k$ 在这个次数区间的系数总和不超过 $B^k$。

取 (9) 的第 $s_0$ 次系数。左边恰为 $\sqrt a$。所以存在同一个
$$
d+2\le n\le h,\qquad r+1\le s\le s_0,
$$
使
$$
\boxed{|[z^s]X_n(z)|\ge
\frac{\sqrt a}{K_dB^{d+2}}.}
\tag{11}
$$
这里没有多出 $s_0$ 个系数的费用：对每一个乘子使用的是其非负系数总和。$X_n$ 的最低次数至少为 $r+1$，故所选非零系数满足所列下界。

以下有限条件将支付从 (11) 到完整标量函数 (3) 的运输：
$$
\boxed{m_0+j_*\ge3,\qquad 2^{j_*}>hv,}
\tag{12}
$$
$$
\boxed{\frac{w_m}{e}\le25\,W_0\,8^{j_*}.}
\tag{13}
$$
再置
$$
Q=\left\lfloor\frac{2^{J+1}}e\right\rfloor,
$$
$$
\begin{aligned}
\mathcal E={}&Q(t+\log2)+\log(Q+1)+d\log(3/2)\\
&+\log(2K_d)+(d+2)\log B+h\log(1/\alpha).
\end{aligned}
$$
第三个有限条件是
$$
\boxed{\mathcal E\le30W.}
\tag{14}
$$
所有量都来自同一个原 $p,F,\delta,v$。

## 4. 同一个标量系数：canonical 项与第一次缺位

对 (11) 选出的 $n,s$，令
$$
S_n=\{J-n+1,\ldots,J\},\qquad
b_n=\sum_{j\in S_n}2^j=2^{J+1}-2^{J-n+1},
\qquad K=b_n-nv+s.
\tag{15}
$$
将 (3) 作为原标量级数展开：
$$
f(z)=\sqrt a\,z^{r+1}
\sum_{\ell=0}^dp_\ell\mathfrak F(z)^\ell
\sum_{k\ge0}\binom{1/2}{k}(b/a)^k
z^{-vk}\mathfrak F(z)^k.
\tag{16}
$$
一个来自第二个和的叶 $j$ 贡献次数 $2^j-v$；来自 $p$ 的叶贡献次数 $2^j$。每片叶的次数至少为 $e>0$。因此任何固定标量次数只有有限项，(16) 的下述分组在实际解析芽中合法。

把每个 $S_n$ 中的高叶恰用一次，其他叶全部取自 $m,\ldots,j_0$ 的项称为 canonical 项。由 (8) 的同一替换，和已刊完整归一化的高叶公式，这部分对 $f_K$ 的贡献精确等于
$$
\mathcal C_{n,s}
=\frac{n!\alpha^n}{\beta_{b_n}}\,[z^s]X_n(z).
\tag{17}
$$
其中 $\beta_{b_n}=\prod_{j\in S_n}\beta_{2^j}$ 是原无进位恒等式。(17) 的 $\alpha^n$ 不省略，也没有改变原物理点。

现在证明任何其他叶组合都损失至少 $30W$ 的原权价格。因 $s-(r+1)\le vd$，
$$
K-(r+1)\le b_n-(n-d)v<2^{J+1}.
\tag{18}
$$

若一个组合包含每片 $S_n$ 叶各一次，则这些叶的最小总次数为 $b_n-nv$。任何额外的高叶 $i\ge j_*$，其次数至少为 $2^{j_*}-v>vd$，由 (12) 已超出剩余预算。因此这样的组合只能是 canonical 项。

对于非canonical 组合，从 $J$ 往下检查 $S_n$。在第一次不同的位 $j$ 之前，较高的 $u=J-j$ 个所选叶都各出现一次。该位不可能出现两次或更多：较高叶加两片 $j$ 叶的最小次数为
$$
2^{J+1}-(u+2)v.
$$
它超过 (18) 的上界，因为两者之差至少为
$$
2^{J-n+1}-(d+1)v>0.
$$
故第一次不同必是缺少该叶，即该位的实际重数为 $0$。

去掉较高的 $u$ 片叶后，剩余总次数至多
$$
2^{j+1}-2^{J-n+1}-(n-d-u)v<2^{j+1}.
\tag{19}
$$
最后严格不等式来自 $n-d-u\ge1-d$ 和
$2^{J-n+1}\ge2^{j_*}>hv>(d-1)v$。这也处理了 $u$ 很大时 $n-d-u$ 可能为负的情形。

所有剩余叶都在 $i<j$。对 $i\ge m+1$，由 (6)
$$
\frac{w_i}{2^i-v}
\le200\,W_0\,8^i
\le25\,W_0\,8^j.
$$
对 $i=m$，相同界由 (13) 及 $j\ge j_*$ 支付。因此 (19) 给剩余叶的总价格严格小于 $50\,W_0\,16^j$。canonical 项在这个位至少拥有 $w_j\ge80\,W_0\,16^j$；其余尚未匹配的 canonical 叶价格也非负。较高已经匹配的叶价格完全相同，故每个非canonical 单词满足
$$
\boxed{\sum_i c_iw_i
\le \log(\beta_{b_n}^{-1})-30W.}
\tag{20}
$$
这一步允许全部重复叶和全部低位拆分。它不是只控制一次把 $2^j$ 拆成两个 $2^{j-1}$ 的局部操作。

## 5. 所有根级数阶数的统一误差及原物理增益

对 (18) 的每一个实际项，叶数 $k+\ell\le Q$。在固定 $k,\ell$ 下，有序叶系数的总量不超过
$$
(\alpha q)^{k+\ell}\le2^Q.
$$
又 $|\binom{1/2}{k}|\le1$、$b\le1$、$a\ge\delta$。对所有 $k$ 求和、对 $p$ 使用 (4)，结合 (20)，得到完整非canonical 余项
$$
\boxed{
|f_K-\mathcal C_{n,s}|
\le
\sqrt a\,\beta_{b_n}^{-1}e^{-30W}
(Q+1)(3/2)^d e^{Q(t+\log2)}.}
\tag{21}
$$
根级数在算子上虽有无限多项，固定真实标量次数的所有阶数已经由 $Q$ 一次性支付；未遗漏因 $\delta$ 很小而增强的高阶项。

由 (11)、$n!\ge1$、$\alpha^n\ge\alpha^h$ 及 (14)，(21) 不超过 (17) 下界的一半。因此
$$
|f_K|\ge
\frac{\alpha^h\sqrt a}
{2K_dB^{d+2}\beta_{b_n}}.
\tag{22}
$$

令 $u=nv-s$。由所选范围，
$$
1\le3r+1\le u\le hv<2^{j_*}\le2^{J-n+1}.
$$
$b_n$ 的最低非零二进位恰为 $J-n+1$。原最后 $u$ 个权的反转于是精确给
$$
\frac{\beta_{b_n-u}}{\beta_{b_n}}
=\frac1{a_{J-n+1}\beta_{u-1}}
\ge\frac1{a_{j_*}}.
\tag{23}
$$
所以 $0\le K<2^{J+1}$，且真正的物理系数满足
$$
|f_K|\beta_K
\ge
\frac{\alpha^h\sqrt a}
{2K_dB^{d+2}a_{j_*}}
\ge e^{50W}.
\tag{24}
$$
最后一步逐项核算如下。记
$P=\log(2K_d)+(d+2)\log B+h\log(1/\alpha)$。
由 $-\log a_{j_*}\ge80W$、$\log a\ge-t$ 及 (14)，
$$
\log\frac{\alpha^h\sqrt a}
{2K_dB^{d+2}a_{j_*}}
\ge80W-\frac t2-P
\ge50W+(Q-\tfrac12)t\ge50W.
$$
(23) 保留了目标系数之前的真实借位权；没有先把对角相似当作酉变换。

## 6. 同一解析圆周与全部无限尾：固定选 $L=J+4$

为了从 (24) 回到原 $f(C)\Omega$，定义
$$
\tau=
\max_{m\le j\le J}
\frac{t+\log8+\log(\beta_v/\beta_{2^j})}{2^j-v},
\qquad \sigma=e^{-\tau}.
\tag{25}
$$
则
$$
\sigma^{-v}\mathfrak F(\sigma)
\le\frac{\alpha q\delta}{8\beta_v}\le a/4.
$$
这在整个闭圆盘上支付同一个正常数平方根芽，且
$$
M_\sigma:=\max_{|z|=\sigma}|f(z)|
\le2\max(1,a)^{d+1},\qquad
\log M_\sigma\le\log2+(d+1)\log B.
\tag{26}
$$
$C$ 拟幂零，因此即使 $\sigma$ 极小，这仍是原 $f(C)$ 的合法函数演算圆周。

这里的费用也由有限门 (12)–(14) 支付。因为
$Q\ge2^J/e$，有 $t/e\le30W/2^J\le30W_0\,8^J$。再用 (13) 和 §4 中的各叶价格比，
$$
\boxed{\tau\le233\,W_0\,8^J.}
\tag{27}
$$
其中 $200$ 支付 $i\ge m+1$，$25$ 的首叶界已被它覆盖，另 $30$ 和 $3$ 分别支付 $t/e$ 与 $\log8/e$。

对每个 $k\ge1$，原 $\beta_k$ 含有某个 $2^j\le k<2^{j+1}$ 的权 $a_j$，故
$$
\beta_k\le\exp(-W_0k^4/16).
$$
Young 不等式及 $\sum_{k\ge0}e^{-k^4/32}<6$ 给
$$
R(\sigma):=\sum_{k\ge0}\beta_k\sigma^{-k}
\le6\exp(2W_0^{-1/3}\tau^{4/3}).
\tag{28}
$$

使用 [原列恢复及完整截断费用 §5](R267-appendix-actual-dyadic-residue-tail-column-recovery-and-analytic-cutoff-cost.md)。取
$$
L=J+4,\qquad D=2^L,\qquad V=W_0\,16^J.
$$
原截断 $C_L$ 只删除最后真实回绕边，所付全空间误差为
$$
E_L=a_LM_\sigma\sigma^{-1}R(\sigma)^2.
$$
(26)、(14) 给 $\log(36M_\sigma)\le35V$；(27) 给 $\tau\le233V$，且 $233^{4/3}<2048$。所以
$$
\begin{aligned}
\log E_L
&\le-16^4V+\log(36M_\sigma)+\tau
+4W_0^{-1/3}\tau^{4/3}\\
&\le-(65536-35-233-8192)V\\
&\le-50000V.
\end{aligned}
\tag{29}
$$
这里 $W_0^{-1/3}(W_0\,8^J)^{4/3}=W_0\,16^J$；尾指标 $m_0$ 没有丢失。

因 (24) 的 $K<D$，同一原物理柱恢复得到完整有限结论
$$
\boxed{
\|p(F)Y\Omega\|
\ge
2^{-3(J+4)/2}\exp(50\,16^{m_0+j_*})
-\exp(-50000\,16^{m_0+J}).
}
\tag{30}
$$
(30) 以 (12)、(13)、(14) 为全部额外有限条件。它不是有限头列下界；原无穷尾的算子范数误差已经在 (29) 支付。

## 7. 同一 Schur 阻尼：不留下未付的 unit 费用

设 $g\not\equiv0$ 为 Schur 函数，$p$ 为其全部 $|\alpha|\le1/2$ 零点构成的首一多项式，$g=pu$。按 [实际 Poisson 比较](R267-appendix-actual-schur-poisson-kernel-comparison-and-zero-mass-budget.md) 记零点及零自由质量为 $\mathcal M(g)$。

[混合头尾截断的全空间逆费用 §§4–5](R267-appendix-hybrid-head-tail-truncation-and-linear-log-inverse-cost.md) 给同一个原 $F$ 上
$$
\|u(F)^{-1}\|\le4^H e^{8\mathcal M(g)},
\qquad
H=2^\ell+q-\ell\le2q,\quad
\ell=\lceil\log_{16}(q+2)\rceil.
$$
所有因子实际交换。因此在上述有限条件下，
$$
\boxed{
\|g(F)Y\Omega\|
\ge4^{-H}e^{-8\mathcal M(g)}
\left[
2^{-3(J+4)/2}e^{50W}-e^{-50000V}
\right].
}
\tag{31}
$$
复 Schur unit 的费用与实际根来源相同；没有只用局部标量逆界代替算子逆。

## 8. 全部 $\delta$ 速率的移动结论

**定理。** 固定 $m_0\ge0$ 和 $\epsilon\in(0,3)$。沿原行族令
$$
q_n\to\infty,\qquad
1\le m_n\le(3-\epsilon)q_n,\qquad
v_n=2r_n+1<2^{m_n}.
$$
取任意 $0<\delta_n\le1/2$；不限制它趋零的速度。设 $g_n$ 是可随全部参数和来源改变的 Schur 函数，且
$$
g_n(F_n)\Omega\longrightarrow\Omega.
\tag{32}
$$
则
$$
\boxed{\|g_n(F_n)Y_n\Omega\|\longrightarrow\infty.}
\tag{33}
$$
在原平方近似应用中可同时保留 $m_n\to\infty$、$\delta_n\to0$，于是仍是同一个 $Y_n^2=CZ_n\to C$ 强*的族。(33) 不把平方收敛当成根列下界的理由。

**证明。** 下标暂略。由实际 Poisson 定理，(32) 给
$$
d=o(\sqrt q),\qquad \mathcal M(g)=o(\sqrt q),\qquad
h=2d+2=o(\sqrt q).
\tag{34}
$$
所以 (12) 最终成立。由 (6)，
$$
\frac{w_m/e}{25W_0\,8^{j_*}}
\le\frac4e\,2^{m-3q+3h}\longrightarrow0.
\tag{35}
$$
故 (13) 也最终成立。

令
$$
N=1+2^m(2d+1),
$$
$$
B_q=
q+W_0(d+1)N^4
+(d+1)\log(q+d+2)+m_0+m,
\qquad x=t/e.
\tag{36}
$$
先考虑满足
$$
x\ge q\,[B_q+\log(t+2)]
\tag{37}
$$
的指标。它们上面
$$
\frac{t}{e\,[B_q+\log(t+2)]}\ge q\longrightarrow\infty.
$$
因此已刊混合逆费用稿 §6 的小常数定理直接给 (33)。这一步使用其完整 $\delta_*$、原 $\beta_N$、真实 cut 和 unit 费用，不另取固定参数极限。

对其余指标，有
$$
x<q[B_q+\log(ex+2)]
\le q[B_q+\log(e+2)+\log(x+1)].
$$
这是一个纯实数不等式。置
$A=B_q+\log(e+2)$、$K_0=A+\log(8q)+1$。
函数 $x/q-\log(x+1)$ 在 $x\ge q$ 递增，并在 $x=4qK_0$ 时严格大于 $A$。又 $e<2^m$、$q\ge4$、$B_q\ge q+m$ 给 $K_0\le4B_q$。故
$$
\boxed{x<16qB_q.}
\tag{38}
$$

(10) 中每个叶满足 $2^j\le s_0+v\le2^m(d+2)$。由 (6) 和 $\alpha q\le2$，
$$
\log B\le100\,16^{m_0+m}(d+2)^4+\log3.
\tag{39}
$$
此外 $\log K_d=O(d^2+d\log(d+1))$，且由 (36)、$N\le2^{m+1}(d+1)$，
$$
B_q\le16\,16^{m_0+m}(d+1)^5
+q+(d+1)\log(q+d+2)+m_0+m.
\tag{40}
$$
固定 $m_0$、使用 $m\le3q$ 和 (34)，(40) 至多是
$16^{m_0+m}$ 乘以 $q$ 的一个固定次多项式。

由 $Q\le2^{J+1}/e$ 和 (38)，
$$
\frac{Qt}{W}
\le
\frac{16q\,2^{J+1}B_q}{16^{m_0+m+q-h}}
\le \operatorname{poly}(q)\,2^{m-3q+4h}
\longrightarrow0.
\tag{41}
$$
这里最后一式只用 $m-3q\le-\epsilon q$ 和 $h=o(\sqrt q)$。同样，$Q/W\to0$；由 (39) 得
$$
\frac{(d+2)\log B}{W}\to0.
$$
$\log(Q+1)$、$d\log(3/2)$、$\log(2K_d)$ 与
$h\log(1/\alpha)$ 除以 $W$ 也都趋零。因此
$$
\mathcal E/W\longrightarrow0
$$
在 (38) 的全部指标上成立，最终付清 (14)。

所以这些指标可用 (31)。其中 $W=16^{m_0+m+q-h}$ 指数增大，而
$J=O(q)$、$H\le2q$、$\mathcal M=o(\sqrt q)$，故右端趋于无穷。与 (37) 指标上的已付小常数结论合并，得到全序列 (33)。证毕。

## 9. 所关闭的输入与保留的原问题

本结果对同一个原正行 $F_{m,q}$ 的根来源，允许任意低复零点、任意碰撞、任意贴零速度和任意保持 $\Omega$ 的 Schur 阻尼。新的部分是原标量运输与全部常数速率的接合：高叶恢复、所有实际拆分、物理借位、原解析圆周和无穷尾费用均属于同一来源。

这里保留了 $m\le(3-\epsilon)q$ 的明确范围。它来自最低叶每单位次数的真实费用 (13)，以及 (41) 的指数预算；本文没有将其删掉。也没有扩展到不同的复平方因子、非 Schur 的无界阻尼、任意平坦分母或任意闭稳定根。普通 ISP 及原全局闭根存在接口仍未完成，后继须在尚未关闭的真实来源上继续。
