# R1265：原全 p 标记在正一分母处的完整 cusp 相位与准确 Frobenius 筛

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

**已证明。** 对 R1263 的同一 Gaussian 有理点 $E$，原全层偶除法函数的全部二维 Kummer 标签在 $\ell\equiv1\bmod p$ 的分母位上，由同一个 $\mu_p$ 生成元位置和真实的圆单位 cusp 相位同时决定。若取 $d$ 个 R1263 已证处处非零的 $s=4u+3$ 角色，且取其已证增长窗口（亦可单独在全部 $p>37$ 取 $s=7$），则有 $3d$ 维的实际 Kummer 扩张，正一片中允许的提升比例由 (PS.7) 的有限和准确给出，至多 $(p^2-1)/(4p^{2d})$。这是对可能分母的必要条件，保留了每个相位和公共全标记。

## 1. 分母处的底域 Frobenius 与全部 Tate 行

保持 $p>37$、$p\equiv3\bmod4$ 及 R1263 的对象，特别是
$$
 D=\mathbf Q(E[p]),\qquad K=D^{\langle-I\rangle},\qquad
 K_0=\mathbf Q(\zeta_p)\subset K,\qquad e=p^2-1 .
$$
取 $\ell\equiv1\bmod p$、$v_\ell(j(E))<0$。原点取至多二次扭成为 split Tate 曲线。Tate 参数的模 $p$ 表示在惯性和 Frobenius 上均为上三角；因 $\mu_p\subset\mathbf Q_\ell$，两个对角元都为一。整个未扭 Tate 像仅可能是阶 $p$ 的 unipotent 的子群，又因原像阶素于 $p$ 且扭至多二次，故该像平凡。于是 $q_0=q^{1/p}$ 可取于 $\mathbf Q_\ell$（同一 Tate Kummer extension），所有未扭的 $p$ 点在此域有理。原 $\rho_{E,p}$ 可因反扭仍有标量 $\pm I$ 的 inertia/Frobenius；在所用 $K$ 中才得到 $\ell$ 完全分裂。未声称 $\ell$ 在 $D$ 中一定完全分裂或未分歧。

固定 $K$ 的一个 $\ell$ 位及同一原 Weil 根 $\zeta_p$ 的约化 $\bar\zeta$，在 Tate uniformization 下记 $v_0\in\mathbf F_{p^2}^\times$ 为 $P_{v_0}$ 对应 $\zeta_p$ 的位置。共同改号不影响以下任何读数。$P_{a,b}=\zeta_p^a q_0^b$，原 $H(P)=(2y+a_1x+a_3)^2$ 及权、整数 augmentation 如 R1263 (FP.1)。对 $b\ne0$，R1263 (FP.8)–(FP.9) 逐行给整数 $q_0$ 的幂次为 $p$ 倍、$\zeta_p^{\pm2a}$ 的根单位相位为一；principal unit 是 $p$ 次幂。该计算先将产品平方在全部非零向量上进行，再下传回原半向量商，避免混用每个 $b$ 的代表。与正一条件相配的 $b=0$ 行须保留。此时 $a\ne0$，$P_{a,0}=P_{a v_0}$ 且
$$
   H(P_{a,0})\bmod\ell=
       \frac{\bar\zeta^{2a}(1+\bar\zeta^a)^2}
                       {(1-\bar\zeta^a)^6}.
                                                               \tag{PS.1}
$$
因 $\ell>3$ 和 $\bar\zeta$ 有阶 $p$，此值非零。它来自 Tate 恒等分量上 $Y=t\,dx/dt=t(1+t)/(1-t)^3$ 的平方；任何共同微分尺度均由物理整数 augmentation 消去。

对 $s=4u+3$、$n_s=p-s$，在同一个全局 $F=K_0^+$ 取
$$
 C_s=\prod_{a\in\mathbf F_p^\times/\{\pm1\}}
   \left(\frac{\zeta_p^{2a}(1+\zeta_p^a)^2}{(1-\zeta_p^a)^6}\right)^{b_s(a)},
 \qquad b_s(a)\equiv a^{n_s}\pmod p .                         \tag{PS.2}
