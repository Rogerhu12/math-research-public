# R1429　原分母全部带标记理想在同一个特征素数射线群中的压缩

2026-11-29。**已证明。** 沿 [R1427](R1427-original-isogeny-discriminant-array-and-flat-third-digit.md) 的同指标 $c=1$、$N=\operatorname{rad}Z$、$m_\ell=6v_\ell Z$；保留R1427 的 $D,\Gamma,y,\kappa,C_z,B_C,\eta,c_3$ 及固定深类。取 $\mathfrak p$ 为 $D$ 的唯一 $p$ 位，$\mathscr R=\operatorname{Cl}_{\mathfrak p^{p+3}}(D)/p$，群律加法。$D$ 全虚，无无限位模条件。射线互反均取算术 Frobenius。对每条 $C\subset V$ 令
$$
 \mathfrak a_C=
     \prod_{\ell\mid N}\prod_{\mathfrak l\mid\ell:\,C_\mathfrak l=C}
                         \mathfrak l^{\,m_\ell},
 \qquad
 r_C=\operatorname{rec}_{\mathfrak p}
                 [1+\tilde z^{\,p-1}y^{p+2}]\ \in\mathscr R
                 \quad(C=C_z).
$$
第一个积是 **$D$** 的素理想，$C_\mathfrak l$ 是 R1427 §1 的原 Tate 连通线，随位 Galois 等变。标量在 $G_D$ 不改变此线，故不依赖更高几何延拓。$m_\ell$ 的每一项均来自真分母。第二个式中的互反先由单一 $p$ 位单位到全局射线群；模 $p$ 时局部的 $p$ 次幂及 $U^{p+3}$ 均消失。

**逐线等式。** 在 $\mathscr R$ 中对全部 $C$ 同时有
$$
                   [\mathfrak a_C]=[(Z^6)]+c_3 r_C.                  \tag{DR.1}
$$
为证，按R1427 §5.2 取 $S=1$ 或 $J$ 的射影类（随 $\eta=+1$ 或 $-1$）。该射影平移与整个二面体群的作用交换，因为 $\bar J=-J$。每条线的全局数
$$
          \Xi_C=Z^{6(p-1)}\, U_{F,C}/U_{A,SC}\in D^\times
$$
给确切主理想
$$
                       (\Xi_C)=\mathfrak a_C^{\,p^2-1}.             \tag{DR.2}
$$
在原 $\ell\mid N$，原 Tate 两类指数为 $p(p-1)m_\ell$ 及 $(1-p)m_\ell$；$Z^{6(p-1)}$ 对各 $\mathfrak l$ 同时补 $(p-1)m_\ell$，因为 $D$ 在这些位未分歧。参考 $A$ 所有这些线商都是单位。因此连通线处为 $(p^2-1)m_\ell$，其余零。$p$ 在原 $Z$ 外，两组线商在 $D_\mathfrak p$ 的赋值都等于 $12$（以 $v_{\mathfrak p}(p)=p+1$），故比值的 $p$ 赋值零。其余有限位潜在好，商判别式比为单位。各 $\mathfrak a_C$ 的支集两两不交，$\prod_C\mathfrak a_C=(Z^6)$。$\operatorname{Norm}_{D/K}\mathfrak a_C=(Z^6)$ 亦成立，每个 $K$ 位在 $D/K$ 完全分裂且这些位的连通线跑遍所有线。

