# R1824：全部异常指数的 Hilbert 类域真 CM 椭圆参考与分辨素位

**状态：已证明下述带明示前提的结论；Serre 一致性主目标仍开放。**

日期 2026-12-04。设 $E/\mathbf Q$ 非 CM，$p>37$ 真异常，$K$ 是实际非分裂 Cartan 商域，$d_K<0$ 基本判别式、$D=|d_K|$、$H$ 是 $K$ 的 Hilbert 类域。$p$ 在 $K$ 惰性，$H/K$ 在有限处未分歧。记 $g=\gcd(12,p+1)$、$w_K=|\mathcal O_K^\times|$。$w_K\mid g$，因为 $\mathcal O_K^\times$ 的阶为 $2,4,6$，且 $p>37$ 惰性使它忠实嵌入模 $p$ 的范数一群。本文不要求 $j(E)$ 整。

## 1. 一条在 p 之前可选择、在二以外好的曲线

对每个虚二次域 $K$，可预先选定一条 $B_K/H$，其几何端同态环为 $\mathcal O_K$、全部端同态在 $H$ 定义，并且它在二以外处处好约化。

当 $\mathcal O_K^\times=\{\pm1\}$，选择奇素数 $r\equiv3\pmod4$ 在 $K$ 分裂，且 $r\nmid D$；$K\ne\mathbf Q(i)$，故对两个不同二次域的合成用 Chebotarev 即可。固定一个 $\mathfrak r\mid r$，以 $\epsilon$ 为 $(\mathcal O_K/\mathfrak r)^\times=\mathbf F_r^\times$ 的二次特征。$\epsilon(-1)=-1$，故 $\psi_0((\alpha))=\epsilon(\alpha)\alpha$ 良定义在素于 $\mathfrak r$ 的主理想上。用普通类群循环分解，对生成元的主理想幂的已知值开对应的代数根，延拓为类型 $(1,0)$、导子 $\mathfrak r$ 的 Hecke 特征；参见[前稿 §5 的完整幂关系构造](R1818-original-linear-ray-class-marking-and-prescribed-dyadic-CM-reference.md)。该特征只有 $\mathfrak r$ 处有限分歧，此处惯性恰为二次。

