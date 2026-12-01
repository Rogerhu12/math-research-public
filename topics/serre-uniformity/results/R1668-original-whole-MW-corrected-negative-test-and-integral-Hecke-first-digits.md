# R1668　原 whole-MW 障碍的修正负测试、整 Hecke 第一位与一个本原对照输入

2026-12-01。沿用 R1651 的实际非零首层共同根 $w_0$、$x_\star=w_0/\bar\beta_{\rm src}$ 及其同一个提升，保持 $p=6k-1\equiv11\bmod12$、$p>37$、$n=k-1$、$a=2k$、$m=3k-1$。本文在 R1666 全点确定 $\kappa_{\rm pol}$ 后，代入原 $I/pI$ 中的障碍，并指出实际 Hecke 元的哪些第一位仍被读取。没有改变指定的点、原饱和整格或共根提升的模数。

## 1. 固定余数与实际余项

写 $B=b^3,\ X=1-B,\ A=bP(B)$。令 $\Sigma=\{A(t)=0\}$，$\mathcal M=\mathcal D h(-d_\zeta\Phi(M^{\rm sat}))\subset P_{\rm pure}$，仍用 R1273 的 $(M^{\rm sat})^\vee=I$。两个 deck 在整个 $P_{\rm pure}$ 中分开，随后只把两个 deck 的和施于同一个 $\Omega\in\mathcal M$。用 $\mathcal S:P_{\rm pure}/p\simeq V$ 写 $S=\mathcal S(\bar\Omega)=S_++S_-=\mathscr DT$，$V_+=b\mathbf k[B]_{\le n}$，$V_-=\ker(\mathfrak c:\mathbf k[B]_{\le n}\to\mathbf k)$。其中
$$
 \mathfrak c(L)=[B^{a-1}]X^a P L,\qquad L_0=1/\mathfrak c(1).
$$
R1610 的 Rodrigues–Saalschütz 原单位给 $\mathfrak c(1)=-\mathscr S(1)\ne0$；因此 $\mathfrak c(L_0)=1$。$T_-$ 下指 $\mathscr DT_-=S_-$ 的那个原输入，保留它的 $b^2$ 角色。取 R1560 的参考格中一个 $\widetilde S$ 提升。令 $Y=\overline{(\nu_{\rm ord}\Omega-\widetilde S)/p}$。R1555、R1560 与 R1666.(5) 给
$$
 Y=\mathcal R_{\rm PP}(S)+\kappa_{\rm pol}(S_-)L_0+G_\Omega,\qquad G_\Omega\in V.             \tag{1}
