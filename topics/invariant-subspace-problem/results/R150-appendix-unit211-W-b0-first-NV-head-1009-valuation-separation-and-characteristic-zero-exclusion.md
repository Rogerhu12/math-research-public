# R150：W/b0 第一 NV 头的 1009 赋值分离与特征零整支排除

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明；本篇不执行新计算。** 新的模 1009 原排除与已经证明的全坐标整性、逐个旧单位相结合，给任意当前特征零 W/b0 原点及其任一 1009 延拓赋值 $\nu$：
$$
\boxed{\min\{\nu(f),\nu(T+u\sigma)\}=0.}
\tag{1}
$$
约定 $\nu(0)=+\infty$。特别，整个特征零
$$
f=0,\qquad T+u\sigma=0
$$
原闭支为空；在整个特征零 $f=0$ 原商中，$T+u\sigma$ 是单位。更强地，只要原点的 $\nu(f)>0$，就已经有 $\nu(T+u\sigma)=0$，不要求其特征零坐标 $f$ 恰等于零。

本篇不是由任意多元模空性直接推出有理空性。下面明确给出同一原点的整模型、所有分母在剩余下非零的原因，以及它进入本次已排空图的完整过程。不排除整个 f0、整个 W 或普通 Hilbert ISP。

## 1. 原坐标和 sigma 方向

固定此前的 $p+q=2$ 原 Gram／值同次规范，工作于当前正确 W、$b_0=0$ 的物理图。记
$$
e=u-1,\quad Q=ek,\quad \delta=1-Q,\quad m=u-\ell,\quad
M=\delta\ell^2-m^2,\quad V_{\rm bar}=uk+2,
$$
$$
J=2u(1-u)+\ell Q,\quad
A_*=4uQ-J,\quad
T_0=2u-\ell Q-2u^2,\quad
\Phi=T_0+4u-4+Q.
$$
原值记号为
$$
\mu=2\lambda-3,\qquad
\kappa=\frac{uQ\ell}{A_*},\qquad T=\kappa\mu,
$$
$$
A_\lambda=2\lambda^2-2\lambda+1,\quad
D=\ell A_\lambda-T^2.
\tag{2}
$$

本篇与新第一 NV 因子稿使用同一方向：
$$
\rho^2=\delta,\quad p=1+\rho,\quad q=1-\rho,
$$
$$
h_B=1+\frac{T+m\sigma}{\ell}-\rho\sigma,\qquad
h_C=1+\frac{T+m\sigma}{\ell}+\rho\sigma.
\tag{3}
$$
因此 $\sigma=(h_C-h_B)/(2\rho)$，且
$$
M\sigma^2=D.
\tag{4}
$$
部分既刊整性稿把中心方向取为 $(h_B-h_C)/(2\rho)$。它与本篇的 $\sigma$ 差一个负号；所引整性、(4) 与单位性结论不变。本篇不把两个方向的三矩或一次式混用。

为免与 $A_\lambda,A_*$ 混淆，以下记新的几何头为
$$
\mathfrak a=T+u\sigma.
\tag{5}
$$

## 2. 已付整模型及完整单位清单

固定 $\nu(1009)>0$ 的延拓赋值，令 $\mathcal O_\nu$ 为其赋值环、$\mathfrak m_\nu$ 为极大理想、$\mathbf k_\nu$ 为剩余域。

以下均是已刊的整个原边界结论，不是本篇新增的假设：

1. [整个一般 mu 极点排除](R150-appendix-unit211-W-b0-entire-general-mu-pole-exclusion-and-1009-integrality.md)证明 $\nu(\mu)\ge0$，包括所有原首项下降及剩余 $P_{02}=0$ 的可能情形。
2. [mu 整与完整归一原 Gram 整性](R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)给同一个原点的全部归一 Gram、$\lambda,T,f,\sigma,w,h_B,h_C$ 坐标在 $\mathcal O_\nu$ 中。其真 singleton 首一二次包含 dual 交叉项，未使用撤回的 e207 均值。
3. [整个 D 正阶排除](R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md) §2 汇总所需的十八个原权单位，§7 补齐 $D,\sigma$ 的单位性。完整清单为
   $$
   \mathcal S=\{
   u,e,k,V_{\rm bar},Q,\delta,\ell,M,m,k+2,Q-2,
   \Phi,k+4,T_0,A_*,J-Q,2u-1,P_{02}\}.
   \tag{6}
   $$
   每个 $s\in\mathcal S$ 都满足 $\nu(s)=0$，另有 $\nu(\sigma)=0$。
4. [原 U0 尺度的 1009 单位性](R150-appendix-unit211-W-b0-original-U0-1009-unit-and-etale-cubic-scale-recovery.md)由 $P_{02}=-2U_0^3$ 支付 $\nu(U_0)=0$，所以归一值坐标确来自同一次规范的原值。该项不以剩余 Gram 秩保持为前提。

因 $2$ 是1009单位，(2) 给 $\lambda=(\mu+3)/2$ 整、$\kappa$ 为单位、$T$ 整。由 (4) 及 $M,D$ 单位，$\sigma$ 为单位。故 $f$ 和 $\mathfrak a$ 都整，(1) 左边至少为零。

