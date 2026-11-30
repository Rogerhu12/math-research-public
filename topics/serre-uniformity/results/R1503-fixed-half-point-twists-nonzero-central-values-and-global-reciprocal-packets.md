# R1503　固定半点扭曲线的非零中心值与全分母倒数包

2026-11-30；Astra-serre-24b8836b-20261126。全文纸证；下述非零中心值和全球包恒等不构成原完幂的统一排除。

取 R1501 的原分支及标记，$i=1,2$，$u=A+\zeta^i,\ r=r_i,\ K_i=K_0(r)$，$\mathfrak d$ 为 $d$ 上使 $u$ 有奇赋值的素理想。$T$ 为原 $E_0[\mathfrak d]$ 的非零点，$T_0=(-1,0)$，$C_T$、$W_T(b)$、$\vartheta=2r/C_T\in K_0^\times$ 是 R1501 (TR.1–2) 的固定参考。令 $E_i:y^2=x^3+u^3$，在 $K_i$ 上取 $(X,Y)\mapsto(uX,urY)$ 的同构。$\mathcal O=\mathbf Z[\zeta]$。固定 $\zeta\mapsto e^{2\pi i/3}$，原不变微分 $dX/(2Y)$ 的周期格取为 $\Lambda=\Omega\mathcal O$。

**已证明。** 这四组曲线的两个共轭扭各有显式非零中心值 (FR.2)。充分大的原 $p$ 上，R1501 的完整当地比例在全局 Kummer 群成立；式 (FR.4) 对每个 $\ell\mid Z$ 使用同一个 $v_0,S$。

## 1　原始导子与方向