$$
这里 $\mathcal R_{\rm PP}$ 是完整 proper 有理函数，在每个 $t\in\Sigma$ 有给定两项 $a_{-2,t},a_{-1,t}$，在三点 $c^3=1$ 有给定单项 $v_{-1,c}$；所有系数都按对应 deck 读取。正侧没有多项式余商。负侧余商及其唯一指定测试是
$$
 \begin{split}
 D(b)&=D_{\rm tail}(b)=b^2\sum_{i=0}^{n}[B^{a+i}](X^aP)\,B^i,\\
 \kappa_{\rm pol}(S_-)
 &=\ell_H(T_-)-\sum_{t\in\Sigma}\big(a_{-1,t}(S_-)D(t)+a_{-2,t}(S_-)D'(t)\big)
               -\sum_{c^3=1}v_{-1,c}(S_-)D(c).
 \end{split}                                                       \tag{2}
$$
在整参考中加上 $p\widetilde V$ 的一项会让 $G_\Omega$ 减去相应的 $V$ 向量，(2) 保持。 全部 $H(\mathcal B_t(0))/p$、物理参数和高源沿原系数，不因写出其主部而设零。

令 $W_+=bK_+(X),\,W_-=b^2K_-(X)$ 为 R1651.(4–7) 的原整测试，横线表示约化；$K_\pm=\operatorname{pp}_{X\le0}((1-X)^{-j/3}\Psi_\star)$，$j=1,2$，保常数。对任意已分 deck 的有理输入 $L$ 定
$$
 C^0(L)=\operatorname{Res}_\infty
       (L_+\bar W_++L_-\bar W_-)\,db,\qquad
 \eta_\star=C^0(L_0)=\frac{[X^{-1}]\bar K_-}{\mathfrak c(1)}.       \tag{3}
$$
末等式直接在 $b=\infty$ 计算：$b^2X^{-1}=-b^{-1}+O(b^{-4})$，故乘 $db$ 后留数为 $+1$，其它 $X$ 的非正幂均无此槽。反射、固定物理微分、$\bar y_\star=\bar x_\star/\bar A_\diamond^3$ 保持 R1651 的原相位。

## 2. 负测试如何改变原 $D_\star$

写
$$
 \mathcal B_\epsilon(S;L)=
 \sum_{t\in\Sigma}\{a_{-1,t}(S_\epsilon)L(t)+a_{-2,t}(S_\epsilon)L'(t)\}.
$$
对同一个 whole 输入逐点作如下除法。$\tau(\widetilde S)=\operatorname{Res}_\infty(\widetilde S_+W_++\widetilde S_-W_-)\,db$ 与 $C_\star(\Omega)$ 的约化相同；后者由真实共同根为零。两个 deck 合计之后可除 $p$。$(1)$ 给
$$
 \overline{C_\star(\Omega)/p}=
 \overline{\tau(\widetilde S)/p}+C^0(\mathcal R_{\rm PP}(S))
                      +\eta_\star\kappa_{\rm pol}(S_-)+C^0(G_\Omega).
$$
把 (2) 代入 R1651.(9)，得到
$$
 \begin{aligned}
 \overline{C_\star(\Omega)/p}+D_\star(\Omega)
 ={}&\overline{\tau(\widetilde S)/p}+C^0(G_\Omega)+C^0(\mathcal R_{\rm PP}(S))\\
 &+\mathcal B_+(S;\bar W_+)
  +\mathcal B_-(S;\bar W_--\eta_\star D)\\
 &+\eta_\star\ell_H(T_-)-\eta_\star\sum_{c^3=1}v_{-1,c}(S_-)D(c).
 \end{aligned}                                                       \tag{4}
$$
$\eta_\star$ 对节点参数是常数，导数测试同时减 $\eta_\star D'$。三 CM 项全保；无穷尖还有 $C^0(\mathcal R_{\rm PP})$，即使 $\mathcal R_{\rm PP}$ 自身 proper，它乘 $W_\pm$ 后也不能舍。对给定输入采用系数 Teichmüller 提升时，$\tau(\widetilde S)/p$ 单独只按该输入取值；(4) 合计才是 R1651.(16–17) 原 $I/pI$ 中的线性行。下一节另给真正 $W$ 线性的整体整提升。未用 $I/pI\hookrightarrow\mathcal R/p\mathcal R$。

这个剩余 $C^0(G)$ 在整个实际纯格上的像可以精确求出。取
$$
             G^\dagger=bX^{n-1}\in V_+,\qquad
       C^0(G^\dagger)=[X^{-n}]\bar K_+
            =\binom{3/2}{3}\bar y_\star=-\bar y_\star/16\ne0.         \tag{5}
$$
第一等式仍按 (3) 的无穷局部参数。原 $\Psi_\star=\sum_{i=1}^k
 \binom{p+3/2}{3i} y_\star^i X^{i-k} F^{p+1+3(k-i)}/G^{3(k-i)}$ 的最低次是 $1-k=-n$，只来自 $i=1$，$F(0)=G(0)=1$ 且外乘 $(1-X)^{-1/3}$ 的常数为 1。共同根非零，$A_\diamond=B_1\widehat\vartheta$ 是已定单位。$\mathcal S$ 为满射，所以同一首中心和全主部的 ambient 提升可加 $p$ 倍该真实正侧前像，$C^0(G)$ 因而遍历 $\mathbf k$。另一方面 $C^0(G)=-R_0(x_\star;G)/\bar K_\diamond$，在 $V_{\mathcal M}=\mathcal S(\overline{\mathcal M})$ 上整个消失。特别 $G^\dagger\notin V_{\mathcal M}$。对给定 whole 行只有一个待辨读数，且其数值依输入而定；(5) 不能作为那个行可选的补项。

## 3. 用指定 Hecke 元的整坐标读取该第一位

取 R1560.(11–16) 的 $F_*=\nu(\Omega_*)$。从 $N\le12p,(N,6p)=1$ 的整生成族选择一组 $\Omega_i=\mathsf H_{N_i}\Omega_*$，其约化是 $P_{\rm pure}/p$ 的基。该族元素数目为 $\mathrm{rank}_W P_{\rm pure}$，行列式为单位，故是整基；相同 $\mathsf T_{N_i}$ 也是 $\mathbb A$ 的整基。各 $\Omega_i$ 的 deck 与原返回同步，无须这些算子保 $\mathcal M$。置 $S_i=\mathcal S(\bar\Omega_i)$，各选原参考 $\widetilde S_i$，并计算
$$
 \begin{split}
 \tau_i&=\tau(\widetilde S_i),\qquad \rho_i=\bar\tau_i=C^0(S_i),\\
 G_i&=\overline{(\mathscr K_{N_i}F_*-\widetilde S_i)/p}
             -\mathcal R_{\rm PP}(S_i)-\kappa_{\rm pol}((S_i)_-)L_0,\qquad d_i=C^0(G_i).
 \end{split}                                                         \tag{6}
$$
$\mathscr K_N$ 是 R1560.(14–16) 的实际模 $p^2$ 同源迹，包括 $\lambda_h^4R_h^2/(\ell\chi_\ell)$、字面 Hasse、六层返回及合数递推。这给 (6) 的整除性和 $G_i\in V$，没有把它当成函数的逐点 Hecke 乘法。

对原 $(r,s)\in M^{\rm sat}$ 取 R1560.(27) 的指定 $a_{r,s}=-d_\zeta(q_{\mathcal H}^2r+q_{\mathcal H}s)$，在同一整基中写 $a_{r,s}=\sum_i A_i\mathsf T_{N_i}$，$A_i=[u_i]+p[v_i]\pmod{p^2}$；方括号是本未分歧 $W$ 中的 Teichmüller 提升。所有 $A_i$ 是这个整输入的 Hecke 坐标。$\Omega=\sum_i A_i\Omega_i$，$S=\sum u_i S_i$。取整线性参考 $\widetilde S=\sum_i A_i\widetilde S_i$，则
$$
 \boxed{\quad
 \overline{\tau(\widetilde S)/p}+C^0(G_\Omega)
 =\overline{\frac{\sum_i[u_i]\tau_i}{p}}
                      +\sum_i v_i\rho_i+\sum_i u_i d_i .\quad}        \tag{7}
$$
事实上对这个参考，(6) 和 (1) 由线性给 $G_\Omega=\sum u_iG_i$；$\tau(\widetilde S)=\sum A_i\tau_i$。$\Omega\mapsto\sum A_i\tau_i$ 是真整线性泛函，在共同根处限制于 $\mathcal M$ 属 $pI$，因为其约化为原 $C_\star$ 的限制。式 (7) 首项只在完整 $\sum [u_i]\tau_i$ 上除 $p$，不可逐项除。外系数无额外 Frobenius。若将 $\Omega$ 改为 $\Omega+p\Omega'$, $\Omega'\in\mathcal M$，则 $v_i$ 增加 $\Omega'$ 的首坐标，$\sum v_i\rho_i$ 的改变量正是 $C^0(\mathcal S\bar\Omega')=0$。若更改整基或参考，各项按同一个左端及 (4) 合计而不变。

因此 (4) 中两个含提升的项可以直接用 (7) 代替。若给出 $a_{r,s}\bmod p^2\mathbb A$，该处没有未定的 regular 多项式或标量。只给约化坐标及全部主部时，真正须取的 Hecke 第一位恰是一个收缩 $\sum v_i\rho_i$；(5) 给其在整个 pure 上的一个实际本原变化。保留 $\bar C_*^{-1}\mathrm{Ob}=-\bar K_\diamond(\overline{C_\star/p}+D_\star)+G_\star\bmod\mathbf kR_0'(x_\star)$ 的 $G_\star$ 原高度二、临界及高尾三项。要排除共同根提升，仍需在真实 $\mathcal M$ 的导数商上证该完整行非零。本文没有由 (5) 推出此非零，也不要求一份在整个 $P_{\rm pure}$ 内选出的参考提升属于 $\mathcal M$。