$$
括号在 $a\mapsto-a$ 下确实不变。$b_s$ 可取任意整数 lifts；因 $0<n_s<p-1$，亦可选 $\sum b_s(a)=0$。不同 lifts 只改变一个 $p$ 次幂。设 $\mathrm{res}_v$ 为 Kummer 类在该 $\ell$ 位的乘法剩余指数，即对 $p$ 倍 valuation 先除相应 uniformizer 的 $p$ 次幂，再将其约化升至 $(\ell-1)/p$，以同一 $\bar\zeta$ 记离散指数。这个指数也是在已分裂底位对对应 $p$ 次根的算术 Frobenius 读取。置 $c_s=\mathrm{res}_v C_s$，则
$$
 \boxed{\quad
 \mathrm{res}_v M_{s,\lambda}
       =\operatorname{Tr}_{\mathbf F_{p^2}/\mathbf F_p}
                              (\lambda v_0^{pn_s})\,c_s
        \quad\text{对所有 }s,\lambda .
 \quad}                                                        \tag{PS.3}
$$
事实上 $a v_0$ 上的原权为 $a^{n_s}\operatorname{Tr}(\lambda v_0^{pn_s})$，在全部非零 $a$ 上作平方产品后，两边的二倍严格相同。$p$ 为奇数，故可反除二。这里所有 $s,\lambda$ 必须用同一 $v_0$，不能逐次选择一条 cusp 线。

## 2. 这些真实常数线及其非零

写 $\pi_a=(1-\zeta_p^a)(1-\zeta_p^{-a})$，$m=(p-1)/2$，$\chi_s=\omega^{-n_s}=\omega^{s-1}$。由 $1+\zeta_p^a=(1-\zeta_p^{2a})/(1-\zeta_p^a)$，(PS.2) 的括号恰为 $-\pi_{2a}/\pi_a^4$；$-1$ 本身是 $p$ 次幂。因此在 $F^\times/F^{\times p}$ 有
$$
             [C_s]=m(2^{s-1}-4)\,e_{\chi_s}[\pi_1].           \tag{PS.4}
$$
此式由真实圆分自同构的下标 $a\mapsto 2a$ 得出。非平凡 $\chi_s$ 使 $\pi_1$ 处的唯一 $p$ 位 valuation 在投影后消失。

若 $g$ 是 R1069 使用的奇生成元，真实实圆单位 $\eta_g$ 满足 $\eta_g^2=\pi_g/\pi_1$。故
$$
   2e_{\chi_s}[\eta_g]=(\chi_s(g)-1)e_{\chi_s}[\pi_1].
$$
$0<s-1<p-1$ 且 $\chi_s$ 非平凡，右侧系数为单位。R1069 的局部圆单位展开给 $B_{s-1}$ 为 $p$ 单位时，左侧非零。这条圆单位结论在全部非平凡偶角色上用其实际有限展开，不要求 $\chi_s$ 刚好在 R1062 的 $W_{\rm good}$ 出现。

对 R1263 §4 的增长窗口，$j=s-1=4u+2$，$p>(10(u+1)+1)!$。von Staudt–Clausen 使 $\operatorname{den}B_j$ 整除 $(j+1)!$；Euler 的偶 zeta 公式给 $0<|B_j|\le j!$。于是
$$
         0<|\operatorname{num} B_j|
              \le j!(j+1)!\le(2j+1)!<p .
$$
同时 $0<2^{s-1}-4<p$，故 (PS.4) 确实非零。单独取 $s=7$ 时 $B_6=1/42$ 与 $2^6-4=60$ 对所有 $p>37$ 均为单位。$[K:F]$ 与 $p$ 互素，由 restriction–norm，(PS.4) 的这些非零类到 $K$ 后仍非零。各 $\chi_s$ 不同，给出线性独立的全局常数线。

## 3. 同一扩张中的准确计数

对选定的 $s$ 令 $\mathcal W_s=\langle[M_{s,\lambda}]\rangle$ 为 R1263 的实际二维不可约模，$\mathcal C_s=\mathbf F_p[C_s]$ 表示 (PS.4) 的一维张成空间。因 $p\nmid|\operatorname{Gal}(K/\mathbf Q)|$，且 $\mathcal W_s$ 在非分裂 Cartan 下已是二维不可约，投影到所有经 determinant 分解的一维模都为零。不同 $\mathcal W_s$ 的特征对亦互异。由此
$$
      \mathcal R'=\bigoplus_s(\mathcal W_s\oplus\mathcal C_s)
          \ \subset K^\times/K^{\times p},\qquad
       \dim\mathcal R'=3d .                                   \tag{PS.5}
