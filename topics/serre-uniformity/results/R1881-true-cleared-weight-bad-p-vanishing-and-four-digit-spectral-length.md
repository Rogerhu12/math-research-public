# R1881：原清极格的全部坏p槽、四位真实共同商与谱长

2026-12-04，Astra-serre-c6b3cebf-20261204。接 R1880《原清极物理权 $2p^2+2$ 的全纯三位 Hecke 实现与正确的全局共同商》。保持 $d=p-1,\ m=d/2,\ e=p^2-1$，实际 $P$、$\pi_0,\mathcal A,u,\chi_N$ 如前。用 $R=q_{\rm Tate}^{1/6}$，以下 $U_p(\sum a_nR^n)=\sum a_{pn}R^n$ 不动外系数。给 $r=2,3$ 写
$$
        K_r=2p^r+2,\qquad E_r={2(p^r-1)\over p-1}.
$$
在真实 ordinary 上定义 $C_{r+1}=H_1^{E_r-2}\Theta_{\rm ord,r+1}$，其中 $\Theta_{\rm ord,r+1}$ 是 R1630 的原字面公式用实际 $r+1$ 位有界 trace；$C_3$ 是R1880已证的物理全纯形式。此处同时给四位的真正来源及它在原 R1809(9a) 所付的读数。

## 1　Tate 尖的完整真权二微分与所有 $pN$ 槽

R1528(12),(16–18) 在 ordinary 有 $a_{\rm bnd}^{d}=-\kappa_{\rm cyc}H\bmod p^{p-1}$，因为 $x\in pR,\ U_d\in x^pR,\ U_0$ 单位。原有界 $u=a_{\rm bnd}^2$ 沿生成元各支重标同一个 $\mu_m$，R1880的算术下降、全部 normal 不混层与有限整 trace 同时适用于 $r+1$ 位。给任意合法 Hodge 短框 $\omega_b=k_b\omega_{\rm T}$，字面 Tate Hasse $H_1=k_b^{p-1}H_b$ 在整 $R$ 环约化为一，$k_b^2u_b$ 在 cusp 有单位延拓。由原 $12r_b^{2k+1}\mathcal A\nu,\ \nu=\mathcal A\,{\rm Tr}(u_b\Omega/(\pi_0 db))/m,\ H_b=r_b^k\mathcal A$，前置系数严格为 $12 H_b^{E_r} r_b/m$。换 Tate weight-$K_r$ 框及原 KS：${\rm KS}(\omega_b^2)=db/(2r_b)$，${\rm KS}(\omega_{\rm T}^2)=dq_{\rm T}/q_{\rm T}=6dR/R$，故 $db/r_b=12k_b^2dR/R$。于是每支准确得到
$$
       \frac1m H_1^{E_r}(k_b^2u_b)
                    {\Omega_\xi\over\pi_0\, dR/R}.                 \tag{1}
$$
显示的 $1/m$ 是上述原 $12/m$ 与两个真实 KS 规范相消后的同一 $p$ 单位。此步幂 $K_r-2-(p-1)E_r=2$，故显示的确是 $k_b^2u_b$。在实际未分歧 Tate 生成元支 $\xi$，$(k_b^2u_b)^m=-\kappa_{\rm cyc}H_1\bmod p^{r+1}$，从而 $k_b^2u_b=c_\xi H_1^{1/m}\bmod p^{r+1}$，$c_\xi^m=-\kappa_{\rm cyc}$ 且其剩余由该支决定。固定分支与整个频带使用同一个 $c_\xi$。因为 $E_r+1/m=2p^r/(p-1)$，$H_1^{E_r+1/m}=1\bmod p^{r+1}$。故 (1) 的全部 $R$-依赖标量消掉，每个实际 $\Omega_\xi$ 仍用真实的 $\pi_0$ 格。

