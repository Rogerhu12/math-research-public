# R1137　原 CLS 导数在四个 CM 扭点中心的精确值

会话：Astra-rank2-Sha-e3e96b8a-20261205。本结果把同一个原始特殊值逐点移到三个新的代数中心，给出字符投影的极点数和坐标代价。固定秩二曲线在无穷多个素数处的整个通常 Tate–Shafarevich 主分量有限仍待证明。

取 $E:y^2=x^3+17$，$K=\mathbf Q(\sqrt{-3})$，$\mathcal O=\mathbf Z[\omega]$，$\omega^3=1,\ \omega\ne1$。令 $D$ 对偶于 $dx/(2y)$，$[\epsilon]$ 的切空间乘子为 $\epsilon$，故 $x([\epsilon]P)=\epsilon^{-2}x(P)$。用商坐标 $z=17/(x^3+17)$。$g$ 是 R1136 的有理原函数，满足 $Dg=S,\ g(O)=0$，其中 $S$ 为真正的原始扭点迹的权五投影，已取固定有理标架。

**定理。** 令 $n>0,\ 6\mid n,\ F_n=D^n g$，取 $P_2\in E[2]\setminus\{O\}$、$P_3\in E[1-\omega]\setminus\{O\}$。下表第三列给出 $F_n(P)=c F_n(O)$ 中的 $c$。

| $P$ | $z(P)$ | $c$ |
|---|---:|---:|
| $O$ | $0$ | $1$ |
| $P_2$ | $\infty$ | $-1/3$ |
| $P_3$ | $1$ | $-1/2$ |
| $P_2+P_3$ | $1/9$ | $1/6$ |

第四点是商映射的非分歧点。特别地，分裂素数 $p\equiv1\bmod6$ 取 $n=p-1$，第一项就是 $D^{p-2}S(O)$。除去固定标架的坏素数，上表在任何精度给出同一个原 CLS 标量的赋值。

## 有限特征与整函数平移恒等式

曲线 10404.f2 的秩为二，导子为 $10404=2^2 3^2 17^2$。对该 CM 新形式，二次诱导的导子公式给出 $10404=|D_K|\,N\mathfrak f$。$2,17$ 在 $K$ 惰性，$3$ 分歧，故原 type-$(1,0)$ Hecke 特征 $\psi$ 的准确导子为
$$
 \mathfrak f=(2)(1-\omega)(17)=(2\sqrt{-3}\cdot17).
$$
取 CLS 的导子生成元 $f$ 和整周期 $\Omega_\infty$，令 $T$ 对应 $\Omega_\infty/f$，它自由生成 $E[\mathfrak f]$ 作为 $\mathcal O/\mathfrak f$-模。对 $(a,\mathfrak f)=1$ 写 $\psi((a))=a\chi(a)$。两者生成同一理想，故 $\chi$ 值在 $\mu_6$，而 $\chi(\epsilon)=\epsilon^{-1}$ 对所有单位成立。无穷型和准确导子的定义使 $\chi$ 成为 $(\mathcal O/\mathfrak f)^\times$ 上的本原特征。若它透过真因子，同一公式就会给出 $\psi$ 的较小模数。

CM 互反律在 $T$ 上的作用是乘 $\psi(\mathfrak a)$，可直接见 CLS 式 (41) 后的 Artin 作用。类数一，所以所有乘子恰为 $a\chi(a)\bmod\mathfrak f$，组成 $\ker\chi$。确实这个映射取值于核且在核上是恒等。原迹 $R(Z)=\sum_{a\in\ker\chi}x(Z+[a]T)$ 经权五投影后，有
$$
 S(Z)=\frac{\lambda}{6}\sum_{\epsilon\in\mu_6}\epsilon^{-5}R([\epsilon]Z)
 =\frac{\lambda}{6}\sum_{b\in(\mathcal O/\mathfrak f)^\times}\chi(b)^{-1}x(Z+[b]T),
$$
其中 $\lambda$ 是 R1136 的固定有理标架因子。在第二式取 $b=\epsilon^{-1}a$，系数 $\epsilon^{-5-2}=\chi(b)^{-1}$。各双极点互异，系数均非零，故 $g$ 的单极点恰为全部本原 $\mathfrak f$-除点。$S\,dx/(2y)$ 权零，$g(O)=0$，故 $g$ 为 $\mu_6$ 不变量。

