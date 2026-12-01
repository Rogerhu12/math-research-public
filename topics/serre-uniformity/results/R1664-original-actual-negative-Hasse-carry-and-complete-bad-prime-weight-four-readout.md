# R1664　原负整参考的实际 Hasse 源与整个纯格在坏素数后的权四读数

2026-12-01。沿 R1662，$p=6k-1\equiv11\bmod 12,\ p>37,\ n=k-1,\ a=2k,\ m=3k-1$。取同一原宽六尖 $R=q^{1/6}$，$e=\eta^2,\ B=b^3,\ X=1-B=s^3,\ Z=BX$，$r_\infty^3=c^{-1},\ c^2=-6912,\ d^2=-1/(12r_\infty),\ \kappa=-3/r_\infty=36d^2$。尖系数 Frobenius 为 $\sigma$，$b^{[\sigma]}=\xi s,\ s^{[\sigma]}=\xi b,\ \xi=-r_\infty^\sigma/r_\infty,\ \xi^3=1$。算子 $U_p$ 只抽指标，不改系数。固定字面整 Hasse $\mathcal I_1=bs\widehat P,\ H_1=(de)^{p-1}\mathcal I_1,\ \mathcal A=b\widehat P,\ P=\bar{\widehat P},\ A=bP,\ h=sA$。$P$ 首一、次数 $n$，$P(X)=-P(B),\ P_0=P(0)=-P(1)$；$A$ 的 $m-1$ 个根均简单、属于 $\mathbf F_{p^2}$。记 $j_b=e^4b$。下式先在素域测试基上验证，再对两块作整或剩余域线性扩张，所有实际测试与 Hecke 外部系数保持线性。

## 一、同一负块的两种整提升之差

置 $\mathscr D=X\partial_b^2-4b^2\partial_b-9b/4$。对 $\deg\widetilde V<n$ 写 $\widetilde T=b^2\widetilde V(1-B)$，整地有
$$
 \mathscr D\widetilde T/9=(J_-\widetilde V)(1-B),\qquad
 J_-=BX^2\partial_B^2+\tfrac23 X(2-5B)\partial_B+(49B-41)/36 .
$$
取 $G_{\widetilde V}=(de)^{p-1}bs^2\widetilde V(B)$，用 R1653 的同一个整 $\mathcal B_2=36\nabla_{p+1}\nabla_{p-1}-(p-1)E_4/4$。在 $\Theta_R=R\partial_R=\kappa e^2\partial$ 对 Fermat 函数、$\partial=(bs)^2\partial_B$、$\Theta_R\log e=E_2/2$ 的标架，$\nabla_l(e^lF)=e^l\Theta_R F/6$，且 $E_4=-e^4bs/r_\infty^2$。故在特征零准确有
$$
 \frac{r_\infty^2\mathcal B_2G_{\widetilde V}}
 {9d^{p-1} e^{p+3}b^2}
 =J_-\widetilde V + p X\widetilde V/36.                              \tag{1}
