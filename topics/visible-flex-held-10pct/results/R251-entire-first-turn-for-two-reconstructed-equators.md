# R251 两条重建赤道的整个首加速弧与固定形状的角向精化

2026-12-02，已证明。R247 从 3108 外端数据的两份原肩场分别得到阶数 16 和 24 的左端法曲率。对每一份保持其真实有限 Fourier 字，按 R247 的精确物理均值修正常项，由此各自确定一条平面赤道。两条曲线分别在同一固定 $g_*$ 的整个首加速经线段上延拓为全圆精确等距嵌入，且关于赤道的水平反射给出 $C^2$ 双侧嵌入。共同范围为 $|\ell|\le\ell_1=0.03174364424489925\ldots$。两者均有 $|\kappa_i|<3.186$、正径向支撑 $>.66735$，第一条曲线的材料半弦差 $G>.2995856$，第二条 $G>.2995674$。$G$ 在各自赤道上由 R247 的准确形状确定。肩更远处的原方程、右端空间二阶接缝及完整闭面尚待解决。[R233 的原首段](R233-actual-equator-entire-first-accelerating-turn.md) · [参考支撑](../scripts/resume_980f70e5/parameters/keep-shared-shoulder/equator-support.json) · [第一条真初值](../scripts/resume_980f70e5/parameters/keep-shared-shoulder/free-equator-3108-k16.json) · [第二条真初值](../scripts/resume_980f70e5/parameters/keep-shared-shoulder/free-equator-3108-k24.json)

## 从真实初值到零初值系统

参考角为 $\xi$，固定物理材料角为 $u$，其正导数 $J=du/d\xi=1+\sum (1-m^2)c_m\cos(m\xi)$ 来自原 c434。令 $n(\xi)$ 为本条新曲线的左端 $N$，其常项按 $[Jn]_0=-1$ 做准确有理修正。$s=1+Jn$ 的常项严格为零。实际新法向角 $\varphi$ 满足 $\varphi_\xi=-Jn=1-s$，真实曲率半径 $\rho=du/d\varphi=J/(1-s)=-1/n$。以 $\gamma_u=(-\sin\varphi,\cos\varphi,0)$ 积分、用半周中心对称固定平移，就得到 R247 的同一条闭曲线。首段的原度量为 $d\ell^2+r(\ell)^2du^2$。令 $q=rr''$、$\lambda=r'/r$、$v=1+\rho N$，则 $M(0)=v(0)=0$。由 $LN=M^2-q,\ M_\ell=L_u-\lambda M,\ N_\ell=M_u+rr'L+\lambda N$ 逐项得

$$
\begin{aligned}
 M_\ell&=A\left[-\frac{2M}{1-v}M_\xi+
           \frac{q-M^2}{(1-v)^2}v_\xi\right]
          +H\frac{q-M^2}{1-v}-\lambda M,\\
 v_\ell&=A M_\xi+\rho^2rr'\frac{q-M^2}{1-v}+\lambda(v-1),\\
 A&=\rho/J=(1-s)^{-1},\qquad
 H=\rho_\xi/J=\frac{J_\xi/J}{1-s}+\frac{s_\xi}{(1-s)^2}.
\end{aligned}
$$

这些 $J,A,H$ 保留了参考角与新形状之间的全部变化。以原剖面峰值 $p$、转弯帽 $k$、二进制字 $\beta=0.1$ 定义 $\ell_1=\beta p/[k(1-\beta)]$，$a=k/\ell_1$，$r(0)=1,\ r'=\sin(a\ell^2/2)$。令 $T=4/125,\ B=23/100,\ \sigma(\ell)=.15-3.45\ell$，得到 $r\le r_*=1+aT^3/6,\ 0\le r'\le31\ell^2,\ 0\le q\le61.6\ell$。

## 全角有理估计和去投影

在 $\sigma=.15$ 的 Fourier Wiener 范数下，记 $S=\|s\|_\sigma,D_s=\|s_\xi\|_\sigma,j=\|J-1\|_\sigma$。程序从两份原 $N$ 字分别与全部 $J$ 字作有理余弦卷积。$e^{m\sigma}$ 的正指数项取到第 96 次，再用几何正尾包围。所有其余运算用 $2^{-160}$ 向外舍入。因而 $\|A\|\le (1-S)^{-1}$、$\|\rho\|\le (1+j)/(1-S)$，且 $\|H\|\le\|J_\xi\|/[(1-j)(1-S)]+D_s/(1-S)^2$。

| 左端字阶数 | $S$ 上界 | $D_s$ 上界 | $\|H\|$ 上界 | 导数列和上界 | $E(T)$ 上界 | 实轴 $\|v\|$ 上界 |
|---|---:|---:|---:|---:|---:|---:|
| 16 | .000282275 | .001329730 | 4.547247 | 3.414862 | .201316 | .022550 |
| 24 | .000323003 | .001509177 | 4.547612 | 3.415001 | .201332 | .022552 |

