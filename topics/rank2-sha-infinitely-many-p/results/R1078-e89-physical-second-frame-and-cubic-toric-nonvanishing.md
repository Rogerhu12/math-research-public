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

## 44. 原二挠平移与同一反射射线的实际非零剪切

取 R1078 §§1–2、22–23 的物理 $E=E_{89}$、$K=\mathbf Q(\omega)$、$f=2\cdot89\delta$、$m_0=1068$，$V_\epsilon,V_{\bar\epsilon}$ 用 $m_0^{-1}\sum_t\epsilon(t)\psi_{T_t,m_0}$ 规范，负曲如同时使用则保 $f_-=2f$、$\iota(x,y)=(-x,-iy)$、共同平滑 $1069^2-1069[g_{1069}]$ 和 $2^{-1}[g_2]^{-1}$、原 N4 父标负号。取正支同一个 CRT 基，将 $T_t$ 写成 $S_s+T_e+T_b$，$s\in\mathbf F_4^\times,e\in(\mathcal O/\delta)^\times,b\in(\mathcal O/89)^\times$。令 $\epsilon=\eta_2\eta_\delta\theta$，$\eta_2$ 为非平凡三次、$\eta_\delta$ 二次、$\theta$ 为原六次。$\epsilon_*=\eta_2\eta_\delta\theta^{-1}=\epsilon\theta^{-2}$，该三次扭就是 §42 的 $K(\sqrt[3]{89})/K$ 之一；在物理 $E[2]^\times$ 上作用即三非零二点的轮换。以 $V_*$ 表直接在同一物理标记取此系数的规范张量，$V_*(O)=1$。下文对乘法张量使用加法记号（零表示乘法单位，函数的 $O$ 归一化仍写作值 $1$），$\tau_SV(P)=V(P+S)$。完整恒等为
$$
 2V_*(P)=\sum_{s\ne0}\bar\eta_2(s)\big(V_{\bar\epsilon}(P+S_s)-V_{\bar\epsilon}(S_s)\big). \tag{AY1}
$$
在非零二标 $b_2$ 处，$\sum_s\bar\eta_2(s)\bar\eta_2(b_2+s)=2\eta_2(b_2)$，因 $s/b_2$ 等于 $\omega,\omega^2$ 的两项均给一；$b_2=0$ 时权平方和零。$\delta,89$ 部始终依次是 $\eta_\delta,\theta^{-1}$；于是全部除子一致，两个 $O$ 值固定常数。二点自身不在原本原 $f$ 支撑。不以改变物理曲线漏一个周期：三次扭在 $K(\sqrt[3]{89})$ 上同构，且直接在正支格 $\Omega\mathcal O$ 有 $D\log V_*(O)=-(6f/\Omega)L_f(\bar\psi_*,1)\ne0$，其中 $D$ 对偶物理不变微分、$\psi_*((a))=a/\epsilon_*(a)$。用 $m_0^{-1}D\log\psi_{T,m_0}=E_1^*(z-T)-E_1^*(z)$，两周期经 $m_0T$ 为格点给整数倍 $2\pi i$、一个常微分不能同时有两此类周期，故定常；按 $a\bmod f$ 重组 $\sum\epsilon_*(a)\bar a/|a|^{2s}$ 在 $s=1$ 的延拓给式。换初标相应保持同一相位。§42 已核的两原中央有理比之一为 $24$ 或 $3$。除有限 $p$，该固定物理导数为 $p$ 单位。

采用 §1 真实射线 $\pi\equiv1\bmod4,\;\pi\equiv-2^{-1}\bmod89\delta,\;\beta=\bar\pi$。它给无穷度一普通 $p$，在 $\pi,\beta$ 处 $\epsilon_*$ 的值亦一，因 $89$ 部在有理剩余上平凡，$\delta$ 部为一。$a_p\equiv-1\bmod89$ 及 Hasse 排除所有大 $p$ 的 $a_p\equiv1\bmod p$，因此 $\beta_\pi(\beta_\pi-1)$ 是单位。固定 $j=k=2,d=m=1$，在真 (Y3) 两轴取 $a=t\in\Delta,\ v\in(\mathbf Z/p^2)^\times$。记
$$
 B(S;\lambda)=\sum_{a,v}v^{-1}V_{\bar\epsilon}(aA+v(B+\lambda A)+S),\quad
 A(S)=\sum_{a,v}a^{-1}V_{\bar\epsilon}(aA+vB+S).
$$
$A,B$ 是两轴 $p^2$ 生成元，所有原乘法类均在 $k^\times/(k^\times)^{p^2}$。对 $u\in\mu_3$ 作 $a\mapsto u_\pi a,v\mapsto u_\beta v$，$u_\beta=u_\pi^{-1}$。故 $B(uS;0)=B(S;0)$、$A(uS)=u^{-2}A(S)$。$[2]_*V_{\bar\epsilon}$ 是常数，因为每一奇父标上三权之和为零；所有常数在各逆 Tate 行消失。于是
$$
  B(S;0)=-B(O;0)/3,\qquad
  3\bar\eta_2(s)A(S_s)=2R_\pi[V_*]. \tag{AY2}
$$
第二式由 (AY1)、$\bar\eta_2(u)=u^2$。在 §22 的小层惯性射线上 $F^2=[-\ell]=[1+p]\bmod p^2$，固定当前全部驯标，$k=\mathbf F_{\ell^{2p}}$，$F^2$ 在乘法剩余类上为 $(1+p)^2$。对 $\lambda=p$ 在完整 $v$ 上用 (Y5) $w=v/(1+pv/a)$，$u=(1-pw/a)^{-1}$。$F^2$ 的幂在 $S_s$ 及函数系数固定，故 $V_{\bar\epsilon}(uZ+S_s)=u^2 V_{\bar\epsilon}(Z+S_s)$；不可把这条 $k$ 特殊式当全域解析缩放。得
$$
 B(S_s;p)-B(S_s;0)=p A(S_s)={2p\over3\bar\eta_2(s)}R_\pi[V_*]\pmod {p^2}.\tag{AY3}
$$
原坏时 $B(O;0)=0$ 来自 (Y3)，每个 $B(S;0)=0$。$p$ 处秩二输入并未给非 CM 剪切加指定 $S$ 的 $B(S;p)=0$。$\mu_3$ 在剪切上同时送 $(S,\lambda)\mapsto(uS,u^2\lambda)$。

这里的秩零行可以在真正指定反射射线上非零。沿 §22 取固定 $M'=K(i,E[f_-],\mu_{1068})$、$M_i=M'(E[p^i])$；固定 $A_1=[\pi]A_2$。定义 $X_i(D)=\sum_{t\in\Delta}t^{-1} V_*(tD)\bmod p$。在 $p$ 的形式 $\pi$ 位，$M'_v$ 未分歧，$M_{1,v}$ 的分歧指数为 $p-1$（$\beta$ 挠为未分歧）。在 $M_{1,v}$ 的 LT 均匀化子 $s(A_1)$ 上，$X_1(A_1)$ 的首项为 $(p-1)(D\log V_*)(O)s(A_1)$，单位尺度由同一物理坐标给出，故非 $p$ 次幂。主单位的 $p$ 幂无此一次项。其在 $M_2$ 仍不成 $p$ 幂：$\operatorname{Gal}(M_2/M_1)\simeq\mathbf F_p^2$，是两 CM 轴的主单位；$\Delta_\pi\times\Delta_\beta$ 上 Kummer restriction 核只能按 $\mu_p$ 的 $ab$ 型（群阿贝尔），而 $X_1(A_1)$ 是 $a$ 型。两因子可由 §22 (X1) 独立取且 $p>3$。这一步不在 $p$ 次扩域上擅除 corestriction。

在 $M_2/\mathbf Q$ 取 $x=\sigma c$，$\sigma$ 固定 $M'$、两 Tate 标签 $(1,1+p)$，$c$ 为真正复共轭。$x^2=\gamma=(1+p,1+p)$，$x$ 在 $M_2$ 上阶 $2p$、在 $\mu_p$ 上为负。设 $R_2=\sum_{t,v} t^{-1} V_*(tA_2+v B_2)$。因 $[\beta]_*V_*=V_*+$常数，全部 primitive $v$ 准确给
$$
 R_2=X_2(\beta^2 A_2)-X_2(\beta A_2).
$$
$\gamma$ 的 $p$ 次全和在每个 $t$ 上正是一个完整 $\pi$-纤维，$[\pi]_*V_*=V_*+$常数，且两个常数消于 $\Delta$，所以
$$
 \sum_{n=0}^{p-1}\gamma^n R_2=\beta_\pi(\beta_\pi-1)X_1(A_1)\ne0
       \quad\hbox{于 }M_2^\times/(M_2^\times)^p. \tag{AY4}
$$
始终用完整 $t$ 和 $v$；权在 $\bmod p$ 中取，故 $t$ 用任意整提升。加 $R_2$ 及所有共轭之 $p$ 根取正规 Kummer 闭包。若 $\tilde x$ 是 $x$ 的任一提升，改变至 $\tau\tilde x$，则其 $2p$ 次幂的差值对 $R_2$ 的配对为
$$
 \big\langle\tau,(1-x^{-1})\textstyle\sum_{n=0}^{p-1}\gamma^nR_2\big\rangle .
$$
这来自共轭 $x^i\tau x^{-i}$ 在 $\mu_p$ 上的 $(-1)^i$，不能把负号删掉。$X_1$ 与 $x^{-1}X_1$ 是互异的 $a,b$ 两 Tate 角，故括号中的类非零。Kummer 完美配对允许取 $\tau$ 任意改变该值，特别可避开 $\tilde x^{2p}$ 的固定 offset。Chebotarev 给无穷好有理素 $\ell$，选择相应上方素为这个真 Frobenius。在 $M_2$ 的实际剩余域 $k=\mathbf F_{\ell^{2p}}$，$R_2$ 非 $p$ 幂，$v_p(|k^\times|)=2$，且 $\ell\equiv-1\bmod1068$、$-\ell\equiv1+p\bmod p^2$。因此 (AY3) 非零且有准确阶 $p$。立方在 $\mathbf F_\ell$ 上双射，故三个非零二点中唯一的 $S_\ell\in E(\mathbf F_\ell)$ 同样实际给这个非零；其余两点由反射互换。论证没有规定旧 (X5) 的更高层双 MW 读数。
### 44.1. 二点同源、其余核与原 Miller 反射余

在上述实际 $k$ 中令 $S=S_\ell$，即真实 $E(\mathbf F_\ell)$ 中唯一非零二点。令 $A_{\bar h}$ 是仅奇父标 $89\delta$、权 $\eta_\delta\theta^{-1}$ 的固定乘法张量，取同一 CRT 父坐标；于是 $V_{\bar\epsilon}$ 和 $V_*$ 的原形式分别是 $\sum_{s\ne0}\bar\eta_2(s)\tau_{S_s}A_{\bar h}$、$\sum_{s\ne0}\eta_2(s)\tau_{S_s}A_{\bar h}$，每式除去自己的 $O$ 值。对于 $\{0,S\}$ 的真实度二商 $\varphi_S:E\to E/\langle S\rangle$，每条 $S$ 与 $0$ 的轨在这两个向量上的系数分别是 $\bar\eta_2(s)$、$\eta_2(s)$，另一条双点轨的系数为两者各自的负。因此 $\varphi_{S,*}V_{\bar\epsilon}$ 与 $\varphi_{S,*}V_*$ 的除子准确成比例 $\bar\eta_2(s)/\eta_2(s)$，常数在度零行不见。这个度二同源在 $\mathbf F_\ell$ 上定义，保全部奇父标的推前。

要同时付真正的非 CM 剪切，可以取局部真实的可分同源。写 $F$ 为 $\ell$-Frobenius，$F^2=[-\ell]$、$F u=\bar u F$，$\{A,B\}$ 是两指定 $p^2$ Tate 基。$FB=[k]A$ 的 $k$ 是 $p$ 单位。取 $b\in\mathcal O$ 满足 $b\equiv1\bmod2,\ b\equiv0\bmod89\delta,\ b_\pi\equiv p/k\bmod p^2,\ b_\beta\equiv0\bmod p^2$。令
$$
 \alpha=1+[b]F .