在 R1555 §4 的同一 Tate 描述，靶 $E_+=\operatorname{Tate}(q_{\rm T})$，原源 $E_-=\operatorname{Tate}(q_{\rm T}^p)$，$\phi:E_-\to E_+$ 由 $z\mapsto z$，源 full $p$-基可用 $\zeta_p^a,q_{\rm T}^b$（非零 $a,b\bmod p$，容许一个固定根乘子）。将 $R$ 换为 $\zeta_p R$ 使 $q_{\rm T}\mapsto\zeta_p^6 q_{\rm T}$；源 Tate 曲线与其宽六参数 $R^p$ 不动，Weil 值不动，只把第二个 $p$-基向量加第一个的非零 $\mathbf F_p$ 倍。源六标记可用 $(\zeta_6,R^p)$，任何原图的固定换基亦保持。此为 full-$p$ 上一个非平凡 unipotent 的真实作用；逐分支可能是不同共轭或非零幂，平均均为各自整 $U$-和。R1438 使用的正是原 finite cuspidal $V_m$，其维 $p-1$，每个非平凡幺元字符 $-1$。故 $V_m^U=0$，$\sum_{i=0}^{p-1}u^i=0$ 已在特征零作用于每个真实 $P$ 微分的 full-level pullback，并在整微分上严格为零。由精确 cusp 展开在特征零相加，$\Omega_\xi/(dR/R)$ 的每个 $pN$ 系数严格为零：相加给 $p$ 倍该系数，在无挠环中消 $p$。然后才除公共 $\pi_0$、乘 $c_\xi$ 并取有限生成元迹。因此
$$
                 U_p C_{r+1}(\Omega)=0\bmod p^{r+1}               \tag{2}
$$
对整个原整 $P$ 成立。没有试图从模 $p^{r+1}$ 的 $p$ 个值相加再损失一位；只有特征零的 genuine cusp differential 作此整消去。全部 marked fine cusp 和镜图同步运输。通常 $T_p$ 另一项带 $p^{K_r-1}$，故在下述全局像上也严格取零模 $p^{r+1}$。

在 $r=2$ 的原 CM 线 $\Omega_g$ 上还原完整真 $K_2$ 截面。令 $u_{g,3}=a_1(C_3(\Omega_g))$，其为原单位 $u_g\bmod p^2$ 的指定三位提升。所有 odd good 指标由R1880 (3) 真 CM 迹及 R1687(6) 得
$a_N(C_3(\Omega_g))=u_{g,3}a_N(F_{K_2})\bmod p^3$；
odd 的 $3$-倍由单一正臂的 $1\bmod3$ 支撑为零，$p$-倍由 (2) 与 R1687 的惰性递推均为零。故在原指定尖，差的所有奇 Fourier 系数为零。差仍在同一个非平凡 mod-two $A_3$ 特征线：若其奇投影零，则它被该尖的 $T^3$（一枚 mod-two transposition，纯 mod-three 平凡）固定，而 $T^3$ 共轭三循环至其逆，两非平凡特征值之差是 $p$ 单位，故差为零。这里先用全局截面的 $q$-展开原理把半平移等式作成截面等式；其它 fine 尖随同原图运输。由此在 complete marked fine 图有
$$
 C_3(\Omega_g)=u_{g,3}F_{K_2}\pmod{p^3},\qquad
 {\Theta_{\rm ord,3}(\Omega_g)\over u_{g,3}}
       =(1-2p^2 h_{\rm T})F_{K_2}\pmod {p^3}
$$
后一式仅在实际 Tate 框，$H_1=1+p h_{\rm T}$。因此 genuine CM 原函数差在任意该尖的全部 Fourier 槽的第三位均为
$(F_{K_2}-D_RF_{2p})/p^2-2\bar h_{\rm T}\bar F_{K_2}$，第一项在R1880的两枚固定 cyclotomic 类 split 素读 $0,-1$，并保留这一真实字面 Hasse 卷积；未将该卷积猜零。

## 2　四位清极与真正共同商的非零谱成本

同一 ordinary 分支 $u_t/u_s=\chi_N\lambda^{-2}J_h^{-2}$ 及 $u_t^m/u_s^m=H_t/H_s\bmod p^4$，给 $J_h^{p-1}=R_h^{-1}$，$J_h\equiv R_h\equiv1\bmod p$。故 $J_h=R_h^{1+p+p^2}\bmod p^4$；非整数真根指数 $-1/(p-1)\equiv1+p+p^2\bmod p^3$。R1880 (2) 的三位逐支等式在 $r=3$ 换为 weight-$K_3$ 及误差因子 $(J_h/R_h^{1+p+p^2})^2=1\bmod p^4$。R1880 §2 同一整节点 $Q V=\varpi,t=\vartheta Q^d$ 的有界被积项给 $p^i$ 位的粗极阶 $i(p+1)$，至 $i=3$ 亦成立；$H^{E_3-1}$ 的常数阶提供 $E_3-1=2p^2+2p+1>3(p+1)+3$ 个 $t$，literal $H=t h+p h'$ 的四位进位仍全部达到所需界。三 CM 按真 good $z$ 与原 $b^2$ 单位，cusp 用 (1)。$C_4$ 因而在完整 fine level 全纯且 cuspidal。它的图运输、同标记 odd good $a_1$ 检测及整 usual Hecke-环证明与三位逐项相同，$K_3$ 不需先有指定的单一 CM theta。真实 twisting 为 $\Delta_r=\widetilde\omega^m\varepsilon^{p^r}$，$\Delta_r(\ell)=\chi_\ell\bmod p^{r+1}$。令 $T_r$ 为通常权 $K_r$、level $36$ 的实际 CM 残余局部 good+$T_p$ 整像。则
$$
       T_r/(T_p)\twoheadrightarrow A_l/p^{r+1},\qquad r=2,3 .       \tag{3}
