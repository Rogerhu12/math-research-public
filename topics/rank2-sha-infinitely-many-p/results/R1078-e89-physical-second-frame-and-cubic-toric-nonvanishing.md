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

## 42. 同一 Brandt 左标、实际的三次环类周期与固定深路径

**原两条混合窗共用的十四维有理系数。** 对所有好处分裂辅助 $q$，以 $\beta=a+bj$ 表示范数 $q$ 的像格代表，$x_q=\beta_qK_q$。对同一像格的十二个代表是 $\beta\gamma$，$\gamma\in\Gamma=\mathcal O_B^\times$。令 $\sigma_2$ 为上文符号型，$\sigma_3$ 为上文二维型，$\sigma_{89}=\sigma_\theta$。用最大阶类数一和良处球向量，原自守表示在这些局部型上的标记值可写为同一个 $\Gamma$ 不变线性型 $L$ 作用于三地张量在 $\beta^{-1}$ 的像。这里 $\Gamma=\mu_6\cup\mu_6j$，中心已除，$\Gamma/\{\pm1\}\simeq S_3$，求值可由三地右作用后在单位类取值定义，故与下式同一像格的右单位选取相容。$\sigma_2\otimes\sigma_3$ 在整个 $\Gamma$ 上平凡，因为 $\mu_3$ 在 $2$ 是偶置换、在 $3$ 模 $\delta$ 恒一，$j$ 在两边各为 $-1$。

又 $N\beta=q$ 为奇数，所以模 $2$ 仅 $a,b$ 之一为非零，分别给符号 $+1,-1$。$q\equiv1\bmod3$ 使模 $\delta$ 也仅一坐标非零，故 $\sigma_3(\beta)$ 分别为 $+I,-I$。令
$$
 s(\beta)=(-1)^{\mathbf1_{2\mid a}+\mathbf1_{\delta\mid a}},\qquad
 \mathcal L(w)=L(v_2\otimes v_3\otimes w).
$$
此符号在左右乘 $\Gamma$ 时都不变（$j$ 同时交换两处）。第二函数 $\mathcal L$ 属于 $(\sigma_{89}^\vee)^\Gamma$。在 $S_3$ 中两个三循环来自 $T$ 三阶元，其 $\theta$ 值为 $1$（$90/3=30$ 被 $6$ 整除），故 $\sigma_{89}$ 迹为 $-2$；三个换位 $u j$ 在该 $89$ 位正则 split，因 $(uj)^2=-1$，故迹为零。群平均给
$$
 \dim(\sigma_{89}^\vee)^\Gamma=(88+2(-2)+3\cdot0)/6=14 .
$$
将每个物理末顶点 $x_{q,u}$ 的正确 $\beta_u$ 取向固定到 $x_{q,u}$ 在坏处实为 $\beta_u^{-1}$，有
$$
 F_+(x_{q,u})=s(\beta_u)\,\mathcal L(\sigma_{89}(\beta_u^{-1})v_{89}),\qquad
 F^{[89]}(x_{q,u})=s(\beta_u)\,\mathcal L(\sigma_{89}(\beta_u^{-1}g^{-1})v_{89}).
 \tag{AX5}
$$
同一像格取 $\beta'_u=\beta_u\gamma$ 时，坏处逆元变成 $\gamma^{-1}\beta_u^{-1}$，由 $\mathcal L$ 的左 $\Gamma$ 不变性消去。这也说明若从按左单位相同的核坐标 $\alpha$ 出发，应先取 $\beta=\bar\alpha$，从而 $\beta^{-1}=\alpha/q$。两曲采用同一像格。这个 $\mathcal L$ 在 split 结构上非零还可由 BHKO 同一固定 split 辅助塔有非零有限层 toric period 推出：若 $\mathcal L=0$，所有范数 $q_0^n$ 物理点同样满足上述两地符号而在每个split辅助高层恒零。此用途只给真固定 $\mathcal L\ne0$，不推出二阶矩。