对 $H$ 的理想 $\mathfrak a$，$N_{H/K}\mathfrak a$ 在 $K$ 为主理想：对素理想，其下方 $K$ 素理想的剩余度正是其普通理想类阶（$H/K$ 的 Artin 互反）；乘法给一般结论。于是 $\psi_0\circ N_{H/K}$ 在允许运算的全部理想上取值于 $K$，且其类型为 $N_{H/K}$。Yang Proposition 2.2 的证明及所引 CM 对应给 $H$ 上的 CM 椭圆曲线 $B_0$，其 Hecke 特征就是 $\psi_0\circ N_{H/K}$。也可直接用 Yang Theorem 3.5(1) 的二次有限因子情形；$D>4$、$\epsilon(-1)=-1$ 满足原题设。[Yang，§§2–3](https://people.math.wisc.edu/~tonghaiyang/HKCM.pdf)

$H/K$ 在 $\mathfrak r$ 未分歧，所以每个 $\mathfrak R\mid\mathfrak r$ 的惯性仍为原来的非平凡二次标量（局部范数在未分歧扩张的单位剩余群上满射）。在所有其它有限处取不同于剩余特征的 Tate 模，两个 Hecke 线均未分歧，故 $B_0$ 在这些处好。Hilbert 主理想定理给 $\mathfrak r\mathcal O_H=(\beta)$；这一步是从 $K$ 向 $H$ 的理想延拓，与上一段从 $H$ 到 $K$ 的范数方向不同。各 $\mathfrak R$ 上 $v_{\mathfrak R}(\beta)=1$，且别的奇处赋值零。对 $B_0$ 作 $\beta$ 的二次扭恰好消掉这些奇处的惯性，不引入其它奇处分歧。[Milne，Class Field Theory，V §3，Principal Ideal Theorem](https://www.jmilne.org/math/CourseNotes/CFTc.pdf)

对所得 $H$ 等源类可选满序模型。若原序为 $\mathcal O_f=\mathbf Z+f\mathcal O_K$，所有端同态在 $H$ 定义，因为 $H\supset K$，而特征零中端同态作用在不变微分上的 $K$ 标量忠实表示使 Galois 作用平凡。在 $B_0[f]$ 上取各 $a\in f\mathcal O_K$ 的像生成的子群，它在 $H$ 有理；在复格子模型 $\mathbf C/\Lambda$ 上为 $\mathcal O_K\Lambda/\Lambda$。取商得到格子 $\mathcal O_K\Lambda$，其乘子环恰为 $\mathcal O_K$。这个操作同样适用于已作二次扭的模型。同源不改变所述好约化性质。参考参数、扭和等源模型均可只依赖 $K$。

两个特殊域有明确模型。$K=\mathbf Q(i)$ 取 $y^2=x^3-x$，$\Delta=64$。$K=\mathbf Q(\sqrt{-3})$ 令 $\pi=\sqrt{-3}$，取
$$
                  y^2=x^3+\pi x^2-x.
$$
对 $y^2=x^3+a x^2+b x$ 有 $c_4=16(a^2-3b)$、$\Delta=16b^2(a^2-4b)$，故这里 $c_4=0,\Delta=16$。两曲线分别有 $j=1728,0$ 及满序 CM，二外均好，且 $H=K$。

## 2. 全部 p 的有界剩余差特征

令 $\lambda:G_K\to\mathbf F_{p^2}^\times$ 为 $E[p]$ 的实际 Cartan 线。固定 $K$ 的嵌入取向使 [R21 定理 A](R21-twelfth-power-signature-and-cm-twists.md) 在 $p$ 的十二次幂惯性为 $\omega_2^{12}$。R21 的完整假设包括真正规化子、$E$ 在取得超奇异好约化的局部扩张上有 $e\le6<p-1$；有限平坦端同态延拓及一维余切模排除混合权。全部 $p$ 外惯性在十二次幂下平凡。这正是 [R63 §2](R63-all-prime-classes-and-quotient-discriminant-growth.md) 对 $K$ 的素于 $p$ 的主理想给出
$$
                    \lambda^{12}((\alpha))=(\alpha\bmod p)^{12}.
                                                               \tag{1}
$$
换 Frobenius 取向时两边须同换。下文沿算术 Artin 取向。

$B_K$ 的 CM Hecke 角色写为 $\psi_B$，选与既定 $K$ 取向相同的一支。对所有素于其导子的 $H$ 分式理想 $\mathfrak a$ 有
$$
           \psi_B(\mathfrak a)\in K^\times,\qquad
           (\psi_B(\mathfrak a))=N_{H/K}\mathfrak a.       \tag{2}
$$
上节的普通域构造直接给出 (2)：在任何继续避开 $r$ 的理想上 $\psi_0$ 在主生成元取 $\pm\alpha$，二次扭只乘单位。一般也可由 CM 主定理的具体类型得出：$B_K$ 具有 $H$ 上的全部 $\mathcal O_K$-CM，故其角色取值在 $K$，在主理想 $(x)$ 上等于 $N_{H/K}(x)$ 乘有限阶单位。对理想类阶 $n$ 写 $\mathfrak a^n=(x)$，取理想后比较 $n$ 次幂即得 (2)。对两个特殊模型，用同一标准 CM 特征描述且 $H=K$ 即可。因 $\mathcal O_K\otimes\mathbf Z_p$ 为未分歧二次 DVR，满序使 $T_pB_K$ 成为其秩一格；所以 $B_K[p]$ 的真实两条系数线为 $\bar\psi_B,\bar\psi_B^p$。这是剩余表示本身。

取素于二、$p$ 和有限辅助集合的 $\mathfrak a$，并写 $N\mathfrak a=(\alpha)$。由 (2)，$\psi_B(\mathfrak a)/\alpha\in\mathcal O_K^\times$，其十二次幂为一。类域互反的范数相容性与 (1) 给
$$
             (\lambda|_{G_H})^{12}=\bar\psi_B^{12}.
$$
先在上述理想的 Frobenius 上比对，再用 Chebotarev 得整个群的等式。两线的 $p+1$ 次幂均为同一模 $p$ 圆分行列式，故
$$
              \lambda|_{G_H}=\bar\psi_B\,\zeta,\qquad
              \zeta^{g}=1.                                 \tag{3}
$$
$\zeta$ 是 $G_H$ 的一个真正有限循环特征；没有断言它的导子仅在二，导子也可以依 $(E,p)$ 变化。

令 $L/H$ 为其核的域，则 $[L:H]\mid g\le12$ 且
$$
                        E[p]|_{G_L}\simeq B_K[p].           \tag{4}
$$
一条有向线相同，另一条为 $p$ 次方，故两条二维 $\mathbf F_p$ 线性表示确实同构。还能少扩一次：令 $L_0/H$ 为 $\ker\zeta^{w_K}$ 的域，则 $[L_0:H]\mid g/w_K\le6$。在 $G_{L_0}$ 上，$\zeta$ 的值属于 $\mathcal O_K^\times$ 的忠实模 $p$ 像。全部 CM 单位在 $H$ 定义，故这个字符（按扭曲约定取它或逆）给 $B_K$ 的真正几何扭 $B'_K/L_0$，并有 $E[p]|_{G_{L_0}}\simeq B'_K[p]$。固定的二外好曲线是 $B_K$，新扭 $B'_K$ 的坏处可变化。$m=1$ 时先前的剩余理论还有更具体的有理扭与 $\sqrt{d_K}$ 扭；(3) 本身不指定这些扭。

## 3. 整数迹能分辨两曲线的地方

在 (4) 的共同好素位 $v\nmid p$ 上，两条整数 Frobenius 迹模 $p$ 相同。若 $Nv<p^2/16$，两条 Hasse 区间长度差严格小于 $p$，于是迹相等。非 CM 曲线不能与 CM 曲线几何同源；Faltings 的同源定理及 Chebotarev 因而保证存在共同好素位使迹不同。但这里没有已证的、独立于 $D$ 的首个不同迹素位上界。

还有两个对选取这种素位的无条件限制。

* 设 $v$ 在某个在 $K$ 分裂的有理素数 $q$ 上方，$\mathfrak q\mid q$。$H/K$ 在 $\mathfrak q$ 的剩余度 $f$ 是 $[\mathfrak q]$ 的理想类阶。写 $\mathfrak q^f=(\alpha)$；此为处理全部 $f$ 的整数生成元，且 $\alpha$ 非实，因为其理想只含 $q$ 上方的一支。二次数域标准整数基给任一非实 $\alpha\in\mathcal O_K$ 的 $|\operatorname{Im}\alpha|\ge\sqrt D/2$。因此
$$
                  Nv\ge q^f=|\alpha|^2\ge D/4.             \tag{5}
$$
$L/H$ 的进一步扩张只能增加素位范数。这些正是二外 CM 曲线普通约化的有理分裂素数。所以要仅用此类素位完成独立于 $D$ 的分辨，需要额外的判别式控制。

* 若 $q\ne2,p$ 在 $K$ 惰性，$E/\mathbf Q$ 在 $q$ 好且 $2\sqrt q<p$，则实际正规化子外陪集的迹为零给 $a_q(E)=0$。对 $v\mid q$ 在 $L$ 的剩余度 $f=[k_v:\mathbf F_q]$ 必为偶数，故 $E$ 在 $v$ 的两个 Frobenius 根都等于 $(-q)^{f/2}$。$B_K$ 在 $q$ 好。其 $L$ 上 Frobenius 的一个根由 (2) 生成 $(q)^{f/2}$，所以等于 $u q^{f/2}$，其中 $u\in\mathcal O_K^\times$。由 (4) 及 $p\ne q$，在同一剩余嵌入上 $u\equiv(-1)^{f/2}\bmod p$，而 $p>37$ 在有限单位群上忠实，故二者在特征零相等。这样的 $v$ 即使范数已大于 $p^2/16$，也不能分辨两条曲线。此说法保留 $E$ 原本于 $q$ 好的假设。

对于整 $j$，(4) 还给 $E_L$ 在二、$p$ 以外好：特征零惯性有限，模 $p$ 约化在它上面忠实，而 $B_K$ 在这些处已好。这里无法对剩余特征 $p$ 本身套用异特征 Tate 模判据。对非整 $j$，乘法约化可能留下，(4) 仍是完整的剩余比较。$[H:\mathbf Q]=2h_K$ 可随 $K$ 增长，因此有界的相对循环扩张次数未给有界的绝对基域次数。

## 4. 与早先条目的关系

[R21 定理 B](R21-twelfth-power-signature-and-cm-twists.md) 在 $h_K=1$ 且有给定有理 CM 参考时比较 $K$ 上角色；[R63 §2](R63-all-prime-classes-and-quotient-discriminant-growth.md) 给全部 $K$ 的十二次主理想式；[R58](R58-ring-class-splitting-and-small-split-primes.md) 的 Hilbert 类域用于阶 $p+1$ 的射影环类分裂。其余已检出的 Hilbert 类域条目使用固定 $-3$ 等域的椭圆单位或固定 Heegner 点。这里对全部 $p$、全部 $K$ 把主理想式拉回到一条预先选定的真实椭圆曲线，确定需要消去的差字符阶，并给 (5) 的定量限制。尚无覆盖改变 $K$ 后全部原曲线的绝对上界，也未构造异常曲线族。