$$
它给实际 $p^2$-基 $A\mapsto A,\ B\mapsto B+pA$。在全部原奇标上是恒等，在二标上是 $1+F$，$S_\ell$ 到 $O$ 而另外两个非零二点都到 $S_\ell$。故确切有
$$
 \operatorname{div}(\alpha_*V_{\bar\epsilon})
   =\bar\eta_2(s)\operatorname{div}(A_{\bar h}-\tau_S A_{\bar h}),
 \qquad
 \operatorname{div}(\alpha_*V_*)
   =\eta_2(s)\operatorname{div}(A_{\bar h}-\tau_S A_{\bar h}).
$$
范数 $\deg\alpha=1+\ell b\bar b$，与 $\ell,p$ 均互素；$\alpha$ 在 $\mathbf F_{\ell^2}$ 定义。在 $\alpha Z$ 的纤维须使用所有 $Z+T,\ T\in\ker\alpha$，在共同分裂域或按闭点范数评值。除 $\langle S_\ell\rangle$ 外的这些点没有从原 $2$、$4$、$\delta$、$89$ 标消去。在 $E[\deg\alpha]$ 内的确 $FT=-b^{-1}T$，但当 $b\notin\mathbf Z$ 时 $F$ 将此核送至 $1+[\bar b]F$ 的核，不能按相同核中的轨道压缩。已证的非零是 (AY3) 的实际秩零一盘差。尚未有原两条通常全 Selmer 坏独立强迫带 $S_\ell$ 的整条剪切（或其余核的全部配对）消失，故不由这个比较宣布主定理完成。

同 §22 的有序 Miller 值也可精确付清这个边界。写 $z_T=F_\pi(\tau_{T,*}W_\beta)$，$T\in E[2]$，此处点除子 $\tau_{T,*}$ 表加 $T$。因 $\deg W_\pi=0$，$\tau_{-T,*}W_\pi-W_\pi=\operatorname{div}G_T$，可由每一原点及 $T$ 的 Miller 弦函数之积取得；$F_\pi(P+T)/F_\pi(P)=c_T G_T(P)^{p^e}$。故 $z_T/z_O=G_T(W_\beta)^{p^e}$。Weil 恒等仍给 $z_T/(Cz_{CT})=\zeta$，$C=F^h$ 在剩余乘法群的 $p$ 初级部分取逆。所以唯一实二点贡献仍严格 $\zeta^{1/2}$，另两点的两个 $p$ 初级值形如 $\zeta^{1/2}d,\zeta^{1/2}d^{-1}$。在 $\bar\eta_2$ 三点和中 $\zeta^{1/2}$ 完全消失，剩反射差的真弦值。它不能替代 (AY4) 的 Kummer 非剩余证明。

## 45. 全部原驯标的野 Miller 弦、固定三次底及无损 Hilbert 转置

### 原全部驯标上逐点可写的野 Miller 弦

以下均在 (AY1)–(AY4) 同一实际惯性素的 $j=k=2$ 小层。两个源和 $S=S_\ell$、$A\in E[\pi^2], B\in E[\beta^2]$、$a\in\Delta$、$v\in(\mathbf Z/p^2)^\times$ 不变，$Z=aA+vB$。一般点用椭圆群的割线/竖线归一函数 $g_{X,Y}$，其除子为 $[X]+[Y]-[X+Y]-[O]$，$O$ 处首项可取一。所有下式使用函数乘法张量的加法记号。Weil 互反在 $X=S+Z,Y=[pv]A$ 给
$$
 V_{\bar\epsilon}(S+Z+[pv]A)-V_{\bar\epsilon}(S+Z)
 =V_{\bar\epsilon}([pv]A)-\sum_T\bar\epsilon(T)g_{S+Z,[pv]A}(T).
 \tag{AZ1}
$$
这里 $T$ 遍正支全部本原 $2\delta89$ 标。$V_{\bar\epsilon}(O)=1$；它的除子无 $O$，故线函数的标量不影响和；所列 $X,Y,X+Y$ 各自有真 $p$ 成分，不碰任一 $T$，且 $X,Y$ 在两轴的 $\beta$ 分量不同，无直线退化。除子的每个权正是 $V$ 的权，不多乘或少除一次 $m_0$。

完整 $\sum_{a,v}v^{-1}V_{\bar\epsilon}([pv]A)$ 在模 $p^2$ 为零。事实上任取 $u\in\mu_3$ 逐 $v$ 重标 $u_\pi v$；$V_{\bar\epsilon}([u]P)=u_\pi^{-1}V_{\bar\epsilon}(P)$，外权也乘 $u_\pi^{-1}$，而该完整和必须在单位 $u_\pi^{-2}-1$ 的核内。因此
$$
 -\sum_{a,v,T}v^{-1}\bar\epsilon(T)\,g_{S+aA+vB,[pv]A}(T)
   = {2p\over 3\bar\eta_2(s)}R_\pi[V_*]\pmod {p^2}.
 \tag{AZ2}
$$
(AY4) 已证明这个具体量对每个充分大指定研究 $p$ 都能在无穷真正辅助 $\ell$ 中取准确 $p$ 阶。等价的一个函数可由上述弦按 $v^{-1}$ 的整提升逐项成积，换提升只差 $p^2$ 次幂；它既保两个本原 $p^2$ 轴，也保额外的非零 $\pi$ 一层点。这里得到的是同一原驯支撑的显式弦非剩余。全域 $I^3$ 直接控制的仍为两个逆 Tate 行；把 $v/a$ 视为与标无关的固定 $\Gamma_\pi$ 幂会遗漏 (AZ2)。

### 实二点商的固定有理母曲线

令 $r^3=-89,\ F=\mathbf Q(r),\ S=(r,0)$；这三个数域嵌入的三点在惯性辅助素处恰有一个度一约化。将 $E=E_{89}$ 的 $x$ 平移后有 $y^2=x(x^2+3rx+3r^2)$。其核 $\{O,S\}$ 的度二同源的靶为 $y^2=x(x^2-6rx-3r^2)$。令 $x=ru,\ X=-89u,\ Y=-89y$，得到同一个固定 $\mathbf Q$ 模型
$$
 C:\quad Y^2=X(X^2+6\cdot89X-3\cdot89^2).
$$
$C$ 的有理二点 $X=0$ 之商再平移给 $Y^2=x^3+64\cdot89^3$，经 $2$ 缩放是 $E_{89^3}$。所以 $E_F\to C_F$ 的度二同源和 $C/\mathbf Q\to E_{89^3}/\mathbf Q$ 的度二同源都是真的，前者一般不在 $\mathbf Q$ 上。特别 $C/\mathbf Q$ 秩零，而 $C/F$ 有来自 $E(\mathbf Q)$ 的两个独立点。

以 $\xi$ 为 $K(r)/K$ 的三次特征，$\operatorname{Ind}_{G_F}^{G_{\mathbf Q}} 1=1\oplus\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\xi$。与 $V_l E=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\psi_{89,l}$ 张量，Mackey 给
$$
 V_l(\operatorname{Res}_{F/\mathbf Q} E_F)
 \cong V_l E_{89}\oplus V_l E_{89^3}\oplus V_l E_{89^5}.
$$
两次非平凡扭正是 §42 的互逆两个，无需指定 $\xi$ 的命名。以 Faltings 同源定理得固定 $\mathbf Q$ 同源；第一分量可取对角 $E\to\operatorname{Res}E_F$，因其迹复合是 $[3]$。后两曲有解析秩零，CM 或 Gross–Zagier–Kolyvagin 的秩零定理给有限通常 Sha。排两个固定 Sha、挠群和同源次数的有限素因子后，Shapiro 的局部直接和与有理点 Kummer 映射相容，故通常 $\operatorname{Sel}_{p^\infty}(E/\mathbf Q)\to\operatorname{Sel}_{p^\infty}(E/F)$ 是同构。这不把秩零 relaxed 读者送入 usual Selmer；若从 (AZ2) 构造通常 $F$-Selmer 类仍须独立支付所有当地条件。