**可见左标、原纯三角与真实单 $7$ 邻点。** 令 $v_0=v_{89}$，$v'=\sigma_{89}(g^{-1})v_0$；固定左评价 $\mathcal L$ 取原 $v_2,v_3$。除 $\mu_3,j$ 外，它在 $T_{89}$ 的二阶 $\delta$ 上也固定：在基点 $R_{89}(\delta)w$ 左乘全局 $\delta^{-1}$，$2$ 处留原 $K_2^\times$、$3$ 处原 $K_3^\times$（此处确包括非单位 $\delta$），良处为单位。故 $\mathcal L$ 由 $T_{89}/C_6=C_{15}$ 的特征成对读取，$j$ 交换每对。$\sigma_\theta|_T$ 各角重数一恰除 $\theta,\theta^{-1}$：其平凡处迹 $88$，$t\ne1$ 处为 $-\theta(t)-\theta^{-1}(t)$，故是正则减这两个角。容许左角有平凡一个、三次一对、五次两对、十五次四对，共八维；两个六次缺角不在其中。$F_+(1)=0$ 给 $\mathcal L(v_0)=0$，而 (AX1) 在零导子同运给 $\mathcal L(v')=0$。

取不变三进整格，缩放使 $v_0$ 本原。记 $P_C$ 为子群平均。由 (AX4)，$P_Tv'=m v_0$ 不属于 $3^{-1}$ 倍整格。$v'$ 在 $C_2$ 上固定，$P_{C_5\times C_3}v'$ 属 $3^{-1}$ 倍整格而只许平凡与纯三次，故纯三次分量非零。$P_{C_5}v'$ 整，若其非平凡三幂角都至多三次，则取 $T$ 的任一生成元 $k_0$，以 $(1+\sigma(k_0)+\sigma(k_0)^2)/3$ 三点平均便得到 $P_Tv'$，仍只损一个 $3$，亦矛盾，故纯九次分量也存在。前者经 $\Gamma$ 对称后仍非零，因为 $jv'=v'$、$j$ 交换其两个非平行特征线。$\mu_3$ 与 $\delta$ 在纯三线上恒一。因此 $P_\Gamma v'$ 与 $v_0$ 独立，两个零基点的约束均有内容。

这一个纯三次分量有真实算术原像。令 $\xi$ 为 $K(\sqrt[3]{89})/K$ 的互逆两原特征之一。$89\equiv-1\bmod9$，$3$ 处是立方（$1+9\mathbf Z_3=(1+3\mathbf Z_3)^3$），$2$ 处亦为立方，惟 $89$ 驯分歧；复共轭反演，故在 $89$ 的真 $T$ 上精确三阶。以 CM 曲线的六次扭拉回，$\psi_{89}\xi,\psi_{89}\xi^{-1}$（互换无妨）为 $E_{89^3},E_{89^5}$ 原 Hecke 特征：一个参数乘 $89^2$，一个乘 $89^{-2}$，后者换六次幂为 $89^5$。第二基变因子经复共轭换元正是反角。两者确有非零复中央值。Cremona 的原数据库文件 allcurves.280000-289999，Git blob 96d52305382e445bdb2a54bc2228905caa0be0a9；allbsd.280000-289999，blob ba273d4d54617e33b90bb80108107a0bfca12211。$285156{\rm b}1$ 是 $x^3+5584059449$、秩零、挠阶 $1$、Tamagawa 积 $6$、解析 Sha 阶 $4$，给 $L/\Omega=24$。$285156{\rm e}1$ 是 $x^3+704969$、秩零、挠阶 $2$、Tamagawa 积 $12$、解析 Sha 阶 $1$，给 $L/\Omega=3$。作者说明零秩的有理因子以精确 modular symbols 给出，https://johncremona.github.io/ecdata/ 的 Table Four。这里仅用解析比值，未假设 BSD。不是将两条曲线的局部表示嵌入 $\sigma_\theta$；实际使用 $\pi_{E_{89},K}\otimes\xi$ 的 Waldspurger 全局分解。所有 $v\ne89$ 保原 toric 标，惟 $89$ 选 $P_\xi v'\ne0$ 的特征线，所以真实 toric period 非零：当地紧 torus 投影同所取角（选相反特征作积分权），其它原向量的测试泛函非零。$K$ 类数一，元积分在全部 $89$ 标上正为 $\mathcal L(P_\xi v')$ 的非零固定倍。$j$ 同时固定 $\mathcal L$ 和 $v'$，故两共轭评价相同。

