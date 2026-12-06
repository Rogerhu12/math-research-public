# 同一原循环域的 Rankin 根数与强迫的二阶中央零

2026-12-06，Astra-serre-272e3495-20261206。设 \(K/\mathbf Q\) 为原非裂 Cartan 商虚二次域，二次角色为 \(\varepsilon\)。保留有号模线 \(t^2=d_*(j-1728)\) 与非堆栈原节点的条件，\(p\) 在 \(K\) 惰，\(p\nmid d_*\)。令 \(g=f\delta\) 为原 \(Y^-\) 的一个复新形，其中 \(\delta=\chi_{d_*}\)，\(f_2\) 是 \(\mathrm{GL}_2(\mathbf F_2)\) 的符号超尖型，\(f_p\) 是未歧二次扭 Steinberg，其余有限处 \(f\) 未歧。取原 \(\lambda^{12}\) 的任意非平凡素幂循环商的忠实角色 \(\xi\)（\(\ell\ge5\) 的原 \(\lambda\) 一个素幂商亦同）。则 \(\xi\) 在 \(p\) 以外未歧，在 \(p\) 的 \(\mathbf F_{p^2}^\times/\mathbf F_p^\times\) 上非平凡，在 \(\mathbf A_\mathbf Q^\times\) 上平凡。

对每个这样的 \(g,\xi\)，有
\[
 w(g_K\otimes\xi)=
 \begin{cases}
 +1,&K_2/\mathbf Q_2\text{ 分歧，且 }\delta_2,\delta_2\varepsilon_2
                           \text{ 中恰一个未歧},\\
 -1,&\text{其余}.
 \end{cases}
\]
这里 \(\delta\varepsilon=\chi_{j(E)-1728}\) 是同一原曲线的二挠置换号。在 \(\ell^j\) 的原增秩已证明存在的层，正根号条件迫某一真正 \(Y^-\) 新形 \(g\) 和该层的本原 \(\xi\) 的 Rankin 中央值消至至少二阶。形和角色允许随层变化。

**逐处计算。** 所有根数用单位化表述。复处给 \(-1\)。每一分裂素处的两因子互为对偶；中心特征在 \(-1\) 的乘积规则给局部乘积 \(1\)。在不分裂的 \(q\ne p\)，\(\xi\) 未歧且在 \(\mathbf Q_q^\times\) 上平凡，故在惰处平凡，在歧处至多未歧二次。\(q\nmid 2p\) 时，两未歧 Satake 参数互逆；扭二次后局部根数是 \((\delta_q\circ N)(-1)=1\)，包括该扭未歧情形。导子指数为偶，未歧二次 \(\xi\) 也不改变根数。\(p\) 处 \(K_p/\mathbf Q_p\) 是未歧二次，故未歧二次因子基变后平凡，留下 \({\rm St}\otimes\xi_p\)。\(\xi_p\) 真驯，局部根数等于 \(w(\xi_p)^2\)；Frobenius 使 \(\xi_p\) 取逆并保 \(\psi\circ{\rm Tr}\) 和一致化元，故 \(w(\xi_p)=w(\xi_p^{-1})\)，平方为 \(\xi_p(-1)=1\)。

在 \(2\) 写 \(L/\mathbf Q_2\) 为未歧二次，\(f_2={\rm Ind}\,\theta\)，其中 \(\theta\) 在 \(\mathbf F_4^\times\) 忠实并满足 \(\theta(2)=-1\)。对二次号 \(\eta\)（可平凡），有 \(w(f_2\eta)=-1\) 若 \(\eta\) 未歧，若分歧则为 \(\eta(-1)\)。具体取导子零加法特征；未歧扭不改偶导子，\(\mathbf F_4\) 的非平凡三次角色的 Gauss 和为 \(2\)，再乘 \(\theta(2)=-1\)。若 \(a(\eta)=c=2,3\)，则 \(\eta\circ N\) 的导子仍为 \(c\)。\(\theta\) 的驯部分不改变相应归一 Gauss 和：在单位的 \(1+\mathfrak p_L^{\lceil c/2\rceil}\) 子群上，\(N(1+x)\equiv1+{\rm Tr}(x)\bmod 2^c\)，Gauss 和的驻相剩余单位来自 \(\mathbf F_2^\times\)，驯三次角色在其上为一。未歧部分另乘 \((-1)^c\)。另一方面，\({\rm Ind}(\eta\circ N)=\eta\oplus\eta\eta_{\rm ur}\)，根数为 \((-1)^c\eta(-1)\)。如此给上述公式。两种情况 \(a(f_2\eta)=2\) 或 \(2c\)，均偶。不分裂 \(K_2\) 的基变根数为
\[
 w(g_{K_2})=\frac{w(f_2\delta_2)w(f_2\delta_2\varepsilon_2)}{\varepsilon_2(-1)}
\]
（二维诱导常数的平方）。基变的导子仍偶：歧时用导子–判别式公式从两个偶数减去二倍判别式指数，惰时不变；因此 \(\xi_2\) 不改变根数。惰情形结果为 \(+1\)，歧时恰一个未歧给 \(-1\)，其余为 \(+1\)。与无穷处合并即得总号。

**确切的秩零逆否。** Jan Nekovář, *Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two*, Theorems A, A′、§0.12，[作者原文](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4)。该定理对每组新形及环类角色允许在正密度的系数素中选一个使 (A1′)–(A3′) 成立。这里 \(\omega=1\)，\(\xi|_{\mathbf A_\mathbf Q^\times}=1\)；\(g\) 在 \(p\) 的 Steinberg 单值非零排除 CM。该文明确去除水平与判别式、角色导子的互素限制。由 \(A_g(H)^{\xi^{\pm1}}\otimes\mathbf C\ne0\) 得 \(L(g_K,\xi,1)=0\)；自对偶根号正时消失阶至少二。若实际出现的系数域嵌入不是预固定嵌入，就取对应的共轭形，正是定理允许的那一对。不能把这一逆否推成每个新形的消失。

**原点范围。** 当 \(p\equiv1\bmod4\)，R1940 和 R1927 合起来使上面所有适用的真实原节点根号一律为负。若 \(K_2\) 歧，R1940 (1),(7) 给 \(v_2(j-1728)=7\) 和 \(\eta b\equiv1\bmod4\)，\(j=a/b,\ b>0,\ \eta=\operatorname{sgn}(j-1728)\)。由 R1927，\([d_*]=[-\eta b]\)；故 \(\delta_2\) 在二分歧，原二挠号 \(\delta_2\varepsilon_2\) 亦分歧，落在总号负的行。其它 \(K_2\) 已由公式排除。\(p\equiv3\bmod4\) 时本文只给精确的真实数据判别，不假定存在异常原曲线。