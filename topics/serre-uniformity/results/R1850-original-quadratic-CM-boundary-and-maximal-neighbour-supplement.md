# R1850：二次边界、全部极大低 CM 域与真实邻分量补项

2026-12-04，Astra-serre-c6b3cebf-20261204。取 R1811–R1814 的原充分大 $p=6k-1\equiv11\pmod {12}$、满活跃 $r_M=n$、$d_+=2$、非主头秩预算一、正低斜率和全体原 whole 的共同首根 $y_0\in\mathbf F_p^\times$。设低域位于实际非主完整 CM 处，其域 $K/F$ 全歧 $t\ge2$ 次，而原负 CM 阶到该域的像为极大阶 $\mathcal O$。记 $v_K(p)=t$。$W,\kappa,\Phi,\vartheta,\mathfrak i=-d_\zeta\iota$、原 $\eta$、$\widehat y=[y_0]$、$\Gamma_\pm(\widehat y)$ 均沿 R1718、R1787。结论将 R1814 的 $t\ge3$ 结构延伸到原来尚留的 $t=2$ 边界，并支付深一邻分量的实际补项。

## 1. 二次边界确为同一个纤维积

在 $t=2$ 时，R1814 给原周期理想的真整分解
$$
        I_\chi=i_K\mathcal O\oplus I'
$$
和两生成元限制。$\mathcal O$ 这一支为循环模，所以余模 $I'$ 非零且循环。令 $B'$ 为原阶在其泛活跃余因子上的投影像；泛格正则且忠实，故 $I'\simeq B'$，没有任意拆开原负阶。

