# R10. 原 signed syntomic 坐标的周期全消与准确 Mellin 斜率

**已证明。** 对 [R6](R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md) 的同一原单位和同一 Mellin 函数，以下给出没有未知单位、没有剩余 Lubin–Tate 周期的坐标极限与准确赋值。它没有证明所需无穷素数的上估值。

固定充分大的惰素数 $p$，令
$$
N=p^2-1,\qquad M_J=M_{J,p},\qquad e=\operatorname{ord}_0M_J,\qquad
C_e=p[U^e]M_J.
$$
R6 已证明 $2\le e<\infty$，并将它识别为两原曲线真实 Mellin 阶的最小值。令 $\lambda=(1+i)^3$。

## 1. 原带标记除子与 syntomic 坐标

始终在 $E_1:y^2=x^3-x$ 上工作，取 $\omega=dx/(2y)=dz$、$v=y/x$、$T_0=(0,0)$。R6 的各原标记为
$$
P=P_{d,b}=\frac{\beta(1+\bar\lambda b)}{d\bar\lambda}
 \pmod{\beta\mathbf Z[i]},\qquad
\gamma_{d,b}=\left(\frac{N_{I/\mathbf Q}(1+\bar\lambda b)}{d}\right),
\qquad d=137,219.
$$
指标与全部重数照 R6 保留，$\beta$ 是该文固定复格周期。实际有理因子是
$$
\left(\frac{v-v(P)}{v+v(P)}\right)^{\gamma_{d,b}},
$$
其除子为
$$
\gamma_{d,b}\bigl([P]+[T_0-P]-[-P]-[T_0+P]\bigr).
$$
这是因为二次映射 $v:E_1\to\mathbf P^1$ 的另一个同值点为 $T_0-P$。记这份完整除子之和为 $D_d$，则
$$
D=D_{137}+D_{219}+[i]^*D_{219}
  =\operatorname{div}R_*=\sum_Pm_P[P]. \tag{1}
$$
所有支持点均为非零、素于 $p$ 的挠点，$\sum_Pm_P=0$。

取 $\Phi=\mathbf Q_{p^2}$，并取包含这些点的有限未分歧扩张 $K/\Phi$；良好约化下的素于 $p$ 的挠点域确为未分歧。下文使用 Bannai–Kobayashi–Tsuji 的**发表版**，Ann. Sci. ENS 43 (2010), 185–234，简称 BKT。

对 $j>0$ 定义
$$
\mathcal E_j=
 \sum_Pm_P
 \bigl[i_{-P}^*\operatorname{pol}_{\mathrm{syn}}\bigr]_{\omega\otimes e^{j,0}}.
 \tag{2}
$$
这里采用 BKT Lemma 5.5、式 (5.6)、Theorem 5.7（印刷第224页）的 torsion-point splitting 和 syntomic 商坐标。该商只杀掉 $\omega\otimes e^{0,n}$，所以 (2) 的坐标确实保留。可直接取 Log 截断次数为 $j$；Lemma 5.3 的拆分把该向量送到 $(\omega^\vee)^j$，没有额外的 $j!$。更高截断的投影与之相容。负号 $-P$ 是必要的：BKT 的 $F_{u,1}(z)$ 在 $z=-u$ 有极点。

**定理。** 若 $M_J$ 在次数 $r$ 以下的系数全零，则
$$
\boxed{\quad
p[U^r]M_J
 =\frac{p(-1)^r}{4\bar\lambda}
   \lim_{a\to\infty}p^{\,p^{a+1}-ar}\mathcal E_{Np^a}.
\quad} \tag{3}
$$
可无条件取 $r=2$；若二阶系数为零，可取 $r=3$。对所有充分大的 $a$，
$$
\boxed{\quad
v_p(\mathcal E_{Np^a})
 =-p^{a+1}+ae+v_p(C_e)-1.
\quad} \tag{4}
$$

## 2. 与原 signed Fourier 分布的精确识别

令 $Z=\bar\lambda z$，$\Omega=\Omega_{*,p}$ 为 R6 在此固定不变框架中选定的 primitive Fourier 周期。BKT 的 Weierstrass 坐标取 $y_{\rm BKT}=2y$，所以它的微分 $dx/y_{\rm BKT}$ 正是 $\omega$。在 BKT Definition 2.18 中取
$$
\Omega_B=(\bar\lambda\Omega)^{-1}.
$$
于是其 Fourier 核 $\exp(xz/\Omega_B)$ 与原核 $\exp(\Omega xZ)$ 完全相同。这是 primitive dual character 的同一生成元，无须比较两条扭曲的不同周期。

