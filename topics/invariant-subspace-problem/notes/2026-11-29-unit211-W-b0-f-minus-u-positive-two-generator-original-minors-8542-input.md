# FIRST：W/b0 的 f−u 正阶、原首一 v 二次与同点 2×8 完整原输入

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。
状态：新自含源，尚未执行。首次只允许本篇固定输入；
不重复旧特征零 fu 的六个投影、两次 QQ 消元或任何已冻原目标。

## 1. 唯一源与预算

源：
[2026-11-29-unit211-W-b0-f-minus-u-positive-two-generator-original-minors-8542.py](2026-11-29-unit211-W-b0-f-minus-u-positive-two-generator-original-minors-8542.py)。

- 29183 字节；
- SHA256 `23596b36c5128aede555a09a241dc3ff73db4a853f97a071f3a6677966dd4f3d`；
- Python / python-flint，自含，零执行依赖；
- 从最初 `START` 起绝对120秒、1 GiB地址空间，外层至多135秒；
- 固定素数1009；只有一次固定 k 投影，不换素数、方向或目标；
- 只保存定义、参数、profile/SHA 与小执行记录，不保存可重算系数证书。

这里的“尚未执行”包括新的原 Gram、29个标量、投影和全部有限域目标。
算术函数的文本可以沿用已实测接口；没有执行任何旧目标前缀。

## 2. 已付范围和整个新条件图

使用当前正确 W、$b_0=0$、固定 $p+q=2$ 规范。
先行结论已给完整归一坐标整、原权单位、$P_{02},D,\lambda,t$ 的1009单位。
本次假设 $v(f-u)>0$，在同一个剩余域施 $f=u$。
没有假设 $\mu=2\lambda-3$ 是单位；没有假设 $G_{36}$ 是1009单位。

完整纯纸来源是
[fu 剩余图的真均值单位与同 v 二次环境](../results/R150-appendix-unit211-W-b0-fu-residue-complete-mean-units-and-same-v-monic-two-environment.md)。
它从原
$$
E_1-(bE_B+cE_C)+(1-\ell)E_0=2bc\,t(4x-4u-t)
$$
先给 $x=u+t/4$。令
$$
v=t-2,\quad \xi=y-1/2,\quad \theta=u-\ell Q,\quad
r_0=e+(1-\ell)Q=\theta-\delta,
$$
$$
H=(1-\ell)\delta u-m\theta,\qquad
P=(2\ell-1)\theta^2+2mu\theta-\delta u^2.
$$
全部真均值给 $\theta,v,r_0,H$ 非零，逐零支证明已在该文列明。
这些单位只在本次整个 fu 剩余图使用，不外推为全 W 单位。

由 $E_0$，$\xi=-uv/(4\theta)$。普通原多项式身份为
$$
q_v=v^2+\frac{4\theta r_0}{H}
 =\frac{4\theta\delta}{H}E_{Bo},
$$
$$
F=r_0P-2\theta(r_0-Q/2)H
 =P\delta E_{Bo}-2\theta H E_{Be}.
\tag{1}
$$
反向 $E_{Bo}=Hq_v/(4\theta\delta)$，
$E_{Be}=Pq_v/(8\theta^2)-F/(2\theta H)$。
所以整个原 mean 商被准确运输到 $F,q_v$；
原 $E_1$ 的 dual 平方始终是 $-4ud_1$。

## 3. 同一 v 的原谱恢复，不倒线性头

源只按准确 W 权定义生成
$$
u=e+1,\quad Q=ek,\quad V_{\rm bar}=uk+2,\quad
\ell=\frac{u((k+2)^2-2ek)}{kV_{\rm bar}},
$$
$$
\delta=1-Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,
\quad bc=M/(4\delta),
$$
$$
T_0=2u-\ell Q-2u^2,\quad J=2u(1-u)+\ell Q,\quad
A_*=4uQ-J,\quad \Phi=T_0+4u-4+Q,
$$
$$
P_{02}=(2-3u)(2u-\ell Q)-Qu+2u^3,
\qquad \kappa=uQ\ell/A_*.
$$
置
$$
a_c=u(1/2-\ell)+2bc,\quad a_v=bc\,r_0/\theta.
$$
完整原 N0/P1 与 $E_0=0$ 给
$$
\lambda=\lambda_c+\lambda_vv,\quad T=T_c+T_vv,
$$
$$
P_{02}\lambda_c=T_0+Q[u(\ell-1/2)+2bc],\quad
P_{02}\lambda_v=Qa_v,
$$
$$
P_{02}T_c=T_0a_c-\ell P_{02}-2bc\Phi,\quad
P_{02}T_v=T_0a_v-bc\Phi.
\tag{2}
$$
源从完整四行 true Gram 重新构造 $N_4(g_0)$ 和三次 P jet，
在普通 $\mathbb Q(u,k)[v,\rho]/(\rho^2-\delta)$ 中分别完整返回
$N_4(g_0)=2\lambda P_{02}$、$P_j=3wP_{02}$。
所有分母检查只使用旧权单位与 (1) 已付的 $\theta,r_0,H$。

原 $b_0=2mA_*\mathcal L$，其中
$$
\mathcal L=T-\kappa(2\lambda-3)=L_0+L_1v.
$$
$L_0,L_1$ 及其共同零面全部保留，$L_1$ 从不反演。
实际 $t=v+2$ 开图不作为新的纯权逆输入；
本模型保留其可能附加的非物理点，只会使必要覆盖更大。