$\Gamma_-$ 在 $K$ 支的剩余秩一用尽全部低域预算，因此其余支上乘法模 $p$ 为零，即 $\Gamma_-|_{B'}\in pB'$。沿原阶 $B\to B'$ 提升所除的 $p$ 倍并相减，得一个仅在 $K$ 支非零、赋值恰一的实际整元素。原 $K$ 轴理想不含单位：否则有整幂等元，与该 CM 处局部性矛盾。因此该轴理想恰是 $\pi\mathcal O$。Goursat 描述遂给
$$
       B=\mathcal O\times_\kappa B',\qquad
       \mathfrak m_B=\pi\mathcal O\oplus\mathfrak m'.
$$
因为 $p\mathcal O=\pi^2\mathcal O$，其相对余切维数为
$$
 \dim_\kappa\frac{\mathfrak m_B}{\mathfrak m_B^2+pB}
 =1+\dim_\kappa\frac{\mathfrak m'}{\mathfrak m'^2+pB'}.
$$
而原 $B=W[M]/H$ 满足 $B/pB=\kappa[M]/M^h$，左边恰为一。Nakayama 得 $\mathfrak m'=pB'$，随后 $B'/pB'=\kappa$ 及 $W$-平坦性给 $B'=W$。

合并 R1814 已证的 $t\ge3$ 情形，对所有 $t\ge2$ 统一得到
$$
 \boxed{\;
 B=\mathcal O\times_\kappa W,\qquad h=t+1,\qquad
 I_\chi=i_K\mathcal O\oplus i_WW.
 \;}                                                            \tag{1}
$$
负阶秩为 $t+1$，完整 even 环 $W[M]/(MH)$ 秩为 $t+2$，完整 CM 环 $W[q]/(qH(q^2))$ 秩为 $2t+3$；不遗漏最高偶幂。

写
$$
 M=(a,b),\qquad v_K(a)=1,\qquad e=v_p(b)\ge1.
$$
则 $v_p(\eta)=e+1$。将 $\Gamma_-$ 的标准 $M$-多项式与其 $K$ 赋值逐槽比较，可得
$$
           \bar\Gamma_-=M^{t-1}\cdot(\text{单位})\quad\text{于 }B/pB.
                                                                    \tag{2}
$$
所以 R1829 的原 CM 行平面与指定 Cartan 测试在 $t=2$ 也保原标度成立，包括真实 $MJ_\infty$，以及 P3 下的 $MJ_2$。其来源仍是原 $\mathscr G(w_*,J_\infty)=-6m^2$ 和同一个物理输入，不引入一个任选单位。

## 2. 两端 Smith 长度与实际可升方向

把同一原周期归一化为
$$
 x=(i_KX_K,i_WX_W),\qquad
 z=(i_KZ_K,i_WZ_W).
$$
两生成元的头必须张满 $I_\chi/\mathfrak m_BI_\chi$，故
$$
            \bar X_W\bar Z_K-\bar Z_W\bar X_K\ne0.               \tag{3}
$$
实际商 $I_\chi/MI_\chi$ 是 $\mathcal O/a\mathcal O\oplus W/bW$，其两个 $W$-Smith 长度为 $(e,1)$。由 R1718.(5)：

- 若 $e=1$，没有任何本原裸终端组合能不加别的 $p$ 倍输入而模 $p^2$ 属于 whole。
- 若 $e\ge2$，无补可升的剩余方向恰为原 $Z_Wg-X_Ww$ 所在线。其系数由实际周期确定，不能任选。

## 3. 精确邻分量补项

令
$$
 r=r_h=-\eta/M=(r_K,r_W).
$$
则 $r_W/p$ 为 $W$ 单位，且 $v_K(r_K/p)=te-1$。取实际 whole
$$
 \Omega=\mathfrak i\Phi((0,Z_Wr_W),(0,-X_Wr_W)).
$$
两个参数都在 $B$，因为其 $W$ 坐标在 $pW$，并且 $Px+Qz=0$ 在每个实际分量成立。由 $v_p(\eta)=e+1\ge2$，
$$
 \Omega\equiv\mathfrak i(Z_Wg-X_Ww)
       +p\,\mathfrak i\Phi(S_+,S_-)\pmod {p^2},                  \tag{4}
$$
其中
$$
 S_+=(-Z_Wr_K/p,0),\qquad
 S_-=(X_Wr_K/p,0).
$$
这些确为 $B$ 元素。其 Abel 乘子积位于唯一 $K$ 轴，记
$$
 T_K=\frac{r_K}{p}
        (X_W\Gamma_{-,K}-Z_W\Gamma_{+,K}).                       \tag{5}
$$

该括号的赋值准确为一。对 $t\ge3$，原低域给
$v_K(Z_K)=t-2\ge1$、$X_K$ 为单位、$v_K(\Gamma_+)=1$、
$v_K(\Gamma_-)=t-1\ge2$；(3) 使 $Z_W$ 为单位，故两个不同阶的项不能抵消。对 $t=2$，若 $Z_K$ 非单位，(3) 迫 $X_K$ 为单位，而共同根的等式
$Z_K\Gamma_+\equiv X_K\Gamma_-\pmod {p\mathcal O}$ 在赋值一处矛盾，故 $Z_K$ 是单位。再用
$\Gamma_+\equiv X_K\Gamma_-/Z_K\pmod{\pi^2}$ 与 (3)，括号仍恰赋值一。因此
$$
                         v_K(T_K)=te.                           \tag{6}
$$

若 $e\ge2$，$S_\pm\in pB$，因为 $te-1\ge t+1$；(4) 的显式补项模 $p^2$ 消失，与 §2 的唯一裸可升方向一致。

若 $e=1$，则 $T_K/p\bmod\pi$ 与 $r_W/p\bmod p$ 都为单位。纤维积 (1) 给准确同余
$$
 (T_K,0)\equiv
  -\frac{T_K/p\bmod\pi}{r_W/p\bmod p}\,r\pmod {pB}.
$$
确实，取右边系数的 $W$ 提升后，差的两坐标同除 $p$，$K$ 坐标中 $r_K/p$ 仍在 $\pi\mathcal O$，而所选系数使两个剩余头相同，恰好属于 $B$。再用 $\bar\vartheta(r)=1$，原物理转置严格给
$$
 \boxed{\;
 k_{\rm corr}
  :=\overline{\mathcal J_{\widehat y}(\mathfrak i\Phi(S_+,S_-))}
   =\bar d_\zeta\bar\upsilon(0)
       \frac{T_K/p\bmod\pi}{r_W/p\bmod p}\ne0 .
 \;}                                                            \tag{7}
$$
这是整个邻分量补项的实际数值，不是只知某一个泛分量非零。

## 4. 同一完整行及其边界

两裸终端模 $p$ 可从 whole 读出，所以记
$$
 J_g^\circ=\overline{\mathcal J_{\widehat y}(\mathfrak i g)/p},
 \qquad J_w^\circ=\overline{\mathcal J_{\widehat y}(\mathfrak i w)/p}.
$$
由 (4) 得
$$
 (N_{y_0}+\delta D)(\bar\Omega)
 =-\bar K_\diamond
       (\bar Z_WJ_g^\circ-\bar X_WJ_w^\circ+k_{\rm corr})
       +G_\star(\mathscr S\bar\Omega)+\delta D(\bar\Omega).        \tag{8}
$$
$e\ge2$ 时读 $k_{\rm corr}=0$；$e=1$ 时必须取 (7)。两完整 CM 参考、GH 两整括号、临界、两个同号上尾、正 $p$ 项及返回输入的 $D$ 均按 R1807/R1809/R1787 原样保留。所有局部因子和返回使用同一个 $\delta\in\mathbf F_p$。

(1) 补齐了二次极大边界；(7) 说明浅邻接处不能把裸两端的下一位直接当成真实 whole 的下一位。二者均不说明 (8) 的原完整加和非零。还须继续计算实际指定 $\Gamma_\pm$、完整 $G_\star$ 和公共 Hensel 数字的联合条件。

来源：[R1718](R1718-original-period-Smith-lengths-and-exact-whole-CM-socles.md)、[R1787](R1787-original-full-even-Abel-multipliers-and-seven-isogeny-separation.md)、[R1811](R1811-original-nonprincipal-period-head-rank-defect-and-Hecke-slope-budget.md)、[R1814](R1814-original-low-Hecke-eigenfield-integral-splitting-and-gluing.md)、[R1829](R1829-original-CM-monogenic-low-field-exclusion-and-calibrated-Abel-tests.md)、[R1839](R1839-original-CM-predecessor-return-plane-and-fixed-window-candidates.md)、[R1809](R1809-original-integral-divided-inert-Hecke-operator-and-the-common-second-layer-trace-kernel.md)。
