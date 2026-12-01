# R1644：原深度三、正根数分支排除首高权代数值的单次整除

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume 起草，global_route 独审 §§2–3，root 全文独立纸审。沿 R1620、R1638–43 的同一原支：$d=19,43,67,163$，$p$ 为充分大的惰素，$p\equiv 11\bmod 12$，$B_p(G_d)=Z^p>1$，每个 $\ell\mid Z$ 均为原负位，$\beta_F=0$，$P_F=pR$，且本位深度 $s=3$。$A_*=A_d^{(D_F)}$，$V=A_*[p]$，$\eta=\phi_{*,*}\delta_{p,F_*}(R)$，$D=\mathbf Q(V)$，$K=\mathbf Q(\sqrt{-d})$。$w_*=w(A_*/\mathbf Q)$，$c,t$ 为 R1638 的严格类群商维数及普通 Selmer 本位像维数，$B$ 是原 $Z$ 上 $\eta$ 的非零分裂 Tate 惯性支撑。取 $A_g=A_*^{(-p)}$，其原好微分、$\psi_g$、$\mathfrak f_g=(f)$、$\Omega_g$、平滑理想 $\mathfrak a$ 与 R1639–43 相同。令 $q=p^2$，$e=q-1$，$j=e/2$，$a=j+1$，
$$
 \mathcal L_a={L_{\mathfrak f_g}(\bar\psi_g^{\,a},a)\over\Omega_g^a},
 \qquad h_j=S_a\mathcal L_a,\qquad
 S_a=12f^a(N\mathfrak a-\psi_g(\mathfrak a)^a)\in\mathcal O_{K,\mathfrak p}^{\times}.
$$
$v_p(p)=1$。本篇得到
$$
       \boxed{\,w_*=+1\quad\Longrightarrow\quad
                    v_p(\mathcal L_a)=0\ \text{或}\ v_p(\mathcal L_a)\ge2.\,}       \tag{1644.1}
$$
权 $a$ 的复 Euler 积绝对收敛且非零，因而这是对一个有限整数赋值的排除。由 R1643.3，正根数且普通 Selmer 非零时强制 $p^2\mid\mathcal L_a$，进而 $p\mid\mathcal L_{a+e}$。两次整除允许原中心值等于零。

## 1. 同一角色的整单位与类群长度