## 4. 完整原值和所有同点二阶 minors

采用原四行
$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r,s_G),\quad
g_B=(p,r,0,t),\quad g_C=(q,s_G,t,0),
$$
$$
A_1=2u-2V+2bct,\quad
r=X-(1-\ell)p-ct,\quad s_G=Y-(1-\ell)q-bt.
$$
源保普通 v 多项式，不先用 $q_v$ 抹掉原式。
以真正 dual 乘法和 $\tau=(1-\ell,1,b,c)$ 形成完整
$$
N_1=\mathcal N_1-4\lambda wP_{02},
$$
$$
N_S=bN_4(g_B)+cN_4(g_C)-2\lambda P_{02}(\ell+2T+A_\lambda),
$$
$$
P_S=bP_2(g_B)+cP_2(g_C)-P_{02}(\ell+3T+3A_\lambda+B_\lambda).
$$
其 $\rho$ 奇部实际检查为零。它们和 $\mathcal L$ 的全部系数
都来自同一组 (2) 的值参数。

对四条原式 $F_j=(\mathcal L,N_1,N_S,P_S)$ 各乘 $1,v$，
作首一短除
$$
v^{s_i}F_{j_i}=Q_iq_v+a_i+b_iv.
$$
每次完整乘回普通原 v 多项式，得到真实 $2\times8$ 原列。
对全部28对列，直接返回
$$
\det(c_i,c_j)=b_jv^{s_i}F_{j_i}-b_iv^{s_j}F_{j_j}
 -(b_jQ_i-b_iQ_j)q_v.
\tag{3}
$$
由 (1) 和 $\mathcal L=b_0/(2mA_*)$，每个 minor 精确返回六个原源
$$
(E_{Be},E_{Bo},b_0,N_1,N_S,P_S).
$$
连同 F，共29条新的纯权必要式。没有把各自 norm 的根拼为同一 v。
首对列 $(\mathcal L,v\mathcal L)$ 的 minor 明确为
$$
N_L=L_0^2+\frac{4\theta r_0}{H}L_1^2.
\tag{4}
$$
同一个自由二次代数保证矩阵是原理想的完整模像；
本次仅以 minors 的必要性做整个原边界的排除，不声称原六式足以定义完整物理解。

## 5. 清分母后的一次固定投影与完整常数域

先对六个普通原多项式逐个取完整纯权分母 $d_i$，
得到普通原分子 $\bar F_i=d_iF_i\in\mathbb Q[u,k,v]$。
对每条标量的六原乘子同时清分母，返回
$$
T_j=\sum_{i=0}^5\Omega_{ji}(u,k,v)\bar F_i.
\tag{5}
$$
仅剥除已经证明的纯权单位支持，保留完整乘积
$T_j=U_jP_j$。每一项重新完整返回；未知头和内容从不剥除。
实际有理系数和所有数值分母均检查1009整性/单位性。
若所需数值单位不存在，保留整个条件图而不作无依据的模外推。

唯一投影固定为前两式 $P_F,P_{N_L}$ 对 k 的 Sylvester 行列式。
容量是在所有模测试之前由本次两个 QQ 定义的实际 k 次数确定。
Bareiss 每次整除完整乘回，末伴随向量返回所有原坐标。
原最高系数为零的纤维仍由固定容量恒等式覆盖。
若输入或投影为零，就准确保留，绝不更换 pair 或方向。

若投影非零且非常数，对完整 $\mathbb F_{1009}[u]$ 多项式因式分解，
全部因子乘回；每个不可约因子 $\phi$ 都取整个域
$K_\phi=\mathbb F_{1009}[u]/\phi$，不挑根或嵌入。
先保全部29个实际同 k 多项式，再逐项作完整 Bézout gcd。
只有旧/本条件图已付纯权单位在整个 $K_\phi[k]$ 恒零时，
才直接禁止该完整域。

若联合 gcd 为 g，只有 g 的完整因子支持全部落在已付 S(k) 上时，
才以实际普通除法返回 $S^{\deg g}=qg$。
全部未知因子和全部 k 重数仍保留；不取平方自由根集代替原多项式。
g 常数、全部行零、最高系数下降都分别准确处理。

## 6. 末端必须回到六个普通原多项式

设同 k Bézout 实际返回 $\sum_j\beta_jP_j=S^a$。
只对非零终端乘子取 $U=\prod U_j$，不用逆 $K_\phi[k]$ 中的 $U_j$：
$$
US^a=\sum_j\beta_j\!\prod_{h\ne j}U_h\,T_j.
$$
再代 (5)，对全部 v 坐标完整返回
$$
US^a=\sum_{i=0}^5\omega_i(k,v)\bar F_i(k,v).
\tag{6}
$$
最后将六个实际 $d_i$ 乘回原有理式，
交叉乘全部分母后再次检查整个 $K_\phi[k,v]$ 普通多项式身份。
目标是已付单位的正幂；不由模 D 幂零或单个模秩推出 QQ 结论。
每个目标、乘子只输出小 profile/SHA，不保存展开载荷。

若任何完整常数域有未付剩余 g，记录 retained，不宣整个边界空。
只有全部域都由上述完整原来源关闭，才能在本1009赋值范围推出
$v(f-u)=0$。
当前尚无任何实际结果，亦未预记 F、$N_L$、投影的非零性或最终单位性。
