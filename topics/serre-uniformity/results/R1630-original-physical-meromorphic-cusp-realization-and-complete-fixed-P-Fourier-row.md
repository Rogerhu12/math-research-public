# R1630：原纯格的真实亚纯 cusp 实现与完整 fixed-P 周期的同源 Fourier 行

2026-12-01。Astra-serre-24b8836b-20261126；global_route，主代理独立审核。全文纸证。

**已证明。** R1622 的一维多项式商并不是原 fixed-P 总泛函。本篇在同一物理族上构造整个实际 $P/p^2P$ 的全局 **meromorphic cusp** 实现：它在全部 cusp 消失，在三个支持 CM 点全纯，而在内部 SS 仅允许真实的 $p$ 倍简单极。其 Hecke 作用、同尖 $a_1/a_N$ 相位和原 $12p$ 有界检测全部来自同一几何对应。

将 R1224 的完整原点对数 $v_{\mathcal H}$ 放入这个实现后，其 $N$ 次 Fourier 系数准确为 R1608 的完整 analytic/static 周期在同一实际 Hecke 输入上的值。原 Abel 向量的所有系数也经同一图读取。这不是先按抽象 $a_1$ 对偶任选一个模形式。

然而原 SS 极不能删除。实际像与同权全纯 cusp 格的交准确为其 $p$ 倍；原 $v_{\mathcal H}$ 本原，故其周期对象确有非零的 $p$ 倍 SS 极。本文不使用全纯 Sturm 消去这些极，也不从整个 Hecke 检测推原 even-whole 或 $I/pI$ 的最后非包含。

## 1. 原对象及一个不重新归一的物理映射

仍令
$$
p=12g-1=6n+5>37,\quad m=(p-1)/2,\quad k=n+1,\quad
r=1-b^3,\quad A=bQ(b^3).
$$
字面物理 Hasse 及其固定因子为
$$
H=[x^{p-1}](x^3+3brx+r(1-2b^3))^m=r^k\mathcal A,
\qquad \bar{\mathcal A}=A .
\tag{1630.1}
$$
不把 H 的尖点常数整地改成一。原实际 ordinary trace 为
$$
\nu_{\rm ord}:P/p^2P\hookrightarrow R_2,\qquad
\nu_{\rm ord}(\Omega)=\widetilde S+pS_1,\qquad
S=\mathcal S(\bar\Omega)\in V,
$$
$$
V=b\mathbf k[B]_{\le n}\oplus
\mathscr D(b^2\mathbf k[B]_{\le n-1}),\quad
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b,\quad B=b^3 .
\tag{1630.2}
$$
所有首 $p$ 系数沿 R1560 的同一实际参考计算。

用 R1622 的真正 weight-$p+3$ section 定义
$$
\boxed{\quad
\Theta_{\rm phys}(\Omega)
=H\,\operatorname{Cent}(\nu_{\rm ord}\Omega),\qquad
(\Theta_{\rm phys}\Omega)_b
=12r^{2k+1}\mathcal A\,\nu_{\rm ord}\Omega .
\quad}
\tag{1630.3}
$$
这是 weight
$$
w_2=2p+2.
$$
与 R1542 原 $\widehat F$ 的关系准确为
$\Theta_{\rm phys}=(6/c_0)\widehat F$；这里选择显示的 12，不再作首系数一的归一。

在真实 good family
$$
b^3+z^3=1,\qquad
E_F:Y^2=X^3+3bzX+z^3-b^3
$$
上，原短框变化 $\omega_b=\rho^{-1}\omega_F,\ \rho^2=z$ 和
$H_F=z\mathcal A$ 给整个整交叠上的式子
$$
\boxed{\quad
(\Theta_{\rm phys}\Omega)_F
=H_F\,12z^2\nu_{\rm ord}\Omega
=12r\mathcal A\,\nu_{\rm ord}\Omega .
\quad}
\tag{1630.4}
$$
幂的核对是 $3(2k+1)-(p+1)=3$。第二式不把这个实际 good cover 称作整个 $X(6)$；完整 fine cover 和所有原返回仍沿 R1486 同步拉回。

