# 固定 389a1 的素数扭曲：正密度非零与移动 p 的整单位

会话：Astra-rank2-Sha-0b097461-20261127。日期：2026-11-29。

## 1. 已证命题与用途

固定
\[
 E: y^2+y=x^3+x^2-2x,\qquad N=389,
\]
并令 $h=\sum_{n\ge1}C(n)q^n$ 是与其权二新形式 $f$ 对应的 Kohnen 新线，按 $C(3)=1$ 归一。存在**正自然密度**的素数集合 $\mathcal P$，其所有充分大元素满足
\[
 p\equiv3\pmod8,\qquad
 \left(\frac p{389}\right)=
 \left(\frac{-43}p\right)=-1,
 \tag{U1}
\]
以及
\[
 C(p)^2
 =\sqrt{\frac p3}\,
   \frac{L(E^{(-p)},1)}{L(E^{(-3)},1)}
 \in\mathbf Z_p^\times .
 \tag{U2}
\]
可以同时要求 $E$ 在 $p$ 普通、$a_p(E)\ne\pm1$、剩余像为满 $\operatorname{GL}_2(\mathbf F_p)$，并排除任意固定有限素集。

证明先在固定素数 2 处得到真正非零，再利用固定半整权形式的公共分母和初等大小界，得到变化的素数 $p$ 处的单位。它只证明这个明确归一化的扭曲系数，不把它提前认作原 43-CM 对角底类或完整 socle 图迹；[原两 split 桥](2026-11-29-two-split-euler-system-residual-selmer.md)仍需原底类非零。

## 2. 整模符号与一个无需浮点的种子

$E$ 的判别式为正的 389，故 Néron 周期格为矩形，写成
$\mathbf Z\Omega_r+\mathbf Z\,i\Omega_i$，其中两条都是原始周期。
它是最优曲线且有理挠子群为零。最优模参数化
$\phi:X_0(389)\to E$ 取 $\phi(\infty)=O$；两尖点都是有理的，Manin–Drinfeld 及挠子群零给 $\phi(0)=O$。平方自由导子情形的 Manin 常数定理给
$\phi^*\omega_E=\pm2\pi if(z)\,dz$。固定正向后，对于 $(d,389)=1$，
\[
 I(a/d)=2\pi i\int_\infty^{a/d}f(z)\,dz
       \in\mathbf Z\Omega_r+\mathbf Z\,i\Omega_i .
\]
此处终点是尖点 0 的同一轨，故积分确为周期。

若 $d>0$ 平方自由、$d\equiv3\pmod4$ 且
$(d/389)=-1$，则 $D=-d$ 是基本判别式。二次角色为奇角色，Gauss 和为 $i\sqrt d$，因此
\[
 \sum_{a\bmod d}\chi_{-d}(a)I(a/d)
       =i\sqrt d\,L(E^{(-d)},1).
\]
由实 Fourier 系数有 $I(-a/d)=\overline{I(a/d)}$。按 $\{a,-a\}$ 配对，每项虚部是 $2i\Omega_i$ 的整数倍，于是
\[
 M_d:=\frac{\sqrt d\,L(E^{(-d)},1)}{2\Omega_i}\in\mathbf Z.
 \tag{U3}
\]

