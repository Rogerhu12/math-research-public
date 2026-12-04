# R1877：原非挠完整周期的归一化两臂比超越性与真实奇 Hecke 商有限性

2026-12-04，Astra-serre-c6b3cebf-20261204。保同一个原 $p$、实际 $D_0$、one-$p$ Serre-tensor/image、原标记及 Hecke 作用。以下为特征零的逐个实际非 CM paired 因子结论。$q=Q_{\mathcal H}$ 是 R1220 的晶体–Hodge 返回，$M=q^2$；区别 R1218 的有限类型幂等元 $e_{V_m}e_N$。把 $\overline{\mathbf Q}$ 沿原本位嵌入 $\mathbf C_p$。

## 1　指定原点的代数 Lie 投影

取负序 $\mathcal R_F$ 泛纤维的一个活跃特征 $\psi$，即 R1268(24–29) 在此的原两个坐标 $x_\psi,z_\psi$ 不同时零。这里 $x$ 是 $v_{\mathcal H}=x_{\rm ev}e+qze$ 的偶坐标在负序的像。原 CM 正特征被 $q$ 杀，不在这个泛特征内，故 $M_\psi\ne0$。在 $\mathbf C_p$ 上负序的一枚特征在完整纯格给真正二维平面 $V_\psi$，两自然臂各一维，由原正则模及 $\Phi$ 的泛纤维同构得。

这个平面及原 Jacobian 到它的 Lie 满射可在 $\overline{\mathbf Q}$ 上取。详列其箭头。R1218(3–10) 以 $E_0=\mathbf Q(\zeta_{p+1}+\zeta_{p+1}^{-1})$ 的有限字符、完整代数 pull–push，在 $J\otimes_{\mathbf Z}\mathcal O_0$ 上给实际几何满射 $v_0$ 到阿贝尔像 $B_{\rm im}$。在泛纤维及固定嵌入 $\iota:E_0\hookrightarrow\overline{\mathbf Q}\subset\mathbf C_p$，$\operatorname{Lie}(J\otimes\mathcal O_0)_\iota$ 通过 $u\mapsto e_\iota(u\otimes1)$ 同构于 $\operatorname{Lie}J$；系数幂等 $e_\iota$ 在 $E_0\otimes\overline{\mathbf Q}$ 已定义。$dv_0$ 满且和这些系数幂等交换，故固定槽也满。原 $f=D_{\rm den}^{-1}v_0$ 只添同一有理单位且 $fE_m=f$。R1222 的 $e_{\rm new}=1-(1+\delta+\delta^2)/3$ 为代数 deck 投影。R1257 §3.3 的全部 good 对应经代数 $\sqrt[3]4$ 的指定三次同构并在满六组件上运输；因此这些泛纤维 Lie 算子都是代数矩阵，含真实 inert 返回。其共同特征值均代数。各同时半单泛特征的投影可由有限多个这样的算子用代数系数插值得到（先在有限多不同元组间逐对选分离算子）。偶子代数亦如此：可取好 Hecke 的偶单项式；按 $D_\delta$ 的共轭，有限偶投影不需用 $q$ 的未知系数。

因此复合有一个代数满射至 $V_\psi$。R1036 §§5–6、R1224 §§3–4 逐个原非挠 paired 块给 $\mathbf Q$-简单簇 $C$、原点像 $\beta\in C(\mathbf Q)$ 及中心 $F_0$，$\dim C=2[F_0:\mathbf Q]$。这里选的是原 $J$ 中唯一的一份：split-good 特征在 $G_{\mathbf Q(\sqrt{-3})}$ 上准确区分其余 paired 块及 CM，在此块区分出 $F_0$ 的嵌入；原 finite $p$ 最高型与 $e_{\rm new}$ 先取，old 不入靶。故上述复合在有理同源分解中杀其它原块，诱导
$
                  L_\psi:\operatorname{Lie}C_{\overline{\mathbf Q}}
                                  \twoheadrightarrow V_\psi .      \tag{1}
$
具体即使先在 $J$ 取整个 isotypic 分量，也用 split-good 与上述实际满射的交换性：在其余特征上线性算子差为非零代数标量，而靶只是给定特征。没有将同源模型上的整格、Néron 指数或局部 $W$ 系数向量 $e$ 当作代数基。原 $D_0$ 若投影为挠点，其对数在整个对应块为零，与活跃矛盾。故此 $\beta$ 非挠。按 R1224(3),(9–11)，投影的 $v_{\mathcal H,\psi}$ 为 (1) 作用于原 $\log\beta$ 乘共同非零标量，允许先将点乘到形式群再除回。原 $\pi_0^{-(a+2m)}$ 归一与固定系数槽对两臂相同。