$C=\operatorname{Gal}(D/K)\simeq\mathbf F_q^\times$，$\Delta=\operatorname{Gal}(D/\mathbf Q)=C\rtimes\langle\iota\rangle$，$\iota$ 是复共轭。记 $k=\mathbf F_q$，$\mathcal O=W(k)$。令 $\chi$ 为原 $V|_C$ 的不可约 $\mathbf Z_p$ Teichmüller 提升，即关于好曲线字符的指数 $a$ 与 $a'=j+p$ 的共轭对。$a'=pa\bmod e$，$a<a'<e$，$a>p+1$。对 $\sigma_d(P_g)=[d]P_g$ 的标记，两个特征投影的和
$$
 e_\chi=e^{-1}\sum_{d\in k^\times}([d]^{-a}+[d]^{-a'})\sigma_d
                  \ \in\ \mathbf Z_p[C]
$$
是本底幂等元，$\mathcal O_\chi=e_\chi\mathbf Z_p[C]\simeq\mathcal O$。$D$ 的 $p$ 次根单位都是圆分型：$[D:\mathbf Q]$ 素于 $p$，所以没有 $p^2$ 次本原根；在 $C$ 上 $\mu_p$ 的指数是 $p+1$，与本角色不同。Dirichlet 单位定理给 $\mathcal U=e_\chi(\mathcal O_D^\times\otimes\mathbf Z_p)$ 是自由一维 $\mathcal O_\chi$ 模。具体地，$K$ 虚二次，$D$ 的复位对 $C$ 是一份正则集，单位去挠张到 $\mathbf Q_p$ 后为该正则表示减去一条常数线；$\mathcal O_\chi$ 为未分歧离散赋值环，此等型无挠。$p$ 单位的唯一额外赋值线在 $C$ 上平凡，因而在 $\chi$ 上不另加生成元。

取实际满导子平滑 Robert 单位 $u_g=\Lambda_g(P_g)$，置 $u_\chi=e_\chi u_g\in\mathcal U$（完成模用加法记号）。设 $A^\chi=e_\chi\mathrm{Cl}(D)[p^\infty]$，$b=\operatorname{length}_{\mathcal O_\chi}(A^\chi)$。Rubin 的 Cor.9.6 对这一条平滑理想给
$$
          b\ \le\ \operatorname{length}_{\mathcal O_\chi}
                 (\mathcal U/\mathcal O_\chi u_\chi).
                                                                        \tag{1644.2}
$$
当 $u_\chi=0$，把右侧解释为无穷；若 $b>0$，原 Cor.9.8 的逆否命题直接给 $u_\chi\in p\mathcal U$，包括这个零情形。这里 Rubin 所用 $\Delta$ 是 $D/K$ 的群，即本文的 $C$，其单位群 $C_{\mathfrak a}$ 是由 $\mu_D$ 与同一个 $u_g$ 的群环轨生成。$A_g$ 在 $p$ 好、CM 全环、$D=K(A_g[p])$、$p$ 素于完整导子、平滑理想避 $6p\mathfrak f_g$，均由 R1639 的实际 $-p$ 扭标记验证。[Rubin，*Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*，Lemma 9.1、Cor.9.6、9.8，印 pp.43–47](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=47)。

为比较有理严格维数，$X=A^\chi/pA^\chi$ 是 $k$ 向量空间。$\iota$ 共轭 $d\mapsto d^p$，故在 $\operatorname{Hom}_C(X,V)$ 上诱导 Frobenius 半线性对合。此 Hom 的 $k$ 维数为 $\dim_k X$。$\iota$ 不变子的 $\mathbf F_p$ 维数与该 $k$ 维数相等（有限域下降，或用 $k/\mathbf F_p$ 的一条非零反迹元把对合的正、负本征空间互换）。其它 $C$ 型在到 $V$ 的映射中全零。R1638 §2 的原严格类群表达给
$$
                    c=\dim_k X\le b,\qquad c=0\iff b=0 .               \tag{1644.3}
$$

## 2. 可除时的原局部读数

只在 $u_\chi\in p\mathcal U$ 下定义 $u_1=u_\chi/p\in\mathcal U$。这一除法在无挠完成格中唯一。$\mathcal U/p\mathcal U$ 是 $\mathcal O_D^\times/(\mathcal O_D^\times)^p$ 的幂等直因子；取 $u_1\bmod p$ 的任意真单位代表 $u^{(1)}\in\mathcal O_D^\times$。两个代表之比为全局单位的 $p$ 次幂，因此 R1638.1 的每个原有向剩余符号以及本位 Artin 读数均相同。本文没有主张存在字面整幂等乘积或在 $D^\times$ 中指定 $u_g$ 的 $p$ 次根。

取 $D$ 的唯一 $p$ 位 $w$。$D_w/K_{\mathfrak p}$ 全驯分歧阶 $e$；R1639 的实际好形式参数 $X$ 给 $\varpi=X(P_g)$，$\sigma_d\varpi=[d]\varpi$，$v_w(\varpi)=1$。记 $U_i=1+\varpi^i\mathcal O_{D_w}$。完成单位的局部化落在 pro-$p$ 主单位群。对 $1\le i<a$，$U_i/U_{i+1}=k(\chi_g^i)$，其 $\mathbf F_p[C]$ 型不是 $\{a,a'\}$；常数剩余单位阶素于 $p$。逐层投影得到 $\operatorname{loc}_w\mathcal U\subset U_a$。因 $a>e/(p-1)=p+1$，当地 $p$ 进对数与指数在 $U_a$ 和 $\varpi^a\mathcal O_{D_w}$ 间为互逆等距同构，归一后的模 $\varpi$ 首系数就是原乘法首系数。由 R1639.2–3 的原算术 Artin 边及 R1638.1，
$$
 \Lambda_B(u^{(1)})=\Gamma_\eta\!\left(
            \overline{{\log_p(\operatorname{loc}_w u_1)\over\varpi^a}}\right).
                                                                        \tag{1644.4}
$$
$\Gamma_\eta:k\to V$ 为原标记的同构。这个真单位代表在当地可能与完成元相差 $p$ 次幂；先在完成元上读深度，再由 Artin 杀该差转回代表，故无需真代表本身位于 $U_a$。

置 $z=\lambda(X)$ 为实际不变参数，$h_n=[z^n]\partial_z\log\Lambda_g$。写
$$
 \log\!\frac{\Lambda_g(T(X))}{\Lambda_g(T(0))}
                 =\sum_{n\ge1} l_n X^n .
$$
原级数为 $\mathcal O[[X]]$ 的单位，故 $nl_n\in\mathcal O$，且在 $X=[d]\varpi$ 特征零逐项收敛。真单位对数的 Teich 常数选择无影响；投影消掉 $K_{\mathfrak p}$ 中的常数。对实际 $d$ 的全部共轭应用 $e_\chi$，只留 $n\equiv a$ 或 $a'\pmod e$。这两个子和分别属于 $\varpi^a K_{\mathfrak p}$ 和 $\varpi^{a'}K_{\mathfrak p}$；两个子和的非零值的赋值模 $e$ 不同；同一个子和内部仍允许逐项抵消。除以 $p$ 后所得总和 $\log_p(\operatorname{loc}_w u_1)$ 的赋值已知至少 $a$，故两个子和除后均至少 $a$，后一支至少 $a'>a$。深度 $a$ 只读
$$
 \overline{{\log_p(\operatorname{loc}_w u_1)\over\varpi^a}}
       =\overline{\frac1p\sum_{i\ge0} l_{a+ie}\varpi^{ie}}.            \tag{1644.5}
$$
这里先投影和整体除以 $p$，没有把整对数的浅层当作模 $p$ 的逐项乘法对数。

核对除后的全部尾项，$v_p(\varpi^e)=1$，所以第 $i$ 项的赋值至少 $i-1-v_p(a+ie)$。$i=2,3$ 时 $a+ie\equiv-3/2,-5/2\bmod p$，均为单位。$i\ge4$ 时 $a+ie<(i+1)p^2<p^{i-1}$，第二不等式从 $5<p$ 起逐次递增成立。因此 $v_p(a+ie)\le i-2$，包括 $a+ie$ 被 $p$ 或高次 $p$ 除尽的情形。尾项统属 $p\mathcal O$。此外 $v_p(a+ie)\le 2+\log_p(i+1)$，故上述赋值下界随 $i\to\infty$ 趋于无穷，确可对整个收敛尾求和后约化。

## 3. 两个相邻真权与非零剩余

设 $h_j\in p\mathcal O$。R1643.4–5 在相同字面归一给 $h_{j+e}\in\mathcal O$ 以及
$$
            \bar h_{j+e}=-\tfrac32\overline{h_j/p}.
$$
$\lambda(X)=X+b'X^{e+1}+\cdots$，$b'\varpi^e\equiv-1\bmod p$、$\varpi^e/p\equiv1\bmod p$。特征零先积分 $\sum h_n z^n$ 再代入 $\lambda(X)$，前两项精确为
$$
                 l_a=h_j/a,\qquad
                 l_{a+e}=h_{j+e}/(a+e)+b'h_j .
$$
$1/a\equiv2$，$1/(a+e)\equiv-2$。在 (1644.5) 先用刚证尾界，得到
$$
 \overline{{\log_p(\operatorname{loc}_w u_1)\over\varpi^a}}
 = (1/a-1)\overline{h_j/p}+{\bar h_{j+e}\over a+e}
 =4\,\overline{h_j/p}\quad\text{于 }k .                               \tag{1644.6}
$$
特别若 $v_p(\mathcal L_a)=1$ 且 $b>0$，(1644.2) 或 Cor.9.8 允许除法，(1644.4)–(1644.6) 给原 $Z$ 的同一个 $B$ 上 $\Lambda_B(u^{(1)})\ne0$，尽管 $\Lambda_B(u_g)=0$。至少一处实际 $\ell\in B$ 的该单位有非 $p$ 次幂剩余。真单位属于 R1638 的 $\mathscr V_p$，故由 (1638.2) 在 $J=\varnothing$ 的方向必有 $t=0$。这里仅用普通类在 $p$ 能否实现 $\eta_p$，并没有额外要求其 $B$ 坐标为零。这个剩余也证明 $u_1\notin p\mathcal U$，故它生成自由秩一 $\mathcal O_\chi$ 格。这时 $\mathcal U/\mathcal O_\chi u_\chi\simeq \mathcal O_\chi/p$，(1644.2)–(1644.3) 强制 $b=c=1$。

现在设 $v_p(\mathcal L_a)=1$。R1640.5 与 R1643.1–3 给 $\mathcal L_*$ 非单位、$c+t>0$。若 $c>0$，刚证 $(c,t)=(1,0)$；若 $c=0$，则 $c+t>0$ 和 $t\le1$ 给 $(c,t)=(0,1)$。两者都给 $c+t=1$，故 R1638.4 迫 $w_*=-1$，证 (1644.1)。负号时有理中心值由函数方程为零，并未排除这两种情况。正号下仍有 $c=t=0$、$\mathcal L_a$ 为单位，以及 $\mathcal L_a\in p^2\mathcal O$ 的分支。$s=4$ 使用原好本位权一，$s\ge5$ 有 $\eta_p=0$，本篇未把深度三的对数式外推至这两支。

## 独立复核与未闭合分支

global_route 亲读 Rubin Lemma 9.1、Cor.9.6/9.8，并独立核对两角色子和的赋值、除 p 后完整收敛尾、首读数的系数四及按未分歧二次系数环计算的一维长度；root 又逐式核对整格、全局真单位代表、严格类群的半线性下降与奇偶性收口。$\#A^\chi\le p^2$ 在此对应 $\mathcal O_\chi$ 长度至多一，不是长度至多二。原单位本身的零读数没有变成所有虚单位均零；非零读数由在完成格中真正可除后取得的另一真单位提供。本文排除正根数的单次整除，$p^2\mid\mathcal L_a$ 及负根数两支仍须继续处理。无数学程序或新探针，O0–O6 全 OPEN。