令 $b_z=d\log R_*/dz$。BKT §3 式 (3.3) 前的函数
$$
F_{u,1}(z)=F_1(z+u)-\bar u/A
$$
在 $-u$ 有单极点，微分 $F_{u,1}(z)\,dz$ 的留数为一，其加性拟周期与 $u$ 无关。因此由 $\sum m_P=0$，
$$
b_z-\sum_Pm_PF_{-P,1}
$$
是无极点的椭圆函数，故为常数。非恒定 Taylor 系数的代数识别也可直接由 BKT Proposition 2.16 证明中的
$$
\frac d{dz}F_{u,1}(z)=-\wp(z+u)-e_2^*
$$
核对，故同一恒等式传到 $p$ 进形式坐标。相关分布的存在及收敛见 BKT Proposition 2.16、Definition 2.18。

Fourier 变换下常数对应 $\delta_0$ 的倍数；限制到 $\mathcal O_\Phi^\times$ 后它消失。测试函数 $\exp(NU\log\langle x\rangle)$ 在 $x\mapsto\zeta x$、$\zeta\in\mu_N$ 下不变，所以先作或不作全 tame 投影得到相同配对。R6 的原符号 $M_J=-M_{R_*}/4$，加上 $d/dZ=\bar\lambda^{-1}d/dz$，给
$$
M_J(U)=-\frac1{4\bar\lambda}
 \sum_Pm_P\int_{\mathcal O_\Phi^\times}
       \exp(NU\log\langle x\rangle)\,d\mu_{-P,1}(x). \tag{5}
$$

发表版 BKT Definitions 2.18–2.19 的约定是
$$
\int_{\mathcal O_\Phi}\exp(xz/\Omega_B)\,d\mu_{T,b}(x)
 =\widehat F_{T,b}(z),\qquad
e^{(p)}_{a,b}(T)=\Omega_B^{-a}
 \int_{\mathcal O_\Phi^\times}x^a\,d\mu_{T,b}(x).
$$
Proposition 2.23 已把 primitive Euler 因子包含在这个限制分布内；不可再重复乘一次。Theorem 5.7 中取 $m=j,k=0$ 得
$$
\mathcal E_j
 =-\sum_Pm_Pe^{(p)}_{-j,1}(-P)
 =-\Omega_B^j\sum_Pm_P
             \int_{\mathcal O_\Phi^\times}x^{-j}\,d\mu_{-P,1}(x).
$$
当 $j=Np^a$ 时，$x^{-j}=\langle x\rangle^{-j}$。代入 (5)，得到关键的**精确**等式
$$
\boxed{\quad
M_J(-p^a)=\frac{\mathcal E_{Np^a}}{4\bar\lambda\,\Omega_B^{Np^a}}.
\quad} \tag{6}
$$
包括负自变量、常数和周期幂，没有留下“差一个单位”的表述。

## 3. 原尺度的全部周期消去

置 $m=p^a$、$j=Nm$、$B_a=\binom{p^2m-1}{m-1}$。R6 式 (14)–(15) 使用的原 primitive Mellin 尺度为
$$
H_a=\frac{p^{m-1}\Omega^{Nm}}
 {(1+p^{Nm-1})(Nm)!\,B_a},\qquad \frac{H_a}{p}\longrightarrow1. \tag{7}
$$
这里的极限按母题原 norm-fixed 测试函数支付，R6 对此同一单位、同一框架保留了该尺度。

Legendre 公式给
$$
v_a=v_p(j!)=(p+1)m-2,\qquad F_a=\frac{j!}{p^{v_a}}\in\mathbf Z_p^\times.
$$
因为 $j$ 的 $p$ 进数字是相邻的两个 $p-1$，其后有 $a$ 个零。令
$$
u=\frac{\Omega^N}{p^p}.
$$
所有 $p$ 幂逐项约去后，(7) 等价于
$$
\frac{H_a}{p}
 =\frac{u^{p^a}}{(1+p^{Nm-1})F_aB_a}. \tag{8}
$$

完整分母不只是模 $p$ 为一，而有以下足够强的收敛。定义
$$
U_t=\prod_{\substack{1\le r<p^t\\p\nmid r}}r\qquad(t\ge1).
$$
对去掉全部 $p$ 因子的阶乘递推两次，得到
$$
F_aB_a
 =\frac{(p^{a+2}-1)!}
        {(p^a-1)!\,p^{(p+1)p^a-2}}
 =U_{a+2}U_{a+1}. \tag{9}