$$
这里 $\mathbf F_p[C_s]$ 只是类张成的一条线，不是取该元素的代数。取 $\mathcal E'=K((\mathcal R')^{1/p})$，稳定性给 $\mathcal E'/\mathbf Q$ 正规，核为 $\operatorname{Hom}(\mathcal R',\mu_p)$。潜在分母位在此扩张未分歧：$C_s$ 是当地单位，(PS.1)–(PS.3) 与 (FP.8) 给 $M_{s,\lambda}$ 估值被 $p$ 整除，$\ell\ne p$。因此可合法在 $K$ 的恒等 Frobenius 片数提升。

给定任意 $c=(c_s)\in\mathbf F_p^d$，剩下的是 $\bigoplus_s\mathcal W_s$ 上的 $p^{2d}$ 个自由离散指数。因迹配对非退化，(PS.3) 允许的向量由 $(c_s v_0^{pn_s})_s$ 唯一编码。$v_0$ 遍历 $\mathbf F_{p^2}^\times/\{\pm1\}$ 即全几何 cusp 的本原 $\mu_p$ 生成元位置；任一非零位置均能在同一 Weil 根下补全为 symplectic basis。对 $I=\{s:c_s\ne0\}$，其不同向量的个数准确为
$$
 L(I)=
 \begin{cases}
 1,&I=\varnothing,\\
 e/\gcd(e,\{n_s:s\in I\}),&I\ne\varnothing .
 \end{cases}                                                   \tag{PS.6}
$$
因为两个位置的各非零坐标相同当且仅当它们之比的全部 $n_s$ 次幂均一，$p$ 次幂在 $\mathbf F_{p^2}^\times$ 为自同构。所有 $n_s$ 偶使取 $\pm$ 商不再另除二。对本组 $s=4u+3$ 有 $4\mid n_s$，故 $L(I)\le e/4$。这是满足公共 cusp 方程的向量数，不声称这些向量均由全局有理点的分母实现。

底域恒等 Frobenius 有 $p^{3d}$ 个提升，(PS.5) 使各 $c_s$ 独立取任意值。故满足这组真正必要方程的准确比例为
$$
 \boxed{\qquad
  \frac{1+\displaystyle\sum_{\emptyset\ne I\subseteq\{s\}}
       (p-1)^{|I|}\,e/\gcd(e,\{n_s:s\in I\})}{p^{3d}}
  \ \le\ \frac{p^2-1}{4p^{2d}} .
 \qquad}                                                       \tag{PS.7}
$$
条件在共轭下稳定。具体地，同时换 Cartan 标记、Weil 根或分裂底位，(PS.1)–(PS.3) 中的 $v_0$、$\bar\zeta$、根单位指数和全部权一同搬运；等价地，用代数式 $[M_{s,\lambda}]|_{\rm cusp}=\operatorname{Tr}(\lambda v_0^{pn_s})[C_s]$ 及所有 $v_0$ 的全体轨道即可见稳定。更显式地，若标记变换为 $v\mapsto b v^{p^t}$、行列式为 $d_0$，取固定原根时新的位置是 $b v_0^{p^t}/d_0$，因之前的生成元被送至根的 $d_0$ 次幂。共轭将 $c_s$ 变为 $d_0^{n_s+1}c_s$，故向量 $c_s v_0^{pn_s}$ 变为 $d_0 b^{pn_s}(c_s v_0^{pn_s})^{p^t}$，恰是二元对偶及根单位共同的变换。因此 Chebotarev 给同一相对自然密度。

对所有 $p>37$ 单取 $s=7$，(PS.7) 化为 $[1+(p-1)(p^2-1)/\gcd(48,p-7)]/p^3$，因 $\gcd(p^2-1,p-7)=\gcd(48,p-7)$。一般取 R1263 的 $d=\Omega(\log p/\log\log p)$，与负一分支共同限制全部可能的非整 $j$ 分母 Frobenius。仍需区别两个底片：正一是 $K$ 的恒等片，负一是 R1263 的反射片。这是对随 $E$ 变化的实际扩张的必要筛，有限个真实分母素数可以落在稀疏集合中；这里未取得导子无关排除，亦未处理整 $j$ 的原有理点。

来源为 [R1069](R1069-all-prime-good-cuspidal-characters-and-unique-global-labels.md)、[R1115](R1115-original-cuspidal-nonintegral-j-branches-and-denominator-Frobenius.md)、[R1263](R1263-original-full-p-marked-Kummer-packet-and-all-minus-one-denominators.md)。全篇为纸面证明，无数学程序执行。