具体地，投影整个右端，置 $E=\|M\|_{\sigma(\ell)}+\|v\|_{\sigma(\ell)}$。在 $E\le B$ 内，一阶导数每列之和至多 $\|A\|\max(1+2B/(1-B),(61.6T+B^2)/(1-B)^2)<3.45$，被衰减条宽项吸收。令 $U=\|H\|+\|\rho\|^2r_*31T^2$，
$A_2=61.6U/[2(1-B)]$，$A_1=UB^2/(1-B)+31T^2(1+B)$，则 $E(\ell)\le A_2\ell^2+A_1\ell$。表中 $E(T)<B$ 闭合全部 Galerkin 阶数的一致延拓。第二式积分中的导数项以 $\|A\|_0(A_2T^3/3+A_1T^2/2)/[(27/10)\sigma(T)]$ 控制。余项由 $\|\rho\|_0^2r_*31(61.6T^4/4+B^2T^3/3)/(1-B)+31(1+B)T^3/3$ 控制，得到表中实轴界。

因 $\sigma(T)=.0396>0$，在任何略小条上可用一致 Fourier 尾和导数界取紧极限。对投影极限与有限阶解之差再损失固定条宽 $\epsilon$，差分主项仍由上述列和吸收，系数差乘已界角导数至多 $C_\epsilon\|w\|$，删余的投影尾至多 $C_\epsilon e^{-\epsilon k}$。零初差的 Gronwall 估计给整个序列趋向同一原方程解及其角导数。对初值框 $(e_z,\gamma_u,\nu)$ 沿 $\ell$ 积分 $A_{\rm frame,\ell}=Ln,\ T_{\rm frame,\ell}=(M/r)n,\ n_\ell=-LA_{\rm frame}-(M/r)T_{\rm frame}$，再积分 $X_\ell=A_{\rm frame}$。Gauss 和两条 Codazzi 式保证角向框的相容方程及 $X_u=rT_{\rm frame}$，所以原极限准确实现固定度量。全圆初值周期保证空间图周期。对相同初值积分各阶框，系数及角导数收敛给空间 $C^2$ 收敛。

## 直接检验新曲线的嵌入和支撑

记 $\eta=\sum_{m>0}|\widehat s^{\,\cos}_m|/m$。新旧法向角逐点差至多 $\eta$。半周中心对称和 $\gamma_u=T_{\rm frame}(0)$ 给
$\|\gamma-\gamma_{\rm ref}\|_\infty\le\pi\eta/2$，$\|\nu-\nu_{\rm ref}\|_\infty\le\eta$。若 $g_0=1+\sum(1+m)|c_m|$，则自身
$\gamma\cdot\nu\ge1-\sum|c_m|-(11/7+g_0)\eta$，$|\gamma|\le g_0+11\eta/7$。R233 的极角与高度 Jacobian 估计由框积分直接用于此组新界。
$|L|\le\rho_{\max}\max(61.6T,E^2)/(1-\|v\|_0)$，$|N|\le(1+\|v\|_0)/\rho_{\min}$，单位框形算子范数至多 $\max(|L|,|N|)+E$。

| 左端字阶数 | $|\kappa_i|$ 上界 | 水平极角分子下界 | 高度与极角 Jacobian 分子下界 | $X\cdot n$ 下界 |
|---|---:|---:|---:|---:|
| 16 | 3.185821 | .8356732 | .8309626 | .6673891 |
| 24 | 3.185911 | .8356477 | .8309369 | .6673591 |

每个纬圈极角递增且度数为一，固定极角时高度严格递增，故全球领嵌入。$\ell=0$ 时 $L=M=0$，水平反射后的两侧具有共同位置、两一阶及三二阶导数。全部时间相位按同一物理 $u$ 搬运。这片领域避开两极固定标记，$g_*$ 在此等于原 $g$。

另取 **同一份 24 阶原赤道字**，仅改方程试验空间。64 个 RK4 径步、每半周至少 256 角点的独立末端读回如下。两列为相邻两阶的 $M,v$ 系数无权 $\ell^1$ 差。此处的数字是离散精化观测，严格收敛由上文给出。

| 角阶数 | $M$ 差 | $v$ 差 |
|---|---:|---:|
| 4→8 | $5.341\,10^{-4}$ | $6.135\,10^{-5}$ |
| 8→12 | $4.178\,10^{-6}$ | $8.565\,10^{-7}$ |
| 12→16 | $7.986\,10^{-9}$ | $2.240\,10^{-9}$ |
| 16→24 | $3.230\,10^{-10}$ | $1.313\,10^{-10}$ |
| 24→32 | $5.002\,10^{-13}$ | $4.119\,10^{-13}$ |

将径步加倍后末行分别为 $5.0012\,10^{-13}$ 和 $4.1182\,10^{-13}$。两份有理程序标准输出 SHA256 依 16、24 为 `73a36a4a93007af67c70047b634d100da686c85903ef62b77954828d6bcdbaa8`、`019365b28af9ea784b433bdf53b33e071089083d56b451a676cb6707e137cf4a`。从 `scripts/resume_980f70e5` 运行下列命令。原固定经线 SHA256 为 `8653df55c241b30f7bab14d0441816e6e0b60a20d4eb296ec9ea8e80c5a1b77b`。

```sh
p=parameters/keep-shared-shoulder
g=parameters/keep-shoulder/fixed-target.json
node free_equator_first_turn.cjs "$p/equator-support.json" "$p/free-equator-3108-k16.json" "$g"
node free_equator_first_turn.cjs "$p/equator-support.json" "$p/free-equator-3108-k24.json" "$g"
node free_equator_turn_refinement.cjs "$p/equator-support.json" "$p/free-equator-3108-k24.json" "$g"
```

[严格计算](../scripts/resume_980f70e5/free_equator_first_turn.cjs) · [同形状角向精化](../scripts/resume_980f70e5/free_equator_turn_refinement.cjs)