单个 $\mathfrak p$ 位的主单位比也无未付公共因子。选近根标记 $F'$ 后，$U_{F,C}$ 对应 $F'$ 的 $SC$ 商，而 $\Delta_{F'}/\Delta_A\in1+p^t\mathbf Z_p$，$t\ge2$，由 $\log/p$ 再 $\exp$ 在 $\mathbf Q_p^\times$ 本身就是 $p$ 次幂。平方根的残域根单位阶素于 $p$。R1427 式 (DW.12) 换 $z$ 为 $Sz$，$\tilde S^{p-1}=\eta$（$\bar S/S=\pm1$ 在 Teich 提升亦然）。因而
$$
          [U_{F,C}/U_{A,SC}]
             =c_3[1+\tilde z^{\,p-1}y^{p+2}]
        \quad\text{于 }D_\mathfrak p^\times/D_\mathfrak p^{\times p}. \tag{DR.3}
$$
这是原空间的**逐线**式，不仅是 $W$ 张量之和。$t\ge3$ 两侧皆零，$t=2$ 时下一深度 $y^{p+3}$ 已全为 $p$ 次幂。由全局主互反，主理想在该射线群的类为其原 $p$ 位互反的负值。用 $p^2-1\equiv-1$ 及 $6(p-1)\equiv-6\bmod p$ 于 (DR.2–3)，得 (DR.1) 的正号；$[(Z^6)]=-6\operatorname{rec}_{\mathfrak p}[Z]$。

**像及所有高特征。** $\mathbf F_p$-线性映射
$$
  \mathbf F_{p^2}\longrightarrow\mathscr R,\qquad
        a\longmapsto\operatorname{rec}_{\mathfrak p}
                                 [1+\tilde a\,y^{p+2}]
$$
是单射。加法及标量乘法先在模 $y^{p+3}$ 成立；$\Gamma$ 以忠实范数一角色、$\tau$ 以取共轭作用在输入上，使之为绝对单的 $W$ 型。若整个图为零，R1427 §6 的固定 $h$ 在每个 $[1+\tilde a y^{p+2}]$ 取零，违反 $\langle h_p,b_{\rm top}\rangle_p=1$。$r_C$ 因而是在该固定二维子空间中由 $z^{p-1}$ 给出的准确范数一轨道，所有 $p+1$ 点互异，其和零。特别 $t\ge3$ 时全部 $[\mathfrak a_C]$ 相同；$t=2$ 时全部互异，减共同的 $[(Z^6)]$ 后，张成的空间恰是上述**一份** $W$。两者的选择就是[R1404](R1404-original-all-cyclic-Fermat-quotients-exact-common-local-p-depth.md) 共同第三位条件。

更明确地，令 $V_0$ 为有基 $e_C$ 的 $p+1$ 维置换空间。$e_C\mapsto[\mathfrak a_C]$ 是 $\operatorname{Gal}(D/\mathbf Q)$ 等变映射。在循环群 $\Gamma$ 上，它消掉全部特征，惟一可能留存的是平凡特征及 $\rho^{\pm1}$，$\rho(a)=a^{p-1}$。特别对任意 $2\le j\le(p+1)/2$，包括二次特征，$\rho^j$ 上为零；不需假定这些分量的普通类群为零，也不只在 $\mathscr R$ 的某个事先选出的商成立。若 $2\le j<(p+1)/2$，置 $W_j=\mathbf F_{p^2}$，$\Gamma$ 以 $(z/\bar z)^j$ 作用，$\tau$ 以横线作用。这些都是两两非同构的绝对不可约二维表示。$\mathscr R$ 的每个这样的型至少实际出现一次。可用任意深 $p$ 模的 pro-$p$ 射线群 $\mathcal X$ 证明：对其与唯一 $p$ 位的局部单位、全局单位闭包的类域论正合列先张 $\mathbf Q_p$。局部 log 的有理 $\mathbf Q_p[\mathcal G]$ 模是 $D_\mathfrak p$ 的正则表示（局部正规基），每个提升的 $W_j$ 重数二；全局单位中各 $W_j$ 重数一（Dirichlet 的 $\operatorname{Ind}_{\langle\tau\rangle}^{\mathcal G}\mathbf1-\mathbf1$），故其局部闭包至多一重。普通有限类群在此步消失，故 $\mathcal X/\mathrm{tors}$ 的有理表示至少含一重。该有限秩 $\mathbf Z_p$ 格的模 $p$ 半单化保持相应重数：$|\mathcal G|=2(p+1)$ 素于 $p$，可先数无分歧系数扩底后分别取特征幂等元，再配回共轭角色。$\mathcal X/p$ 满射到此自由格的模 $p$，并等于 $\mathscr R$，因为 $U_\mathfrak p^{p+3}$ 已在局部为 $p$ 次幂。没有把模 $p$ 态射从有限普通类群的精确列上未经检验地左正合。

所以，对任何仅在 $p$ 容许分歧的实际等变 $h_j:\mathscr R\to W_j$，都有同一组 $N$ 的等式
$$
  \sum_{\ell\mid N}\frac{6v_\ell Z}{f_\ell}
    \operatorname{Tr}_{\mathbf F_{p^2}/\mathbf F_p}
       \big((z_\mathfrak l/\bar z_\mathfrak l)^{-j}
                                    h_j(\operatorname{Frob}_\mathfrak l)\big)=0,
\qquad C_\mathfrak l=\mathbf F_p z_\mathfrak l e_0 .                 \tag{DR.4}
$$
直接将全部 $C$ 的 $h_j([\mathfrak a_C])=0$ 乘相反的标记权并求和，所有共轭位的迹相同；除以 $[D:\mathbf Q]$ 即为所列 $1/f_\ell$。虽然所有这些约束使用相同 $Z$，不同 $\ell$ 的固定射线值未证独立，故没有从等式数目推出 $\omega Z$ 下界或异常点不存在。


**root 核验与范围。** 逐线核 (DR.2) 的全部有限赋值，特别唯一 $p$ 位的两组估值准确相消；原不分歧扭经实际 $S$ 重标给 (DR.3) 的同一 $c_3$。以主 idèle 关系核 $p^2-1\equiv-1$、公共 $Z$ 因子和正号。深层的局部加法、全局单射以固定 $h$ 检验，未假整个普通类群没有 $p$ 部；高型存在性先在 pro-$p$ 射线群张 $\mathbf Q_p$ 后取自由商，避免误用模 $p$ 左正合。所有共轭位的标记与值同步运输，给 (DR.4) 的 $1/f_\ell$。本文给同一原整数的全部高型齐次约束，没有证明不同素数的读数独立，也没有由像的维数推出素因子数或质量上界。主目标仍 OPEN；全文纸证。