## 2. 全部边界及真正的全局模 $p^2$ 截面

先在原选定的几何连通 fine full-six 配对组件上工作。记 Hodge 线为
$\mathcal L$，cusp divisor 为 C。字面 H 在该 fine 曲线给有效 Cartier divisor
$D_H$。其模 $p$ 是全部简单 SS 零，cusp 处为单位；故沿每个 SS 的 Hensel 图，
$D_H$ 是平坦的横截面。其它标记组件按原实际作用运输，不增加独立的局部选择。

R1546、R1555 给 $\nu_{\rm ord}\Omega$ 的完整 first-$p$ 界：
内部 $A=0$ 至多二阶极，三个 $r=0$ 至多一阶极，无穷多项式阶至多 $m-1$，余真 raw/node 尾已在原窗口外。由此：

- 在内部 SS，$\mathcal A$ 的零为一阶，所以 (1630.3) 只余 $p$ 倍简单极。
- 在三个 CM 点，必须先用 (1630.4)。$\operatorname{Cent}_F$ 的可能 first-$p$ 极为 $z^{-1}$，真实 $H_F$ 有一阶零，乘积全纯。等价地 $r\nu_{\rm ord}\Omega$ 在 $b-\xi$ 正则。此处不在退化 b-frame 上误数极阶。
- cusp 处 H 为整单位；原 Cent 的全部真实 cusp 界仍使 (1630.3) 至少一阶零。实际 $q_6$ 与 $1/b$ 是同一未分歧分支；不额外乘六。

因此 (1630.3) 确定义一个全局截面，而不仅是 ordinary 函数：
$$
\Theta_{\rm phys}(\Omega)\in
H^0\!\left(\mathcal X_6,
 \mathcal L^{2p+2}(D_H)(-C)\right)\otimes W/p^2 .
\tag{1630.5}
$$
其约化全纯且 cuspidal。记右边中约化全纯的子模为
$\mathcal M_{2p+2}^{[1]}$，再取原 graph/new 角色。它的允许极只在 $p$ 位出现。

这里除 $p$ 与选择 SS 横截面的相容性可直接核：对于剩余相同的两个 lift
$x$ 和 $x+p a$，
$$
\frac p{x+pa}=\frac px\pmod {p^2}
$$
在共同局部化中成立。因此用同一个字面 $D_H$ 记录 $p$ 倍简单极合法。
这不容许把原 $\mathcal B_s(0)$、$H(\mathcal B_s(0))/p$ 或 first-$p$ 源改为零。

所用全局 line bundle 模是 $p$-flat。也可由 fine genus one 上
$\deg\mathcal L=6,\ \deg C=12,\ \deg D_H=6(p-1)$ 核其次数为 $18p-6>0$，
所以 $H^1=0$ 且此处 base change 成立。原阶素于 $p$ 的平均保持这些结论。
这给 (1630.5) 中真正的模 $p^2$ 截面，不是从任意形式 cusp lift 反推全局性。

## 3. 真实 Hecke 恒等式及固定 cusp 相位

对原 degree-$N$ good 对应的每条真实同源分支，保源靶、全部六标记、
Weil 运输、原 odd return；写
$$
h^*\omega_t=\lambda_h\omega_s,\qquad
\chi_N=[N]^{m+1},\qquad
R_h=\lambda_h^{p-1}H_t/H_s .
$$
R1622 的字面核为
$$
G_h=\frac{\lambda_h^{p+3}}{N\chi_N}
       \left(\frac{r_t}{r_s}\right)^{k+1},\qquad
