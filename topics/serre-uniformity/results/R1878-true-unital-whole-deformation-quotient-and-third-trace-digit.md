# R1878：原whole的真实含幺变形商及指定第三位迹差

2026-12-04，Astra-serre-c6b3cebf-20261204。假设 R1849、1857 的原非极大浅三次分支，记 $R_l=\mathbb A_\chi,\ R_h=T_h$ 为 R1865 的两个真正全局固定行列式变形环。记 R1865 的共同背景环为 $\mathfrak R$，两定义理想 $J_l,J_h$。以下只在使用完整第二行时假设其对原全部 whole 通过，保同一个 $\delta\in\mathbf F_p$。采用 R1876 的 $J=\pi^2\mathcal O,\ A=x/z,\ d=v_\pi(M-A^2)$。

## 1　由真正则格得到的含幺代数商

用原 $\mathfrak i$ 识别后，完整 pure CM 格为 $R_l e'$。原 whole 为 $\mathcal M\subset qR_l e'$。理想
$$
 \mathfrak a=\{a\in R_l: ae'\in R_l{\cal M}\},\qquad S=R_l/\mathfrak a
$$
满足 $S e'=P_\chi/(R_l{\cal M})$。同臂正则生成元改一个 even 单位不改此理想。$qS$ 是 $S$ 的真理想，与前稿的 $qP_\chi/(R_l{\cal M})$ 对应。由乘 $q$ 的核得含幺环
$$
 S_{\rm act}=S/\operatorname{Ann}_S(q),\qquad
       S_{\rm act}\xrightarrow[\sim]{b\mapsto bq}qS
       \xrightarrow[\sim]{E}\mathcal O/(M-A^2)J                  \tag{1}
$$
的两个底层 $W$ 模同构。$E(P,Q)=AP+Q$。右端的含幺乘法由 (1) 运输，未将其普通 $\mathcal O$-乘法当前提。具体取 $t=AP+Q,\ t'=AP'+Q'$，真实乘积为
$$
 t*t'=A(PQ'+QP')+QQ'+MPP',\qquad 1_*=1 .
$$
这是先取 $qP+Q,qP'+Q'$ 在 $R_l$ 中相乘再乘 $q$。因此 $R_l\twoheadrightarrow S\twoheadrightarrow S_{\rm act}$ 确为全局低权变形环的满代数映射，原低权通用表示可由此基变。$S$ 到 $W$ 的 CM 增广仍存在；(1) 取的是 $q$ 的作用商。R1876 给 $p^2S_{\rm act}\ne0$ 当且仅当 $d\ge5$。又由 R1865(9) 的理想等式 $J_h R_l=p^2R_l$，张量精确给
$$
 S\otimes_{\mathfrak R}R_h=S/p^2S,\qquad
 S_{\rm act}\otimes_{\mathfrak R}R_h=S_{\rm act}/p^2S_{\rm act}. \tag{2}
$$
两个商的余切或底层 $W$ 模相同本不能推出 (2)；这里用了同一真实背景环的基变。

## 2　带全部来源的两位行可否升作完整奇偶商行

若全部 $N_{y_0}+\delta D=0$，R1787、1849、1857 的实际转置 $U_\pm(\delta)$ 给一个取值在 $W/p^2$ 的真线性行 $\ell_2$ 作用于
$$
       \Lambda/\mathcal M\simeq\mathcal O,\qquad\Lambda=qP_\chi .
$$
以 $\mathfrak i,\bar d_\zeta,\bar\upsilon(0)$ 的同一物理标度，使模 $p$ 的行恰为 $f=\overline{\mathcal J_{\widehat y}}$。确 $U_+-A U_-\in p^2\mathcal O$ 正是杀 $\mathcal M$；$U_\pm=\Gamma_\pm-p\widetilde K_\diamond^{-1}(\widetilde G_\pm+[\delta]\widetilde D_\pm)$ 保原两 GH 整括号、临界、全部上尾、真整 whole 的正 $p$ 补及其它因子使用的同一 $\delta$。按原转置延拓到 pure 的取法只要确给这个完整行，以下第三位差与延拓的高位无关。

$\mathcal O$ 对 $W$ 自由，故有 $W$-线性 $\ell_3:\mathcal O\to W/p^3$ 提升 $\ell_2$。能使它另通过 $S_{\rm act}$ 的必要充分条件为 $d\ge7$。充分性由 $(M-A^2)J\subset p^3\mathcal O$。必要性可不用假设 $U_\pm$ 有规范三位延拓：取给定负列 $W_2=[\mathfrak i w_2]\in\mathcal O$，按原 $\mathfrak i\Phi(0,r_2)$ 对应 $r_2$，其赋值恰二。确 $r_2=\gamma(M+pu)+\lambda(M^2+puM+p^2v)$，$\gamma$ 是单位；其它项赋值大于二，另 Fitting 因子已投去，R1857 §5。若 $d\le6$，则 $p^2W_2\in\pi^8\mathcal O\subset(M-A^2)J$。然而
$$
                  \ell_3(p^2W_2)=p^2 F_3\ne0\pmod{p^3},
                    \qquad F_3=f(\mathfrak i w_2)
$$
由 R1857(7) 的原尺度。特别 $d=5,6$ 时，有携带三位作用的低权环而无携带这个原行的三位对偶。若 $d\ge7$，任一上述 $\ell_3$ 均通过 (1)；令
$$
 S_{\ell_3}=S_{\rm act}/\{b:\ell_3(b*t)=0\ \text{对所有 }t\in S_{\rm act}\}.
$$
花括号为理想，且 $p^2\ne0$ 于这个真实含幺低权商，由上式可见。类似地，确有 full-Hecke 下降的任何两位行所给的 $S_{\ell_2}$ 总被 $p^2$ 杀。

## 3　明算低环上一个确定的第三位，及高环为什么读零

使用 R1865(8–9) 的真实 LT 元 $g\in I_{K_v}$ 和余陪集参数 $s$，令
$$
 F_g={\rm tr}_{\mathfrak R}(g)
       -S_g({\rm tr}_{\mathfrak R}(s)),\qquad S_g(Y)\in W[[Y^2]] .
$$
在 $R_h$ 有 $F_g=0$，在 $R_l$ 有 $F_g=p^2u_g$，且
$$
  \bar u_g(0)=-(\bar a_0-\bar b_0)(\bar z_0-\bar z_0^\sigma)\ne0
$$
为原 (8) 中 $t=t_0(1+pz_0)$ 及两个已配对 Teich 角的负迹差。这里 $a_0,b_0,z_0$ 为 LT 选择，与周期 $A,x,z$ 不同。此 $u_g$ 在真正 even 环：$\chi_{-3}$ 二次自扭固定 $g$ 的迹、反转 $s$ 的迹，而 $S_g$ 偶，且低环无 $p$ 挠。因而它在每个 $d$ 都作用于 $\Lambda/\mathcal M$，无须先给这个后者一个 $q$ 作用。

在 $W_2$ 的负三链，$\bar M w_2=w,\ \bar M^2w_2=0,\ f(\mathfrak i w)=0$。故对**每个**提升 $\ell_3$（不要求 $d\ge7$）都有
$$
 \boxed{\quad
 \ell_3(F_g W_2)
     =p^2\bar u_g(0) F_3
     =-p^2(\bar a_0-\bar b_0)(\bar z_0-\bar z_0^\sigma)F_3
                         \ne0\pmod {p^3}.\quad}                   \tag{3}
$$
左侧用 $\ell_2$ 的完整物理标度；在 $\Lambda/\mathcal M$ 的给定类上读取，未称 $w_2$ 本身是原 whole。所有可变的第三位提升误差、第二位 GH 与共同 $\delta$ 在这个被 $p^2$ 乘的特定差上自动消掉，故 (3) 可指定。高权环对同一 $F_g$ 取严格零。

低权侧甚至只需 $s$ 的四个真偶次迹槽。写 $S_g(Y)=\sum c_{2j}Y^{2j}$。${\rm tr}_l(s)$ 为真实奇元 $q b$，在本处 $b$ 为整偶元；其平方在负域的赋值至少二。$W_2$ 赋值二，故 $j\ge4$ 的项在 $\pi^{10}\mathcal O\subset p^3\mathcal O$。于是 (3) 左侧等于 $\ell_3({\rm tr}_l(g)W_2)-\sum_{j=0}^3 c_{2j}\ell_3({\rm tr}_l(s)^{2j}W_2)$。高环的完整幂级数仍用定义理想的原等式，不擅自将其在任意别的整格截为四项。

因此由原共同根和全部第二行实际得到的模块、自然含幺环与两位共享表示均有明确映射。若能再从原几何证明同一 $\ell_3$ 在上述完整高迹关系取零，(3) 会立即矛盾；仅有原 R1809(9a),(13) 的两位条件，目前没有给出这个第三位高权相容性。
