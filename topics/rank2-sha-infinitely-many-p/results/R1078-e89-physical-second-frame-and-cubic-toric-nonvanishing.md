# R1078：原正负89曲线的第二框与真实三次环类周期

本卷接已登记§§1–37；§§38–40的冻结原稿因执行器失联尚待完整取回，本卷不把它们冒作已登记输入。这里逐条保留同一物理标记、原曲线和全部测试线。主目标仍未完成。

## 41. 原正负曲线的第二分裂 Cartan 框与 89 处整重叠

本节沿已登记的 §34 及其原 Brandt 顶点、球态和标记。拟编 §§38–40 的冻结原稿在本稿合成时尚未登记，本证明只使用下列直接定义及已登记的物理输入。

### 原正负二次扭的同一分裂 $q$ 框及剩余 $89$ 标

令 $K=\mathbf Q(\omega)$，$\delta=1+2\omega$，$B=K+Kj$，$j^2=-1,\ jz=\bar zj$。设 $g=1+j$，$\operatorname{Nrd}(g)=2$。用原正负曲线 $y^2=x^3\pm89$、原 $f_+=178\delta,f_-=356\delta$、原 $\mathcal O_B=\mathcal O_K+\mathcal O_Kj$、$\mathcal R_f=\mathcal O_K+f\mathcal O_Kj$。令 $R_v(g_v)$ 为右移，即 $(R_v(g_v)F)(x)=F(xg_v)$。固定原两条本原有理 Brandt 函数 $F_+,F_-$。两条曲线相差 $\chi=\chi_{-4}$ 二次扭，故在同一 $\pi_+^B$ 内，$F_-^\natural(x)=\chi(\operatorname{Nrd}x)F_-(x)$ 在 $K_v^\times$ 上取型 $\chi_v\circ N_{K_v/\mathbf Q_v}$。在 $2,3,89$ 中，$89$ 的整条二次角色恒一，$3$ 的角色在 $\delta$ 上为 $-1$ 且在当地单位上恒一，$2$ 的角色在 $1+2\mathcal O_{K,2}$ 上由下文计算。其余有限处球向量不变，在无穷处正范数不引符号。本段用 BHKO *Hecke L-values, definite Shimura sets and mod l non-vanishing*（当前原刊前本 https://arxiv.org/pdf/2408.13932），Def. 3.4, Lem. 3.8, Def. 3.10 的各处原线及 §3.4 的正规化，不替换表征。

**2 处。** $B_2=M_2(\mathbf Q_2)$，$\mathcal R_{f_+,2}^\times$ 是 $\mathrm{GL}_2(\mathbf Z_2)$ 中非分裂 Cartan $\mathbf F_4^\times=A_3$ 的逆像。正向量 $v$ 在该群下固定，故其 $\mathrm{GL}_2(\mathbf Z_2)$ 张成至多包含平凡与符号两个型。其导子指数为二，球空间为零，故全顶点稳定子在 $v$ 上按模二的 $S_3$ 符号作用。$T=K_2^\times$ 在三个相邻顶点上传递，$g$ 取其中之一。其稳定子为 $H=\mathbf Q_2^\times(1+2\mathcal O_{K,2})$。若 $h=1+2z$，则 $g^{-1}hg$ 在模二是幂零三角元加一，其非对角项是 $\bar z$ 在 $\mathbf F_4/\mathbf F_2$ 的非零线性泛函。具体把原格和相邻格置为对角初等因子 $1,2$，非对角项就是乘 $\bar z$ 发一个标记 $\mathbf F_2$ 线至其商的系数，核恰为标量域。故此项等于 $\operatorname{Tr}_{\mathbf F_4/\mathbf F_2}\bar z$。另一方面 $Nh\equiv1+2\operatorname{Tr}\bar z\bmod4$。由此 $R(h)R(g)v=\chi_2(Nh)R(g)v$，中心因子平方无碍。对 $u\in\mu_3$ 作 $v_-^{(2)}=\frac13\sum_uR(ug)v$，这是 $\chi_2\circ N$ 投影（$\chi_2(Nu)=1$）。三支两两正交：任意两个对应的格距二，可置为 $\mathbf Z_2^2$ 与 $\mathrm{diag}(4,1)\mathbf Z_2^2$。$\bigl(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\bigr)$ 在首格模二为换位、在次格模二恒一，故酉内积为零。三项平均非零，唯一性给原负线。

