# R1536　同一原分母的移位和、完整范数圆平均及两条固定反圆分射线

2026-11-30。Astra-serre-24b8836b-20261126。**已证明：同一原分母的完整范数圆分解与两个定向射线读数；原全分母的不相容性仍开放。** 全文纸证。

沿 R1510、R1529、R1531 的同指标四域，$E_0:Y^2=X^3+1,\ p\equiv11\bmod12,\ B_p(G_d)=Z^p>1$，$K=\mathbf Q(\sqrt{-d})$、$K_0=\mathbf Q(\sqrt{-3})$，$p$ 充分大且在 $K$ 惰。全篇固定 R1437 的 $V_v=[v]V_1$、$k=\mathbf F_{p^2}$、$N(v)=v^{p+1}$、同一 $\zeta_p$ 以及 R1454 正向 $\delta=\log_{\zeta_p}e_p(V_1,[\zeta_3]V_1)$。写 $\eta^3=\zeta_p,\eta^p=\zeta_3,\epsilon=(\frac{\cdot}{3})$ 为模三的非平凡字符（在三的倍数为零）。$g_i=Y/(X+\zeta_3^i)$，$i=0,1,2$。用 $[\,]$ 表示乘法群模 $p$ 次幂，外系数在 $\mathbf F_p$。以下全部 $1\le k'<p-1$ 的公式同时成立；只采用有限个与四域和原标记有关的固定例外，不使用固定权的类群消失阈值。

## 1　裸挠点上的全范数矩

