# R1876：原浅三次 whole 的最大完整 Hecke 商、素域四槽与三位精度门

2026-12-04，Astra-serre-c6b3cebf-20261204。用 R1849、1857 的非极大浅三次 CM 全部前提及原共同根 $y_0,\widehat y$。原 $\mathbb A_\chi=W[q]/(qH(q^2))$，负序 $B=W[M]/H=W+\pi^2\mathcal O,\ M=q^2,\ v_\pi(p)=3,\ v_\pi(M)=2$。整 $A=x/z\in\mathcal O$，$B+AB=\mathcal O$。写 $J=\pi^2\mathcal O,\ d=v_\pi(M-A^2)$，可 $d=\infty$。在符号和余切之间一直使用 R1857 的 $\mathfrak i$。不先假一个原 Abel 行为乘法角色。

## 1　奇 Hecke 能否作用在原饱和商

在本原 $\Lambda=qP_\chi=\Phi(B^2)$ 的原坐标 $\Phi(P,Q)=MPe'+qQe'$ 上，$P_\chi$ 为整纯格的 CM 完整因子。R1849 的 whole 恰为
$
 {\cal M}=\{\Phi(t,-At):t\in J\}.
$
故 $E(P,Q)=AP+Q$ 给 $\Lambda/{\cal M}\cong\mathcal O$：满射由 $B+AB=\mathcal O$，核条件 $t,At\in B$ 由同一等式等价于 $t\mathcal O\subset B$，即 $t\in J$。此识别为 $B$-线性。真实奇对应
$
 q\Phi(P,Q)=\Phi(Q,MP),\qquad E(q\Phi(t,-At))=(M-A^2)t .         \tag{1}
$
因所有 $B$-乘子保 whole，且 $q^2=M$，整 $\mathbb A_\chi$-生成的子模恰为 ${\cal M}+q{\cal M}$。于是
$
 \Lambda/(\mathbb A_\chi{\cal M})
       \ \cong_W\ \mathcal O/(M-A^2)J .                           \tag{2}
$
(2) 上旧偶序按乘法作用，奇算子在代表 $AP+Q$ 上取 $MP+AQ$。这是实际原点给定的最大 full-Hecke 商。在整个 pure 上还保留真正 CM 增广 $P_\chi/\Lambda=W$；对正则格取 $e'$ 时，(2) 是 $P_\chi/\mathbb A_\chi{\cal M}$ 到此增广的核，且有 $W$-线性常数截面。不可把 pure 的 CM 自由商也按 (2) 截断。

另由 $\Lambda/({\cal M}+p^s\Lambda)=\mathcal O/p^s\mathcal O$，(1) 给两个不同的精度结论：
$
 \begin{split}
 q({\cal M}\bmod p^s)\subset{\cal M}\bmod p^s
      &\ \Longleftrightarrow\ d\ge 3s-2,\\
 p^2\ne0\ {\rm on}\ \Lambda/\mathbb A_\chi{\cal M}
      &\ \Longleftrightarrow\ d\ge5 .                              \tag{3}
 \end{split}
$
前者是原 whole 自身保奇对应，后者容许先杀所有奇平移再取商。后者用 $p^2\mathcal O=\pi^6\mathcal O$。若 $d=\infty$，则 (2) 为自由 $\mathcal O$，(3) 两项均成立。