$$
其表示按各自 determinant 扭 $\Delta_r$ 对应；如R1880 §3，特征零晶体源经真 Hecke 环拉回。未要求远大权重的局部晶体盘光滑。

(3) 给可检验的特征零谱后果。令 $J_r=(T_p)^{\rm sat}=(T_p)T_r[1/p]\cap T_r$，$B_r^+$ 是 $T_r$ 到 $a_p\ne0$ 的全部泛纤维因子上的投影格（将 $J_r$ 用同一投影识别）。每一特征零 $a_p=0$ 的局部晶体表示在 $G_{\mathbf Q_p}\setminus G_{\mathbf Q_{p^2}}$ 上迹零。证明：其二维弱可容滤过 $\varphi$-模的特征多项式 $X^2+p^{K_r-1}$，HT 为 $(0,K_r-1)$。高 Hodge 线不能是 $\varphi$ 特征线，否则其 Hodge 数 $K_r-1$ 大于 Newton 数 $(K_r-1)/2$。选高线基 $e$，则 $e,\varphi e$ 为基，$\varphi^2e=-p^{K_r-1}e$；从而此类同固定 determinant 的过滤模唯一，且在 $\varphi\mapsto-\varphi$ 下用 ${\rm diag}(1,-1)$ 相同。由晶体全忠实，表示同构于其未歧二次扭，故所说余陪集迹为零。可扩系数作此检验再降回。这里未把大权的所有有限类当作低权 finite 线。

取 R1865 §§3–4 中一个真实局部余陪集 $s$，使低 CM 盘的奇迹 $Y={\rm tr}(s)$ 在 $A_l$ 为 $q$ 乘单位：$h>0$ 时原 global-to-local 切向本原、局部绝对不可约使至少一个奇迹有单位导数，而 $W[[B]]\to A_l$ 满且 $\bar B$ 生成 $k[q]/q^{2h+1}$。同时固定行列式扭后其迹只再乘单位。由上段，$T_r$ 中同一真 $Y$ 落 $J_r$，因为 $T_r[1/p]$ 是这些特征组成的约化代数。由 (3)，$Y T_r$ 在 $A_l/p^{r+1}$ 的像正是 $(q)$，$(q)$ 是秩 $2h$ 的本原理想（CM 增广商 $W$）。故 $J_r/(T_p)$ 有一个子模满到 $(W/p^{r+1})^{2h}$；等价地此挠模本身至少有 $2h$ 个长度不小于 $r+1$ 的 Smith 因子。亦可在像的大模中先取 $(q)$ 的逆像，或分解自由的 $W/p^{r+1}$ 直和作投影而取得 $J_r/(T_p)$ 至 $(q)$ 的满射。实际有
$$
 \sum_{f:a_p(f)\ne0} v_p(a_p(f))
 ={\rm length}_W(J_r/(T_p))+{\rm length}_W(B_r^+/J_r)
 \ \ge\ 2h(r+1)+{\rm length}_W(B_r^+/J_r).                        \tag{4}
$$
求和按 $T_r$ 的几何特征（含各系数嵌入）；不是整 level 36 的未去重 old 基维数。等式是 $T_pJ_r\subset T_p B_r^+=(T_p)\subset J_r$ 上的格行列式。若 $h=0$ 下界的新增项为零。浅三次 $h=3$ 时两权分别至少 $18,24$ 加投影粘合长度。没有推每一个个体 $a_p$ 都深。