**3 处。** $B_3$ 是除代数，$\delta\mathcal O_{B,3}$ 为其极大理想。$1+\delta\mathcal O_{B,3}\subset\mathcal R_{f_+,3}^\times$ 在 $B_3^\times$ 正规，因此整个局部不可约表示均经此商。模平凡中心后，单位群是 $\mathbf F_9^\times/\mathbf F_3^\times=C_4$，$\delta$ 的共轭是三次 Frobenius（送 $j$ 至 $-j$），在 $C_4$ 上为反演，且 $\delta^2=-3$ 居中。真实商为 $D_8$。原局部 Jacquet–Langlands 型非一维，因原曲线潜好、Weil–Deligne 单值算子零；一维除代数表示经 JL 是特殊表示的扭。其二维不可约在 $C_4$ 上为两个原四次特征，故 $R_3(j)=-1$。原向量 $v_3$ 在 $K_3^\times$ 上固定。计算 $g^{-1}\delta g\delta^{-1}=-j$，同时 $K_3$ 的单位模 $\delta$ 仅在 $\mathbf F_3^\times$；因此 $R_3(g)v_3$ 的整个 $K_3^\times$ 型精确是 $\chi_3\circ N$。在 $89$ 保持 $v_{89}$。由各处唯一性有固定 $C\in\mathbf Q^\times$ 使
$$
F_-^\natural=\frac C3\sum_{u\in\mu_3} R_2(ug)R_3(g)F_+ .\tag{AX1}
$$
有理性由两原本原函数有理且右移及有限平均有理。

**原 $q$ 上的同一变换。** 固定研究素数 $p>3$、单辅助分裂 $q$，取 $\chi(q)=1$ 的子列（若放宽则保公共 $\chi(q)$）。取 $x_{q,t}$ 为原各处单位基点、仅在 $q$ 取格为模 $q$ 逆像直线 $(t:1)$ 的邻点。$t\in\mathbf F_q^\times$ 是原非轴道。固定 $H$ 为真 $p$-Sylow 商，$[t]$ 为其群环标签；$q$ 处二次扭因子 $\chi(\operatorname{Nrd} x_{q,t})=\chi(q)$ 与 $t$ 无关，因为其余处取单位且 $q$ 处行列式赋值一、角色未分歧。在全和 $\sum_t[t]F_-^\natural(x_{q,t})$ 中，三支可由左乘全局 $u^{-1}$ 互换：$q$ 处 $t$ 乘 $(u/\bar u)^{-1}$，$p>3$ 使标签不变；3 处 $R_3(g)v_3$ 已得真 $K_3^\times$ 型且 $Nu=1$，89 处仍原 toric，余处为球单位，无穷处平凡。继而可在存留支左乘全局 $g^{-1}$；在 $2,3$ 精确抵消，其余所有良处矩阵是整单位，唯独 $89$ 必保 $g_{89}^{-1}$ 的右移。令 $F^{[89]}=R_{89}(g^{-1})F_+$。在 $q$ 用 $j=\bigl(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\bigr)$，则 $g(t)=(t-1)/(t+1)$，$g^{-1}(t)=(t+1)/(1-t)$。遂有整群环恒等（除固定 $C$ 的分母）
$$
\sum_{t\ne0,\infty}[t]F_-(x_{q,t})=
 C\chi(q)\sum_{v\in\mathbf P^1(\mathbf F_q)\setminus\{-1,1\}}
 \left[\frac{v-1}{v+1}\right]F^{[89]}(x_{q,v}).\tag{AX2}
$$
$v=0,\infty$ 对应 $t=-1,1$，其群环标签是单位，均留在常数阶。在二次系数中 $d_q(-1)=d_q(1)=0$，故原负读数是右侧保全部 $89$ 标的 $d_q((v-1)/(v+1))^2$。原正读数仍为 $\sum_t d_q(t)^2 F_+(x_{q,t})$。固定 $89$ 新标满足 $R_{89}(g^{-1})^2v_{89}=R_{89}(j)v_{89}$ 因 $g^2=2j$ 且中心平凡；$j$ 在 $89$ 的原符号为 $+1$，由两曲原全符号、2 处换位与 3 处上计算，也可沿 BHKO Lem. 3.13 用原已付的全局 $j$ 比例检验。同步转移 $q$ 与 $89$ 后得到原两曲的两种不同函数核。$g_{89}$ 自身既不在 $K_{89}$ 也不在其正规化子；只知平方回到原线不足以删除这一个新标。