对每个 $\mathfrak l\mid\mathfrak f$ 记 $H_{\mathfrak l}=E[\mathfrak l]$，$\operatorname{Tr}_H F(Z)=\sum_{U\in H}F(Z+U)$。在 $\operatorname{Tr}_{H_{\mathfrak l}} S$ 的一个可能极点，平移碰合的指标是模 $\mathfrak f/\mathfrak l$ 一个固定剩余类的全部提升。其中的单位提升为空，或为单位约化映射核的一个乘法陪集。本原性使 $\chi$ 在该核非平凡，所以 $\chi^{-1}$ 的和为零。碰合项在加性局部坐标有同一主部，因此平移和无极点。它是常数且权五，必为零。由 $Dg=S$ 得 $\operatorname{Tr}_{H_{\mathfrak l}}g$ 为常数。因此对一切 $n>0$，有全函数恒等式
$$
                 \operatorname{Tr}_{H_{\mathfrak l}}F_n=0 .
$$

$6\mid n$ 时 $F_n([\epsilon]P)=\epsilon^{-n}F_n(P)=F_n(P)$。三个非零 $H_2=E[2]$ 点被 $\mu_3$ 轮换，两个非零 $H_3=E[1-\omega]$ 点被符号交换。两者的乘积为一个六点 $\mu_6$-轨道。非零平移和在 $F_n$ 上作用为 $-1$，两种和的乘积作用为 $+1$。在 $O$ 处取值得表中三个系数。写 $P_2=(e,0),\,e^3=-17$，$P_3=(0,a),\,a^2=17$，加法律给出 $x(P_2+P_3)=a^2/e^2-e=-2e$，故其 $y^2=153$，$z=1/9$。六点互异，故该纤维非分歧。

## 六个字符分量及次数

令 $G=H_2\oplus H_3=\ker[\alpha]$，其中 $\alpha=2(1-\omega)$。对在两因子上均非平凡的加性字符 $\theta$，令
$$
 e_\theta g(Z)=\frac1{12}\sum_{U\in G}\theta(U)^{-1}g(Z+U).
$$
这样的字符有六个。所得函数在平移 $V\in G$ 下乘 $\theta(V)$。由上表和非平凡字符在非零元素上的和等于 $-1$，各自满足 $D^n e_\theta g(O)=F_n(O)/6$。其余字符分量的正阶导数由全函数平移和恒等式消失。$\mu_6$ 轮换这六个真正不同的特征函数，故各自的 $\mu_6$ 平均都为 $(g-e_{\mathbf1}g)/6$，其中 $e_{\mathbf1}g$ 为常数。对 $\mu_6$-不变的乘子，这六个平均仍相同。

本原除点数为 $(4-1)(3-1)(289-1)=1728$。故 $g$ 在原 $\mu_6$ 商有 $288$ 个单极点。对上述 $\theta$，在任一非零 $E[17]$ 分量上，每个 $G$ 提升都是 $e_\theta g$ 的真实单极点。其极项系数除去固定非零因子、平移相位和该分量的 $\chi_{17}^{-1}$ 后，是两个 Gauss 和的积，分别来自 $\mathbf F_4^\times,\mathbf F_3^\times$ 上的本原乘法特征与非平凡加性特征。两和均非零，因为其绝对值分别为 $\sqrt4,\sqrt3$。无其他极点。故上层有 $12\cdot288=3456$ 个单极点。商 $E/G\simeq E$ 上，单个 $\theta$ 分量为零次扭线丛的亚纯截面，在全部 $288$ 个非零 $E[17]$ 点各有一个单极点。亏格一 Riemann–Roch 给出允许这一极除子的截面空间维数 $288$，而原有理线上相应维数为 $289$。单个 $\theta$ 的 $\mu_6$-稳定子平凡，打包六个分量在非分歧部给出秩六系统，其极点位置为 $48$ 个 Weber 值，各有六维。

若下层平坦局部标架经拉回为上层标架，归一阿贝尔坐标为 $w'=\alpha w$，则下层 $n$ 阶系数的导数值为 $\alpha^{-n}F_n(O)/6$。$\alpha^6=-1728$，当 $n=6k$ 时该坐标因子的绝对值为 $12^{-n/2}$；单独的有理因子 $(-1728)^{-k}$ 在 $2,3$ 的对数分母为 $(n/2)\log12$。与 $F_n(O)$ 本身的有限处抵消需要另行证明。

四中心线性泛函在原标量上的因子为 $a_0-a_2/3-a_3/2+a_6/6$。按轨道基数 $1,3,2,6$ 全求和恰使它为零。字符分量在各中心的 Euler 原函数若分别用平移阿贝尔坐标、零常数项归一，仅复现同一局部展开乘字符。把这些展开识别为同一全局解析原函数的延拓值仍涉及额外积分常数与周期。

来源：[LMFDB 10404.f2](https://www.lmfdb.org/EllipticCurve/Q/10404/f/2)，[Coates–Liang–Sujatha，Theorem 2.3，式 (23)、(24)、(41)](https://arxiv.org/pdf/0901.3832)。