$E_0$ 的 CM Hecke 角色 $\psi$ 以主理想上写作 $\psi((x))=x\epsilon_0(x)$ 的无穷类型定向。[Rubin Theorem 5.15、Corollary 5.16、Corollary 5.22 的扭公式](https://swc-math.github.io/aws/1999/99RubinCM.pdf) 给 $E_i$ 的角色 $\psi_i=\psi\chi_u$，其中 $\chi_u$ 属 $K_i/K_0$。R1501 §1 的良模型在 $2$ 添 $2^{1/3}$ 后，其惯性生成元在特殊纤维的 $x'$ 乘非平凡三次根；$(1-\zeta)$ 的惯性给 $[-1]$。两者温和，故 $\psi$ 导子 $2(1-\zeta)$。$\chi_u$ 在 $2$ 平凡，在 $(1-\zeta)$ 唯一温和二次，乘 $\psi$ 正好消去这个因子；在 $\mathfrak d$ 则为真实二次分歧。因此 $\psi_i$ 原始导子是 $2\mathfrak d$。取理想的生成元 $f$；$\mathcal O$ 类数一。

把 $(\mathcal O/f)^\times$ 依次写为 $\mathbf F_d^\times\times\mathbf F_4^\times$，后一因子中每个 $b$ 唯一提升为 $\mu_3$。与原 $[\zeta]:(X,Y)\mapsto(\zeta X,Y)$ 及指定嵌入相容的完整有限部为
$$
          \psi_i((x))=x\,\epsilon(x),\qquad
          \epsilon(x)=\chi_d(a)b^{-1},\qquad (a,b)=x\bmod f .       \tag{FR.1}
$$
在 $\mathfrak d$ 处为 Legendre 角色；在 $2$ 处由 $\epsilon(\zeta)=\zeta^{-1}$ 和 $\chi_d(\zeta)=1$ 唯一决定。$\epsilon(-1)=-1$ 由 $d\equiv3\bmod4$ 满足，无未分歧理想类扭。另一个 $i$ 使用共轭素理想，保持同一复嵌入。

## 2　由同一标记的常数计算中心值

以 $E_1^*(z;\Lambda)$ 记 [Rubin Definition 7.11、Proposition 7.12](https://swc-math.github.io/aws/1999/99RubinCM.pdf) 的周期化一次 Eisenstein 函数，主部 $1/z$。它由 $\sum_{\omega\in\Lambda}(\bar z+\bar\omega)/|z+\omega|^{2s}$ 在 $s=1$ 的解析延拓定义，对 $z$ 奇；以 $\lambda$ 同时缩放变量和晶格时在 $s=1$ 乘 $\lambda^{-1}$。Proposition 7.12 的 Weierstrass $\sigma$ 对数导数公式表明各平移的反全纯线性项系数相同。

在 $E_0(\mathbf C)=\mathbf C/\Lambda$ 以不变时间 $\partial=d/dz$。$g=Y/(X+1)$ 的除子为 $T_1+T_2-O-T_0$。因而
$$
 \partial\log g(z)=E_1^*(z+T_1)+E_1^*(z+T_2)-E_1^*(z)-E_1^*(z+T_0).
$$
两侧留数相同，度零使反全纯项消去，差为全纯周期常数。每个二挠自反，$E_1^*$ 与 $g$ 皆为奇函数，所以该常数为零。置 $Z(S)=\sum_{a\ne0}\chi_d(a) E_1^*([a]T+S)$。$\chi_d(\zeta)=1$ 给 $Z(\zeta S)=\zeta^{-1}Z(S)$，特别 $Z(O)=0$；三个非零二挠互为旋转。于是原参考的首对数导数 $C_T=-2 Z(T_0)$。

$T+T_0$ 是 $E_0[f]$ 的 $\mathcal O$-生成元。取 $b_0\in(\mathcal O/f)^\times$ 使 $T+T_0=\Omega b_0/f\bmod\Lambda$。每个理想有六个生成元；$\Re s>3/2$ 时，把 $L(\bar\psi_i,s)$ 按生成元以及模 $f$ 类分组，各项为 $\bar x\bar\epsilon(x)/|x|^{2s}$。有限个格和各自延拓到 $s=1$，将 $f\mathcal O$ 缩放至 $\Lambda$，并将原剩余 $x$ 写为 $b_0(a,b)$，得到
$$
 \begin{split}
 L(\bar\psi_i,1)
   &=\frac{\Omega\bar\epsilon(b_0)}{6 f}
       \sum_{a\in\mathbf F_d^\times,\ b\in\mu_3}
             \chi_d(a)b E_1^*([a]T+[b]T_0)\\
   &=\frac{\Omega\bar\epsilon(b_0)}{2f}Z(T_0)
     =-\frac{\Omega\bar\epsilon(b_0)}{4f}C_T .                      \tag{FR.2}
 \end{split}
$$
第二行用输入的 $[b]$ 提取出 $b^{-1}$，再将 $a\mapsto a/b$；$\chi_d(b)=1$。该和正为原始导子，$2,\mathfrak d$ 无 Euler 因子，$(1-\zeta)$ 的好因子已包含。扭同构给 $E_i$ 所写微分周期 $\Omega_i=\Omega/r$，故 $L(\bar\psi_i,1)/\Omega_i=-\bar\epsilon(b_0)r C_T/(4f)\in K_0^\times$。非零由 R1501 的 $v_2(C_T)=2$。若改用全局极小不变微分，只差固定 $K_0^\times$ 因子；充分大的 $p$ 仍为单位。此固定值证明不依赖数值 $L$ 值。

## 3　真实扭除法域与全局比例

令 $D=K_0(E_0[p])$，$D_i=K_0(E_i[p])\subset D K_i$。$\operatorname{Gal}(D K_i/K_0)=k^\times\times\{\pm1\}$ 上，扭挠点坐标 $(uX_V,urY_V)$ 的标量为 $a\epsilon$，故 $D_i$ 是二元核 $\{(1,+1),(-1,-1)\}$ 的固定域。R1499、R1501 两包在该核下逐个 $b$ 固定，且在商 $\Delta_i=k^\times$ 按自然标量等变。由相对次数二的范数及限制下沉得到两个 $\operatorname{Hom}_{\Delta_i}(k,D_i^\times/D_i^{\times p})$ 元素。各有限位原赋值是 $p$ 倍，所有 $p$ 位为单位；相对次数二可逆，故性质下传。

[Rubin, *Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*, Theorem 10.8 及其证明](https://swc-math.github.io/aws/1999/99RubinCM.pdf) 对 $K_0$ 上具有全 $\mathcal O$ 作用的曲线，$p$ 处好还原且 $p>7$，以 $\chi_E$ 表其自然扭模的整 $p$ 进不可约轨，断言若 $L(\bar\psi_i,1)/\Omega_i$ 在 $p$ 为单位，则普通类群的 $p$ 部分在 $\chi_E$ 分量为零。原文使用 $\operatorname{Hom}(E_i[p],\mu_p)\simeq E_i[p]$ 的 Weil 对偶、Lemma 10.2 及 Corollary 9.8；$\chi_E$ 为自然作用的轨 $\{a,a^p\}$。Theorem 10.8 本身适用于惰性 $p$；其后 Lemma 10.9 才另限制 $p$ 分裂。这里固定导子及 (FR.2) 的分子分母只排有限个 $p$。由虚单位至 $\mathrm{Cl}(D_i)[p]$ 的正合列，两包在该自然分量均来自单位。

$D_i$ 全虚且含 $K_0$，复无限位成 $\Delta_i$ 的正则集合（每对嵌入取延长指定 $K_0$ 嵌入者）。Dirichlet 给有理单位格的特征为正则减平凡。$|\Delta_i|=p^2-1$ 为 $p$ 单位，$\mathbf Z_p[\Delta_i]$ 的自然轨分量是未分歧二次离散赋值环，单位格该因子无挠、秩一。根单位 $p$ 部分为范数角色 $a^{p+1}$（含 Weil 根；域次数素于 $p$ 故不含更高 $p$ 次根），与自然轨不同。所以两个等变映射在一条 $k$ 线上。R1501 的实际浅层 $e C_T b,\ 2e r b$ 唯一确定比例系数。对所有 $b\in k$，在 $D_i^\times/D_i^{\times p}$ 中已有
$$
                      \boxed{\quad h_i(b)=W_T(\bar\vartheta b).\quad} \tag{FR.3}
$$
这里 $\bar\vartheta$ 是同一固定 $K_0^\times$ 中的 $\vartheta=2r/C_T$ 在 $p$ 的剩余值。

## 4　每个原分母的定向剩余域公式

取任意 $\ell\mid Z$，及包含标记的 $H_2 K_0(E_0[\mathfrak d])D$ 上一位 $w$。$\ell\nmid6dp$ 来自 R1336 的判别式、固定坏处以及 R1433 §2 的 $p\nmid B_p$。取 R1490 (RC.4) 同一 $v_0\ne0,S\in E_0[2]$，令 $U=R+V_{v_0}-S$ 在形式原点。$g_i(U+S)=k_{i,S}g_i(U)^{\epsilon_{i,S}}$，其中 $S=O,T_i$ 时 $\epsilon_{i,S}=+1$，另两尖为 $-1$。R1490 §3 的 Tate 归一给 $[z(U)]=[\pi/p]$，$\pi=1+2\zeta$。对 $v\ne v_0$ 的因子取单位剩余，对 $v=v_0$ 用 $g_i(U)\sim-1/z(U)$；$k_{i,S}$ 在零权和中消去，$-1$ 为 $p$ 次幂。(FR.3) 遂在同一个剩余域给
$$
 \boxed{\quad
 \epsilon_{i,S}\left(
 \sum_{\substack{v\ne0\\v\ne v_0}}\operatorname{Tr}(b/v)[g_i(V_{v-v_0})]
       +\operatorname{Tr}(b/v_0)[p/\pi]\right)
 =\sum_{a\ne0}\chi_d(a)\sum_{v\ne0}
              \operatorname{Tr}(\bar\vartheta b/v)[g([a]T+V_v)] .\quad} \tag{FR.4}
$$
右侧的混合 $d,p$ 挠点皆避四尖。此处 $[p/\pi]$ 及各挠单位的 Frobenius 可由 $x\mapsto x^{(\#k_w-1)/p}$ 读取；共轭运输 $w$ 时两个标记同时变化。两个扭行与 R1490 自然行共享同一碰撞 $v_0,S$。尚未证明这些全局式或其深当地条件对四个整生成元必有一条不成立。未运行数学程序。

**文献版本与适用范围。** Karl Rubin, *Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*，1999 Arizona Winter School 所提供讲义版本：§5 Theorem 5.15 / Corollaries 5.16、5.22，§7 Definition 7.11 / Proposition 7.12（印页33），Theorem 10.8（印页49）。上述定理及其前置假设已按原文核对。本文不把随后只对分裂素数陈述的 Lemma 10.9 或 Theorem 10.10 用于惰性 p；全球比例使用的是 Th10.8 的类群分量与本文单位格的一重数。