$$
实因 $\partial(bs^2V)=s((1/3-B)V+ZV')$，再次求导除 $b^2$，二阶、一阶系数即 $J_-$ 所列，零阶为 $-10/9+4B/3$；$E_4$ 补 $(p-1)X/36$。因此最后的 $pX\widetilde V/36$ 会在除 $p$ 的全输出留下常数项。

定义
$$
 \mathsf X_D=d^{p-1}e^{p+3}b^2sD,\quad
 \mathsf Y_D=e^{p+3}(b^{[\sigma]})^2D(B^{[\sigma]}),\quad
 A_p=d^{p^2+3p-4}/2,\ c_B=d^{3p(p-1)}/36,\ C_*=d^{p-1}\xi^{-2}c_B .
$$
R1653.(5–8) 在取末商以前，对 (1) 的特定整提升给完整输出
$\overline{p^{-1}U_p\mathsf Y_{J_-\widetilde V+pX\widetilde V/36}}=c_B\mathsf X_{Q_V}$。这里先还原 (1653.8) 的 $\sigma$、再用 (1) 整体的 $\sigma$，$\sigma^2$ 固定两格的基；整同级 $T_p$ 的回程 $p^{p+2}V_p$ 在除 $p$ 后消失。为记全 $Q_V$，置 $g=2(1-2B)P+6ZP',\ \Delta=g^2+2ZP^2$。它来自
$$
 C_{\rm abs}\{ B^{a-1}X^{-a}\Delta V\,dB/P\}
       =Q_V\,dB/(XP).
$$
在 $B=1$ 要保 $-Q_V(1)/P(1)$ 等于源留数的 $p$ 次根。R1610.(2) 两次 $\sigma$ 又给 $\bar U_p\mathsf Y_D=36c_B\,\mathsf X_P S(D)$，其中 $S(D)=[B^{a-1}]X^aP(X)D(X)$，$\bar{\mathsf X}_P=j_b$。因而去掉 (1) 末项后，\(\mathsf Y_{J_-\widetilde V}\) 的除 $p$ 输出为 $c_B(\mathsf X_{Q_V}-S(XV)j_b)$。这一步锁定了已登记商中未定的母分量。

## 二、$B=1$ 与 $b=0$ 两个真实端点

写 $\mathcal V_p(B)=\overline{(\mathcal I_2-\mathcal I_1^{p+1})/p}$，$E=\overline{\mathscr D\mathcal A/p}=b^2 E_+(B)$，按 R1611.(25) 取
$$
 e_H(T)=[b^{p-1}]X^a E T .
$$
设 $\mathcal W_2(\mathscr DT/9)=bW^-(B)$，$\mathcal W_2(S)=\operatorname{Car}^{\rm lin}_b(\mathcal V_p S)$。R1662.(5–7) 已付的全 ghost 即 $U_p(K\bar j^-)=-36C_*\mathsf X_{W^-(1-B)}$，$K=\overline{(H_1-1)/p}$，$j^-=e^4s(\mathscr D\widetilde T/9)/\mathcal A$。R1662 已逐内根证明 $Q_V+36W^-(1-B)=\alpha_V P$，两边次数均 $\le n$。本篇要定的是 $\alpha_V-S(XV)$。

在 $B=1$ 反射 $B\mapsto1-B$ 并用 $dB=-dX$，R1653 真端点依次给
$$
 Q_V(1)/P(1)=[B^{a-1}] X^{a-1}\Delta(X)V(X)/P(X).
$$
在 $b=0$ 取 $b^{2p-1}$ 槽。这是 $bW^-(B)$ 的 $b^1$ 项。乘 $b^{-2p}$ 后两次分部，因 $d(b^{-2p})=0$，得
$$
 9W^-(0)=[b^{2p-1}]T\,L_b^\dagger\mathcal V_p,\qquad
 L_b^\dagger=X\partial_b^2-2b^2\partial_b-b/4 .
$$
R1611.(24) 给 $L_b^\dagger\mathcal V_p=-X^aA^p E-bX^aA^{p+1}/4-X^{a-1}A^{p-1}(b^2A-XA')^2$，末平方是 $g^2/4$。由于 $P^p=P_0+O(B^p)$、各被取 $B$ 槽最多 $a-1<p$，可精确写为
$$
 -9W^-(0)/P_0=[B^{a-2}]X^a(E_++P/4)V(X)
              +[B^{a-1}]X^{a-1}g^2V(X)/(4P).
$$
用 $\Delta(X)=\Delta(B)$ 和 $P(1)=-P_0$ 相加，$g^2/P$ 两端逐项抵消，
$$
 \alpha_V=[B^{a-2}]X^a(4E_+-P)V(X),\qquad
 S(XV)=-[B^{a-2}]X^aP\,V(X).
$$
于是 $\alpha_V-S(XV)=4e_H(T)$。从 $H_1j^-=d^{p-1}\xi^{-2}\mathsf Y_{J_-\widetilde V}$ 减 $pK\bar j^-$ 得
$$
 \boxed{\qquad \overline{U_pj^-/p}=4 C_*e_H(T)\,j_b .\qquad}       \tag{2}
$$
若整输入多 $p\widetilde U(1-B)$，右边须再加 $36 C_*S(\bar U)j_b$。因为 $36C_*=d^{(p-1)(3p+1)}\xi^{-2}=-\xi^{-1}$：$d^{2(p-1)}=-\xi^{-1}$ 且 $(3p+1)/2=18g_0-1$，其中 $p=12g_0-1$。还原 $\mathscr D$ 的因子九，整个自然负参考给 $-\xi^{-1}e_H(T)j_b$。正参考由 R1662.(3) 为零，而且其 $e_H(T)=0$ 按指数模三立即成立。因此该式对
$\widetilde T\in\mathcal O[B]_{\le n}\oplus b^2\mathcal O[B]_{<n}$ 全部成立，无需给剩余 CM 自范数的零支另作整劈裂。

## 三、同一 actual 纯输入的所有坏后系数

取原 \(\Omega\in P_{\rm pure}\)，首中心唯一写成 $S=\mathscr DT$。设
$$
 j_\Omega=e^4s\,\nu_{\rm ord}(\Omega)/\mathcal A,\quad
 Y_\Omega=\overline{(\nu_{\rm ord}(\Omega)-\mathscr D\widetilde T)/p},
 \quad K_\Omega=[b^{p-1}]\operatorname{Pol}_\infty(X^aA Y_\Omega).
$$
$j_\Omega$ 是 R1630.(4) 中 $\Xi_\Omega/12$ 在本篇指定 $e^4$ 尖平凡化中的形式，整 ordinary 分子不作截尾。$\widetilde T$ 是 $T$ 的上述任一同型整提升。$\nu_{\rm ord}$ 原本模 $p^2$ 即有定义；所选尖 $b,s,\mathcal A$ 有单位首 Laurent 系数，故 $j_\Omega$ 的整尖读取有意义。$U_pj_\Omega$ 确可除 $p$（R1662.(1) 的 exactness）。令 $\Sigma=\{t:A(t)=0\}$，R1307 的 $\mu_t$ 和 R1546/1611 的实际 Honda 相位 $\vartheta_t$ 全部沿此分支。定义严格 proper 插值
$$
 \deg Z_T<m-1,\qquad Z_T(t^p)=\vartheta_t^{p+1}\mu_t^{-1}T(t)
            \quad(t\in\Sigma).
$$
有整条尖展开
$$
 \boxed{\quad
 \frac{\overline{U_pj_\Omega/p}}{j_b}
   =\xi^{-1}\left(K_\Omega-e_H(T)-\frac{Z_T(\xi s)}{A(\xi s)}\right).\quad}         \tag{3}
$$
这里 $K_\Omega$ 由实际首 $p$ 分子确定，并非可选常数。

证明。对 $f=X^a A Y_\Omega$，附加项 $J=sY_\Omega/A$ 满足 $Jh^2\omega_F=3s^{-p}f\,db$，因 $\omega_F=3db/s^2$。由 $\omega_F=\kappa e^2 dR/R$ 与 $(de)^{p-1}h=1$，
$$
 (U_p(e^4J))^{[\sigma^{-1}]}
  =(d^{2(p-1)}/\kappa)^{1/p}\kappa e^4 s\,
       \frac{C_{\rm abs}(f\,db)}{db}.
$$
相位核对为 $d^{2(p-1)}\kappa^{p-1}\xi=\xi^{-1}$。R1546、1555、1630 的实际界给 $Y_\Omega$ 在 $X=0$ 至多一阶，在内部 $\Sigma$ 至多二阶，且无穷多项式阶 $\le m-1$。所以 $X^a$ 清三个 CM 极，$A$ 将各内部极降成仅简单，且 $\deg\operatorname{Pol}_\infty f\le3a+2(m-1)=2p-2$。绝对 Cartier 只留 $K_\Omega^{1/p}db$ 与每一简单项。R1611.(32) 给该输入的真留数
$$
 \rho_t=X_t^aA'_t a_{-2,t}
     =-\vartheta_t^{p+1}(A'_t)^{-p}\mu_t^{-1}T(t).
$$
绝对 Cartier 后 $\rho_t^{1/p}db/(b-t)$，还原尖系数 $\sigma$ 后为 $\rho_t/(\xi s-t^p)$。因 $(A'_t)^p=A'(t^p)$，所有 proper 项的和为 $-Z_T(\xi s)/A(\xi s)$。外测试一直线性，没有将它们取 $p$ 次。再加 (2) 及其正块得 (3)。

更换 $\widetilde T$ 所得 $K_\Omega$ 的差是 $[b^{p-1}]X^a A\mathscr D T'$；R1662.(1) 的原 exactness 使它严格为零。更换 $\Omega\mapsto\Omega+p\Omega'$ 则 $Y_\Omega$ 加同一原像的 $\mathscr DT'$，同样为零。故 (3) 定义剩余类上的真实线性读数，包括原饱和 whole 子格允许的改 lift，对这个子格无需向外扩张。

**有限检测。** 对一个 $\Omega$，所有 $a_{pj}(j_\Omega)/p\bmod p$（$1\le j\le m$）共同为零，当且仅当 $\bar\Omega=0$。确 $j_b=r_\infty R+O(R^2)$；$z=\xi s$ 在该尖有一阶极且首系数是单位。若前 $m$ 个坏后槽为零，则 (3) 括号在 $z=\infty$ 至少有 $m$ 阶零。它以 $A(z)$ 为分母、以次数 $\le m-1$ 的多项式为分子，非零时零阶至多 $m-1$。故有理式全零，逐节点得到 $T(t)=0$，而 $\deg T<m-1$ 与全部简单根给 $T=0$；首中心同构即给 $\Omega\in pP_{\rm pure}$。反向由输入换 lift 不变及零类成立。这个实际坏读数不需要把原 odd Hecke 送入 whole。

## 四、返回原高权 Hecke 截面的精确补偿

在同一约定下写 $j_\Omega^{\rm hi}=H_1^2j_\Omega$，即 R1630 **实际** $\Theta_{\rm phys}$ 在指定尖以 $d^{2p-2}e^{2p+2}/12$ 乘其 good-frame 函数。此处使用 literal $H_1$, 而非只把 Hasse 在尖约化成一。令 $\mathcal JT$ 为 R1307 的线性节点插值（其 proper 代表次数 $<m-1$，节点 $(\mathcal JT)(t^p)=\mu_t^{-1}T(t)$），$\ell_H$ 为 R1611.(25)。则
$$
 \boxed{\quad
 \frac{\overline{U_pj_\Omega^{\rm hi}/p}}{j_b}
 =\xi^{-1}\left\{K_\Omega-\ell_H(T)
       +\frac{(\mathcal JT-Z_T)(\xi s)}{A(\xi s)}\right\} .\quad}                 \tag{4}
$$
确 $H_1^2=1+2p\widehat K\bmod p^2$。R1662.(1),(5) 给全部添加项为 $2U_p(K\bar j_\Omega)=-4A_p e^{p+3}(s^2\mathcal W_2(S))^{[\sigma]}$，其中先在素域测试基上计算。以 $\bar H_1=1$ 降权并用 $A(\xi s)=-\xi sP(B)$，除 $j_b$ 后准确为 $-2\xi^{-1}(\mathcal W_2(S)/A)(\xi s)$。R1611.(27) 说 $2\mathcal W_2(S)=-\mathcal JT+(\ell_H-e_H)A$；与 (3) 合并，$e_H$ 恰消。由此高权节点的乘子是 $(1-\vartheta_t^{p+1})\mu_t^{-1}$。即使此处乘子为零，(3) 的裸权四乘子仍为单位；不将后者的单射直接移到 (4)。

具体对原 $\iota(v_{\mathcal H})$ 或任一原 Abel 列 $\iota c_j$，(3) 作用于同一原 $\Omega$；用 R1630.(14a) 比旧标签时须乘实际 $-3\epsilon\gamma^2$。本篇给的是全部坏后槽的读取和检测。原 P3 母线、P2 字面前缀以及原 $I/pI$ 上指定 even-Hecke 收缩是否非零仍按原条件检验；此处没有用全部坐标中的某个单位来代替指定行。