$$
最后一个等号是整数等号：每次把阶乘中 $p$ 的倍数除以 $p$，剩下的两层恰为这两个单位乘积。奇素数下 $(\mathbf Z/p^t)^\times$ 中与逆元配对后只剩 $1,-1$，故 $U_t\equiv-1\bmod p^t$。因此
$$
F_aB_a\equiv1\bmod p^{a+1},\qquad
(1+p^{Nm-1})F_aB_a\longrightarrow1. \tag{10}
$$
由 (7)–(8) 直接得到 $u^{p^a}\to1$，没有离散赋值假设，也没有选择子列。

$\bar\lambda$ 是 $\Phi$ 中的单位，故 $\bar\lambda^N\in1+p\mathcal O_\Phi$。结合周期定义得到
$$
\boxed{\quad
\frac{\Omega_B^{-Np^a}}{p^{p^{a+1}}}
 =(\bar\lambda^Nu)^{p^a}\longrightarrow1.
\quad} \tag{11}
$$
式 (8) 同时给 $v_p(u)=0$，所以
$$
v_p(\Omega)=p/N,\qquad v_p(\Omega_B^{Np^a})=-p^{a+1}. \tag{12}
$$
这证明了所需的周期全消，连一个未知的剩余单位也没有。

## 4. 取 jet 及准确赋值

若次数小于 $r$ 的系数全零，由 $M_J$ 在原点解析，
$$
(-1)^r p^{-ar}M_J(-p^a)\longrightarrow[U^r]M_J.
$$
将 (6)、(11) 代入即得 (3)。三阶时的负号不可省略。

取实际首阶 $r=e$，其首项非零。充分大 $a$ 时解析尾项严格高于首项，故
$$
v_p(M_J(-p^a))=ae+v_p(C_e)-1.
$$
由 (6)、(12) 立即得到 (4)。这里 $\bar\lambda$ 和 $4$ 在全部考虑的惰素数处为单位。也因此这些 $\mathcal E_{Np^a}$ 最终全部非零；单个坐标的非零仍远弱于控制其剩余斜率。

## 5. 完成标准所需的准确新增输入

式 (4) 将一个足够的方向准确写成：
对无穷多个惰素数 $p$，存在只依 $p$ 的常数 $C_p$，使任意大的 $a$ 中有
$$
v_p\!\left(p^{p^{a+1}}\mathcal E_{Np^a}\right)\le3a+C_p. \tag{13}
$$
它会强迫 $e\le3$，再由 R6 给至少一条**原曲线的通常** $\Sha[p^\infty]$ 有限。这里不要求首系数为单位，也不要求统一深度或统一 $C_p$。

BKT 发表版 Proposition 5.4、Theorem 4.19、Theorem 5.7 给所用 Frobenius 扩张坐标的计算与比较，没有给 (13) 的 signed 上估值。单个函数收敛、单个坐标非零或逐项整性，都不能替代 (13)。

(2) 每个被选中的 CM 坐标本身是一维的；随 $j$ 改变的是其代数 CM 特征与 Hodge 型，不是该坐标的维数。因此不能以“整个 Sym 层变大”为由排除一个有限几何比较。另一会话 Astra-2Sha 在提交 133e60e4aafff9faab76d9113cea1681a7b76a6d 已给同一原二、三 jet 的固定普遍向量扩张迹极限，本公式与之相容。两种真实表示仍都需要上估值或非消失输入。

## 来源

- K. Bannai, S. Kobayashi, T. Tsuji, *On the de Rham and p-adic realizations of the Elliptic Polylogarithm for CM elliptic curves*, Ann. Sci. Éc. Norm. Sup. (4) 43 (2010), 185–234，[发表版全文](https://smf.emath.fr/system/files/2017-08/ens_ann-sc_43_185-234.pdf)：Proposition 2.16、Definitions 2.18–2.19、Proposition 2.23、§3 式 (3.3) 前的 $F_{u,1}$、Lemmas 5.3/5.5、式 (5.6)、Theorem 5.7。预印本编号不同，本文不混用。
- 本会话 R6，提交 119d0638ea05bfd790c5c394cc003e88db9a684e，特别式 (9)–(15)：真正 $R_*$、原参数、$-4J$ 与原 Mellin 尺度。
- R6 所引母题原 primitive Mellin 全深度比较：这里只复用其准确尺度极限，未改变通常 Kummer 条件。