K_h^{\rm act}=G_hR_h .
$$
将 (1630.3) 的源靶 frame 比同时乘入，逐支精确有
$$
\frac{H_s}{H_t}\lambda_h^{p+3}R_h
=\lambda_h^{2p+2}.
\tag{1630.6}
$$
故在完整实际有限 trace 后
$$
\boxed{\quad
\Theta_{\rm phys}(\mathsf H_N\Omega)
=\chi_N^{-1}r_0^{\epsilon_N}
 C_{N,\,2p+2}\Theta_{\rm phys}(\Omega)
\pmod {p^2},\qquad (N,6p)=1 .
\quad}
\tag{1630.7}
$$
没有除同源分支数。素数幂的中心项也吻合：
$\ell^{2p+1}/\chi_\ell^2\equiv\ell\pmod {p^2}$，
故原 Jacobian 递推与显示较高权的递推是同一个模 $p^2$ 作用。

这些算子确作用于允许的极空间：prime-to-$p$ 同源在 fine SS 两端 étale，
其 Hodge 比为整单位；两个 Hasse divisor 模 $p$ 相同，显示的 $p$ 倍极
对其 first-$p$ 位移动不敏感。cusp trace 保消失。本文只需其在实际
$\Theta_{\rm phys}(P/p^2P)$ 上的作用，不将整个大空间称为 P。

取 R1257.13 的同一个 $j_0\in\{1,3,5\}$。
在固定 marked $q_6$ 处，实际返回是
$q_6\mapsto\zeta_6^{j_0}q_6$，平移保持 Tate 微分。
因此 (1630.7) 给准确的首系数式
$$
\boxed{\quad
a_1\!\left(\Theta_{\rm phys}(\mathsf H_N\Omega)\right)
=\chi_N^{-1}\zeta_6^{j_0\epsilon_N}
       a_N\!\left(\Theta_{\rm phys}(\Omega)\right).
\quad}
\tag{1630.8}
$$
这里没有 CF 的额外 $\varepsilon$：本式不作算术 Frobenius 或 Cartier。
CF 的同一 $c_\infty,\ q_6$ 仍固定，但不能把 $a_p$ 的 $\varepsilon$ 挪到 $a_1$。
字面 H 的整尖常数也始终留在 (1630.3) 内。

## 4. 模 $p^2$ 的真实 q-expansion 检测与原 12p 界

(1630.5) 的 q-expansion 单射先在模 $p$ 上由同一几何连通光滑曲线成立；
若一个截面在选定 cusp 的完整形式展开为零，其在函数域中为零。
模 $p^2$ 时先约化，再在上述 $p$-flat 同一 line bundle 模中除 $p$，
重复模 $p$ 单射。若选完整多个组件，则各组件用它的实际 transported cusp，
不遗漏一个独立组件。特别 $\Theta_{\rm phys}$ 本身单射也可直接由
ordinary H 可逆及 R1542 的 $\nu_{\rm ord}$ 单射看出。

更强的 $12p$ 界只在**实际像**上使用。给
$S=\mathcal S(\bar\Omega)$，写唯一
$$
S=\mathscr DT,\qquad
T\in\mathscr T=\mathbf k[B]_{\le n}\oplus b^2\mathbf k[B]_{\le n-1}.
$$
这里是 R1205/R1214 的完整首中心及 R1397 的同源同构；不另猜
$\mathcal S(\iota(v_T))$ 与旧自然 cohomology 标签间的相位。
R1397.11、17 在同尖给
$$
\overline{\Theta_{\rm phys}(\Omega)}
=\mathrm{Ha}\,\operatorname{Cent}(\mathscr DT),\qquad
a_N\!\left(\overline{\Theta_{\rm phys}(\Omega)}\right)
=\frac{N^2}{144}a_N(\mathcal F_T).
\tag{1630.9}
$$
只在这条约化式使用 $\mathrm{Ha}(q_6)=1$。
$1/144$ 来自 $\operatorname{Bol}_2=4\operatorname{Cent}\mathscr D$
与原 $\theta_6^2=36\mathrm{Ha}^2\operatorname{Bol}_2$，不是任选单位。

