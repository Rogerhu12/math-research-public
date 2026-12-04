# 实际模三与模 p 联合像的算术尖点

日期：2026-12-05；Astra-serre-c19f8e22-20261205。此为路线去重核验，不新增独立的异常素数排除。

设 $E/\mathbf Q$ 非 CM，$j(E)$ 整，$p>37$、$p\equiv1\pmod{12}$ 为异常素数。同一 $E$ 的实际模 $3p$ 像 $H$ 定义的模曲线在 $\mathbf Q$ 上只有一个算术尖点轨道。这里允许两个除法域有非平凡交，故没有把实际联合像误换为两个正规化子的直积。

## 1. 两个实际像及共同商

[R15 §1(3)](../results/R15-ramification-splitting-and-cube-numerator.md) 给 $j(E)=t^3$、$t\in\mathbf Z$。[R1320 §1](../results/R1320-original-three-Cartan-quotient-and-entangled-discriminant.md) 给实际 $E[3]$ 的射影像为八阶二面体群 $D_8$，其保留分拆来自非分裂 Cartan。该满性还用 R1320 已核的 Lemos 两个排除；不只由 $j$ 为立方推出。

写
$$
N_\ell=\mathbf F_{\ell^2}^{\times}\rtimes\langle\tau_\ell\rangle,\qquad
\tau_\ell(x)=x^\ell .
$$
模三实际像就是 $N_3$：射影阶四旋转的任一线性提升在 $\mathbf F_9^\times$ 中阶八，故已含标量 $-I$。模 $p$ 的本范围实际像是 $N_p$。因此 $H$ 向两因子均满，Goursat 引理将 $H$ 写为它们在共同商 $Q$ 上的纤维积。

$|N_3|=16$，所以 $Q$ 是阶至多十六的 $2$ 群。$p$ 端 Cartan 的循环像若阶至多四，$\tau_p$ 对它取 $p$ 次幂；因 $p\equiv1\pmod4$，此作用平凡，$Q$ 交换。若 $Q$ 不交换，循环像必阶八、指数二，故 $|Q|=16$、$Q\simeq N_3$。$N_3$ 唯一阶八循环群是 $\mathbf F_9^\times$：外元素满足 $(a\tau_3)^2=N(a)$，故其阶至多四。外陪集在此阶八循环群上的作用为三次幂，与生成元选择无关；而 $p\equiv1$ 或 $5\pmod8$，矛盾。因此 $Q$ 交换。

$N_\ell$ 的交换化由 $\det_\ell$ 和 Cartan 商号 $\varepsilon_\ell$ 给出
$$
N_\ell^{\mathrm{ab}}\simeq\mathbf F_\ell^\times\times C_2 .
$$
确切地，Cartan 内的交换子为 $(\ell-1)$ 次幂子群，恰为范数一群。故 $Q=C_2^r$、$r\le2$。

## 2. 真纠缠最多一条且在 p 端为 Cartan 商号

$p$ 端全部二次域由 $\mathbf Q(\sqrt p)$ 和实际 Cartan 商域 $K$ 生成。它们都在三未分歧：前者因 $p\ne3$，后者由 R15 (1.1) 及 $(-p/3)=-1$。三端的行列式域 $\mathbf Q(\sqrt{-3})$ 在三分歧，所以不可能是共同商的二次子域。若 $r=2$，它必出现，故 $r\le1$。此处没有排除三端两个号的某个乘积。

由 [R1898](../results/R1898-original-projective-division-tower-and-minimal-anticyclotomic-base.md) 的本位论证，本范围的 $E/\mathbf Q_p$ 经至多二次扭后好约化：潜在好缺陷 $e\in\{1,2,3,4,6\}$，且 $e\mid p+1$、$p\equiv1\pmod{12}$，只剩 $e=1,2$。故 $E[3]$ 在 $p$ 的惯性落在标量 $\{\pm I\}$；这两个标量被三端整个交换化杀掉。$p$ 端的行列式二次号在 $p$ 分歧，$\varepsilon_p$ 在 $p$ 未分歧，故唯一可能的非平凡共同二次号在 $p$ 端恰为 $\varepsilon_p$。

## 3. 原始向量的真联合轨道

CRT 将模 $3p$ 的原始向量集合识别为
$$
(\mathbf F_3^2\setminus0)\times(\mathbf F_p^2\setminus0).
$$
$N_3\times N_p$ 在其上传递。若有上节的一条纠缠，对任意目标向量 $v\in\mathbf F_{p^2}^\times$，线性变换
$$
x\longmapsto(v/v^p)x^p
$$
固定 $v$ 且翻转 $\varepsilon_p$。所以可以用这个目标稳定子修正任一送点元素的不匹配符号，而不动目标点，得到 $H$ 的传递性。再取全局 $\{\pm1\}$ 商亦传递。

$H$ 含 $(-I,-I)$，因为两端的 $-I$ 在共同交换商中都为一。又由同一原曲线的 Weil 配对，$\det H=(\mathbf Z/3p)^\times$。

## 4. 几何轨道与算术轨道的区别

满水平 $\Gamma(3p)$ 的几何尖点用模 $3p$ 原始向量除全局 $\pm1$ 标记；因此 $X_H$ 的几何尖点为该集合的 $(H\cap\mathrm{SL}_2)$ 轨道。沿 [R4 §2](../results/R4-runge-cover-obstruction.md) 的 Tate 尖点作用，圆分元素 $\delta$ 以
$$
\operatorname{adj}(g)=\det(g)g^{-1},\qquad g\in H,\quad\det g=\delta
$$
作用。这一式在 $\mathbf Z/(3p)$ 上仍由同一满水平基变换给出。

需检查伴随矩阵确保持实际 $H$，不能仅由行列式满作断言。对两端各自，Cartan 乘法型的 $\operatorname{adj}(m_a)=m_{a^\ell}$，半线性型的 $\operatorname{adj}(g)=-g$。它们均保 $\det_\ell$ 和 $\varepsilon_\ell$；故保上一节所有可能的共同商关系。又 $\operatorname{adj}$ 为对合，所以这些圆分作用与 $H\cap\mathrm{SL}_2$ 一起给出的恰是 $H$ 的全部轨道。

由 §3，算术尖点轨道数恰一。通常 Runge 的严格不等式需要尖点轨道数大于包含无穷位的 $|S|$，此处仍不满足。该计数没有排除其它除子或另加算术结构，也未限制异常素数的投影；不能再次把“三水平增加几个几何尖点”登记为本分支的 Runge 出口。