在任一实际奇父标 $h$ 与两野基状态 $Y$，以 $A_{\bar h}$ 表原 $\eta_\delta\theta^{-1}$ 奇父张量，$P(Y)=R_\beta[A_{\bar h},Y]$。任一二点 $S'$ 的真实端点 $Y'=\varphi_{S'}Y$ 采用 $(\varphi_{S'})_*A_{\bar h}$、推前的两框和各奇标。两点完整范数逐项给
$$
 R_\beta[A_{\bar h}-\tau_{S'}A_{\bar h},Y]=2P(Y)-P(Y').
$$
所以 (AY4) 的大同源数据在有限态比较时只须读末顶点及其一个实际二邻点的奇父值，不由谐函数的实谱排除 $p$ 扭。在原物理 $E$ 的正交两轴，$P(Y)$ 的两个未剪切逆行都因 $[\mu_3]^*A_{\bar h}=A_{\bar h}+$常数而零；(Y7) 还给一步 $p$ 剪切后模 $p^2$ 的该顶点值零。但邻点是上述固定 $C$ 的实际 $F$ 标与正确四盘，并未由这个原顶点的零消去。

### 实际 $\pi$ 单野层的无损转置和对偶角

仍取 (AY4) 的 $M'=K(i,E[f_-],\mu_{1068})$、$M_j=M'(E[p^j])$、$A_1=[\pi]A_2$。令 $L_\pi=M_1(A_2)$；以下全局 Kummer 类取模 $p$，两轴 CM 标独立。完整 $\beta$ 本原范数先给 $R_2=X_2(\beta^2A_2)-X_2(\beta A_2)$，右式本在 $L_\pi^\times/(L_\pi^\times)^p$。对 $L_\pi/M_1$ 的 $p$ 个自同构，在每个 $t\in\Delta$ 的项内恰走一个完整 $\pi$ 纤维。两个真正的 $\pi$ 及 $\beta$ 推前系数同 (AY4)，常数消于 $\sum t^{-1}$。因而已在底域严格有
$$
 N_{L_\pi/M_1}R_2=\beta_\pi(\beta_\pi-1)X_1(A_1)
 \qquad\text{于 }M_1^\times/(M_1^\times)^p .
 \tag{AZ3}
$$
右系数在指定物理研究射线上是单位。取 (AY4) 检出的 $\ell$ 和标定上方素，写 $\mathfrak Q_1$ 在 $M_1$、$\mathfrak Q_2$ 在 $L_\pi$。$\ell$ 在 $M_1/\mathbf Q$ 的实际分解群阶 $2$。其平方在 $\operatorname{Gal}(L_\pi/M_1)$ 是生成元 $1+p$，故 $\mathfrak Q_2$ 是 $\mathfrak Q_1$ 的唯一上方素，且当地非分歧度 $p$。分别有剩余域 $\mathbf F_{\ell^2}$ 及 $\mathbf F_{\ell^{2p}}$。两域均含 $\mu_p$。固定同一 $\zeta_p$ 以将 Hilbert 杯值读入 Brauer 不变量；对每个底域当地 Kummer 测试 $y$，投影公式给
$$
 \operatorname {inv}_{\mathfrak Q_2}
  \bigl(R_2\cup\operatorname {res} y\bigr)
 =
 \operatorname {inv}_{\mathfrak Q_1}
  \bigl(\beta_\pi(\beta_\pi-1)X_1(A_1)\cup y\bigr).
 \tag{AZ4}
$$
这是 $\operatorname {inv}\circ\operatorname {cor}=\operatorname {inv}$，不除任何 $p$。取 $y=\ell$，它在两地都是均匀化子。当地单位于剩余域不成 $p$ 次幂精确等价于对该均匀化子的 $p$ 次 Hilbert 符号非零，故 (AY4) 给 (AZ4) 的两边同时非零。在 $\mathfrak Q_2$ 还含 $\mu_{p^2}$，(AZ2) 是明确的 $p$ 倍 $R_2$ 乘单位，因此其与 $\ell$ 的 $p^2$ 次 Hilbert 符号有准确阶 $p$。这只在该真正剩余域用 (AY3) 的 $F^2$ 标量等式取根；没有声称全域原弦函数即该全域 $p$ 倍。

若先过完整 $M_2$，$\mathfrak Q_2$ 在 $M_2/L_\pi$ 裂成 $p$ 处（完整 $M_2/\mathbf Q$ 的分解群阶仍为 $2p$）。从 $L_\pi$ 限制同一 $R_2,y$ 再取这所有局部不变量的推前，结果是 $p$ 倍上式，在 $p$ 扭中为零。在单处取两条好约化单位的 $p^2$-Hilbert 杯也给零：$\ell\ne p$、含 $\mu_{p^2}$，单位的 Kummer 类均非分歧，且非分歧商的 $p$ 上同调维数一。原弦的非剩余是与均匀化子所测的数。

将这个单处检测升为全局闭点迹时需两套相位。在 $K(E[2])/K$ 的三处 $S_s$ 上，(AY3) 的系数为 $2/(3\bar\eta_2(s))$，常数赋值的三处和为零。另在固定驯标与 $i$ 后，$(d,e)\in\Delta_\pi\times\Delta_\beta$ 对 $X_1$ 作用为 $d$，对 $\mu_p$ 作用为 $de$。若 $y$ 的除子是 $\mathfrak Q_1$ 的全轨组合，测 $X_1$ 的 Hilbert 值在 $(d,e)\mathfrak Q_1$ 的相位因此为 $de/d=e$；轨上系数须取反傅里叶的 $e^{-1}$ 权，即除子本征型为 $\beta$。在三处相应取对偶立方相位。只改变三处赋值而让第二槽在整个 $\Delta_\beta$ 固定，全部闭点求和仍消失。两者合成的是秩零参照的对偶 Tate 分量，不能以原两支 usual Selmer 之一自动替换。

最后，固定实三次标的三个同源满足 $\varphi_{uS}\circ[u]=\varphi_S$（$u=\omega$）。在上面的两个 Weierstrass 换元里 $r\mapsto ur$，源 $x\mapsto ux$，Vélu 商的 $x'\mapsto ux'$，最后 $r^2x'$ 不变，$r^3y'$ 也不变。因此三映射之迹为零，两个不同标的往返是 $[2u^i]$。这些通常 Selmer 上的实际往返保留各 CM 轴。仍须把原通常坏强迫与 (AZ2) 的完整双槽弦对齐，或给能从同一原类产生对偶两相位的真正算术对应。


本节的固定秩零输入、两条三次扭和中央值均承 §42；通常 Selmer 的同源不变性及 Shapiro 在排除固定次数后逐处用于完整 Kummer 当地条件。这里新的非零检测保留全闭点及双对偶角，不声称其已经受原坏条件强迫为零。

## 46. 原 Mordell 点的双角 Miller 检测与单一原始辅助层

### 46.1. 两真实角的整 Miller 函数

在 (AY1)–(AY4)、(AZ1)–(AZ4) 的正支物理曲线 $E=E_{89}$，取 $P=(-2,9)$，$0\ne B_1\in E[\beta]$，写 $X=X_1(A_1)$。对 $G=\operatorname{Gal}(M_1/K)$ 中的 $g$，记其在两 $p$ 轴及二标的乘子分别为 $d,e,u$。由 (AY1) 的二标变换，$gV_*=\eta_2(u)V_*$（常数消于 $X$）。也可由 $\epsilon(\rho_f(g))=1$ 核 $\epsilon_*(\rho_f(g))^{-1}=\eta_2(u)$。故 $X\bmod p$ 的角为 $d\eta_2(u)$，$\mu_p$ 的角为 $de$。两组整数 $c_s,b_v$ 分别提升研究嵌入下的 $\eta_2(s)$、$v^{-1}$，其中 $s\in\mathbf F_4^\times,v\in\mathbf F_p^\times$。各取精确和零（前者调整一项，后者取 $b_{-v}=-b_v$）。定义
$$
 D=\sum_{s,v}c_s b_v[S_s+vB_1],\qquad
 F=\prod_{s,v} g_{S_s,vB_1}^{-c_s b_v}.
 \tag{BA1}
$$
全部四点弦在 $O$ 处首项一。两精确零质量消 $[S_s],[vB_1],[O]$，故 $\operatorname{div}F=D$、$F(O)=1$，没有 $p$ 阶 Miller 分母。逐标 $b_{e^{-1}v}\equiv e b_v$、$c_{u^{-1}s}\equiv\bar\eta_2(u)c_s$ 给 $gF=e\bar\eta_2(u)F$ 于函数模 $p$ 次幂。换整提升只差弦的 $p$ 次幂，特征零的整函数并非这个模 $p$ 特征的本征向量。

### 46.2. 在同一反射射线上选择原 Mordell 点

$P$ 在 $E(K)$ 非挠。除有限 $p$，它不被 $\pi$ 或 $\beta$ 整除，否则有理共轭将给两者皆整除、即 $p$ 整除。在素于 $p$ 的 $M_1/K$ 两 Kummer 角保持非零，再到 $M_2$ 的限制核来自两主单位群对 $E[p]$ 的同态，其在 $\Delta_\pi\times\Delta_\beta$ 的不变部为零。两角不等，故 $\operatorname{Gal}(M_2(p^{-1}P)/M_2)=E[p]$。$P\notin2E(\mathbf Q)$ 可在良素 $5$ 直接核：$\#E(\mathbf F_5)=6$，$2\widetilde P=(0,3)$、$3\widetilde P=(1,0)$，故 $\widetilde P$ 阶六而非 $2E(\mathbf F_5)$ 中元素。$E(K)[2]=0$ 保到 $K$ 的注入。$K(E[2])/K=C_3$ 之模二正上同调为零且 $E[2]$ 不可约，故 $K(E[2],2^{-1}P)/K(E[2])$ 的平移群为全 $E[2]$，在 $K$ 上的最大阿贝尔子域为 $K(E[2])$。

令 $N=|E(\mathbf F_p)|=p+1-a_p$，原射线上 $p\nmid N$。在 (AY4) 的真惯性 $\ell$ 同时加 $\ell\equiv-1\bmod N$、$\tilde P$ 在 $E(\mathbf F_\ell)$ 非二倍亦非 $p$ 倍。为证兼容，在 $\mathbf Q(\mu_N)$ 取实际复共轭；它对 $K$ 的合成域阿贝尔且在 $p$ 未分歧，因此 (AY4) 的两处主单位标签可保持（$M_2/M'$ 的两净 $p$ 方向各由相应惯性生成）。添此圆分层不缩减所需 Kummer 自由度：该 $K$-阿贝尔扩张的共轭作用平凡，$P/p$ 的两个平移角和参照 (AY4) 的两个 $\mu_p$-对偶角在 $\Delta_\pi\times\Delta_\beta$ 上均非平凡。在 $M_2$ 的 $p$-Kummer 扩张中比较 $P/p$ 与包含各 $R_2$ 共轭之根的场，取固定 $\ker\epsilon$ 三次投影在二标不平凡而固定 $E[p^2]$（原 $p$ 两惯性给两轴独立于固定驯标）。它在 $P/p$ 平移群平凡，在参照闭包只给互逆非平凡三次部，故可独立选择。二分半层对 $K$ 的阿贝尔交已核，余为二次幂度、与这些 $p$-Kummer 层互素。因而可独立变 $P/2,P/p$ 两仿射集合上的平移，使分别避开 $(x-1)E[2]$、$(x-1)E[p]$。两个余商皆非零，因为反射固定一个非零二点，且在 $E[p]$ 上有 $+1,-1$ 各一条线。再用 (AY4) 的 rank-zero Kummer 方向使 $\tilde x^{2p}$ 的剩余值非零。Chebotarev 给无穷同时满足的良 $\ell$，仍有 $v_p(\ell+1)=1$。

$\tilde P$ 的二分量在循环二群中（唯一非零有理二点），$p$ 分量是反射正线的非零 $p$ 点，其 $\beta$ 投影非零因反射交换两轴。用整数 $n$ 将二分量送至 $S_\ell$、保持 $p$ 分量并杀其余素，再用 $\alpha\in{\cal O}_K$ 使 $\alpha=1\bmod2$、$\alpha=0\bmod\pi$、$\alpha=1\bmod\beta$。于是 $P'=[\alpha n]P\in E(K)$ 非挠，且在该标定 $\mathfrak Q_1$ 有 $\widetilde {P'}=S_{s_0}+v_0 B_1$，$S_{s_0}=S_\ell$、$v_0\ne0$。该真 CM 倍取决于 $\ell$。

### 46.3. 全部位及新的实际 $\ell$ 除点

定义真全局第二槽
$$
 Y=F([-\ell]P')/F(P')\in M_1^\times .
 \tag{BA2}
