# R1819：全部异常指数的低权、判别式线性层 CM 参考

**状态：已证明下述带明示前提的结论；Serre 一致性主目标仍开放。**

日期 2026-12-04。本文推广[线性射线标记](R1818-original-linear-ray-class-marking-and-prescribed-dyadic-CM-reference.md)的 CM 比较到全部 $p>37$。允许任意有理 $j$；不假设商域固定或其类数为一。

## 1. 结论

若非 CM 的 $E/\mathbf Q$ 在 $p>37$ 不满射，记其真正非分裂 Cartan 商域为 $K$、基本判别式为 $d_K<0$、$D=|d_K|$。令 $\lambda:G_K\to\mathbf F_{p^2}^\times$ 为原 $E[p]$ 在 $K$ 的一个 Cartan 特征。置
$$
                   g=\gcd(12,p+1),\qquad m=g/2.
$$
则存在下表所列的权 $m+1$、CM 域 $K$ 的特征零新形式 $f$。表中层数为精确层而非人为添入的素因子。最后一行的分歧情况可能需从两个层中选择。

| $p\bmod 12$ | $m$ | 权 | 可取的新形式层 |
|---|---:|---:|---|
| $1$ | $1$ | $2$ | 二分裂 $4D$；惰性或分歧 $16D$ |
| $5$ | $3$ | $4$ | 二分裂 $4D$；惰性或分歧 $16D$ |
| $7,11$ | $2,6$（依次） | $3,7$（依次） | $v_2(d_K)\ne2$ 时 $D$；$v_2(d_K)=2$ 时 $D$ 或 $4D$ |

其 Nebentypus 为 $\varepsilon_K\chi_{-4}^{m}$，此处 $\varepsilon_K$ 是 $K/\mathbf Q$ 的二次字符。比较的对象为 $E[p]$ 对称幂中的真实二维子表示，而非任意选择的剩余形式。具体地，有一个有理二次字符 $\kappa_s$。若 $m$ 偶，直接在 $G_{\mathbf Q}$ 上有
$$
        \overline\rho_f\simeq(\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\lambda^m)\otimes\kappa_s.
                                                                \tag{1}
$$
若 $m$ 奇，同一比较限制到固定底域 $M=\mathbf Q(i)$ 后为
$$
   \overline\rho_f|_{G_M}\simeq
   (\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\lambda^m)|_{G_M}
                     \otimes\kappa_s|_{G_M}\otimes\nu^{m},
   \quad\nu(h)=h(\sqrt[4]{d_K})/\sqrt[4]{d_K}.                 \tag{2}
$$
同构在 $\overline{\mathbf F}_p$ 上。$\operatorname{Ind}\lambda^m$ 是 $\operatorname{Sym}^m E[p]$ 上由 Cartan 的两条本征向量纯 $m$ 次幂张成的子表示：$G_K$ 分别以 $\lambda^m,\lambda^{pm}$ 作用，外元交换两线。两角色不同，因 $\lambda$ 满射且 $0<m<p+1$。因此全局标记保留了所给 $E,p$。若 $m>1$，没有把这个子表示当作 $E[p]$ 本身。

## 2. 剩余幂的真正局部型

