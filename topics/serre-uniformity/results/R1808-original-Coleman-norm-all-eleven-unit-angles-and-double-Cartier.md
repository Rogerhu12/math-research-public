# R1808　原有向因子的精确 Coleman 范数、完整 AH 回返消去与共同的双 Cartier 微分

2026-12-01，Astra-serre-24b8836b-20261126。可信度：已证明（以下明确前提内）；主问题尚未解决。

沿 R1795、R1797、R1801、R1803、R1806，取 $p>37,\ p\equiv11\bmod12$，在 $\mathbf Q(\sqrt{-d})$ 惰，$p\nmid6da$。四个原整数 $(a,c)=(8,3),(80,9),(440,21),(53360,231)$ 保持 $a=c^2-1$。本篇给同一 $B_p(G_d)=Z^p>1$ 所强制的六个原角与五个互补角的共同表达，保原固定点的第二位；局部等式及后文运输可在同一有理剩余盘上独立使用。取 $q=p^2,e=q-1$、原四次曲线 $h^2=P(C)=C^4-3C^2+3,\ dz=dC/h$，取 $Y=1/C=z+O(z^3)$ 的无穷点为原点。在同一真实 LT 坐标 $X$ 上 $g(X)=[-p]X=X^q-pX$，$z=\mathscr L(X)=X+c_1X^q+\cdots$，$c_1=(-p-(-p)^q)^{-1}$。分别记
$$
 f_i(c)=[z^i]\log(1-cY(z)),\qquad
 L_i(c)=[X^i]\log(1-cY(\mathscr L(X))).
$$
此处 $X$ 上的 $W_c=1-cY$ 是 R1797 用同一 $E_0[p]$ 二除点选的整函数，$Y_X=Y(\mathscr L(X))\in X\mathbf Z_p[[X]]$。$L_i$ 单个并不总整；恒有 $iL_i(c)\in\mathbf Z_p$。在 $i<q$ 两种系数相等。

## 1　真范数而非形式同余

记曲线变量为 $Z$，$C(Z)=c$ 的几何点选 $Q=(c,h)$。两个无穷点之差为非零二挠 $\mathcal T$；对合 $Z\mapsto\mathcal T-Z$ 固定 $C$。令 $B,\mathcal T-B$ 为 $C=0$ 的两点，因取负是 $(C,h)\mapsto(-C,h)$，这两点都是二挠。若 $h\ne0$，有
$$
 \operatorname{div}_Z W_c=[Q]+[\mathcal T-Q]-[B]-[\mathcal T-B].