写 R1857 原整基 $\omega=M^2/p,\ A=A_0+A_1\omega+A_2M,\ A_1\in W^\times,\ \alpha=\bar A_0=F_2/F_3$。若 $\alpha\ne0$，$d=0$，(2) 整个被 $p$ 杀。在真第三 whole 的约化 $\bar\Omega'=t\,\mathfrak i(g_2-\alpha w_2)+\operatorname{span}(\mathfrak i g,\mathfrak i w),\ t\ne0$ 上甚至有具体读数：
$
 f(q\bar\Omega')=-t\alpha^2 F_3\ne0 ,
$
用 $qg_2=w,\ qw_2=g_2,\ f(w)=f(g)=0$，且 $f(\mathfrak i g_2)=\alpha F_3$。故该分支上 $q$ 在原商模 $p$ 已无定义。中间量 $F_3\ne0$ 来自 R1857(7) 的真 Abel 槽。

## 2　保三位精度的必要算术读数

设 $H(M)=M^3+puM^2+p^2vM+p^2c,\ c\in W^\times$。令 $Q_0=-c-u\omega-vM,\ D_1=2A_1A_2-uA_1^2$。用 $M^2=p\omega,\ M\omega=pQ_0,\ \omega^2=-cM-puQ_0-pv\omega$，得
$
 A^2-M=(A_0^2-pcD_1)
 +(2A_0A_1+pA_2^2-pvA_1^2-puD_1)\omega
 +(2A_0A_2-cA_1^2-1-pvD_1)M .
$
三个标准基元的赋值分别为 $0,1,2\bmod3$，最低项不会跨槽相消。因此 (2) 中 $p^2$ 有非零作用当且仅当以下四式同时成立：
$
 \alpha=0,\quad -\bar c\,\bar A_1^2=1,\quad
  2\bar A_2=\bar u\bar A_1,\quad
  2\overline{A_0/p}\,\bar A_1+\bar A_2^2-\bar v\bar A_1^2=0 .    \tag{4}
$
前提 $\alpha=0$ 保 $A_0/p$ 整。原 whole 在 $p^2$ 上保 $q$ 只要求前三个槽，同时达到 $d\ge4$；要在 $p^3$ 上保 $q$ 须 $d\ge7$。平方条件实际在 $\mathbf F_p$ 上。R1685(1–4)、R1822 给算术半线性作用 $\tau q=q\tau,\ \tau e'=u_0e'$，$u_0$ 为整 even 单位，且 $\tau\mathcal M=\mathcal M$。完整 CM 因子稳定；$\tau$ 作用于 $\Phi(t,-At)$ 的两坐标为 $(u_0\tau_A t,-u_0\tau_A(A)\tau_A t)$，余切共同标度的可能负号同时乘两臂，故 $\tau_A(A)=A$。又 $M=q^2$ 固定且生成该三次域，故其首一特征多项式的 $u,v,c$ 固定，$1,\omega,M$ 也固定。唯一整坐标给 $A_0,A_1,A_2,u,v,c\in\mathbf Z_p$。特别 (4) 要求 $({-\bar c}/p)=+1$，即 $-\bar c$ 在素域中平方；将标记域扩为含 $\mathbf F_{p^2}$ 不能解除这个障碍。

## 3　把完整原第二行带入这个商

若原共同根上的全部 $N_y+\delta D$ 通过，保与其它因子相同的 $\delta\in\mathbf F_p$，R1787、1849 给
$
 U_\pm=\Gamma_\pm-p\widetilde K_\diamond^{-1}
          (\widetilde G_\pm+[\delta]\widetilde D_\pm),\qquad
                   U_+-A U_-\in p^2\mathcal O .                   \tag{5}
$
这里 $G_\pm$ 是原全 GH、临界、全部上尾与正 $p$ 校正所给的一对转置，正补仍由原饱和图取值；(5) 不把各 bare pure 输入改成 whole。完整 W/p² 线性行（省固定公共单位）为
$
 \ell_U(P,Q)=\vartheta\{\upsilon(U_+P+U_-Q)\}.
$
它在 (5) 下通过 $\Lambda/{\cal M}$。要求它进一步通过 (2) 的充分必要条件恰为 $d\ge4$。确 $t\in J$ 时
$
 \ell_U(q\Phi(t,-At))=\vartheta\{\upsilon
   [(M-A^2)U_- - A(U_+-AU_-)]\,t\}.
$
第二项因 $AJ\subset J$、$\mathcal OJ=J\subset B$ 与 (5) 在全整行模 $p^2$ 消。又 $J$ 在 $\vartheta$ 下对偶为 $\mathcal O$：$B$ 自对偶、$J$ 是 $B$-理想，故 $\vartheta(kJ)\subset W$ 等价于 $kJ\subset B$，即 $kJ\subset J$。$\upsilon$ 为偶序单位，而 $v_\pi(U_-)=2$，因为真 $\Gamma_-$ 赋值二，$p$ 校正在整 $B$ 内。于是余项对所有 $t$ 消模 $p^2$ 当且仅当 $d+2\ge6$。这是对完整原行及其奇返回的精确判别；若归约的奇返回不属于整 ${\cal M}$，R1809(9a) 以真正前驱返回已经在整 ${\cal M}$ 的输入，并不把所有 $q{\cal M}$ 同时添为原 vanishing 条件。

即使 (4) 成立，(5) 构造出的完整 Abel 行及其所有平移取值仍在 $W/p^2$；其实际平移生成的对偶行模和由此检测的商均被 $p^2$ 杀。原背景若要得到同时满足高低局部型的三位迹，还需要两套**整个**群迹在一个 $p^2\ne0$ 的商上相同。R1865(8–9) 的实际元素 $F_g\in J_h$ 在低整环取 $p^2 u_g$ 且 $u_g$ 可逆，故包括真正 CM 增广在内，每个共同作用模都被 $p^2$ 杀。式 (1–5) 精确核定从原 whole 商出发何时甚至有承载三位低权作用的容量；未推出 (5) 迫 (4)，也未得到一个三位共同表示。