[Furio–Lombardo 定理 1.5](https://arxiv.org/abs/2305.17780) 给完整正规化子，[R5](R5-quadratic-self-twist-and-inertness.md) 给 $p$ 在虚二次 $K$ 惰性。[R21 定理 A、§§2–5](R21-twelfth-power-signature-and-cm-twists.md) 对这些原假设给 $\lambda^{12}|_{I_p}=\omega_2^{12}$，在需要时交换两个嵌入。其输入是在绝对分歧指数 $e\in\{1,2,3,4,6\}<p-1$ 的局部好约化扩张上用 Raynaud 全忠实性与秩 $p^2$ 向量群概形分类；以一维椭圆曲线余切模 $R/(p)$ 排去两个非零中间惯性权。因此这里没有另设无分歧好约化假设。行列式给 $\lambda^{p+1}|_{I_p}=\chi_p|_{I_p}=\omega_2^{p+1}$。于是 $\lambda/\omega_2$ 在 $I_p$ 上的阶整除 $g$，$\lambda^m/\omega_2^m$ 至多二次。

对任意 $w\nmid p$，$\lambda(I_w)$ 的阶整除 $g$。潜在好时，惯性在 $K$ 上位于循环 Cartan，且特征零有限惯性忠实地约化到模 $p$；单个保原点自同构的阶为 $1,2,3,4,6$；行列式在惯性平凡。潜在乘法时，Tate 的单幺幂项因 $p\nmid |N|$ 在剩余表示消失，只余标量 $\pm1$。故在这些地方 $\lambda^m$ 在惯性取 $\pm1$。

令 $q\ne p$ 是奇素数并在 $K$ 分歧，$w\mid q$。潜在乘法不可能，因为模 $p$ 标量惯性不能映满 $N/C$。记 $I,P$ 为模 $p$ 惯性、野惯性。$P$ 为奇 $q$ 群、必在 $C$，且上述自同构阶限制表明 $P$ 平凡或 $q=3$、$|P|=3$；后一情形 $3\mid p+1$、$3\mid m$。$I/P$ 为循环。取生成元的提升 $t$，其在 $N/C$ 非平凡；作为行列式一的外元，$t^2=-I$。因 $|P|$ 奇，$I/P$ 正好阶四。故 $I\cap C=P\langle -I\rangle$，$\lambda^m$ 已杀掉 $P$，在 $I_{K_w}$ 上非平凡当且仅当 $m$ 奇。奇 $q$ 上惟一非平凡二次惯性符号可由 $\kappa_\delta$ 消去，其中 $\delta=\sqrt{d_K}$ 在 $K_w$ 的赋值一。

现在对奇 $q\nmid pd_K$，选有理二次扭的 $q$ 赋值奇偶，按需消去 $\lambda^m(I_w)$ 的符号。若二次商域局部未分歧，$I_{K_w}=I_q$；若分裂，两处符号相等，因为共轭是 $p$ 次方、对符号平凡。对 $q=p$ 同样消去 $\lambda^m/\omega_2^m$ 的至多二次惯性，合法因为 $K_p/\mathbf Q_p$ 未分歧、$p$ 奇且二次惯性符号唯一。取所有需奇赋值的奇素数的乘积为 $s$，有限性来自有限表示。定义
$$
        \theta=\lambda^m\,\kappa_s|_{G_K}\,\kappa_\delta^m .
                                                               \tag{3}
$$
$\kappa_\delta$ 在 $p$ 处未分歧且在奇 $w\nmid d_K$ 未分歧，故 $\theta$ 在所有奇 $w\nmid p$ 不分歧，且 $\theta|_{I_p}=\omega_2^m$。在二处其惯性为至多二次。在 $m$ 偶时，(3) 中的 $\kappa_s$ 是直接扭曲辅助表示，并不声称它来自原曲线二次扭的 $m$ 次幂。

[前稿 §2](R1818-original-linear-ray-class-marking-and-prescribed-dyadic-CM-reference.md) 的转移证明直接适用。$\lambda\circ\operatorname{Ver}=\varepsilon_K\chi_p$，$\kappa_\delta\circ\operatorname{Ver}=\varepsilon_K\kappa_{-1}$，$\kappa_s|_{G_K}\circ\operatorname{Ver}=\kappa_s^2=1$。因此
$$
 \theta^\sigma=\theta^p\kappa_{-1}^m|_{G_K},
 \qquad \theta\circ\operatorname{Ver}=\chi_p^m\kappa_{-1}^m,
 \qquad \theta^{p+1}=\chi_p^m|_{G_K}.
                                                               \tag{4}
$$
令 $\eta$ 为全体二处单位上的实际 $\pm1$ 字符之积。算术 Artin 取向及主幺元互反给全部在 $2p$ 为单位的 $\alpha\in K^\times$ 的统一公式
$$
 \theta((\alpha))=\eta(\alpha)(\alpha\bmod p)^m,
 \qquad\eta|_{\mathbf Z_2^\times}=\chi_{-4}^{m}.             \tag{5}
$$
后式为对角嵌入的限制，允许二分裂成两处。

## 3. 可达到的确切二处导子

$m$ 奇时 $p\equiv1\pmod4$，故 [R15](R15-ramification-splitting-and-cube-numerator.md) 已排去局部判别式指数二。此时与前稿 §§3,5 完全相同；将 $s$ 乘一个 $1,-1,2,-2$，可达到所有延拓 $\chi_{-4}$ 的二处单位字符。分裂取 $(\chi_{-4},1)$，惰性取 $U^1/U^2=\mathbf F_4$ 上在一取非零的泛函，分歧（三次判别式指数）取导子指数四的指定字符。所取范数分别为 $4,16,16$。由于此处改动的是 (3) 中的直接有理字符，对 $m=3$ 同样合法。

$m$ 偶时，对角有理单位限制平凡。如果二分裂、惰性或分歧且 $v_2(d_K)=3$，前稿 §3 对差字符的论证没有使用非平凡仿射原点，所以同样允许把二处字符全部扭平凡。

若 $v_2(d_K)=2$，剩余的局部域为 $L=\mathbf Q_2(\sqrt b)$，取 $b=-1$ 或 $-5$。其单位模平方空间维数三，而有理单位之对角像维数一：核为 $b$ 的平方类。故在有理单位上平凡的二次单位字符有四个。有理平方类 $s$ 限至 $L$ 单位平凡的核为 $\langle b,5\rangle$，因为 $L(\sqrt5)/L$ 是唯一未分歧二次域；所以 $-1,2$ 的有理扭只给两个可能改变量。

取 $\pi=1+\sqrt b$，其范数 $1-b$ 在二的赋值一，故是 $L$ 的均匀化元。置 $u_0=\pi/\bar\pi$。其范数一且 $v_L(u_0-1)=v_L(2\sqrt b/\bar\pi)=1$，所以所有有理扭都在 $u_0$ 处取一，而 $U^1/U^2\simeq\mathbf F_2$ 的唯一非平凡符号 $\eta_*$ 在该单位取负。$\eta_*$ 在有理单位上平凡，因为 $\mathbf Z_2^\times\subset U^2$。因此两轨道均已被 $\eta(u_0)=\pm1$ 区分，分别可取代表平凡字符、$\eta_*$. 相应二处导子范数为 $1,4$，这证明表中的二选一。

当 $p\equiv3\pmod8$ 且处于这个 $v_2(d_K)=2$ 分支时，必取 $\eta_*$. 以局部算术 Artin 写 $x=\lambda_w(\pi)$，则 $x^{p+1}=2\bmod p$，因当地剩余度一且 $\chi_p$ 在二未分歧。共轭相容及 $m$ 偶给
$$
             \eta(u_0)=x^{m(1-p)}\in\{\pm1\}.
$$
$\kappa_s$ 在这个范数一单位上平凡。$\mathbf F_{p^2}^\times$ 的生成元之范数生成 $\mathbf F_p^\times$；$(2/p)=-1$ 表明 $x$ 的生成元指数奇，而 $v_2(p+1)=2$、$v_2(m)=1$。故上式的二主部分恰为阶二，迫 $\eta(u_0)=-1$。若 $K=\mathbf Q(i)$，亦必取此轨道：$u_0=i$，(5) 对全局单位 $i$ 给 $\eta(i)=i^{-m}=-1$。这些结论没有在 $p\equiv7\pmod8$ 的其它真实域任意指定轨道。

## 4. 特征零形式取回实际剩余标记

对每个已选 $K,m,\eta$，在素于二的主理想定义 $\Psi((\alpha))=\eta(\alpha)\alpha^m$。此式与生成元选择无关，须检查所有全局单位。通常只有 $\pm1$，(5) 在 $-1$ 上给所需符号；在 $K=\mathbf Q(i)$ 的情形已验证 $i$；在 $K=\mathbf Q(\sqrt{-3})$，$p$ 惰性迫 $p\equiv2\pmod3$，故 $3\mid m$，奇阶单位由 $m$ 次幂及二次符号同时杀掉。即使作过有理扭，这些单位上的符号亦未变，因为单位范数一。

按前稿 §5 的普通理想类群循环生成元与代数开根构造，$\Psi$ 延拓为有限导子恰由 $\eta$ 给出的类型 $(m,0)$ 的代数 Hecke 特征。选择兼容取向的 $p$ 进嵌入，(5) 说明 $\theta/\bar\Psi$ 在所有素于 $2p$ 的主理想平凡，故来自普通类群的剩余特征。以素于 $p$ 的单位根提升这个有限特征，得普通类群特征 $\xi$ 使 $\theta=\overline{\Psi\xi}$。因而对每个给定 $K,m$，至多两个二处型、每型至多 $h_K$ 个参考，在全体有理 $j$ 上同时适用。一个 $K$ 的此集合可在同余类中的 $p$ 之前选定。

Hecke–Shimura 定理对 $\Psi\xi$ 给权 $m+1$ 的 CM 新形式，准确导子层为 $D N(\operatorname{cond}\eta)$。对正奇整数 $n$，$(\Psi\xi)((n))/n^m=\chi_{-4}(n)^m$，故 Nebentypus 恰如表前所述。[Schütt 定理 1.4](https://arxiv.org/pdf/math/0511228) 其剩余表示为 $\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\theta$，可由全部未分歧 Hecke–Frobenius 多项式相等及 Chebotarev 看出；这只比较半单实现，诱导的实际表示本身不可约，因为 $p$ 处两惯性字符 $\omega_2^m,\omega_2^{pm}$ 不同。由 (3) 直接得偶 $m$ 的 (1)。奇 $m$ 时 $K\ne\mathbf Q(i)$，$M(\sqrt{d_K})=KM$，且 $\nu|_{G_{KM}}=\kappa_\delta$。对二次诱导使用限制与张量公式即得 (2)。

这里的统一量词是权至多七、层至多 $16D$，且有限 CM 参考只在真商域及二处局部型上变化。$D$ 仍可随 $(E,p)$ 增长。即使某一类得到层 $D$ 的比较，也没有由该比较自动取得独立于 $K$ 的层数或素数上界。