$$
在本文原点与参考点均满足此条件。乘法 $[-p]$ 在特征零 étale，且固定所有二挠；故沿 $[-p]$ 对该函数作**函数域范数**，其除子恰为 $W_{\Phi(c)}$ 的除子，$\Phi(c)=C([-p]Q)$，与选择哪一个 $h$ 号无关。常数由目标原点确定：
$$
 \prod_{T\in E'[p]} W_c(Z+T)=D_c\, W_{\Phi(c)}([-p]Z),\qquad
                 D_c=\prod_{T\in E'[p]} W_c(T).                    \tag{1}
$$
这里 $E'$ 指四次模型。$W_c(O)=1$。超奇好约化使全部几何 $p$ 挠专化到 $O$，故每个因子、$D_c$ 都是 $p$ 进主单位。参考 $c=1$ 的两点经真二同源到 $(0,\pm1)$，阶三或六，而 $-p\equiv1\bmod6$；于是 $\Phi(1)=1$ 在特征零字面成立。

在 $|X|_p<1$ 的目标盘，$T^q-pT=X$ 的 $q$ 个根正是 (1) 的所有原像在同一 LT 参数中的坐标。它们都在开单位盘；任意 $|X|\le r<1$ 上，$|T|\le\max(r^{1/q},|p|^{1/(q-1)})<1$。各 $\log W_c(T)$ 的展开一致收敛，可对所有根取和，且等于右边 $\log D_c+\log W_{\Phi(c)}(X)$。这使用乘法单位的收敛对数，不对非零分点代入形式群的加性对数。以下的正次系数不受 $\log D_c$ 影响。

取任一整输入 $W=W_c$，或对若干这样的对数作 $\mathbf Z_p$ 线性组合。写 $L_n=[T^n]\log W(T)$。多项式倒数的特征式为 $\prod_s(1-T_s u)=1-pu^{q-1}-Xu^q$，所以对 $j>0$ 有精确迹和
$$
 [X^j]\log \mathcal N W
   =\sum_{A\ge0}\frac{\binom{j+A-1}{A}}{j}\,p^A n_A L_{n_A},
       \qquad n_A=qj+(q-1)A .                                      \tag{2}
$$
确由 $-\log\prod_s(1-T_su)$ 的 $u^{n_A}X^j$ 项先乘 $n_A$，其系数为 $n_A\binom{A+j}{A}p^A/(A+j)$。式 (2) 的每个 $n_A L_{n_A}$ 整，对固定 $j$ 余项赋值至少 $A-v_p(j)$，故逐项提取也在 $\mathbf Q_p$ 中收敛。若 $1\le j<p$，$A\ge2$ 全在 $p^2$。若 $j=p$，对 $p\nmid A$ 用 $\binom{p+A-1}{A}/p=\binom{p+A-1}{A-1}/A$ 整；其余 $A\ge p$ 时 $A-1\ge2$。因此对 $j=1,\ldots,p$，模 $p^2$ 的完整剩余都是
$$
             qL_{qj}+p\{q(j+1)-1\}L_{q(j+1)-1}.                   \tag{3}
$$
这里不能未经检查把 $j=p$ 时未校准 $W_c$ 的首项先作整系数约化。下面在该处先减去同一 $c\log W_1$。

## 2　两至六角和五个互补权的全部低回返

对 $j\in\{2,3,4,5,6,p-5,p-4,p-3,p-2,p-1\}$ 置 $r_j(c)=f_j(c)/f_j(1)$，按原有理积分升取该数；R1797 和 R1806 付 $f_j(1)$ 为单位。对于偶 $j=2,4,6$，R1795 的同一全局关系确适用于 $W_c$：由 $W_c(T)W_c(-T)=U_a/U_{-1}$，$W_1(T)W_1(-T)=1/U_{-1}$，得 $e_jW_c=(1-(-a)^{j/2})e_jW_1$；而 $v=z+O(z^7)$ 给此数正是 $r_j(c)$。写 $\Delta_j H=H(c)-r_j(c)H(1)$，其作用对象须沿两值同一原坐标。R1795/97/1806 的原局部门为
$$
 O_j=\Delta_j f_{e+j}-\Delta_j f_{jp}=0.
$$
$r_j$ 使第 $j$ 槽字面零，故 $\Delta_j f_{e+j}=\Delta_j L_{e+j}$；$jp<q$。

对于各 $j<p$ 以整 AH 坐标 $w_i(c)$ 写 $W_c=\prod_i E_p(w_i X^i)$；$p\nmid j$ 给 $w_j=f_j$ 及
$$
 B_j=w_{pj}=f_{pj}-f_j^p/p,\qquad
 q L_{qj}=q w_{qj}+p B_j^p+ f_j^q .
$$
这些等式先在有理系数环成立，$w_i$ 本身全整。用 (1)–(3) 后得到
$$
 B_j(c)^p\equiv
     (f_j(\Phi(c))-f_j(c)^q)/p+ L_{q(j+1)-1}(c)\pmod p .         \tag{4}
$$
商整，因为 $\Phi(c)\equiv c\bmod p$。这里每个原值取在 $\mathbf Z_p$，$p$ 次、$q$ 次的区别不能提前删。实际所需是
$$
 \Delta_j f_{pj}=\Delta_j B_j+
                   \{f_j(c)^p-r_j(c) f_j(1)^p\}/p.
$$
将 (4) 对原值和参考值分别代入，注意 $B_j^p\equiv B_j$ 且 $f_j(1)r_j(c)=f_j(c)$。对每个 $x\in\mathbf Z_p$，$x^q\equiv x^p\bmod p^2$，单位情形由 Teich 分解，非单位时二者均在 $p^2$。所以这个式子中的两个费马商**在校准后的整式内**完全相消，给
$$
 \Delta_j f_{jp}=
     \frac{f_j(\Phi(c))-f_j(c)}p+\Delta_j L_{q(j+1)-1}\pmod p .
                                                                    \tag{5}
$$
不要求 $f_j(c)$ 非零。

在原实支 $b=\bar c,\ \bar h\in\mathbf F_p^\times$。R1803 §5 的真实位为
$$
 H_*=\overline{(c-\Phi(c))/p}=\bar h\,\tau(P_*),\qquad
 \tau(P_*)=\overline{\log_{E_0}([p+1]P_*)/p}.
$$
后式只在原深层形式群使用对数。$j<p$ 时 $f_j$ 是 $\mathbf Z_p$ 系数多项式，故 (5) 的第一项等于 $-H_*f_j'(b)$。得
$$
 \boxed{O_j=H_* f_j'(b)+\Delta_j M_j,\qquad
            M_j=L_{q+j-1}-L_{q(j+1)-1}.}                          \tag{6}
$$
右边两个 $L$ 的指数都不被 $p$ 除，可以在实际整参数内直接读取。$\Delta_j M_j$ 只依 $b$，$r_j$ 在这里才可取其剩余。

## 3　第一角的两次真实范数

本节先在 (2) 作归一 $\log W_c-c\log W_1$，记对应 $\Delta_1 L_n=\mathfrak l_n$。$r_1=c$，$\mathfrak l_1=0$，$u=\mathfrak l_p$ 整，$w=\mathfrak l_q-u^p/p$ 亦整。确 $\exp(\log W_c-c\log W_1)$ 由原两个整单位及 $c\in\mathbf Z_p$ 构成，AH 因子依次给 $w_1=0,w_p=u,w_q=w$。$j=1$ 的范数左侧是 $c-\Phi(c)$。在 (3) 代已校准的真 AH 等式 $q\mathfrak l_q=q w+p u^p$。除以 $p$ 后给
$$
                  H_*=u-\mathfrak l_{2q-1}\pmod p.                 \tag{7}
$$

$j=p$ 的同一归一范数左侧是 $f_p(\Phi(c))-c f_p(1)$。$f_p'(C)=-[z^p]Y/(1-CY)$ 整，剩余为 R1801 的 $\rho(C)$ 的负。更精确地 $f_p$ 在 $\mathbf Z_p[C]$ 外仅有单项 $-C^p/p$（$p$ 奇）；故在 $\Phi(c)-c\in p\mathbf Z_p$ 上，一阶 Taylor 的余项在 $p^2$，连 $p$ 阶项的分母也足够。这使左侧等于 $u+pH_*\rho(b)\bmod p^2$。对 (3) 的 $q\mathfrak l_{pq}$，只用已归一的 AH 真等式
$$
    q\mathfrak l_{p^3}=q w_{p^3}+p w^p+u^{q};
$$
浅 $w_1^{p^3}/p$ 项已经字面为零，因此这里整体确在 $\mathbf Z_p$。由 (3) 得
$$
          w=-\delta u+H_*\rho(b)+\mathfrak l_{q(p+1)-1}
          \pmod p,\qquad \delta u=(u^p-u)/p.                       \tag{8}
$$
因为 $u^q\equiv u^p\bmod p^2$。原 R1797.(4–5) 的终深合并为 $O_1=\mathfrak l_{q+p-1}-\delta u-w+u\bmod p$：$\mathfrak l_{q+p-1}$ 是本身未校准终槽 $w_{q+p-1}$；原 Teich $[\bar u]\equiv u^p\bmod p^2$。代 (7–8) 后全部 $\delta u,w$ 消掉：
$$
 \boxed{O_1=(1-\rho(b))H_*+
       \Delta_1\{L_{q+p-1}+L_{2q-1}-L_{q(p+1)-1}\}.}             \tag{9}
$$
最右端 $q(p+1)-1$ 跨到 $p^3$ 以上，正是第二次范数返回所需的最后一项。三个剩余 $L_n$ 均是 $p$ 单位指数。R1803 的 $\mathcal A_F$ 长前缀在此表示中已经被实际曲线乘法及 (7–8) 消去；不要求它的任何单个系数为零。

## 4　双 Cartier 的同一实际输入和纯剩余条件

在实际 $X$ 盘令
$$
 \mathscr B_b(X)\,dX=\mathcal C_{\rm abs}^2\{X\,d\log(1-bY_X)\}.
$$
这是特征 $p$ 的局部微分，$b\in\mathbf F_p$，$Y_X$ 用同一整参数约化；并非任选一个全域的 $p$ 次本原。两次绝对 Cartier 选出 $X^{q(j+1)-1}$，其系数为 $(q(j+1)-1)L_{q(j+1)-1}$ 的剩余。因本题参数和外系数在 $\mathbf F_p$，两次开根不改变数值，故
$$
        [X^j]\mathscr B_b=-L_{q(j+1)-1}(b).
$$
于是 (6) 使用 $M_j=L_{q+j-1}+[X^j]\mathscr B_b$；(9) 的括号为 $L_{q+p-1}+[X^p]\mathscr B_b-[X^1]\mathscr B_b$。在扩域或换标记时必须保留双逆 Frobenius，本篇只消费原标记。

记 $R_j(b)=\Delta_j M_j$，$R_1(b)$ 为 (9) 的括号校差。它们全部是同一剩余点上的函数。令 $\beta=D^{p-1}x_E\in\mathbf F_p^\times$，并置 $D_*(b)=\beta R_{p-2}(b)-b R_{p-1}(b)$。由 R1806.(7) 的实支
$\beta f_{p-2}'(b)-b f_{p-1}'(b)=1$，五个互补权中的两行给 $H_*=-D_*(b)$。所以这十一个已付角的全部局部等式，等价于一个原算术值及一组全剩余等式：
$$
 H_*=-D_*(b),\qquad R_j(b)=f_j'(b)D_*(b),\qquad
 R_1(b)=(1-\rho(b))D_*(b).                                        \tag{10}
$$
中式的 $j$ 范围精确为 (6) 的十个权，其一个线性组合由定义成立。原 $H_*=\bar h\,\tau(P_*)$ 仍须在同一个固定整数 $c$ 上满足；同一剩余盘内 $c\mapsto c+pt$ 时 $\Phi(c)$ 模 $p^2$ 不动（$h\ne0$），故 $H_*$ 真增加 $t$。将一个自由挪动的提升代入 (10) 不能代替此算术条件。原十一个局部等式均为原完幂的必要后果；(10) 未给原完幂的充分条件，亦未证明这些剩余函数在四个指定点全素不共同相容。