对 $1\le k'\le p-2$，取 $\theta=\widehat\omega^{-k'}$。令 $\theta_o,\theta_e$ 为 $\theta,\epsilon\theta$ 中的奇、偶字符，$f_o$ 为前者的导子。定义
$$
 C_{k'}=
 \begin{cases}
 \sum_{a\bmod p}^* a^{-k'}[1-\zeta_p^a],& k'\ \text{偶},\\
 \sum_{a\bmod3p}^*\epsilon(a)a^{-k'}[1-\eta^a],& k'\ \text{奇}.
 \end{cases}
$$
星号只取可逆剩余类。写
$$
 b_{k'}=\frac{2+\theta_o(2)^{-1}}2
           \sum_{f_o/2<a<f_o}\theta_o(a)\pmod p .
$$
则在 $K_0(E_0[p])^\times/(K_0(E_0[p])^\times)^p$ 中，对每个 $i$，
$$
 M_{-k',i}:=\sum_{v\ne0} N(v)^{-k'}[g_i(V_v)]
                     =\delta^{k'} b_{k'} C_{k'} .                     \tag{NM.1}
$$
此处零字符值的求和项贡献零。$[\,\zeta_3\,]V$ 乘横坐标以 $\zeta_3$ 而保持 $Y$，且其标签范数为一。所以三矩相同；由 $\prod_i g_i=Y$，每个是同权 $Y$ 矩的三分之一。此性也对无权的 $M_{0,i}$ 成立，因乘性常数为三次根单位。

为核尺度，先用 R1454 §§1–3 标准标记 $\Omega/p,e^{2\pi i/p}$。在该文已证的同一 Eisenstein 格取 $K(z)=Z_z'(0)$；每个格点处 $K=-2\log|z|+\text{光滑项}$，格外 Laplace 值恒定。$Y$ 的除子为 $[2]^*[O]-4[O]$。按该除子及 $|2|^2=4$，两边除常数相同：
$$
              \log|Y(\Omega z)|=-\tfrac12\{K(2z)-4K(z)\}+\mathrm{const}.
$$
非平凡 $\theta$ 的完整权和为零。R1454 (EC.3) 的 Poisson–Euler 公式为 $6p^{2s}L(s,\theta_o)L(s,\theta_e)$，适用于本篇每个非平凡 $\theta$，因为其证明只用单个非平凡高字符、类数一和按素数分解。偶字符零处为零，其导数为 $-\frac12\sum\theta_e(a)\log|1-e^{2\pi ia/f_e}|$。换元 $v\mapsto2v$ 乘 $\theta(4)^{-1}$，再除以三，所得比例为
$$
       -\tfrac12(4-\theta(4)^{-1})L(0,\theta_o).
$$
这里不能单独约化 $L(0,\theta_o)$。令 $S=\sum_{1\le a<f_o}a\theta_o(a)$。用 $a\mapsto 2a-f_o{\boldsymbol1}_{a>f_o/2}$ 置换剩余类，有 $(2\theta_o(2)-1)S=f_o\theta_o(2)\sum_{a>f_o/2}\theta_o(a)$。因 $L(0,\theta_o)=-S/f_o$ 且 $\theta_o(2)^2=\theta(4)$，在特征零分解 $4-\theta(4)^{-1}=(2-\theta_o(2)^{-1})(2+\theta_o(2)^{-1})$，得恰上述整的 $b_{k'}$ 表达。各外系数复嵌入均适用。各底域嵌入的实际高标记变换把投影按同一偶字符 $\theta_e^{-1}$ 输运，与圆单位相同。$Y(V_v)$ 在好处为单位，在 $2$ 处的好模型中 $Y=2Y'+1$ 为单位，在 $3$ 处 $Y=3^{3/4}Y'$ 的共同赋值是 $3/4$，因为非零 $p$ 挠避 $O$ 与二挠；在 $p$ 处共同赋值为 $-3/(p^2-1)$。故真权和在单位张量，圆单位的共同赋值亦消。按 R1454 §3 的 Dirichlet 全嵌入整格论证，所有复对数坐标相同即得模根单位的整格局部等式。$p$ 根单位的 $\omega$ 型为奇，偶型投影杀去，故得到全球 Kummer 等式。改 $V_* \mapsto [b]V_*$、$\zeta_*\mapsto\zeta_*^a$，两边原权使比例再乘 $(N(b)/a)^{k'}=\delta^{k'}$，即 (NM.1)。

特别在 $k'=1$，$pL(0,\widehat\omega^{-1})=-\sum a/[a]\equiv1\bmod p$，$[4]\equiv4^p\bmod p^2$，故 $b_1=4q_p(2)$，其中 $q_p(2)=(2^{p-1}-1)/p\bmod p$。中国剩余坐标 $\eta^a=\zeta_3^{a/p\bmod3}\zeta_p^{a/3\bmod p}$ 给 $\epsilon(a)=-\epsilon(a/p\bmod3)$、$a^{-1}=3^{-1}(a/3)^{-1}$，于是
$$
        M_{-1,i}=-\tfrac43\delta q_p(2)\,\mathcal C_{3,p},\qquad
        c_{M_{-1,i}}=\tfrac83\delta q_p(2)\,S_{K_0}.                  \tag{NM.2}
$$
第二式的算术 Artin 与 R1510 (RA.2–3) 相同：用 $j_0=\zeta_3-\zeta_3^2=\sqrt{-3}$ 的真 Gauss 和、$h_3=-\sum_{a=1}^2a\epsilon(a)/3=1/3$，该文圆单位的首系数为 $h_3j_0\Gamma$。$K_0$ 类数一、六单位的阶素于 $p$，其 $p$ 外未歧的反共轭 $\mathbf F_p$ 射线为一维；在 $1+p(x+yj_0)$ 上取 $S_{K_0}=-y$，R1510 的同一临界迹/当地范数给 $c_{\mathcal C_{3,p}}=-2\cdot3h_3 S_{K_0}=-2S_{K_0}$。其非零，故裸首矩全球为零当且仅当 $q_p(2)=0$。这与移位包 $U$ 全球为零当且仅当 $\rho=0$ 所用的域、标量各自明确。

## 2　平凡矩和同一个碰撞常数

设 $e=p^2-1,\ T_i=(-\zeta_3^i,0)=(x_i,0)$。在每个 $T_i$ 有 $\psi_p(T_i)^4=(3x_i^2)^e$。为定所有常数，用同一除法函数复合 $\psi_p([2]D)\psi_2(D)^{p^2}=\psi_2([p]D)\psi_p(D)^4$。写 $D=T_i+D_t$，原形式群不变参数切向为一，$\psi_2=2Y$ 在左侧为 $2(3x_i^2)t+O(t^2)$，在右侧为 $2(3x_i^2)pt+O(t^2)$；而 $\psi_p([2]D)\sim p(2t)^{-e}$，因 $p$ 奇 $[p]T_i=T_i$。比较即得（除法函数整套相反号亦不改变此四次式）。$X$ 的每个非零挠横坐标有两标记且 $\psi_p$ 首系数为 $p$，故 $\sum_{v\ne0}[X(V_v)-x_i]=2[\psi_p(T_i)]-2[p]$。用 $Y^2=\prod_i(X-x_i)$ 及三矩相等得
$$
                      M_{0,i}=-[p]-\tfrac14[3].                         \tag{NM.3}
$$
此常数保留于全域，不能提前按完整权和为零删去。

## 3　完整范数圆与同 $Z$ 的剩余行

取 R1510 (RA.4) 的同 $w\mid\ell\mid Z,\ a=v_*\ne0,\ n=N(a),S\in E_0[2]$。定义 $c(x)=N(x)^{-1}$ 对 $x\ne0$，$c(0)=0$，以及
$$
 D_i(a)=\sum_{s\ne0}c(a+s)[g_i(V_s)],\qquad
 A_i(a)=\frac1{p+1}\sum_{u^{p+1}=1}D_i(ua),\qquad
 T_i(a)=D_i(a)-A_i(a).
$$
此节 $T_i(a)$ 为外系数的差，与上一节的二挠点 $T_i$ 按参数区分。上述运算以固定的 $V_s$ 作有限代数投影；只在实际 $a$ 代回原式。$c(a+s)=(a+s)^{p-2}(a^p+s^p)^{p-2}$ 在零处也正确。范数一平均只保两个二项指标相等，因其差的绝对值 $<p+1$；$\binom{p-2}{j}^2=(j+1)^2$。于是
$$
     A_i(a)=\sum_{k'=1}^{p-1} (k')^2 n^{k'-1}M_{-k',i}.              \tag{NM.4}
$$
最后一项是 $n^{-1}M_{0,i}$。仍使用同一个 $\pi=\sqrt{-3}$ 和 (RA.4) 的碰撞 $n^{-1}[p/\pi]$，二者准确相加为 $-3[3]/(4n)$。所以在共同剩余域有
$$
 \boxed{\quad
 \epsilon_{0,S}\!\left\{T_0(a)
      +\sum_{k'=1}^{p-2}(k')^2n^{k'-1}\delta^{k'} b_{k'} C_{k'}
      -\frac{3}{4n}[3]\right\}
     = \frac{2e\rho v_R}{h_d j\Gamma}\mathcal C_{d,p} .\quad}          \tag{NM.5}
$$
$C_{k'}$、$\mathcal C_{d,p}$ 在这里均按同一所选 $w$ 约化。如把 $[3]$ 通过原 R1457 (ET.1) 替换，则末項也等于 $4[2]/(3n)$，若 $c_0=0$ 该項本身为零。$n=3N(u)/4$ 同 R1529 (5)，故 $4n\nu=h_w$ 在原 Frey 高连通线使用；此处不把两套高基或其 $\delta$ 同一化。取 $\log_{\zeta_p}$ 的算术幂剩余符号，(NM.5) 的右侧为 $-4ej\rho v_R f(w/\mathfrak l)S_K(\mathfrak l)/\Gamma^p$，和式的第一项 $k'=1$ 为 $8\delta q_p(2) f(w/\mathfrak l_0)S_{K_0}(\mathfrak l_0)/3$，$\mathfrak l=w|_K,\ \mathfrak l_0=w|_{K_0}$。对分裂素理想按各自虚二次基定向，(RA.4) 后的主元公式给两个射线读数；两剩余次数各自保留。

若 $\ell\equiv-1\bmod p$，原 $\ell$ 在 $K$ 惰沿 R1529 §1 的原表示比较。在 $K_0$ 亦惰：否则原 $M_d$ 的好约化 Frobenius 属于非分裂 Cartan（$p$ 在 $K_0$ 惰），而非零 $\bar G_d$ 的阶为 $p$，故 Frobenius 固定一非零向量。非分裂 Cartan 中此元只能为恒等，迫行列式 $\ell\equiv1\bmod p$，矛盾。因此 $\ell\equiv-1\bmod3$，于 $\mu_{3p}$ 的 Frobenius 是复共轭。每个 $C_{k'}$ 的偶型在此固定；在剩余域模 $p$ 次幂上 $\ell$ 次幂却为 $-1$，故各自为零。同理 $[3]=0$，$S_K,S_{K_0}$ 在有理主理想 $(\ell)$ 上皆零，得同一负一原位的 $T_0(a)=0$。若 $\ell\equiv1\bmod p$，此论只能按 (NM.5) 读实际剩余符号。三条 $A_i(a)$ 完全相同，故 $D_1(a)-D_2(a)=T_1(a)-T_2(a)$；R1531 §3 的权和恰是全部非范数角部分的差，并未因抽出两个射线而消失。$q_p(2),\rho$ 同时为零时，$k'\ge2$ 各矩与残项仍照式读取。以上未证明同一 $Z$ 必存在正一不分裂素位，亦未对 $T_0(a)$ 预设消失。