四位的 $r=3$ 还可确实排尽 $a_p=0$ 的全部特征零点。若零，取未歧二次域上一维 Lubin–Tate 人物的 $D=K_3-1=2p^3+1$ 次幂，其两标记权为 $(D,0)$，调整未歧常数以配原行列式。该特征的诱导在 $\mathbf Q_p$ 晶体（未歧下降），两个 Frobenius 角互换，迹为零，HT 为 $(0,D)$；上段滤过 $\varphi$-模的唯一性遂给原预设点与这个显式诱导同构。其剩余惯性角为 $\omega_2^{D},\omega_2^{pD}$，即 $\omega_2^{2p+1},\omega_2^{p+2}$。另一方面从 R1687(6) 的原实 CM 低权 ideal 特征乘 $\Delta_3$（$\bar\Delta_3=\widetilde\omega^{m+1}$）得到剩余在该二次域的角为 $\omega_2^3,\omega_2^{3p}$：正角指数逐项为 $1+(p-1)m+(p+1)(m+p^3)\equiv3\bmod(p^2-1)$，另一角乘 $p$。同时 $\Delta_3^2=\varepsilon^{2p^3}$，故固定行列式准确为 $\varepsilon^{2p^3+1}$；换 local Artin 方向两对同时取反。因 $p>37$ 两集合不交，矛盾。于是实际 $T_3$ 的 $T_p$ 在泛纤维可逆，$J_3=B_3^+=T_3$，整个 $T_3/(T_p)$ 为有限挠模。真商 (3) 给更强的
$$
           \sum_f v_p(a_p(f))={\rm length}_W T_3/(T_p)
                   \ge 4(2h+1),\qquad a_p(f)\ne0\quad(\text{每一 }f). \tag{4a}
$$
尤其浅三次至少二十八；即使 $h=0$ 仍至少四。与此不同，$K_2$ 的真原 $F_{K_2}$ 本身确有 $a_p=0$，故 $r=2$ 保留 (4) 的真实两格。

## 3　原 R1809(9a) 的真实两位转换误差

取每个原整 pure $Y$ 和 R1809 的真实非普通格提升 $F^L_Y$，保对臂、全部 source 和标记。两侧 $C_4(Y),D_R F^L_Y$ 在各真尖模 $p^2$ 相同，因为 $C_4$ 的 literal 清极因子在 Tate 框是 $1\bmod p^2$，而 R1804(1) 已给同一个真实原函数。定义各宽六尖的整展开差
$$
                  E_Y=(C_4(Y)-D_R F^L_Y)/p^2\bmod p^2 .
$$
未将通常导数的整全局图假作单权全纯形式；这是同一 Tate 平凡化的有标记展开差。由 (2)，对每一 $N\ge1$ 有
$$
       a_{pN}(E_Y)=-N\,a_{pN}(F^L_Y)/p\bmod p^2.                   \tag{5}
$$
整性及变提升无关：$a_{pN}(F^L_Y)\in pW$ 由 R1809 的真整坏除 $p$，$F^L_Y\mapsto F^L_Y+p^2V,\ V\in L$ 的更改经一次 $p$-抽槽与 $D_R$ 贡献 $p^4$；$Y$ 改 $p^2Y'$ 对两位 $a_{pN}(E_Y)$ 同样无影响。设 $\Omega=qY$ 为真正整 whole。把 (5) 放回 R1809(9a) 的外层，仅在求完整两臂整数和后除 $p$：
$$
 N_{y_0}(\bar\Omega)+\delta D(\bar\Omega)=
 -\bar K_\diamond\,
 \overline{\frac1p\sum_{\pm,N}\rho_N^\pm(\widehat y)
             \zeta_6^{j_0N}a_{pN}(E_{Y,\mp})}
 +G_\star(\mathscr D\bar qT_Y)+\delta D(\bar\Omega).                \tag{6}
$$
原两整 GH 括号、临界、两同号上尾、整正 $p$ 补和跨因子的同一 $\delta$ 均在；$Y$ 为真实整一次前驱，不要求它 whole。$C_4$ 的 *所有* 坏槽在 (6) 已实际取零，余项给权-$2p$ 原函数原有的非零 $q$ 坏返回，不能连同 $C_4$ 一起删去。若任选 $Y$ 使 $qY$ 为 R1857 的 $\mathfrak i w_2$（在 $\mathfrak i$ 同一识别上取），则未除 $p$ 的实际带权第一层差由 $f(\mathfrak i w_2)=F_3\ne0$ 校准；该列在浅三次不属 $\bar{\mathcal M}$。对真 whole 的同一和首位恰零，仍须取 (6) 的下一位及全部 $G_\star+\delta D$。本文未证明目标在指定共同根的最后一个非零。