写 $h(k)=\mathcal L(\sigma(k)v')$，它是 $C_{15}$ 上的固定偶函数，$h(1)=0$，三次两角在基点同值且非零。取 $\lambda=(5+\delta)/2=3+\omega$，$N\lambda=7$，$k=[\lambda]\in T_{89}$。$u=\lambda/\bar\lambda$ 满足 $U_i=u^i+u^{-i}$，$U_1=11/7=27\bmod89$，$U_2=15,U_3=22,U_5=36,U_9=-9,U_{15}=1,U_{18}=79,U_{30}=-1,U_{45}=-2$；所以 $k$ 生成整个 $T_{89}$。三角投影遂给
$$
 2h(k^3)+2h(k^6)\ne0.
\tag{AX6}
$$
具体均值是商 $C_{15}$ 的五阶子群平均，它消去五次、十五次角，保原三次对，平凡分量的评价为零。

这里 $T/C_6$ 的阶数为十五；因为 $3\mid 6$ 且 $3\mid 15$，不能将这个商和 $T$ 内嵌的十五阶子群等同。若 $k$ 生成 $C_{90}$，真实纯三次特征在内嵌的 $\langle k^6\rangle$ 上恒一，而在商 $T/C_6$ 上仍为三阶。上面的五阶平均是在这个商上进行。

## 43. 原两曲在 7 的首次球面与真正的两条深路径

原曲线在 $7$ 良好，$\mathbf P^1(\mathbf F_7)$ 对其物理 $K$ 有两个水平邻点和六个非轴邻点。令 $A_0=\sum_t[t]F_\epsilon(x_{q,t})$，$A_e$ 同取原 $q$ 窗、另在 $7$ 取邻点 $e$。此段先在未二次扭运输的原 $F_\epsilon$ 证明。全局 $\mu_3$、$\delta$ 对 $7$ 处的比值张成整 $\mathbf F_7^\times$，对应 $q$ 处的比值都在 $\mu_6$、$p$-标签恒等；右移 $2,3,89$ 的原真 $K_v^\times$ 各固定，故六个 $A_e$ 严格相同。两个水平评价左乘 $\lambda^{-1},\bar\lambda^{-1}$ 给 $[s_q]^{\pm1} A_0$，$s_q=\lambda/\bar\lambda\bmod q$。相加应用 $T_7$ 得真实整群环恒等
$$
 6A_e=(a_7(E_\epsilon)-[s_q]-[s_q]^{-1})A_0 .
\tag{AX7}
$$
在 $\mathbf F_7$ 上非零立方是 $\pm1$、各三次；$89\equiv5$ 逐项计点给 $a_7(E_+)=1,a_7(E_-)=-1$。故两个增广都是 $p>3$ 单位。(AX7) 可用于任意平滑后的原整 $q$ 窗，全单位保留。若改在 $\pi_+$ 里读负曲，$7$ 的邻点行还有 $\chi_{-4}(7)=-1$，而 $A_0$ 无该因子。选两个特定非轴 $e=\pm1$，经全局 $g^{-1}$ 运输后恰成物理正 $K$ 的两水平；再由 $\lambda^{-1}$ 或 $\bar\lambda^{-1}$ 搬回基点，$89$ 真实态成 $\sigma(k^{\pm1})v'$，$q$ 核为 $d_q(g(s_q^{\mp1}t))^2$，必须同步保二者。零导子 $A_0=F_-(1)=0$ 给 $h(k)=h(k^{-1})=0$。同样将 $\lambda^{-n}$ 反搬，(AX6) 的两项是负曲真正 $7^3$、$7^6$ 物理路径的基点评价，选择 $n$ 的正负由水平取向决定而 $h$ 偶。若 $\lambda$ 在 $2,3$ 处的因子来自 $\delta$ 搬动须核对应标：$\lambda$ 在这两处均为 $K$ 单位，正原测试中均固定；$\chi_{-4}$ 乘范数七的$n$次符号不许遗漏。$7$ 首次分支的逐支拆分依赖全 $\mathbf F_7^\times$ 的六阶覆盖。再往下走，原共轭 $K_7$ 的路线和中心的交阶已是导子 $7$ 的非极大阶，全球六单位稳住上一支后只余平凡投影；每条后续的七个子支不能由 (AX7) 原样逐一分离。

因此 (AX6) 支付两条已指定路径的固定评价之和非零，而原通常全 Sha 坏在 (AX7) 支付的是首次六支及其完整原 $q$ 窗。要以深度三或六完成反证，仍须证明同一原 $q$ 二次矩能单独控制这两条指定深路径，或证明其线性张成确实包含上面的三次投影；把整球面改为任意子支不能完成这一步。