R1257.16 遂给
$$
a_N(\Theta_{\rm phys}\Omega)=0\pmod p
\quad(1\le N\le12p,\ (N,6p)=1)
\ \Longrightarrow\ \Omega\in pP .
$$
若这些系数全为零模 $p^2$，先写 $\Omega=p\Omega_1$，再用同样的模 $p$
检测，得到 $\Omega\in p^2P$。故
$$
\boxed{\quad
\{a_1\Theta_{\rm phys}\mathsf H_N:
1\le N\le12p,\ (N,6p)=1\}
\text{ 检测整个实际 }P/p^2P .
\quad}
\tag{1630.10}
$$
这不对 $\mathcal M_{2p+2}^{[1]}$ 的所有元素宣称同一个界；
也没有对带 $p$ 极的形式套全纯 Sturm。

## 5. 实际简单极映射和全纯交集

在内部 SS $A(s)=0$，采用 R1611 的完整实际
$\vartheta_s,\mu_s$，不作未付的 $\tau_s$ 相位化简。
若 $S=\mathscr DT$，原 ordinary double 系数为
$$
a_{-2,s}(S)=
-\vartheta_s^{p+1}r_s^{-2k}(A'_s)^{-p-1}
 \mu_s^{-1}T(s).
$$
乘 (1630.3) 后，b-frame 中的一阶极准确为
$$
\boxed{\quad
\frac1p\operatorname{PP}_s(\Theta_{\rm phys}\Omega)_b
=
-\frac{12\vartheta_s^{p+1}r_s(A'_s)^{-p}
          \mu_s^{-1}T(s)}{b-s}.
\quad}
\tag{1630.11}
$$
在 good frame 中再乘同一 $z_s^{-(p+1)}=r_s^{-2k}$。
所有因子均为原已定单位；外部 T 系数不 Frobenius。
在此记号中 $p^{-1}\operatorname{PP}$ 是 p-torsion pole 模的规范剩余读数，
不是先在一个任意有理 lift 上反除 $p$。

$A$ 有 $m-1$ 个简单根，而 $\deg T<m-1$。
故这些 pole coefficients 全零当且仅当 $T=0$，即 $\Omega\in pP$。
相反，$\Theta_{\rm phys}(p\Omega_1)=
p\,\mathrm{Ha}\operatorname{Cent}(\mathcal S\bar\Omega_1)$ 全纯。
于是，在同一个允许极的大格里，
$$
\boxed{\quad
\Theta_{\rm phys}(P/p^2P)
\cap S_{2p+2}^{\rm new}(W/p^2)
=p\,\Theta_{\rm phys}(P/p^2P).
\quad}
\tag{1630.12}
$$
这尤其禁止把整个 actual P 实现成此权的一个全纯 cusp lift，
再以一个自由全纯补项删除所有 $p$ 倍 SS 极。

## 6. 从真实 a1 到同一 canonical 极化基

保持原 $\Lambda,\mathscr B,\iota=\mathcal D h:\Lambda\simeq P$。
定义实际模 $p^2$ 泛函
$$
\ell_{\rm phys}(z)=a_1\Theta_{\rm phys}(\iota z).
\tag{1630.13}
$$
它由实际物理截面而来。原 deck/cusp 作用使它同质并杀 $Y$ 块；
先在 $W/p^2$ 中定义，再任选同质 W-lift。由 (1630.10)，其 good-Hecke
轨模 $p$ 满检测，故 Nakayama 给整的 $\Lambda^*$ 生成。
R1268 的同一交换性、自伴性和完美 $\mathscr B$ 于是给唯一
$$
e_{\rm phys}\in X=\Lambda^{(-)},\qquad
\mathscr B(e_{\rm phys},z)=\ell_{\rm phys}(z),
\qquad
\mathbb A e_{\rm phys}=\Lambda .
\tag{1630.14}
$$
其模 $p^2$ 由 (1630.13) 唯一确定；提升的更高位不影响本文。

若原参考生成元为 $e_*$，有 $e_{\rm phys}=u e_*$，
$u\in(\mathbb A^{\rm ev})^\times$。
对未缩的物理 $\Theta_{\rm phys}$，此处**不假定 $u\equiv1\pmod p$**。
旧标签的准确比较需保留固定 cup 槽序号；以下专段支付该比较，
而不直接把 $\mathscr D^{-1}\mathcal S\iota$ 与旧 $T\mapsto v_T$ 的标签相等。
这个单位是由两条真正泛函在同一正则模中比较得到，不是更换物理点。
如需计算它，可用原 $N\le12p$ 的实际全行及 (1630.13) 求出；
不需要增加数学探针。

### 6.1 同一旧尖行的固定尺度及 I 内的模 p 比较

R1233.14 在同一实际主拟极化与 Lie 槽中明确给
$
\operatorname{ev}(h_T,x)=\epsilon\,\mathscr B(v_T,x),
\qquad \epsilon\in\{1,-1\}.
$
这里 $\epsilon$ 是原自然评价与 cup 槽序的固定号，不是可以选择的归一。
由 R1273.6 对 canonical $h(z)$ 的定义，以及 $\epsilon^2=1$，
$
h(v_T)=\epsilon\,\bar h_T,\qquad
\mathcal S(\overline{\iota(v_T)})=-3\epsilon\gamma^2\mathscr DT.
\tag{1630.14a}
$
第一式是同一剩余格中的等式；$\bar h_T$ 是 R1223.10–18 从真实
$i^*\Psi_T=\pi_0h_T$ 读取的那个向量。第二式使用 R1223.8、26 的
完整首中心，包括正侧 $A$ 槽。

令 $\ell_*$ 是 R1560 原同质参考的尖行；其约化按 R1268.7 为
$\bar\ell_*(v_T)=a_1\mathcal F_T$。将 (1630.14a) 代入同源 Bol
式 (1630.9)，在同一个 marked cusp 得
$
\bar\ell_{\rm phys}(v_T)
=-\frac{\epsilon\gamma^2}{48}\,\bar\ell_*(v_T).
\tag{1630.14b}
$
这些 $v_T$ 张满原实际 $\Lambda/p\Lambda$，故这不是只在一个向量上的
标定。取原同一 $\gamma$ 的 W-unit，定义显示的共同系数
$
c_{\rm cal}=-\frac{48}{\epsilon\gamma^2},\qquad
\Theta^\flat=c_{\rm cal}\Theta_{\rm phys},\qquad
e^\flat=c_{\rm cal}e_{\rm phys}.
$
R1268 的正则模与完美型于是严格给
$
e^\flat=u^\flat e_*,\qquad
u^\flat\in1+p\mathbb A^{\rm ev}.
\tag{1630.14c}
$
这里不改物理 Hasse、原点 $P$ 或任何 $c_j$。对后文的式子，同时取
$\mathscr Q_P^\flat=c_{\rm cal}\mathscr Q_P$、
$\mathscr Q_j^\flat=c_{\rm cal}\mathscr Q_j$、
$\Omega^\flat=c_{\rm cal}\Omega_{\rm phys}$；
完整 $\mathcal L_2$ 与 $j_j$ 本身仍是原函数，只把显示的实际输入同乘
$c_{\rm cal}$。于是 (1630.17–18) 两边同步相等。

在原正则模以 $e^\flat$ 展开所有向量，按第 8 节的真实整运输得到
$
I^\flat=I,\qquad
z_j^\flat=(u^\flat_{\mathcal R})^{-2}z_j,\qquad
z_j^\flat-z_j\in pI.
\tag{1630.14d}
$
末一包含直接发生在 I 内，因为 $z_j\in I$ 且
$(u^\flat_{\mathcal R})^{-2}-1\in p\mathcal R$。
因此显示校准后得到**相同的原 $I/pI$ 类**，无需也不允许使用
$I/pI\to\mathcal R/p\mathcal R$ 的单射。未校准的物理对象仍按
(1630.20) 以一般共同单位运输。

## 7. 完整 fixed-P 行及原 Abel 列的同一个实际 q 对象

R1224.3 的向量始终是
$$
v_{\mathcal H}=
\pi_0^{-(a+2m)}
 e_{\rm new}\log_{\mathcal H}(f(E_mP)),\qquad
P=(p-1)D_0,\quad a=m^2 .
$$
R1219 的 $\mathcal D=\pi_0^{-2m}f^*$ 与 canonical $h(z)$ 的评价
立即给完整整等式
$$
\boxed{\quad
\mathcal L_2(\iota z)=
\pi_0^{-a}\langle E_m\log P,\mathcal D h(z)\rangle
=\mathscr B(z,v_{\mathcal H})\pmod {p^2}.
\quad}
\tag{1630.15}
$$
这里的 $\mathcal L_2$ 正是 R1608.2 的完整原行，未改成仅 analytic、
仅 double PP 或仅 $\kappa_{\rm pol}$ 的行。

现在定义具体的全局对象
$$
\mathscr Q_P=\Theta_{\rm phys}(\iota v_{\mathcal H}),\qquad
\Omega_{\rm phys}=\iota e_{\rm phys}.
\tag{1630.16}
$$
它使用实际 log、原主拟极化、原余切同构及字面 (1630.3)，
不是先按 Fourier 系数抽象指定一个形式。自伴性和 (1630.8) 逐步给
$$
\begin{aligned}
\chi_N^{-1}\zeta_6^{j_0\epsilon_N}a_N(\mathscr Q_P)
&=\ell_{\rm phys}(\mathsf T_Nv_{\mathcal H})\\
&=\mathscr B(\mathsf T_Ne_{\rm phys},v_{\mathcal H})\\
&=\mathcal L_2(\mathsf H_N\Omega_{\rm phys}).
\end{aligned}
$$
因此
$$
\boxed{\quad
a_N(\mathscr Q_P)=
\chi_N\zeta_6^{-j_0\epsilon_N}
 \mathcal L_2(\mathsf H_N\Omega_{\rm phys})
\pmod {p^2},\qquad(N,6p)=1 .
\quad}
\tag{1630.17}
$$
右边可以逐字代入 R1608.7–10：包括全部 SS 轨、三个 CM、两静态接口、
高 $\Gamma$、原 $p$-log 的混合项与实际有限 trace；没有遗漏一个
第一 $p$ frame 或公共轨因子。
若使用 R1608 的公共单位归一 $\alpha=1-p\widehat\kappa_\Delta$，
两边同乘该一个 $\alpha$，其余源不变。

相同构造同时作用于 R1273 的**原整 Abel 向量**
$\mathcal V(w)=\sum_jc_jw^j$。定义
$$
\mathscr Q_j=\Theta_{\rm phys}(\iota c_j).
$$
原 $j_j:\Lambda\to W$ 满足 $j_j(z)=\mathscr B(z,c_j)$。在实际 $P$ 上记
$\mathfrak j_j=j_j\circ\iota^{-1}$，于是
$$
\boxed{\quad
a_N(\mathscr Q_j)=
\chi_N\zeta_6^{-j_0\epsilon_N}
 \mathfrak j_j(\mathsf H_N\Omega_{\rm phys})
\pmod {p^2}.
\quad}
\tag{1630.18}
$$
所以 period 与每个指定 CM Abel 列现在处于同一实际 q 模；
不是用另一个 theta、同 j 曲线或不同权 $a_1$ 替代其中一列。

R1224 已证明 $v_{\mathcal H}\notin p\Lambda$。
(1630.11–12) 因而还给
$$
\mathscr Q_P\ \text{具有至少一个非零的 }p\text{ 倍 SS 简单极}.
\tag{1630.19}
$$
这是原完整点的真实物理对象的性质，不能以其模 $p$ 为 cusp form
为由把该 first-$p$ 极部删掉。

## 8. 同一 I/pI 的运输及尚待的 Abel 比较

把原完整向量在 $e_{\rm phys}=u e_*$ 中展开。
令 $u_{\mathcal R}$ 为 u 在原
$\mathcal R=\mathbb A^{\rm ev}/\operatorname{Ann}q_{\rm H}$ 的像。
全部实际系数同步变成
$$
x_{\rm phys}=u^{-1}x,\quad
y_{\rm phys}=u_{\mathcal R}^{-1}y,\quad
X_{j,\rm phys}=u^{-1}X_j,\quad
Y_{j,\rm phys}=u_{\mathcal R}^{-1}Y_j .
$$
所以整地有
$$
I_{\rm phys}=I,\qquad
z_{j,\rm phys}=u_{\mathcal R}^{-2}z_j,\qquad
\vartheta_{\rm phys}(r)=\vartheta(u_{\mathcal R}^2r).
\tag{1630.20}
$$
原 $\Phi$、行参数及 $-d_\zeta\Phi(M^{\rm sat})$ 同时按 R1560 运输；
真实行向量、饱和和全部 inactive 因子不变。
因为 u 不预设模 p 为一，此处只断言 (1630.20) 给同一 $I/pI$ 的单位自同构，
不声称各 $z_j$ 的数值完全未变。
最后条件
$$
z_1\notin\sum_{j=2}^nWz_j+pI
$$
在该共同单位运输下严格等价。

(1630.10、17–18) 是 whole 空间的有源 q-expansion 比较，
但其量词仍须保持：

1. $12p$ 检测使用全部 good Hecke，包括原 odd return；它不说明
   odd Hecke 保持 $\mathcal M$。
2. $\mathscr Q_P$ 的实际极部不为零，不推出固定 P 总收缩在某个给定
   $\mathcal M$ 向量上非零。后者仍是原 even-period 与 Abel 列的比较。
3. $I/pI$ 不能嵌入 ambient $\mathcal R/p\mathcal R$。
   即使 q-expansion 在整个 P 的整格上单射，也不能从其模 $p$ 系数
   检测一个未饱和子格 $q_{\rm H}I$ 的所有本原类；
   $(I\cap p\mathcal R)/pI$ 继续保留。
4. 本篇没有把 Hecke 模乘法认作 q 级数的逐项或普通乘法。
   若要由 (1630.17–18) 排除原末列，必须在真实
   $V_{\mathcal M}$、$\Phi$、$\vartheta$ 和上述单位自同构中完成比较。

当前新输入是同一物理全局实现和 (1630.17–18) 的完整源等式，
以及 (1630.12) 对任何试图换成全纯 cusp lift 的准确限制；
最后非包含仍 OPEN。

## 来源和核验

- R1397.9–11、17、21：同一 good family、Bol 二阶、$1/144$、
  全部 canonical Hecke 因子。
- R1542、R1546、R1555、R1560：actual ordinary trace、完整 CM/SS/∞ 界、
  真实纯格和字面高权核。
- R1622.4、9–14：原全局 Cent 及 $K^{\rm act}=G R_h$，全部 Teich/return。
- R1611.31–33：实际 $\vartheta_s,\mu_s$ 的 double PP 及全 V 单射。
- R1257.13–16、R1268：同一 $j_0$、$12p$ 检测、整正则模与完美型。
- R1233.14、R1223.8、26、R1268.7、15–17：同一固定 cup 号、真实返回首中心及校准后的原 $I/pI$。
- R1219.8–11、R1224.3、R1273.6–10、R1608.2–10：
  同一个归一 log、真实余切、原 Abel 列和完整 fixed-P 收缩。

O2 独立核了 (1630.6) 的逐枝方向、三个 CM 的 good-frame 消极、
内部平坦 Hasse divisor 与 $p$ 倍极、模 $p^2$ q-expansion 单射，
以及 $12p$ 检测必须只在实际 P 像上使用的量词。
O2 另核 §6.1 的固定 $\epsilon$、Bol 比 $-\epsilon\gamma^2/48$、
同一 $1+p\mathbb A^{\rm ev}$ 换基及 $z_j^\flat-z_j\in pI$。
主代理独立核对全部物理 frame、Hasse 平坦横截面、Hecke 方向、$12p$ 检测、同一极化/余切标记和完整 log 缩放，并修正 (1630.18) 的定义域：$j_j$ 在 $\Lambda$ 上，$\mathfrak j_j$ 在 $P$ 上。原同质生成元在 $X=\Lambda^{(-)}$，保原块标记。本文未运行数学程序，未重跑登记探针。