$\log\beta$ 不落任何真 $\overline{\mathbf Q}$ 线性子空间。所用 Fuchs–Pham Theorem 2.2 给包含指定代数点的正维代数子群；其 Lie 在给定代数子空间内。取 $\beta$ 的一个非零整数倍进入原小邻域。由于 $C/\mathbf Q$ 简单且点有理非挠，其整数倍的循环子群的 Zariski 闭包在 $\overline{\mathbf Q}$ 上为整个 $C$：闭包对绝对 Galois 稳定，单位分支在 $\mathbf Q$ 上定义，非挠迫正维。故定理给的子群不能有真 Lie 包含，矛盾。由 (1)，原 $v_{\mathcal H,\psi}$ 不落 $V_\psi$ 的任何代数直线，公共非零标量不影响这一结论。[Fuchs–Pham, *The $p$-adic analytic subgroup theorem revisited*, Th. 2.2](https://arxiv.org/pdf/1502.00768#page=2)；原指定点版本亦见 R682 §2、R1011 §6。

## 2　除去局部晶体特征标度

取 $\lambda_\psi^2=M_\psi$ 任一平方根。虽然没有声称 $q$ 或 $\lambda_\psi$ 自身代数，其相对算子 $J_\psi=q/\lambda_\psi$ 在 $V_\psi$ 上代数。确原 $\mathbb A^{\rm odd}=q\mathcal R$；若每个实际 odd good 单项式都在此平面为零，整个 odd 部都零，与 $q^2=M_\psi\ne0$ 矛盾。故可取一枚非零实际奇 good 算子 $H$，或取一个非零奇单项式后取其一个非零奇素因子。$H=q\,s(M)$ 中 $s$ 只记该平面上的偶标量，不需假所有分量单生成。于是 $H$ 在 $V_\psi$ 上的两特征为 $\pm a$，其中 $a\ne0$ 是代数数；在所选配对号下 $J_\psi=\pm H/a$。这付清了归一化算子，不从局部正则 Hecke 展开的 $W$ 系数推出代数性。

$e_\psi$ 所在正自然臂是代数 deck 特征线。取其非零代数基 $e_0$，则 $e_\psi=\mu e_0$ 且 $\mu\ne0$ 可为任意本地标量。因为 $J_\psi^2=1$ 且 $J_\psi$ 换臂，$e_0,J_\psi e_0$ 为 $V_\psi$ 的代数基。在该基下原同一对数为
$
       v_{\mathcal H,\psi}
           =\mu\{x_\psi e_0+\lambda_\psi z_\psi J_\psi e_0\}.
$
两坐标各自非零，否则落代数直线。它们之比亦不能是代数数，否则仍落一条指定代数直线。因此
$
 \boxed{\quad x_\psi z_\psi\ne0,\qquad
 \frac{x_\psi}{z_\psi\sqrt{M_\psi}}\ \text{对 }\overline{\mathbf Q}
                   \text{ 超越},\qquad
          M_\psi z_\psi^2-x_\psi^2\ne0.\quad}                     \tag{2}
$
换平方根只改符号。原齐次生成元的未知共同 $\mu$ 已消去；没有把 $A=x/z$ 或 $M$ 单独称为对 $\mathbf Q$ 代数或超越。

## 3　真实满活跃商的精度

当 $r_M=n$ 时置 $I=(x,z)\subset\mathcal R,\ I^{-1}=(\mathcal R:I)$。R1268(25–29) 给 whole 在 $\Phi(\mathcal R^2)=qP_{\rm pure}$ 中的同一两份坐标 $(zt,-xt),\ t\in I^{-1}$。满活跃使泛纤维每个分量的 $x,z$ 不同时零，故 $xP+zQ$ 的核恰为这个饱和模，像为整 $I$。如 [R1876](R1876-maximal-full-Hecke-whole-quotient-and-third-digit-capacity.md) 的真实 $q(P,Q)=(Q,MP)$，而 $q^2=M$ 已保 whole。遂有
$
       qP_{\rm pure}/(\mathbb A{\cal M})
              \cong_W I/\{(Mz^2-x^2)I^{-1}\}.                    \tag{3}
$
由 (2)，该分母的泛乘子在整个满活跃 $\mathcal R_F$ 可逆；(3) 的确是有限 $W$-模。此结论同时覆盖满活跃主处和非主处，另存真正 pure CM 自由增广。未满活跃的 inactive 泛方向不可用 (2) 删除。

例如原非极大浅三次 $I=i\mathcal O,\ z/i$ 单位，(3) 是 $\mathcal O/\pi^{d+2}\mathcal O,\ d=v_\pi(M-(x/z)^2)$，现在 $d$ 必为有限整数。归一化的超越性排除精确根，并不排除 $d\ge5$ 或给统一上界。真实两位 $N_{y_0}+\delta D$ 仍需 R1809(9a),(13) 的完整前驱、GH、临界、全上尾与正 $p$ 补；(2) 不将某个指定有限位的总和判作非零。