$\rho$ 由 $\rho^2=\delta$ 为单位。原
$$
b=\frac{\ell+m/\rho}{2},\qquad
c=\frac{\ell-m/\rho}{2}
$$
先都整，而
$$
pq=Q,\qquad bc=M/(4\delta)
$$
是单位，所以 $p,q,b,c$ 也各为单位。取剩余后整个原 dual 代数、两个 singleton 与同一 Gram 的多项式必要条件都有定义。需要使用的除数均已列出；没有在这里预付 Bv、G36、$\mu$、$\mu+2\sigma$ 或新的消元首项。

## 3. 新模排除的准确输入范围

[新完整 N1 范数排除整个第一 NV 因子](R150-appendix-unit211-W-b0-f-zero-entire-first-NV-factor-original-N1-norm-exclusion.md)已经在 $\mathbb F_{1009}$ 的当前原单位图证明
$$
(I_{\rm f0},\mathfrak a)=(1).
\tag{7}
$$
它用完整原 N1 的新八阶乘法范数，得到普通原必要式 $G_{110}(\zeta)$。该新式的完整不可约因子次数为
$$
1,\ 1,\ 1,\ 3,\ 14,\ 83
$$
并保全部重数。因此它与此前已证明不可约的 $C_{63}(\zeta)$ 原必要覆盖互素。一元 Bézout 与两条完整原来源给 (7)，不是仅在约化点集的排除。

准确来源包括：source3efcd3a3c23e9edf1a86212dc64adee9e3283043，
发布/执行读取提交9f139cde825a94a0249c1a5145998c56b672cd95；
唯一首次执行2026-11-29 04:02:05.376470—04:02:07.897554 UTC，
2.5210655580012826秒、exit0。其普通三原分子和全部实际分母均已返回。
旧63次域没有重跑，本篇也不计算新的 Bézout 乘子。

(7) 在任意特征1009扩域中仍成立，因为它是原理想身份。它所用的全部旧支持恰是 (6)、$\sigma$ 及以下坐标的明确拉回。因而可以应用于 $\mathbf k_\nu$；不要求该剩余域等于 $\mathbb F_{1009}$ 或先选某个不可约因子的单一嵌入。

## 4. 反设同时正阶时的同点完整约化

假设反而
$$
\nu(f)>0,\qquad \nu(\mathfrak a)>0.
\tag{8}
$$
取同一原点在 $\mathbf k_\nu$ 中的剩余。所有归一坐标整，(6) 和 $\sigma$ 的剩余都非零。由 (8)，
$$
\bar f=0,\qquad
\bar T+\bar u\,\bar\sigma=0.
\tag{9}
$$
定义同一点的新坐标
$$
\zeta=\bar u\,\bar\sigma=-\bar T,\qquad v=\bar u^{-1}.
\tag{10}
$$
$\zeta,v$ 非零。原 b0 的 $\bar T=\bar\kappa\bar\mu$ 与旧 $\kappa$ 单位进一步给
$$
\bar\mu=-\zeta/\bar\kappa\ne0.
\tag{11}
$$
这只是附加 (9) 后的推论，不支付整个 W 的 $\mu$ 单位。

令
$$
A=2\bar\lambda^2-2\bar\lambda+1,\qquad
B=4\bar\lambda^3-6\bar\lambda^2+3\bar\lambda-1,
$$
$$
\Omega=2A\zeta v+B,\qquad
\Lambda=2\zeta^2v-A.
$$
原二、三矩和 (9) 正是新模型的同点恢复，给
$$
\bar u=1/v,\quad
\bar Q=\frac{\Omega}{\zeta^3v^2},\quad
\bar\ell=\frac{\zeta\Lambda}{\Omega},\quad
\bar e=\frac{1-v}{v},\quad
\bar k=\frac{\Omega}{\zeta^3v(1-v)}.
\tag{12}
$$
全部新写分母有原单位身份
$$
v=1/\bar u,\qquad
1-v=\bar e/\bar u,\qquad
\Omega=\bar Q\,\zeta^3v^2.
\tag{13}
$$
故 (12) 没有把原点送到一个被新坐标反演删除的边界。

(3)、(9) 给
$$
\bar h_B=1-\bar p\,\bar\sigma,\qquad
\bar h_C=1-\bar q\,\bar\sigma,\qquad
\bar w=\bar\lambda-1+\zeta,
$$
与新源的完整原值恰相同。其 f0 恢复采用
$$
S=\frac{(1-\bar u)\bar T_0-\bar\lambda\bar P_{02}}{\bar Q},
$$
$$
t=-\frac{\bar T_0S+(\bar\ell+\bar T)\bar P_{02}}
{\overline{bc}\,\bar\Phi}.
\tag{14}
$$
(14) 的分母由 (6) 和 $bc=M/(4\delta)$ 支付；原 E0/N0/P1 使它恢复同一个 $t$，不为不同方程另选根。恢复 $x,y$ 只再倒旧 $M$。