$$
非挠性保证两值有定义。真正的 $[-\ell]$ 既在 $2p$ 标上恒等，又是原 $\ell$ 处的平方 Frobenius 的约化。$P'\in E(K)$ 使 $Y\bmod p$ 保整个 $e\bar\eta_2(u)$ 角。在 $\mathfrak Q_1$ 处只有 $T_0=S_{s_0}+v_0B_1$ 同管。$[-\ell]T_0=T_0$，而该局部域在 $\ell$ 未分歧，形式对数在正整数估价是等距的。因此 $t([-\ell]P'-T_0)$ 比 $t(P'-T_0)$ 的估价恰多 $1$。同一垂直常数在比中消去，得到
$$
 v_{\mathfrak Q_1}Y=c_{s_0}b_{v_0}\not\equiv0\bmod p,\qquad
 (X,Y)_{\mathfrak Q_1,p}\ne1 .
 \tag{BA3}
$$
后一非零由 (AY4)、(AZ3–4) 的真剩余非幂及单位/均匀化子的 Hilbert 公式。全 $G$ 轨上 $(d\eta_2(u))(e\bar\eta_2(u))=de$，在共同的 $\mu_p$ 中各处 Hilbert 值都相同。$(\ell)$ 在 $M_1/K$ 完全分裂，轨长 $|G|$ 是 $p$ 单位，故所有 $\ell$ 位总乘积仍非一。

在两个 $p$ 位，$[-\ell-1]P'\in E_2(\mathbf Q_p)$，因 $[N]P'\in E_1(\mathbf Q_p)$、$p\mid(-\ell-1)/N$。在 $\pi$，$B_1$ 是 étale，各 $S_s+vB_1$ 的约化阶 $2p$，故不能碰 $N$ 阶群中的 $\tilde P'$。在 $\beta$，$B_1$ 是一层形式挠，参数估价 $1/(p-1)$。同一 $S_s$ 管内，$P'-S_s$ 定义在未分歧域、参数估价至少 $1$，故 $P'$ 与每个 $S_s+vB_1$ 的参数差估价恰 $1/(p-1)$，异管则差为单位。整好模型的该管上可逐标除去 $(z-z(T))$ 的真实水平整数幂，余同一垂直因子与整正规单位。因此各零极因子在两次取值的比均在 $1+\{v_p\ge 2-1/(p-1)\}$，正规单位的比在 $1+\{v_p\ge2\}$。$p>3$ 时前一深度大于 $1+1/(p-1)$，用对数、除 $p$、指数得 $Y$ 在所有 $p$ 位为 $p$ 次幂。

$X$ 在任一 $r\nmid p$ 的估价在模 $p$ 为零。确实取固定潜在好扩域（度素于充分大 $p$），每个 $tA_1$ 的 $p$ 阶约化与全部驯 $f$ 标互异，固定函数的垂直常数消于 $\sum_t t^{-1}=0\bmod p$。而 $Y$ 的评值函数在特征零的全除子为
$$
 \operatorname{div}([-\ell]^*F/F)
 =\sum_{0\ne C\in E[-\ell]}\tau_{C,*}D .
 \tag{BA4}
$$
因 $[-\ell]$ 在所有旧 $2p$ 标上是恒等，旧除子严格抵消。在任一预先固定需排的素 $r$（含全部坏素）选同一潜在好域，$P'$ 的约化阶受固定剩余群阶的界。取 $\ell$ 足够大，(BA4) 的每点有非零 $\ell$ 分量，不碰 $\tilde P'$ 或 $O$。又比函数在 $O$ 精确取一，故垂直估价也为零。这些位 $Y$ 是单位。

全域 Hilbert 乘积由此给另一良位 $\mathfrak r\nmid 2p\ell f$，其中 $v_{\mathfrak r}Y\not\equiv0\bmod p$ 且 $X$ 的剩余单位部分非 $p$ 次幂。令 $\mathfrak r_K=\mathfrak r|K$；由 (BA4)，
$$
 \widetilde{P'}=S_s+vB_1+C,\qquad C\in E[-\ell]\setminus\{0\},\quad v\ne0 .
$$
三项阶互素且 $P'\in E(K)$，故分别在 $\kappa(\mathfrak r_K)$ 有理。$2,\ell$ 在 $K$ 惰性，$K$-Frobenius 在相应 CM 素层是有限域标量，各固定一个非零点即固定全层。故 $\mathfrak r_K$ 完全分裂 $E[2]$、$E[\beta]$、$E[\ell]$。这是由原 Mordell 倍点与完整双角取得的实际闭点及非剩余。原 usual 坏是否会杀 (BA3) 或 (BA4) 全部额外位，仍须由原 Selmer 类或全 $\ell$ 射线的有限—奇异比较证明；单个 Frobenius 在 $E[\ell]$ 是恒等不足以删这些位。

还有同一辅助层的精确全范数。取 $0\ne C_0\in E[\ell]$，$M_{1,\ell}=M_1(E[\ell])$。$M_1$ 在好惯性 $\ell$ 未分歧，$[-\ell]$ 在其原二次底域约化为 $\ell^2$ 次 Frobenius，导数为均匀化子 $-\ell$。这个一维形式 $\mathcal O_{K,\ell}$ 模的非零一层挠参数估价恰 $1/(\ell^2-1)$，其 Weierstrass 方程除以参数是 Eisenstein；故当地总分歧度 $\ell^2-1$。全局 CM 作用上界已是 $|(\mathcal O/\ell)^\times|=\ell^2-1$，因而每个 $\mathfrak Q_1$ 有惟一上方素，且完整非零 $E[\ell]$ 是单一 Galois 轨。两边除子 (BA4) 及 $O$ 值一准确给
$$
 Y=N_{M_{1,\ell}/M_1}\frac{F(P'-C_0)}{F(-C_0)} .
 \tag{BA5}
$$
在该 $\ell$ 位，$C_0$ 的估价严格小于 $P'-T_0$，在新域归一化后 $t(P'-C_0-T_0)$ 的估价恰一，$F(-C_0)$ 是单位。上层杯的余数域不变、单素的 $\operatorname{inv}\circ\operatorname{cor}=\operatorname{inv}$；因此 (BA5) 连同 (BA3) 未在实际 $p\mid(\ell+1)$ 的辅助层丢因子。新层的函数由原 $P'$、真二点和 $\beta$ 一层给定。把它与原 $V_{\bar\epsilon}$ 的已付单辅助有限—奇异类等同，仍需给出逐角比较；(BA5) 本身只证明了这个完整 $\ell$ 范数。

## 47. 同域二点转置和完整一轴辅助迹


在 (BA1) 的同一固定原标、两个对立研究位上取 $A=A_1$、$B=cA$（其它原基只重标单位）。$C_2=E[2]$，$H=C_2\oplus\langle A\rangle\oplus\langle B\rangle$。写 $T=S+iA+jB$，$i,j\in\mathbf F_p$。函数乘法在 $W=M_1^\times/(M_1^\times)^p$ 里用加法记。$A_\eta=\sum_{s\ne0}\eta(s)\tau_{S_s}$，$B_\pi=\sum_{a\ne0}a^{-1}\tau_{aA}$，$B_\beta=\sum_{b\ne0}b^{-1}\tau_{bB}$。各逆权用和零整提升，故对常数为零。取实二点为 $s=1$ 固定标签，则 $cA_{\bar\eta}c^{-1}=A_\eta$。用 $U=V_{\bar\epsilon}$，$\bar U=cU$，$V=V_*$、$\bar V=cV$；对 $c$ 始终在同一物理域内作用，外 $\mathbf F_p$ 系数不动。故 (AY1) 是 $2V=A_{\bar\eta}U+$常数及其真共轭，不混两研究嵌入。评值均不撞原 $f$ 本原标，因为所有 $H$ 的点阶只含 $2,p$。

先在任一有 Hilbert 配对的同一局部域取 (BA2) 的第二槽 $Y_T=F([-\ell]P'+T)/F(P'+T)$，$T\in C_2$。$X_T=(B_\pi V)(T)$ 的三个非零二点值按 $\mu_3$ 等同，真 $N_2V$ 为常数，故 $X_S=-X_0/3$；又 $\sum_T Y_T=0$。原 $y$ 有 $\mathrm{div}\,y=\sum_{T\in C_2}[T]-4[O]$，故 $-4Y_T=(A_\eta B_\beta W_0)(T)$，$W_0(T)=y([-\ell]P'+T)/y(P'+T)$，常数在比中消去。直接将群上同时平移的四项重标，$A_{\bar\eta}^\#A_\eta=4-N_2$（逆为恒等，原三非平凡频 Gauss 积为4），$N_2 U$ 为常数。因此在同一个双线性配对内严格有
$$
 \{X_0,Y_0\}=-\frac38\sum_{T\in C_2}
 \{(B_\pi U)(T),(B_\beta W_0)(T)\}.
 \tag{BB1}
$$
两边在 (BA3) 的所选 $\ell$ 位非零。写 $F^+$ 的无权全部 $\pi$ 标时只须将同一未动的素外标算子加至 $W_0$。另外 $\sum_v v^{-1}[\tau_{vB}]=-\log[\tau_B]$ 于 $\mathbf F_p[\langle\tau_B\rangle]$；令 $J=[\tau_B]-1$，$J^p=0$，真 Teich 一次本征线唯一，$J$ 的系数是 $\sum v^{-1}v=-1$。这是平移群的一次增广等式。

在 (BA3) 原选约化 $P'=S_{s_0}+v_0B$（$a_0=0$）时，还可对两槽同时沿全 $\langle A\rangle$ 平移而不损失。若 $i\ne0$，$P'+T+iA$ 的约化带非零 $\pi$ 成分，与 $F$ 的全部 $S_s+vB$ 支撑互异；$[-\ell]$ 对 $2p$ 标恒等。因此 $Y_{T+iA}$ 是单位，而首槽的全部原标评值也是单位，故它们在此 $\ell$ 位的 Hilbert 符号为一。于是
$
 \sum_{T\in C_2,\ i\in\mathbf F_p}
 \{(B_\pi V)(T+iA),Y_{T+iA}\}_{\ell}
 =\frac43\{X_0,Y_0\}_{\ell}\ne0 .
$
在这条完整和中可将 $B_\pi$ 以负号真转到另一槽。对应再加 $\beta$ 移位时，$P'$ 的非零 $\beta$ 成分使检测位置移到 $j=-v_0$；没有把该位当成 $j=0$。


## 48. 原双源同点张量的非零与真正偏移位置

沿 §47 的 $C_2,H,W,U,V,B_\pi,B_\beta$ 及全部实际标记。

现保两条起先可独立检测的真正 $p$ 轴，定义
$$
 x_T=(B_\pi V)(T),\quad y_T=(B_\beta\bar V)(T)=c x_{cT},\qquad
 Z=\sum_{T\in H}x_T\otimes y_T\in W\otimes_{\mathbf F_p} W .
 \tag{BB2}
$$
沿全 $H$ 同一平移求和的转置以及 $B_\pi^\#=-B_\pi$、$B_\beta^\#=-B_\beta$ 给
$$
 Z=\sum_{T\in H}(B_\beta U)(T)\otimes(B_\pi\bar U)(T).
 \tag{BB3}
$$
系数为一：两边 (AY1) 各除 $2$，二点 $4-N_2$ 给4，两个研究轴奇转置有两个负号。此式保留每个 $S,i,j$，没有按两个独立点分别求和。

在所选 $\pi$ 位，以 $t(A)$ 为首形式参数，在任一当地单位先除剩余的 Teich 升，再测首单位格；$p$ 次幂不给首格，故在所用单位模 $p$ 次幂上是线性函数。$\pi$-valuation 若需延到全 $W$，可补选 $\mathbf F_p$ 线性延拓；实用向量均为单位。形式 $\pi$ 位的 (BB2) 第一槽在规范不变微分下的首格是 $-f_\star^\pi(S+jB)$，其中 $f$ 是物理微分的正规 $D\log$。因为同一未分歧标 $S+jB$ 上 $\sum_a a^{-1}(i+a)=-1$，常数无贡献。对第二槽在共轭 $\beta$ 位同样得 $-f_{\bar\star}^\beta(S+iA)$，不依 $j$。因而齐次首格乘积的全 $i,j$ 和分别是两完整 étale 纤维范数，等于 $\beta_\pi f_\star^\pi(\beta S)$ 与 $\pi_\beta f_{\bar\star}^\beta(\pi S)$ 之积；此射线 $\beta S=\pi S=S$。两个源的匹配导数在二点满足三个非零处皆为 $-f(O)/3$，两个 $O$ 值均是 §42 的固定非零参照，故 $\pi\otimes\beta$ 处首格合计是 $(4/3)\beta_\pi\pi_\beta f^\pi_\star(O) f^\beta_{\bar\star}(O)$，单位于充分大 $p$。若用首格中任一 $\mathbf F_p$ 线性函数 $l$ 及其真共轭，选 $l$ 不杀 $\beta_\pi f_\star^\pi(O)$，得到同一非零平方乘 $4/3$。

同位 $\pi\otimes\pi$ 的首格和为零，因 $x_T$ 首格不依 $i$，$y_T$ 的首格有因子 $i$：所有 $S+(j+b)B$ 在 $\pi$ 未分歧，其未平移单位没有一次形式项；$\sum_i i=0$。共轭同理。逆序 $\beta\otimes\pi$ 的首格和也为零。在那里两个首项分别是
$$
 j\sum_{a\ne0} a^{-1} f^\beta_\star(S+(i+a)A),\quad
 i\sum_{b\ne0} b^{-1} f^\pi_{\bar\star}(S+(j+b)B).
$$
先对 $i,j$ 进行两次有限求和分部，用 $\sum_a a^{-1}=0$ 与 $\sum_a1=-1$，余相应完整 étale 范数的乘积，带因子 $f^\beta_\star(S)f^\pi_{\bar\star}(S)$。前者在每个二点为零：原秩二 $U$ 的匹配 $\beta$-CW$_1(O)=0$，其 $\mu_3$ 不变的对应导数及原 $2$ 范数令三个非零二点导数也为零，故 $2V=A_{\bar\eta}U$ 的 $\beta$ 处导数在全部二点仍零。另一因子同理。此论证也适用于两个首格分别先以 $g,h\in G$ 重标：$i,j$ 分离且只乘单位、$s$ 逐次在原三点间置换，逆序的两个点值照旧为零。

令 $\lambda_\pi$ 为上述 $\pi$ 格经 $l$ 后的函数。还可先把它投到 $G$ 的 $\chi=d\eta(u)$，因为 $G$ 的阶素于 $p$。对于 $g$，$g x_T=\chi(g)x_{gT}$，而正序相应的两个完整 étale 和在 $gS$ 的值等同原 $S$（只区分是否零），故正序的上述非零值不变。其余三种仍为零。写此投影为 $\lambda$，并令 $\Lambda=\lambda-\lambda c$。于是
$$
 (\Lambda\otimes\Lambda)(Z)\ne0,\qquad\Lambda c=-\Lambda.
 \tag{BB4}
$$
这可在同一个真反射素 $\ell$ 读到。取所有 $H$ 处上述原单位的 $p$ 根之 Galois 闭包。真 Kummer 对偶准许给 $G$-稳定的有限 span 指定线性函数。$M_2/M_1$ 的限制核在 Kummer 侧仅有 $de$；$\chi,\chi^c$ 均非此型。保留 (AY4) 的主单位层 Frobenius $(1,1+p)c$，将其提升乘 Kummer 群的元素；在 $\mu_p$ 上 $c$ 为负，其平方的 Kummer 读者改变 $\lambda-\lambda c$ 的任意标量倍。选取规约 $\ell^2$ 的剩余 Kummer 值时只在 $M_1$ 层使用此平方。两槽采用同一变动，所得二次多项式的最高项 (BB4) 非零，故对 $p>2$ 可避其零点；若同时避 (AY4) 的一个仿射零点，在相应非零线上的有限坏根数仍有界（或以独立自变量并取充分大 $p$）。Chebotarev 得无穷同型真 $\ell$ 使完整同点对角张量经同一剩余非幂读者的平方仍非零。这是两次数值 Frobenius 读数的乘积；若把一槽解释为有限—奇异导数，须对真正属于辅助 Euler 系统的标及范数分别核对，不能把单位对单位的 Hilbert 杯认作此乘积。

底层单标栏可见尚欠处。纯 $\chi,\chi^c$ 变动中，$u(s,i,j)=\Lambda(U(S_s+iA+jB))$ 的 $\chi^c$ 部不合原 $\mu_3$ 权而零；$\chi$ 及独立的 $d,e,u$ 迫 $u=\eta(s)i C_0$ 于 $j=0$，$u=\eta(s)i C_1$ 于 $j\ne0$，$S=O$ 或 $i=0$ 时零。整 $\beta$ 范数给 $C_0-C_1=\beta_\pi C_0$。于是 $B_\beta u$ 在 $j\ne0$ 是 $-\eta(s)i\beta_\pi C_0/j$，在 $j=0$ 为零；对方是真共轭的 $j/i$。这逐项解释 (BB3) 的全迹为何能非零，亦保留原已付 native 零中心及实际的同轴平移。仍须由原 usual 坏在相同高层或另一源支付这些偏移，才可推出目标。
## 49. 同一反射素的真实升层惯性及跨曲线杯


取原 $E_0=E_{89}$，$V_0=E_0[p]$，及 §42 的两条秩零三次扭。设 $\xi=\eta_2(u)$，其中 $u$ 为 §46 在三个非零二点上的物理标号。以 $d,e$ 分别记 $E_0[\pi],E_0[\beta]$ 的字符。用 $+$、$-$ 给两条秩零扭加以区分，使
$$
 V_i|_{G_K}=(d\xi^i)\oplus(e\xi^{-i}),\qquad i=0,+1,-1 .
 \tag{BC1}
$$
在每一条曲线的两轴取 $B_i=cA_i$；$c$ 是实际复共轭。这个正负号用于两条三次扭，与 $E_{\pm89}$ 的符号各自定义。研究素及辅助素都取 §§44–48 的真射线。于是 $\ell$ 在各曲线都好，$a_\ell=0$，$v_p(\ell+1)=1$，在共同的 $p$ 挠与三次标域上确定的 $\mathrm{Fr}_\ell=c$；若先整体共轭上方素，须相应共轭三套基。

在每一固定下层的权二新形式，排有限个 $p$ 后，残余绝对不可约，且在 $\mathbf Q(\sqrt{(-1)^{(p-1)/2}p})$ 上仍绝对不可约。这也可由 CM 两轴不同及真正交换两轴的元素看出：在该二次域与 $K$ 的合成上两轴之比的惯性像阶随 $p$ 增长，且该二次域不含 $K$。各旧坏位潜在好，惯性作用及其高分歧过滤在大 $p$ 的剩余表示中保持，故原层即剩余导子。对同一固定权、层和特征的其余新形式分别取一处不同的 Hecke 特征值，排其非零差的范数素因子；原有理新形式在这个原层没有同余伙伴。两个条件的例外不随 $\ell$ 改动。

对 $V_-$ 对应的下层新形式 $f_-$，Ribet 带符号升层给 $\ell$-new 权二、平凡特征的 $g_\varepsilon$，$U_\ell(g_\varepsilon)=\varepsilon$，$\varepsilon=\pm1$ 任取。条件是 $\bar\rho$ 绝对不可约及 $a_\ell(f_-)=\varepsilon(\ell+1)\pmod p$；剩余最小性保证新层是原层乘 $\ell$。取系数域 $\varpi\mid p$，$e_\varpi=v_\varpi(p)$，$t$ 为 $g_\varepsilon,f_-$ 的整体表示同余的最大 $\varpi$-整指数。Dieulefait–Taixés i Ventosa 定理 2、推论 3 给真实的
$$
  \rho_{g_\varepsilon}(\tau)=1+\varpi^t uN
  \quad\hbox{对适当的驯惯性生成元，}\qquad
  1\le t\le e_\varpi .
  \tag{BC2}
$$
其中 $u$ 为单位，$N$ 为秩一原始幂零矩阵。上界由两条原 Frobenius 迹 $0$ 与 $\varepsilon(\ell+1)$ 给出。该文推论 4 本身包括下层 CM，新高阶降层用在 $\mathbf Q$ 上。因而 $\rho_{g_\varepsilon}$ 与原表示不能在模 $p^2$ 全同；$\varpi^{t}/\varpi^{t+1}$ 绝不能默认就是那个整数 $p/p^2$ 层。

选同余到 $\varpi^t$ 的整基后，
$$
 C_\varepsilon(\sigma)=
 \overline{(\rho_{g_\varepsilon}(\sigma)\rho_{f_-}(\sigma)^{-1}-1)/\varpi^t}
 \in H^1(\mathbf Q,\operatorname{ad}^0 V_-\otimes k_\varpi).
 \tag{BC3}
$$
余圈律来自表示乘法，迹为零来自两行列式相同，换同余基只改余边界或共同初始标架。下层在 $\ell$ 未分歧，故该处惯性值独立于余边界。在反射基 $A_-\pm B_-$，斯坦伯格惯性把 $\varepsilon$ 线送到 $-\varepsilon$ 线，且不杀前一条线。其像线的 Frobenius 标量是 $\ell\varepsilon$，商线的标量是 $\varepsilon$。原 $H^1(\mathbf Q_\ell,V_i)$ 的未分歧线和奇异线各一维，分别取于 $\mathrm{Fr}_\ell=+1$ 与 $\mathrm{Fr}_\ell=\ell=-1$ 的本征空间；$H^2(\mathbf Q_\ell,V_i)$ 亦一维。到了 $K_\ell$，$\mathrm{Fr}_\ell^2=1$ 且 $\ell^2=1\bmod p$，两条 $H^1$ 部分各有二维。原普通 Selmer 在 $\mathbf Q_\ell$ 的条件是未分歧线。BD 定理 4.1、4.2 的可容许素另要求 $\ell^2\ne1\bmod p$；不能在本处借其一维 $K_\ell$ 识别。

### 两条秩零扭之间的一项，值在原 $V_0$

从 $\operatorname{ad}^0 V_-$ 取关于两条 $K$-CM 轴的两个非对角项。这是 $G_{\mathbf Q}$-等变投影：$G_K$ 保持每个标，$c$ 互换两个标。同一固定标架给
$$
 (\operatorname{ad} V_-)_{\rm off}
  \simeq \operatorname{Hom}(V_+,V_0)_{\rm off}.
 \tag{BC4}
$$
确实，从第二轴到第一轴的字符为 $(d\xi^{-1})/(e\xi)=(d/e)\xi$，等于 $d/(e\xi^{-1})$；相反项共轭。两边的 $c$ 均真正互换矩阵元。此关系也来自 $\rho_{g_\varepsilon}\otimes\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\xi$ 在 CM 基点的直和 $V_0\oplus V_+$：在 $G_K$ 展开四条轴，作用保持 $\xi$ 或 $\xi^{-1}$ 的张量因子，非对角才在两曲间横行。若写完整矩阵，另一个反向块和原对角项亦存在；(BC4) 是取指定 $G_{\mathbf Q}$ 直和投影。

以 $X=(B_\pi V_*)(O)$ 表 §§45–48 的同一个乘法类。它在 $G=\operatorname{Gal}(M_1/K)$ 上的真实角为 $d\xi$。$\kappa(X)\otimes(d\xi)^{-1}$ 因而给 $G$ 不动的 $H^1(M_1,\mu_p\otimes(d\xi)^{-1})$ 类，系数即 $e\xi^{-1}$。$|G|$ 素于 $p$，所以唯一下降至 $H^1(K,e\xi^{-1})$；以其共轭与 Shapiro 对应得
$$
 z_X\in H^1(\mathbf Q,V_+) .
 \tag{BC5}
$$
这里的下降直接用单个已证明不为 $p$ 次幂的 $X$。在 (AZ4) 已选的同一 $\ell$，$\kappa(X)$ 对剩余 $\mathrm{Fr}_\ell^2$ 非零，$z_X$ 未分歧，其 $\mathbf Q_\ell$ 的未分歧 $+$ 线值亦非零：在余圈上平方使该本征坐标乘 $2$。这个构造不需要把任意 relaxed 类代入。

令 $C_\varepsilon^\times$ 为 (BC3) 经 (BC4) 的像。给定惯性生成元并吸收非零单位，真惯性矩阵在 $A_-,B_-$ 基为
$$
 \frac12\begin{pmatrix}1&1\\-1&-1\end{pmatrix}
 \quad\hbox{或}\quad
 \frac12\begin{pmatrix}1&-1\\1&-1\end{pmatrix}.
$$
因此 (BC4) 之后在两个不同曲线的反射基间，惯性给非零倍的
$(A_++B_+)\mapsto A_0-B_0$。未分歧—驯惯性剩余杯公式推出
$$
 \operatorname{loc}_\ell
  (C_\varepsilon^\times\smile z_X)
 \ne0\quad \text{于 }H^2(\mathbf Q_\ell,V_0\otimes k_\varpi).
 \tag{BC6}
$$
可直接在 $H^1(I_\ell,V_0)$ 先代惯性余圈，再用未分歧 Frobenius；局部 $H^2$ 取 $\mathrm{Fr}_\ell-\ell$ 的余核，所得非零负本征线正好保留。若需 $\mathbf F_p$ 系数，择 $k_\varpi\to\mathbf F_p$ 的线性函数不消此惯性单位。其真全域作用也可放进模 $p^2$ 扩张：在 $T_0/p^2\oplus T_+/p^2$ 的下层直和作用左乘 $1+p\widetilde C_\varepsilon^\times$，填入从后者到前者的单一块。余圈律保证表示律，提升 $\mathbf F_p$ 余圈到矩阵系数的选择不影响结果。这给一个在 $\ell$ 确实分歧的系数模。

(BC6) 是新增 $\ell$ 后的全域 $H^2$ 的非零局部边界。在旧坏集 $\Sigma$ 的定位序列中，它在 $H^1(\kappa(\ell),V_0(-1))$ 的分量非零，因而它不在旧 $H^2(G_{\mathbf Q,\Sigma},V_0)$ 的像内。将单个秩零扭的斯坦伯格层换回整 $E_0[p^2]$ 也会消去该真实惯性。现有通常坏对原 Euler 类的增广阶尚无蕴涵使 (BC6) 归零。要比较这种跨曲线变形与原 usual 门，须付完整 $\ell$-Euler 因子和原 $\Sigma$ 的紧支撑比较；仅此非零局部边界在原 Selmer 有限时同样成立。

带符号的 Ribet 定理见 Dieulefait–Soto, *Raising the level at your favorite prime*, Theorem 1.8；高阶惯性与 CM 范围见 Dieulefait–Taixés i Ventosa, *Congruences between modular forms and lowering the level mod $\ell^n$*, JTNB 21 (2009), 109–118, Theorem 2 and Corollaries 3–4。BD 的本地条件见 Bertolini–Darmon, *Iwasawa’s main conjecture for elliptic curves over anticyclotomic $\mathbf Z_p$-extensions*, §2 及 Theorems 4.1–4.2。

原始来源：[Dieulefait–Soto, Raising the level at your favorite prime, Thm. 1.8](https://arxiv.org/pdf/1805.10937)；[Dieulefait–Taixés i Ventosa, JTNB 21 (2009), Thm. 2、Cor. 3–4](https://www.numdam.org/article/JTNB_2009__21_1_109_0.pdf)；[Bertolini–Darmon, 2005, §2、Thms. 4.1–4.2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/27.Main-conjecture/pub27.pdf)。这里的剩余不可约性、下层最小性和唯一同余伙伴已在应用前逐一核对；辅助素为反射 Kolyvagin 素，未借用另一种 admissible 素的局部维数。

## 50. 一次整 Bockstein 返回原坏素集合


令 $\Sigma$ 包含 $p,\infty$ 及三条固定曲线的坏素，$\ell\notin\Sigma$。取 $T=T_pE_0$、$W=T(-1)$、$\bar T=T/p$。在 $\mathbf Q_\ell$ 的算术 Frobenius 满足 $F^2=-\ell$，令 $s=\sqrt{-\ell}\in1+p\mathbf Z_p$。因 $p>2$，$T$ 是 $F=s,-s$ 两条整本征线的直和。$W$ 上 $F$ 要除以 $\ell$，相应本征值为 $-s^{-1},s^{-1}$。因此
$$
 H^0(\kappa(\ell),W)=0,\quad
 H^1(\kappa(\ell),W)=\mathbf Z/p,\quad
 \delta_\ell:H^0(\kappa(\ell),\bar W)\xrightarrow{\sim}H^1(\kappa(\ell),W)[p].
 \tag{BC7}
$$
最后的局部系数正合列边映射在负 $F$ 线上是 $(s^{-1}-1)/p$。在 §44 的 $-\ell=1+p\bmod p^2$ 射线上，这个数为 $-1/2\bmod p$。系数模 $p$ 的 $H^1(\kappa(\ell),W)\to H^1(\kappa(\ell),\bar W)$ 也是同构。

记 $A=H^2(G_{\mathbf Q,\Sigma},T)$、$B=H^2(G_{\mathbf Q,\Sigma\cup\{\ell\}},T)$。定位三角及 (BC7) 给短正合列 $0\to A\to B\to H^1(\kappa(\ell),W)\to0$。这里有限 $p$ 系数的全局上同调维数至多二，整系数取逆极限时有限群满足 Mittag–Leffler，故没有 $H^3$ 尾项。于是 $B/pB=H^2(G_{\mathbf Q,\Sigma\cup\{\ell\}},\bar T)$；$A/pA$ 同理。用 $\mathbf F_p$ 线性系数迹保 (BC6) 的非零惯性单位，记其模 $p$ 全域杯为 $\bar y_\ell$，取任一整升 $y_\ell\in B$。记系数约化为 $\mathrm{red}_\ell:H^1(\kappa(\ell),W)\to H^1(\kappa(\ell),\bar W)$。整局部边界是 $r_\ell=\mathrm{red}_\ell^{-1}\partial_\ell(\bar y_\ell)$，是 (BC6) 的非零剩余的唯一整升。因为 $p r_\ell=0$，整 $p y_\ell\in A$。更换整升只使此值改变 $p^2B\subseteq pA$；一般地，具有同一整局部边界的两个整类的 $p$ 倍之差也在 $pA$。因此它定义一个原坏集的真首格
$$
  b_\ell=p y_\ell\bmod pA
   =\pm i_{\ell,*}(\delta_\ell^{-1}r_\ell)\in A/pA.
 \tag{BC8}
$$
式中固定一种定位三角的边映射号即可固定整体正负；非退化性与该选择无关。等式由在 $0\to T\xrightarrow pT\to\bar T\to0$ 的两套定位长列取边得到：先在上层提升 $r_\ell$ 再乘 $p$ 与先在闭点取 Bockstein 逆、再从闭点 Gysin 回旧 $H^2$ 相同至三角符号。也可取闭点零次余链 $w$ 满足 $d w=p\,r_\ell$；将其提升到定位锥以修正 $p y_\ell$，模 $p$ 只剩 $w\bmod p$ 的 Gysin。

这个旧格可以在同一类辅助素中严格非零。令 $P,Q$ 为原两独立有理点，排其在饱和格的固定指数素因子。$p$ 普通非异常，$E_0(\mathbf Q_p)^\wedge_p$ 是秩一无挠格。以适于此格的物理对数为尺度，将 $\log_p(Q)P-\log_p(P)Q$ 在 $\mathbf Z_pP+\mathbf Z_pQ$ 中归一至原始元 $x$。非挠点的局部对数不为零，两点全局独立，所以此元确有非零模 $p$ Kummer 类。在 $p$ 它严格局部零，在每个固定旧坏素的 $p$ 完备群对所有充分大 $p$ 为零；实位用 Tate 修正且 $p$ 为奇。故 $x$ 有 $H^1_c(\mathbf Z[1/\Sigma],T)$ 整提升 $x_c$。这里经 Weil 配对认 $T=T^*(1)$。

在选择 (AZ4)、(BA3) 的反射素时，亦可要求 $\mathrm{res}_\ell x(\mathrm{Fr}_\ell)\ne0\bmod p$。写 $\bar x=aP+bQ\bmod p$，它来自一个实际整 Mordell 点。原两点在 $E(K)$ 张开的饱和 $\mathcal O_K$-格中也仅有固定指数：$E(K)$ 中的 $\mathcal O_K$ 关系与共轭相减，由两点的有理无关性可得所有系数为零。$p$ 充分大时，$\bar x$ 在两个轴分量均非零。$M_1$ 的素于 $p$ 次数、$M_2/M_1$ 的两个 CM 主单位及其剩余角说明这两个 Kummer 平移在所需合成域仍然可变，正如 (BA3)。它们的 $E[2]$ 立方角为平凡，而秩零 $X$ 的线带非平凡立方角，故可互相独立选择。原 $P$ 和 $\bar x$ 若在模 $p$ 成比例，两项非零条件相同；若不成比例，固定的若干非零线性（或取 $P/p$ 半点的仿射）条件只须同时避开有限条真超平面。研究 $p$ 充分大时可保持 (AZ4)、(BA3) 的旧选择。对 $\bar x$，反射平方在剩余不分歧正线上取值为两倍；故这确是同一 $\mathbf Q_\ell$ 的正线。Chebotarev 给无穷这样的 $\ell$。

紧支撑 Artin–Verdier 对偶对 Gysin 的投影公式，将 $\langle b_\ell,\bar x_c\rangle$ 化为 $\langle\delta_\ell^{-1}r_\ell,\mathrm{res}_\ell\bar x(\mathrm{Fr}_\ell)\rangle$。这里 $\bar W^{F=1}$ 是 $\bar T$ 的负线加上 $(-1)$ 扭，$\bar T/(F-1)$ 是正线；两条线在真 Weil 交错配对下正相配。因此该标量非零，且 $\langle p y_\ell,x_c\rangle$ 是 $\mathbf Z_p$ 单位。这样返回旧坏集的元素确有非零自由部分，而单个未经 $p$ 的 (BC6) 没有旧坏集原像。原秩二已经允许旧 $H^2$ 有一个这样的方向。这个结果逐一标明了 $\ell$ 阶成本及真实秩零来源，但没有推出旧 $H^2$ 的秩上界。

## 51. 原严格类上全部真实辅助素的评值


令 $D$ 为原 $H^1_c(\mathbf Z[1/\Sigma],T)$ 经忘紧支撑、系数约化所得的原严格模 $p$ 像，可只取其中自由直和格的像。如此先商去局部零次紧支撑补项。取 $\mathbf F_p$ 基 $d_1,\ldots,d_n$。原 $V_0$ 对 $G_{\mathbf Q}$ 绝对不可约，$\operatorname{End}_{G_{\mathbf Q}}V_0=\mathbf F_p$。$M_1/\mathbf Q$ 的次数素于 $p$。$M_2/M_1$ 的两主单位在 $G_K$ 的有限剩余 CM 角下平凡，而 $V_0$ 的两轴均非平凡。故对这组类限制到 $M_2$ 单射。其在 $G_{M_2}$ 上的联合评值像为 $V_0^n$：它是 $G_{\mathbf Q}$ 稳定的子空间，$V_0^n$ 为半单等型模；若像真小，某个非零 $G_{\mathbf Q}$ 模映射 $V_0^n\to V_0$ 将它消掉，与基独立矛盾。

固定 (AY4) 秩零检测及下文 (BD3) 的非零局部单位。它们与 $D$ 的剩余模均不等型：前者为原立方扭的两归纳轴，后者为二次逆 Tate 的两共轭轴。由同一等型论证，在保持这些基域与指定评值后，$V_0^n$ 上仍可独立变化。对反射 Frobenius 的提升作这一 Kummer 平移，$\mathrm{Fr}_\ell$ 在 $V_0/(c-1)=V_0^+$ 上可取 $n$ 个任意坐标；改用其平方就是 $1+c$，乘二仍满。Chebotarev 给相应真素。归一 (BC8) 的非零局部边界后，其对 $D$ 的配对向量遍历 $D^\vee$。若额外要求一个已指定的原 Mordell 线也须非零，则取得的是相应超平面的补，其线性张成仍为 $D^\vee$。故单有这些来源相同的辅助真非零向量，不会给旧 $H^2$ 的秩上界。它们在 $D^\vee$ 上共同因子化于固定一线，已经蕴含 $\dim D\le1$。

## 52. 固定权三 CM 系数的真实椭圆单位射线


在 (BC1) 的标号下，$\xi=\theta_{89}^2$。的确 $\psi_0(\mathfrak a)=a/(\eta_2(a)\eta_\delta(a)\theta_{89}(a))$；在 $\mathcal O_K/2$ 中取三次分量即 $\theta_{89}^{-4}=\theta_{89}^2$。因此 $V_-$ 的有限特征在 $89$ 为 $\theta_{89}^3$；其曲线为 $E_{89^3}$，即 $E_1:y^2=x^3+1$ 的二次扭。若 $e_1$ 为 $E_1[\beta]$ 的物理字符，$e_1^2=(e\xi)^2$，而
$$
 \chi_{\rm cyc} e_1^{-2}=(d/e)\xi
     =\operatorname{Hom}(V_{+,\beta},V_{0,\pi}).
 \tag{BD1}
$$
这是两次 inverse-Tate 的实际权。$M_1$ 含原三次标和 $\sqrt{89}$（由 $\mu_{89}$），故可在此域用一套相容的第六根尺度作 $E_1$ 与原曲线的实际同构。互换两轴须共轭所有有限标。

不用新形式变化即可构造该一维系数的同一族射线类。取 $S_s=(-s,0)$，$s\in\mu_3$；这些点在 $K$ 有理。固定有理函数
$$
 F(P)=\frac{(x(P)+1)^2}{(x(P)+\omega)(x(P)+\omega^2)} .
$$
其 $O$ 值一，偶，除子 $4[S_1]-2[S_\omega]-2[S_{\omega^2}]$。取物理不变对数 $z$，$x=z^{-2}+O(z^4)$，故 $(D^2\log F)(O)=6$。取 $0\ne B\in E_1[\beta]$ 及 $p>3$，$w_b$ 为 $b^{-2}\pmod p$ 的偶整提升，且 $\sum_{b\ne0}w_b=0$（先在 $\pm$ 对各取同一升，再调一对）。乘法群以下用加法写。$W=\sum_b w_bF(bB)$ 的模 $p$ 类有角 $e_1^2$。在 $\beta$ 的形式盘，取 $z_1=t(B)$ 是第一 LT 分点的参数。每个 $F(bB)$ 的一次项为零，二次项为 $3b^2z_1^2$；首系数总和 $3(p-1)$ 是单位，$p$ 次幂没有这个次数的首项。因此 $W$ 真为非 $p$ 幂。限制到 $M_2$ 仍非零：两主单位轴的 Kummer 限制核仅为 $de$，异于 $e_1^2$ 的大 $p$ 角。

对任何前述实际辅助素 $\ell$，$v_p(\ell+1)=1$，$G_\ell=\operatorname{Gal}(M_1(E_1[\ell])/M_1)=(\mathcal O/\ell)^\times$；满性及各 $\ell$ 位唯一总分歧由原高度二 LT 一层，且 $M_1$ 在 $\ell$ 未分歧。写 $G_\ell=H\times H'$，$H$ 为阶 $p$，$h=|H'|=(\ell^2-1)/p$，$C$ 是任一本原 $\ell$ 点。定义上面唯一 $p$ 次子层的单位
$$
 U_\ell=\operatorname{Tr}_{H'}\sum_{b\ne0} w_bF(bB+C).
 \tag{BD2}
$$
这里 Tr 是乘法范数的加法记号。$[\ell]_*F$ 与 $F$ 除子相同，因 $\ell$ 为奇数；常数在 $w_b$ 的整和中消。于是 $N_HU_\ell=\sum_b w_b(F(\ell bB)-F(bB))=0$ **精确**，因 $\ell b=-b$ 在 $E_1[\beta]$ 上且 $F$ 偶。对多个互异这类素，尚留标 $C_m$ 时同一全范数等于 $(\mathrm{Fr}_{(\ell)}-1)$ 作用于 $\sum_b w_bF(bB+C_m)$：$F(-bB+\ell C_m)=F(bB-\ell C_m)$，而 $[-\ell]C_m$ 是该 $K$-素的真 Frobenius。若先取其它 $p'$ 部分范数，该式仍成立。故全部辅助素同出一个固定函数及同一范数系。

取 $\sigma$ 生成 $H$ 并解 Hilbert 90，$U_\ell=(\sigma-1)a_\ell$。定义 $Z_\ell=-N_H a_\ell\bmod p$，换解只改变底域的 $p$ 次幂。在上层其限制等于 $(\sum_{i=0}^{p-1}i\sigma^i)U_\ell\bmod p$。在所选 $\ell$ 位留 $k_1=\mathbf F_{\ell^2}$，以真均匀化子 $\varpi$ 令 $\zeta=\overline{\sigma\varpi/\varpi}$（本地阶 $p$）。$C$ 的约化为 $O$，$bB$ 均不碰二点，故 $\overline{U_\ell}=\bar W^h$。任一 $a_\ell$ 的 $\sigma$ 商的剩余值为 $\zeta^{v(a_\ell)}$，因唯一上方素总分歧、剩余不变。于是
$$
 v_{\mathfrak Q} Z_\ell=-\operatorname{ind}_{\zeta}(\bar W^h)\pmod p .
 \tag{BD3}
$$
底域的 $e_1^2$ 投影保此值：在全部共轭位，$g$ 与 $\sigma$ 可交换，上式对 $gW$ 也成立，而其在 $k_1^\times/k_1^{\times p}$ 的值是 $e_1^2(g)W$。这也可由上层限制核的唯一非平凡 Kummer 类在此总分歧位有非零估价来核。故该真实固定射线的下降给 (BD1) 的异块局部惯性。就 $G_K$ 上两不同角及其交换的 $c$ 而言，底行 $W$ 的 Kummer 平移与 $X$、$P/p$ 的旧角可独立避零。$\mathrm{Fr}_{\mathfrak Q}^2$ 的变动用原反射幂的 $(1-c^{-1})$；$e_1^2$ 与其共轭不同，故在 (BC6) 所用的一类 $\ell$ 上可同时令 (BD3)、$\bar X$ 的剩余读者及原 $x$ 的未分歧评值均非零。以 $Z_\ell$ 及其 $c$ 共轭代 (BC4) 的首差，只要规范同一惯性单位，(BC6) 的局部边界与 (BC8) 的旧首格相同。这里不要求两全局 $H^1$ 类在所有位都相同。

## 53. 相对二点符号中的原秩二函数和真实高层读数


为保持相对符号的二点相位，取
$F_\eta(P)=\sum_{s\in\mu_3}s\,(x(P)+s)$，右侧为乘法张量 $K^\times\otimes\mathcal O_K$ 的加法记号，$s$ 系数用指定研究 $\pi$ 嵌入。$F=F_\eta+F_{\bar\eta}$。在 $\beta$ 形式盘，外嵌入下的 $s$ 等于物理 $s_\beta^{-1}$，所以未平移的 $b^{-2}$ 完整行只留 $F_\eta$。$R=(0,1)$ 是实际 $\delta$ 点，$Z_0=S_1+R=(2,-3)$。在 $\beta$ 和 $\pi$ 处，
$$
 D\log F_\eta(Z_0)
  =-6\sum_{s^3=1}\frac{s_\beta^{-1}}{2+s_\beta}=4,\qquad
  -6\sum_{s^3=1}\frac{s_\pi}{2+s_\pi}=-2
 \tag{BD4}
$$
分别成立，因 $(2+s)^{-1}=(4-2s+s^2)/9$。故 $F_\eta(\,\cdot+Z_0)$ 有真正可检测的一次 $\beta$ 权。其 $b^{-1}$ 行在固定该驯标的域上是 $e_1$，未平移的 $b^{-2}$ 行才是 $e_1^2$ 并给 (BD1)。以下通过两槽配对的原函数除子比较，分别保留两行的权。若取 $O$ 或单个 $R$，不能沿用这个首系数。

在同一物理第六根尺度运输到 $E_0$，$S_s,R$ 同样指运输后的点，$A,B$ 取两条 $p^j$ 轴标（$j=1,2$ 均可）。令 $F_b(Z)=F_\eta(Z+Z_0+bB)$，$V_a(Z)=V_*(Z+aA)$。两除子支撑彼此分离；一个含 $bB$ 非零而另一含 $aA$ 非零，固定驯标阶素于 $p$。用 $\partial\{u,v\}=(-1)^{mn}u^n/v^m$。先将 $\{F_b,V_a\}$ 在每一 $S_s-Z_0-bB$ 的剩余以规范 Miller 函数 $\psi_{S_s-Z_0,m_0}(Z+bB)$ 和恒定系数 $2sV_a(S_s-Z_0-bB)/m_0$ 消掉；在每一 $T-aA$ 的剩余以 $\psi_{T,m_0}(Z+aA)$ 和系数 $-\epsilon_*(T)F_b(T-aA)/m_0$ 消掉。$m_0=1068$ 同时杀这些驯标，$S_s-Z_0$ 因 $R$ 成分皆非 $O$。故只余 $-bB,-aA$ 两处，前者读
$-2\sum_s s V_*(S_s+aA-bB-Z_0)$，后者为其相反数（全 Weil 互反）。这里 $2V_*=A_{\bar\eta}U+$常数、$A_\eta A_{\bar\eta}=4-N_2$，且 $N_2U$ 常数在 $O$ 为零，因为 $U$ 奇、二点值在反演 $2$ 后全零。因此同一固定曲线上的真实边界为
$$
 4\,U(aA-bB-Z_0)\bigl([-aA]-[-bB]\bigr).
 \tag{BD5}
$$
特别其 $U$ 已是原秩二的完整 $V_{\bar\epsilon}$。$Z_0$ 经实际小标运输后仍是二点加 $\delta$ 点；在任一整逆权行，$U$ 奇而逆权奇，故在 $S+R$、$S-R$ 两行相同。三点 $\delta$ 迹零再给每一行为 $S$ 行的 $-1/2$ 倍，包括 §44 的高层剪切差。

在 $j=1$ 定义真正 $\operatorname{div}H_{ab}=p([-aA]-[-bB])$ 的 Miller 函数。取驯基点 $P$ 避开上面两标及其 $B$ 平移，例如 $R$。实际有限域 Tate–Lichtenbaum 配对给
$$
 \left(\frac{H_{ab}(P+B)}{H_{ab}(P)}\right)^h
   = e_p\bigl(-aA+bB, [(-\ell-1)/p]B\bigr)^{\pm1}\quad \text{于 }k_1.
 \tag{BD6}
$$
这是点值的约化；整体符号取决于 Weil 配对规范。$\mathrm{Fr}_{k_1}=[-\ell]$ 在真实 $p^2$ 挠上成立，故 Kummer($B$) 的未分歧评值恰给第二个括号。若暂取随标的 $bB$ 代 $B$，真指数是单位倍的 $ab$。将 $H_{ab}(P+B+C)/H_{ab}(P+C)$ 如 (BD2) 沿 $H'$ 取范数，其 $H$ 整范数也是一：$[-\ell]$ 固定 $-aA,-bB,P,B$，对上下同一 $H_{ab}$ 的推前只多同一常数。再如 (BD3) 取 H90 下降的第二槽 $Y_{ab}$，得
$v_{\mathfrak Q}Y_{ab}=u_\ell a\bmod p$，其中 $u_\ell\in\mathbf F_p^\times$ 与 $a,b$ 无关。这是有估价的真正第二槽。

在 $j=2$，把 $Y_{\bar a,\bar b}$ 从底层限制到 $k_2=\mathbf F_{\ell^{2p}}$ 所在非分歧局部高层，其估价不变（$k_i$ 指剩余域）。$a\in\Delta,\ v\in(\mathbf Z/p^2)^\times$。给两份相同的 (BD5) 留值分别在 $aA+v(B+pA)$ 与 $aA+vB$；每对与同一底标 $Y_{\bar a,\bar v}$ 取 $p^2$-Hilbert 符号，再给真首权 $a^{-1}v^{-1}$。按 (AY3) 的 $w=v/(1+pv/a)$ 换标，$\bar w=\bar v$，故两测试是同一个实际元素。标量 $1+pv/a$ 对 $U$ 点值施其平方，逆 $v$ 权施其逆；相减后有一个 $p$ 因子，余式仅取估价模 $p$。于是 $v(Y_{\bar a,\bar w})a^{-1}=u_\ell\bmod p$ 给出的完整真 Hilbert 求和，正是 $4u_\ell$ 倍 (AY3) 在 $-Z_0$ 盘的 $p$-阶读数（取一致的局部 $p^2$ 次根及符号）。这里单参数的高层读数采用旧 $k_2^\times/(k_2^\times)^{p^2}$ 与同一个均匀化子；没有把二次底层 H90 的估价擅升模 $p^2$。该差在已付反射素非零。要从原坏消去它，还须支付修边后相对 $K_2$ 符号的整下降及同轴剪切：原 usual 条件只杀未剪切行，二点剩余 (BD5) 相消的整体不能逐处拆零。

## 54. 同一 Miller 射线的全局根类及原 p 位消失


仍在含 $\mu_p$ 的同一 $M_1$ 及其真实 $p$ 次 $\ell$ 射线层 $L$。约定 $d_\ell\in M_1^\times/(M_1^\times)^p$ 为该射线的 Kummer 根类；以一个真实 $\ell$ 位归一 $v_{\mathfrak Q}(d_\ell)=1\bmod p$。此归一存在，因为 $L/M_1$ 在该位为完全驯分歧的 $p$ 次扩张，而当地所有单位类所给的 Kummer 扩张均未分歧。

先选 $\operatorname{div}H_A=p([A_1]-[O])$ 以及相应 $H_B$。$[-aA_1]-[-bB_1]$ 与 $-a([A_1]-[O])+b([B_1]-[O])$ 的度、Abel–Jacobi 像分别相同，故
$$
 H_{ab}=c_{ab}H_A^{-a}H_B^b G_{ab}^p .
$$
各函数在 $M_1$ 定义。$G_{ab}$ 的极零只在这些真 $p$ 标。把任意这类函数的同一算子写作
$$
 \mathcal L(H)=N_{H'}\frac{H(P+B+C)}{H(P+C)} .
$$
只要其除子支撑在底层 $p$ 标，$[-\ell]$ 固定该除子并固定 $P,P+B$，故 $N_H\mathcal L(H)=1$；所差的推前常数在同一比式中准确消去。$P=R$ 避开这里真点。于是上述 $p$ 次幂的 H90 下降模 $p$ 确为零，得到 $Y_{ab}=-aY_A+bY_B$。在 $r\nmid p\ell$ 的潜良模型，标记 $P+C$ 与 $P+B+C$ 带非零的 $\ell$ 部，与 $p$ 挠除子分离；竖常数在比式相消。$H'$ 范数仍为单位。各 $r$ 未分歧于 $L/M_1$，若为惰性则范数估价为 $p$ 倍，若全裂则 H90 的 $\sigma$ 商为单位迫全部共轭估价相同，仍是 $p$ 倍。

实际上该下降可精确求到一维。对上面三个 $H$，写 $\operatorname{div}H=pD$，$\deg D=0$。平移给 $(\tau_{-B,*}-1)D$ 的度与 Abel–Jacobi 像均为零，故对 $M_1$ 上的函数 $G$ 和常数 $c_0$ 有
$$
 H(Z+B)/H(Z)=c_0G(Z)^p .
$$
令 $J=N_{H'}G(P+C)$，得 $\mathcal L(H)=c_0^h J^p$。因其 $H$ 范数为一，$\xi_0=c_0^hN_HJ\in\mu_p$。若 $D_\sigma=\sum_{i=0}^{p-1}i\sigma^i$，则
$$
 (\sigma-1)D_\sigma=p-N_H,\qquad
 \mathcal L(H)=\xi_0\,\frac{\sigma(J^{D_\sigma})}{J^{D_\sigma}}
$$
（群环作用采用指数记号）。$N_H D_\sigma J$ 是 $N_HJ$ 的 $p(p-1)/2$ 次幂，模 $p$ 消去。取 $\sigma a_0/a_0=\xi_0$ 后 $a_0^p\in M_1$，$N_Ha_0=a_0^p$，故实际 $Y(\mathcal L(H))$ 落在 $\ker(M_1^\times/p\to L^\times/p)=\mathbf F_p d_\ell$。这里 $M_1^\times/p$ 表模 $p$ 次幂。用 (BD6) 在一处准确的估价决定整条线，遂有
$$
 Y_{ab}=a u_\ell d_\ell,\qquad Y_B=0\qquad\text{在 }M_1^\times/(M_1^\times)^p ,
 \tag{BD7}
$$
$u_\ell\ne0$ 依赖一致的 Weil 与射线定向。这一全局等式只需在被 $p$ 乘过的剪切差里使用，无须将其擅自升成模 $p^2$ 等式。

该 $d_\ell$ 的真实 $p$ 地杯有确定值。$E_1$ 在研究 $p$ 良，$E_1[\ell]$ 在 $p$ 未分歧。因此 $L/M_1$ 在各 $p$ 位未分歧，升到真正单野 $L_\pi$ 后仍然未分歧。当地不分歧扩张对单位的范数满，故任一本地单位同 $d_\ell$ 的 $p$ 次 Hilbert 配对都为一。原 $R_\pi[V_*]$ 的各标在 $p$ 处确为单位：驯除子的极零含非零的 $89$ 部，所取 $p$ 挠自变量或只加 $2\delta$ 标的自变量与它不相交；归一 $O$ 值确定竖常数。于是抽去已付的 $p$ 后，将全 $\beta$ 本原纤维推到 $L_\pi$ 的原 $R_\pi[V_*]\cup d_\ell$ 在每个 $p$ 位均零。其它 $r\nmid p\ell$ 同样以真 $\ell$ 射线的未分歧性和原椭圆单位的无极零给零。后一单位性也可对 $R_\pi[V_*]$ 的 $X_2(\beta^2 A_2)-X_2(\beta A_2)$ 表示核验：潜良后 $r\ne p$ 保留非零 $p$ 挠部，原驯支撑的 $p$ 部全零；同一规范的竖因子在差中消去。因此在指定一处的 (AZ4)、(BD6) 非零与其余 $\ell$ 上方素的完整不变量和相消相容。秩零的裸射线类、(BD1) 的权三固定母、(BD5) 的成对原秩二剩余以及 (BD7) 的实际 $p$ 端各有其明确来源；这些等式仍未给出原 usual 坏迫指定单独剪切杯为零的同源映射。

## 55. 同一秩零椭圆单位派生的指定普通位非零及共轭位严格零

取 $K=\mathbf Q(\omega)$，$\delta=1+2\omega$，$h=89\delta$，$f=2h$，$m_0=1068$。用 (BC1) 的物理轴 $d,e$，$de=\bar\chi_{\rm cyc}$，三次驯角色 $\xi$，以及 $V_0=E_{89}[p]$、$V_+=E_{89^5}[p]$、$V_-=E_{89^3}[p]$。取原普通分裂射线 $p=\pi\beta$、$\pi\equiv1\bmod4$、$\pi\equiv-2^{-1}\bmod h$，保留 (AY4)、(BC1) 的非异常单位根，去掉固定有限例外。$\Sigma=S\cup\{p,\infty\}$，$S$ 含所有旧坏素，独立于辅助素 $\ell$。$M_1=M'(E_{89}[p])$，$M'=K(i,E_{-89}[2f],\mu_{1068})$，$[M_1:K]$ 素于 $p$。取 (AY4)、(BD3) 同时检出 $X,W$ 的实际反射素，$\ell\equiv-1\bmod m_0$，$-\ell\equiv1+p\bmod p^2$，选定 $\mathrm{Fr}_\ell|_{M_1}=c$，$c$ 为物理复共轭。

原 $X=\sum_{a\in\mathbf F_p^\times}a^{-1}V_*(aA_1)$ 下降为 $x\in H^1(K,e\xi^{-1})$，$cx\in H^1(K,d\xi)$；两乘法角分别为 $d\xi,e\xi^{-1}$，两上同调系数相乘为 $\mu_p$。在 $\mathbf Q$ 上这是 (BC5) 的 $z_X$。固定 Weil 配对定向后，交叉乘与 Weil 配对只差固定非零因子。旧坏位 $r\ne p$ 的固定当地椭圆点群对充分大 $p$ 没有 $p$ 挠，故 $V_+^{G_r}=0$；对偶亦然，Euler 公式给 $H^1(\mathbf Q_r,V_+)=0$。其它良位 $r\nmid p$ 两未分歧类的杯为零。全域 Weil 自杯 $z_X\smile z_X$ 各地不变量和为零；唯一有理研究 $p$ 位，两同轴配对为零，两个交叉项因上同调与 Weil 各出一次负号而相同。两轴非异常，局部一阶上同调各一维。$x_\pi\ne0$ 已由 (AY4) 第一 LT 分次付出，故 $(cx)_\pi=0$，即 $x_\beta=0$。

在 (BD2) 改用 $V_*^c$，取 $b^{-1}\bmod p$ 总和零的奇整提升，于真正生成元 $B_1=cA_1$ 求值。全部辅助标 $bB_1+C_\ell$ 都保留；$-\ell$ 固定原驯标及 $B_1$，$H$ 范数准确等于一。按 (BD3) 循环下降并取 $e\xi^{-1}$ 乘法角，得 $z_\ell=Z_\ell(X^c)\in H^1(K,d\xi)$。$G=\operatorname{Gal}(M_1/K)$ 与射线的 $H$ 交换，(BD3) 对所有共轭位等变，而 $|G|$ 是 $p$ 单位，故真角投影保有
$$
v_{\mathfrak Q}Z_\ell(X^c)
 =-\operatorname{ind}_\zeta
   ((\overline{X^c})^{(\ell^2-1)/p})\pmod p.
$$
在选定反射位 $\overline{X^c}=\bar X^\ell$。$(\ell)$ 在 $M_1/K$ 全裂，其中一槽为单位，另一槽有上述估价。因此
$$
\operatorname{inv}_{(\ell)}(x\smile z_\ell)
 =u_\ell\big(\operatorname{ind}_\zeta
       \bar X^{(\ell^2-1)/p}\big)^2\ne0,
 \qquad u_\ell\in\mathbf F_p^\times.
\tag{BE1}
$$
这里的 $u_\ell$ 是局部配对单位，不是 (BC8) 的旧 $H^2$ 类 $b_\ell$。

对每个 $g\in G$，两乘法本征角 $d\xi$ 与 $e\xi^{-1}$ 相乘正好是 $\bar\chi_{\rm cyc}$，即所选根基的 Tate 变化。所以每个共轭完备域的 **Brauer 不变量** 都相同。亦可直接因杯来自 $K$，各局部限制次数一，得全和为 $[M_1:K]$ 倍的 (BE1)。分母为单位。在旧坏位可同样于 $K_v$ 用固定当地 $p$ 挠最终为零；其余 $r\nmid p\ell$ 原源未分歧，真 $\ell$ 标不碰驯支撑，(BD2–3) 的 H90 在其它良位给 $p$ 的倍估价。故全域互反与 $x_\beta=0$ 给
$$
\operatorname{inv}_\pi(x\smile z_\ell)
 =-\operatorname{inv}_{(\ell)}(x\smile z_\ell)\ne0.
\tag{BE2}
$$
$d\xi$ 在 $\pi$ 为形式普通线，该一维 $H^1$ 全为 finite。

还可对未改动的同一 $z_\ell$ 付出另一研究位。在 $\mathfrak Q\mid\ell$，$L/M_1$ 为所选全分歧 $p$ 次射线。$Z_\ell=-N_H a$ 本来就是局部范数，整线性组合及共轭仍是范数。$M_{1,\mathfrak Q}$ 含 $\mu_p$，其乘法群模 $p$ 次幂二维，Hilbert 配对交替完美。若 $d_{\ell,\mathfrak Q}$ 是此扩张的 Kummer 根类，范数线为
$$
 d_{\ell,\mathfrak Q}^{\perp}
       =\mathbf F_p d_{\ell,\mathfrak Q}.
$$
射线层在 $c$ 下稳定，故 $z_\ell,cz_\ell$ 同属这条线，在 $\ell$ 处总 Weil 自杯为零。将两者按 Shapiro 合成为 $H^1(\mathbf Q,V_+)$，其余旧坏处 $H^1=0$、其它良位均未分歧；全域自杯只剩唯一有理 $p$ 位的两倍完美交叉配对。(BE2) 已证 $z_{\ell,\pi}\ne0$，迫 $(cz_\ell)_\pi=0$，即未经增减的
$$
                  z_{\ell,\beta}=0.
$$
这个真实类在 $\ell$ 处 transverse，在两研究位 finite，于 $\pi$ 非零。所证是指定秩零伴曲来源、完整射线和各研究位的实际性质；尚未将原 $E_{89}$ 的 $I^4$ 或通常坏条件转成对此类的消失。


## 56. 两种带符号升层首差与同一个全域 CM 射线类

令 $f_-$ 为 $E_{89^3}$ 的固定权二平凡特征新形式，$\Sigma=S\cup\{p,\infty\}$ 同前，$S$ 固定，排除可变辅助素 $\ell$。Weston, *Unobstructed modular deformation problems*, Proposition 2.2、Theorems 5.4–5.5 及其证明给
$$
 H^2(G_{\mathbf Q,\Sigma},\operatorname{ad}V_-)=0
$$
于全部充分大的研究 $p$ 满足 $a_p^2\not\equiv1\pmod p$。用的是原证明实际得到的 $H^2$ 消失，而非由环光滑逆推。原文无非 CM 假设；剩余绝对不可约性由 (BC1–2) 核实。$E_{89^3}$ 有有理二点 $(-89,0)$，故奇良 $p$ 的 $a_p$ 为偶；充分大的 $p$ 由 Hasse 界及偶性排除 $a_p\equiv\pm1\bmod p$。此处 $\operatorname{ad}$ 为完整伴随。原始来源：[Weston](https://arxiv.org/pdf/math/0212091)，尤其 pp.10–11 的实际消障碍证明、§2.2 的定义和 Proposition 2.2；其中固定伴随 Selmer 输入为 Diamond–Flach–Guo 的定理。Weston 亦明确说明算术规范适用，本处伴随不因转为该规范而改变。

取
$$
 M=(\operatorname{ad}V_-)_{\rm off}
        =\operatorname{Ind}_K^{\mathbf Q}L,\qquad
 L=(d/e)\xi=\bar\chi_{\rm cyc}e_1^{-2},
$$
其中 $e_1$ 是物理 $E_1:y^2=x^3+1$ 的 $\beta$ 轴。它同时是 $\operatorname{Hom}(V_+,V_0)_{\rm off}$。非对角项是直和分量，投影分母素于 $p$。故 $H^2(M)=0$，$H^0(M)=0$，复共轭交换两线，负特征维一。全局 Euler 公式
$$
 h^0-h^1+h^2=-\dim M^{c=-1}
$$
及 Shapiro 给
$$
          H^1(G_{K,\Sigma_K},L)=\mathbf F_p w.
\tag{BE3}
$$
这里 $w$ 是 (BD1–3) 的固定二次逆 Tate 椭圆单位类。其 $\beta$ 处的 $U^2$ 首项非零，旧集之外无额外支撑。$L$ 在 $\beta$ 处惯性角为 $\bar\chi_{\rm cyc}^{-1}$，其 Cartier 对偶惯性角为 $\bar\chi_{\rm cyc}^2$；对本处充分大 $p$ 二者均非平凡，故 $H^1(K_\beta,L)$ 一维并由 $w_\beta$ 生成。

对 (BC3) 取 $k_\varpi$ 系数，令 $c_{\ell,\varepsilon}$ 为 signed level-raised $g_\varepsilon$ 的真实首差经 (BC4) Shapiro 后的 $\beta\to\pi$ 分量。$K$ 上只新增一素 $(\ell)$。$H^1(I_{(\ell)},L)^{\mathrm{Fr}_{(\ell)}}$ 一维，因 $\mathrm{Fr}_\ell^2$ 在 $L$ 上恒等、$\ell^2\equiv1\bmod p$。(BC2) 给 $c_{\ell,\varepsilon}$ 的惯性非零；(BD3) 及同一次辅助素选择给固定 $Z_\ell(W)$ 同样非零。唯一 $u_{\ell,\varepsilon}\in k_\varpi^\times$ 匹配两者，差在 $(\ell)$ 未分歧，故由 (BE3) 是 $w$ 的倍数。

$K_\beta$ 上 $V_-$ 的 $\beta$ 轴为形式，$\pi$ 轴为 étale。$a_p(g_\varepsilon)\equiv a_p(f_-)\not\equiv0\bmod\varpi$，老形式与两种新形式均为 ordinary，实际有稳定形式线和未分歧商。模 $\varpi^t$ 的同余识别形式线，因在惯性可取一个两剩余本征值相异的元素，以同余算子的特征投影检测。作模 $\varpi^t$ 恒等的局部换基，使两稳定线一致；这只给首差加余边界。因此从形式到 étale 的非对角首差在此处为零。代入 (BE3) 确定旧线系数，即有**全域**等式
$$
 c_{\ell,\varepsilon}
  =u_{\ell,\varepsilon}\left(
     Z_\ell(W)-
      \frac{\operatorname{loc}_\beta Z_\ell(W)}
           {\operatorname{loc}_\beta w}\,w
                         \right)
\tag{BE4}
$$
于 $H^1(G_{K,\Sigma_K\cup\{(\ell)\}},L)\otimes k_\varpi$。两符号在同一惯性规范下给同一类，分式是在明确的一维空间取系数。这里不是只匹配一个局部惯性边界；旧全域差、整个旧空间和 $\beta$ 位的实际 ordinary 规范都已确定。

这条全域同一性约束的是 $H^1(\operatorname{Hom}(V_+,V_0)_{\rm off})$ 中的首差。$H^2(\mathbf Q,V_0)$ 的维数仍由原 Selmer 问题决定，§51 的全部严格类评价结论没有被这条伴随旧线取代。

§57 起续于[原整 Picard 杯与一次负 Tate 返回](R1078-original-picard-cup-and-tate-shifted-return.md)。