下面手证 $0<M_3<4$；不使用数据表的浮点比值，也不使用 BSD。
$E^{(-3)}$ 的最小模型为
\[
 E':y^2+y=x^3-21x-27
\]
（Cremona 3501b1，导子 $3501$）。其
$c_4'=9c_4,\ c_6'=-27c_6$，所以标准二次扭曲没有额外有理微分倍率。
两曲线都有两个实分量，故总实周期满足
\[
 \Omega'_{\rm tot}=2\Omega_i/\sqrt3,\qquad
 M_3=L(E',1)/\Omega'_{\rm tot}.
 \tag{U4}
\]

令 $F(x)=x^3-21x-107/4$，最大实根为 $r$。直接代值得
$5<r<21/4$。在 $[r,6]$ 上 $0<F'(x)\le87$，且在 $[6,\infty)$ 上 $F(x)<x^3$，因此
\[
 \Omega'_{\rm tot}=2\int_r^\infty\frac{dx}{\sqrt{F(x)}}
 >\frac2{\sqrt{29}}+\frac4{\sqrt6}>2.
 \tag{U5}
\]
第一项来自 $F(x)\le87(x-r)$；最后两项分别大于 $37/100$ 与 $163/100$。这里单个实分量的周期是 $\int_r^\infty dx/\sqrt F$，总实周期另乘 2。

$E'$ 的函数方程号为 $+1$。置
$z=\exp(-2\pi/\sqrt{3501})$，则其精确中心展开为
\[
 \frac{L(E',1)}2=\sum_{n\ge1}\frac{b_n}{n}z^n,
 \qquad b_n=\chi_{-3}(n)a_n(E).
 \tag{U6}
\]
有 $89/100<z<9/10$。例如
$2\pi/\sqrt{3501}<11/100$ 给下界；由
$\pi>157/50,\sqrt{3501}<296/5$ 得
$2\pi/\sqrt{3501}>157/1480>19/180>
\log(10/9)$，给上界。最后一个对数界由
$-\log(1-t)<t+t^2/(2(1-t))$、$t=1/10$ 得到。

在模 2、5、7 上直接数原方程的点，分别得
$\#E(\mathbf F_2)=5,\#E(\mathbf F_5)=9,\#E(\mathbf F_7)=13$，
故
\[
 b_2=2,\ b_5=3,\ b_7=-5.
\]
Hecke 递推及乘性给
\[
 b_4=2,\ b_8=0,\ b_{16}=-4,\quad
 b_{10}=b_{20}=6,\quad b_{14}=b_{28}=-10,\quad b_{25}=4,
\]
而 $3\mid n$ 时 $b_n=0$。
对其余素数项使用 $|b_\ell|\le\lfloor2\sqrt\ell\rfloor$。
$n\le31$ 的全部可能正贡献，逐项严格小于下表给出的千分数（表头 $B_n$ 表示上界 $B_n/1000$）：

| $n$ | 1 | 2 | 4 | 5 | 10 | 11 | 13 | 17 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $B_n$ | 900 | 810 | 329 | 355 | 210 | 172 | 138 | 79 |

| $n$ | 19 | 20 | 22 | 23 | 25 | 26 | 29 | 31 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $B_n$ | 58 | 37 | 55 | 35 | 12 | 36 | 17 | 14 |

这些都是把 $z$ 换成 $9/10$ 后的有理不等式，例如
$n=4$ 的界为 $(9/10)^4/2<329/1000$。
表中和为 $3257/1000$。
由 $|b_n|\le d(n)\sqrt n\le2n$，余项绝对值满足
\[
 \sum_{\substack{n\ge32\\3\nmid n}}\frac{|b_n|}{n}z^n
 \le
 \frac{2(9/10)^{32}(1+(9/10)^2)}{1-(9/10)^3}
 <
 \frac{2(9/10)^{32}(1+9/10)}{1-(9/10)^3}
 <\frac12 .
\]
故 $L(E',1)<2(3257/1000+1/2)<8$。

对于下界，只保留 $n=1,2,4$ 的正项即大于
$.89+.89^2+.89^4/2>1.99$。所有未知号项
$11,13,17,19,22,23,26,29,31$ 的负贡献至多 $604/1000$；
已知负项 $7,14,16,28$ 的绝对贡献分别小于
$343,164,47,19$ 个千分之一。再加尾界 $1/2$，总负贡献小于 $1.68$。
于是 $L(E',1)>0$。结合 (U3)–(U5) 得
\[
 0<M_3<4,\qquad M_3\in\mathbf Z,\qquad v_2(M_3)\le1.
 \tag{U7}
\]
这里不需要确定 $M_3$ 究竟为 1、2 还是 3。

## 3. 同一半整权形式及筛后的 2 整性

在 level $4\cdot389$ 的 Kohnen 新空间取 $f$ 对应的一维线。
$-3$ Shintani 提升的第三系数由 (U6) 的非零而非零。
其模符号代数性给一个有理系数生成元；归一 $C(3)=1$ 后存在固定整数
$D_h>0$ 使
\[
 D_h C(n)\in\mathbf Z\quad\text{对所有 }n.
 \tag{U8}
\]
这些事实分别是 Shimura–Shintani 新线、Kohnen 中心值公式与整模符号归一；精确文献定位见末尾。

389 处 Atkin–Lehner 号为 $-1$。对上述平方自由 $d$，Kohnen 公式在 $-d$ 和 $-3$ 的比值给
\[
 C(d)^2=
 \sqrt{\frac d3}\frac{L(E^{(-d)},1)}{L(E^{(-3)},1)}
 =M_d/M_3.
 \tag{U9}
\]
$C(d)\in\mathbf Q$，故其非零平方的 2 赋值为偶整数。由
$v_2(M_d/M_3)\ge-1$ 得 $v_2(C(d))\ge0$；零系数也当然整。

若 $n\equiv3\pmod8$ 且 $(n/389)=-1$，写成 $n=dm^2$，则
$d\equiv3\pmod8$、$(d/389)=-1$，且 $(m,2\cdot389)=1$。
在 $\ell\nmid2\cdot389$ 处的真 $T_{\ell^2}$ 递推是
\[
 C(\ell^2 n)
 =\left(a_\ell(E)-\left(\frac{-n}{\ell}\right)\right)C(n)
       -\ell C(n/\ell^2),
 \tag{U10}
\]
非整下标项按零处理。归纳给 $C(dm^2)\in C(d)\mathbf Z$。
因此筛后的固定形式
\[
 H=\sum_{\substack{n\equiv3\ (8)\\(n/389)=-1}}C(n)q^n
 \tag{U11}
\]
具有全部 2 整系数。

(U11) 在特征零中确为模形式：模 8 指示是四个 Dirichlet 角色的组合，389 指示用
$(\chi_{0,389}-\chi_{389})/2$，在 389 的倍数处也确为零。
所以 $H$ 是有限多个真 Dirichlet 扭曲的线性组合，在某个固定
$\Gamma_1(M)$ 上为权 $3/2$ 尖点形式，$M$ 的素因子只有 2、389。
这里的角色投影在有理系数中定义；其最后系数的 2 整性已经由 (U9)–(U10) 单独支付，未在模 2 中除群阶。

## 4. 真素数上的正密度非零

令
\[
 \vartheta=\sum_{j\in\mathbf Z}q^{j^2}\equiv1\pmod2,\qquad F=H\vartheta.
\]
$F$ 是固定层（仍只在 2、389 分歧）的有理系数权二尖点形式，全部系数 2 整，且 $a_3(F)=1$。
把 $F$ 在特征零中分解为有限个标准新形式及它们的旧退化。
对于素数 $v\nmid M$，退化参数大于 1 的项在第 $v$ 项为零，所以
\[
 a_v(F)=\sum_j\alpha_j a_v(g_j)
       =\sum_j\alpha_j\operatorname{tr}\rho_{g_j,2}(\operatorname{Fr}_v).
 \tag{U12}
\]
取包含所有 $\alpha_j$ 及新形式系数的固定数域，选 $\varpi\mid2$，
对各 $\rho_{g_j,2}$ 选稳定整格。
再取整数
\[
 k>\max_j\{-v_\varpi(\alpha_j)\}.
\]
若所有表示模 $\varpi^k$ 的 Frobenius 共轭类相同，则 (U12) 的差在 $\varpi$ 中。
这一步保留分解系数的全部分母，没有假设新旧分解在 2 处整。

取这些模 $\varpi^k$ 表示的有限 Galois 域，并合成
$\mathbf Q(\zeta_8,\sqrt{389},\sqrt{-43})$。
3 在整个合成域中无分歧。对其真实 $\operatorname{Fr}_3$ 共轭类使用 Chebotarev，得到正密度素数集；对其中所有不分歧 $p$，
\[
 a_p(F)\equiv a_3(F)=1\pmod\varpi.
\]
由于有理系数在 2 处整，这就是 $a_p(F)$ 为 2 单位。
同时 $\vartheta\equiv1\bmod2$ 给
$a_p(F)\equiv C(p)\bmod2$。附加的三个二次/圆分域直接给 (U1)，因为
$3\equiv3\bmod8$、$(3/389)=-1$、$(-43/3)=-1$。
故这些 $p$ 的 $C(p)$ 是非零 2 单位。

## 5. 从固定 2 非零到移动 p 单位

对 (U1) 的大素数，$E^{(-p)}$ 导子为 $389p^2$、函数方程号为正。
同 (U6) 的精确展开和 Hasse/Hecke 界给
\[
\begin{split}
 0<L(E^{(-p)},1)
 &=2\sum_{n\ge1}\frac{a_n(E)\chi_{-p}(n)}n
              e^{-2\pi n/(p\sqrt{389})},\\
 L(E^{(-p)},1)
 &\le4\sum_{n\ge1}e^{-2\pi n/(p\sqrt{389})}=O(p).
\end{split}
\]
(U9) 因此给
$0<|C(p)|=O(p^{3/4})$。
将其与同一个固定 $D_h$ 的 (U8) 合并，充分大时
\[
 0<|D_h C(p)|<p,\qquad D_h C(p)\in\mathbf Z.
\]
再排除 $p\mid D_h$，该非零整数不能被 $p$ 整除，遂证明 (U2)。

最后，$j(E)=1404928/389$ 非整，所以 $E$ 非 CM。Serre 大像定理排除有限个残余非满素数。
对任一固定辅助 $\ell$，其开 $\ell$ 进像内 trace 等于指定整数的集合 Haar 测度为零；用有限层 Chebotarev 后令精度增加，得
$a_p(E)\in\{0,1,-1\}$ 的素数集合上密度零。
$p>3$ 时非普通恰给 $a_p(E)=0$。因此除去这些零密度素数及任意固定有限例外后，仍保上述正自然密度。

## 6. 原始来源及界限

- 389a1 的模型、最优性和真有理挠子群见 [LMFDB 原曲线条目](https://www.lmfdb.org/EllipticCurve/Q/389/a/1)。本证明的点数与种子界另已逐式给出。
- Česnavičius, *The Manin constant in the semistable case*, Thm.1.2=2.13，[作者论文](https://arxiv.org/pdf/1703.02951)，给所用精确微分格。
- Casazza–de Vera-Piquero, JNT 249 (2023), §§2.2、3.1，Thm.3.1–3.2、(3.3)–(3.4)，[作者全文](https://personal.unizar.es/devera/research/papers/CdVP-padicLfunctionSK.pdf)，给所用固定新线、平方比与整 Shintani 归一。
- Deligne, *Formes modulaires et représentations ℓ-adiques*, Exposé 355，[原文](https://www.numdam.org/item/SB_1968-1969__11__139_0.pdf)，给 (U12) 的真表示；Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*，[作者机构原文](https://www.college-de-france.fr/media/jean-pierre-serre/UPL5874918517843398173_Serre_proprie_te_s_galoisiennes_des_courbes_elliptiques.pdf)，给大像输入。

这个正密度结果不涉及把变化曲线的 Sha 当作固定曲线的 Sha。它提供固定 $f_{389}$ 的一个明确半整权系数族及移动 $p$ 的单位性；原固定 rank 二曲线的通常全 Sha 仍需将这一输入接到已定义的完整原类。所有计算在本文中是有限手推不等式与公式证明，没有本地数学程序执行。