新模型的两条普通首一来源为
$$
q_\lambda=-\frac{\bar\sigma}{8}\,NV,\qquad
q_v=\frac{L_b}{4\zeta\bar u^3}.
\tag{15}
$$
它们的所有除数都非零。完整原 W、真 dual E1、singleton 两均值、N1、NV、b0 和原矩在约化后仍为零；各式只使用原整坐标和已支付的分母。因此 (9)–(15) 确实给 (7) 的一个同点解。

把 (7) 的原恒等式代入该点，得到 $1=0$，矛盾。这排除 (8)。两项本来都非负，故 (1) 完全证明。证明也涵盖任一项为零、即其赋值为 $+\infty$ 的情形。

## 5. 特征零整支排除与原商单位

若存在特征零物理点满足 $f=\mathfrak a=0$，则取任一1009延拓赋值便违反 (1)。

这个取赋值步骤不要求原矩阵轨道全部定义在数域上。此前[整 b0 的规范坐标 Artin 包络](R150-appendix-unit211-W-entire-b0-23088-normalized-Artin-length.md)已证明所用比值、Gram 和值坐标所在的有限生成有理商有限维。每个这些规范坐标的复点因此定义在一个有限数域扩张中；$\rho$ 及需要的 $U_0$ 只分别再作已列首一二次、三次扩张。选该数域中任一位于1009上的素理想即可得到所需赋值。未纳入的物理矩阵轨道或额外缩放不参与此规范坐标论证。

于是整个特征零规范原商加 $(f,\mathfrak a)$ 后没有复点。该商是有限生成有理代数的有限局部化，弱 Nullstellensatz 及 $\mathbb Q\to\mathbb C$ 的忠实平坦性给
$$
\boxed{(I_{\rm phys},f,\mathfrak a)=(1)
\quad\text{于当前特征零规范原单位环}.}
\tag{16}
$$
因此 $\mathfrak a$ 在 $f=0$ 的完整原商中是单位。这是理想层面的存在性结论，连同任意幂零结构；本篇没有声称已打印一组新的有理多项式单位乘子。

与 (16) 相比，(1) 还控制没有满足特征零 $f=0$ 的原点：只要 $\nu(f)>0$，就有 $\nu(\mathfrak a)=0$。这正是后继使用 f0 剩余图时所需的边界保持，不靠原特征零开条件自动延续。

## 6. Bv 整零补图上新增的准确单位

定义未约去 $\ell$ 的原值头
$$
\mathfrak b=2T+2m\sigma-\ell\mu.
$$
它等于 $\ell$ 乘既刊的 $h_B+h_C+1-2\lambda$；因为 $\ell$ 已为单位，两者定义同一个 Bv 零图。普通恒等式为
$$
\boxed{2\mathfrak a-\mathfrak b=\ell(\mu+2\sigma).}
\tag{17}
$$
证明仅用 $u-m=\ell$。

新模原排除 (7) 已支付 $\mathfrak a$ 在整个特征1009真 f0 商的单位性。因此在附加 $\mathfrak b=0$ 的原商内，
$$
\boxed{\mu+2\sigma=2\mathfrak a/\ell\ \text{为单位}.}
\tag{18}
$$
同理，(16) 给特征零 f0、Bv0 商上的 (18)。

对赋值点还有精确版本：若 $\nu(f)>0$ 且 $\nu(\mathfrak b)>0$，则 (1) 给 $\nu(\mathfrak a)=0$。由 (17) 两项中一个为单位、另一个为正阶，
$$
\nu(\mu+2\sigma)=0.
\tag{19}
$$
这里 $2,\ell$ 是旧1009单位。

(18)–(19) 不恢复被撤回的 Bv 单位，反而是在完整 Bv0 图上工作。也不把 $\mu+2\sigma$ 支付到未附加 Bv0 的整个 f0 或 W。新单位的来源是此次完整第一 NV 头排除，而非旧 e207 泛覆盖。

## 7. 来源、去重与后继范围

本稿只合成已刊原整性与本次新的完整模原排除，未运行任何数学源、重算旧63域或修改旧预算。直接读过的来源正文包括：

- mu 极点整支：4fa21005f8ddea3fb9e6f0820fbd6fdb44f5e1a0；
- 全归一 Gram 整性：d4fbc1e63d887dd639a4f004868d3c20af772303；
- D／sigma 单位：be7b4ae8ae02db27b26f613bbc27bd3c1d688127；
- U0 原尺度：9ce38637d6c41ced360e46ebe4f8c5c8d1714747；
- b0 有限规范包络：8de4153999c42b9f98ae1d79582d898bc2a70354；
- 新 N1 模全排：2a9f18b51cb8a58fa025bde8a1fb06de8dd247f0。

第2项清单中的 D 单位来源准确链接为
[整个 D 正阶排除与三个1009单位](R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md)。
sigma 方向已在第1节明示；其平方、整性和单位性与旧正向命名相容。

新的真 N1、Bv 补图与其它 f0 原条件继续保留；(1)、(16)、(18) 只关闭和支付明列的原范围，普通复可分无限维 Hilbert ISP 仍未完成。