**固定 $89$ 局部投影。** 令 $l=89$, $k=\mathbf F_l$, $T=k_2^\times/k^\times$。扭 $y^2=x^3+89$ 在 $K_{89}$ 经 $89^{1/6}$ 的真六次驯扩张同 $y^2=x^3+1$，故惯性特征在 $k_2^\times$ 的阶恰为六。$K_{89}/\mathbf Q_{89}$ 非分歧二次，故深度零 cuspidal $K_1$ 型为 $\sigma_\theta$，$\theta$ 精确六次，中心平凡而经 $T$。深度零 rectifier 在单位平凡（Adrian–Roe，https://math.mit.edu/~roed/writings/research/rectifiers.pdf ，Prop. 9.4, Thm. 9.5）。正向量 $v$ 的 $T$ 固定空间为一维。设 $P_T=90^{-1}\sum_{t\in T}\sigma(t)$。令 $m=\langle R_{89}(g)v,v\rangle/\langle v,v\rangle$，则
$$
S=90m=\sum_{t\in T}{\rm tr}\,\sigma(gt).
\tag{AX3}
$$
此式由 $\operatorname{tr}(\sigma(g)P_T)$，所以所取是实际原 toric 线。还可在同一模型直接读 $j$ 的原符号：$jt$ 迹零、行列式 $Nt$，因 $89\equiv1\bmod4$，恰 $45$ 项 $Nt$ 非平方给 nonsplit，特征根在 $T$ 中阶二、$\theta$ 值 $-1$，每项迹 $2$。另 $45$ 项 split 迹零。因此 $90^{-1}\sum_t\operatorname{tr}\sigma(jt)=1$。$g^2=2j$ 而 $R_{89}(j)v=v$，故 $g^{-1}$ 同 $g$ 给相同矩阵元。

$gt$ 的迹是 $t+\bar t$，行列式是 $2 N t$。多项式判别式为 $\Delta_t=(t+\bar t)^2-8Nt$。若为零，$r=t/\bar t$ 将满足 $r+r^{-1}=6$，故 $r=3\pm2\sqrt2$ 在 $k^\times$（$89\equiv1\bmod8$）却不为 $\pm1$，不可能同时在 $\ker N$。故所有项均为正则半单。Green 的具体 $\mathrm{GL}_2(k)$ 角色公式在 split 元给零，在 nonsplit、特征根 $z,\bar z$ 给 $-(\theta(z)+\theta(\bar z))$ （该表亦见 Thomas Robert Adams, *Realising the Smooth Representations of GL2(OF) Using p-adic Geometric Methods*, 2025, §2.1、Table 2，https://api.repository.cam.ac.uk/server/api/core/bitstreams/dd672c13-1343-4723-9935-02a1edbb4faf/content ）。各值在 $\mathbf Z$。记 $\eta$ 为 $k$ 的平方特征，对 $\theta$ 模 $1-\omega$ 后，只余 $T$ 唯一二次，实际等于 $\eta(Nz)$。$\operatorname{ord}_{3}$ 仅对整的 $S$ 读普通模三同余。$\sum_{t\in T}\eta(2Nt)=0$，且 $\eta(2)=1$，从而
$$
\begin{aligned}
 S&\equiv-\sum_{t\in T}(1-\eta(\Delta_t))\eta(2Nt)\\
  &\equiv\sum_{r\in\ker N}\eta(r+r^{-1}-6)\\
  &=-\sum_{u\in k}\eta((u^2-4)(u-6))\pmod3 .
\end{aligned}\tag{AX4}
$$
末等号用 $r+r^{-1}=u$ 在范数一群有 $1-\eta(u^2-4)$ 个根，包括 $u=\pm2$ 的单根；$\sum_u\eta(u-6)=0$。末和为 $y^2=(u-2)^3-16(u-2)$ 在 $89$ 的 Frobenius 迹。以 $u-2=4x,\ y=8Y$ 即 $Y^2=x^3-x$。后者的 CM 是 $\mathbf Z[i]$，$89=5^2+8^2$，Frobenius 迹的绝对值是 $10$ 或 $16$，无论哪种都不被 $3$ 整除（其全有理二挠也可排除 $16$，因为 $90\pm16$ 不被 $4$ 整除）。遂 $3\nmid S,\ v_3(m)=-2$。这直接支付了 $P_T F^{[89]}=m F_+$ 上的非零标量。

式 (AX2) 对完整原负槽有效。抽出 (AX3) 那一个投影仍须把 $q$ 窗口和所有其余实际 $89$ 分量同步处理；上述非零重叠不允许直接删去新标。

