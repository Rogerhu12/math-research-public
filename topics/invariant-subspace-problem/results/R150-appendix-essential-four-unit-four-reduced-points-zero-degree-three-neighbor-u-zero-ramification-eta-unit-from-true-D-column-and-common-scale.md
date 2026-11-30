# R150：分歧位置 eta 的真实 D 列普通付款——E* 的第五系数与共同尺度

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 准确范围与新付款

在原三邻完整 K4、u0、零点分歧图中，继续使用：

- [真实邻值 theta 与共同尺度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-one-neighbor-parameter-and-full-original-scale.md)；
- [全部二十七物理系数及真 gammaD](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-twenty-seven-physical-coefficients-and-common-cubic-scale.md)，发表 blob 2260f9a068dbe59acc14247c4a307fb033a342a9；
- [真实 D 尺度的一次原恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-true-D-scale-linear-recovery-and-complete-original-errors.md)，blob b3b4c6d15bc7c152b545155b81b1fd4067fdfe0e，发表 main fe4d3571c84277fd891e7db06b403c7bff24c8f2。

这里 $H_j$ 始终表示真实向量 $E_*$ 的 polar 系数。它**不是**原十一 H 梯度系数的另一个名称。

本篇证明

$$
\boxed{\eta=H_5/H_4\text{ 在当前真实原分歧商中为单位}.}
\tag{1}
$$

该结论不需要 eta 两行的某个单头为单位，也不依赖新增的双头零面排除。先前 theta/纯两行位置稿保留 eta=0 是准确的阶段范围；这里用尚未省去的真实 D 列、gamma 定义和同点 Frobenius 矩身份，普通关闭这个额外零面。

没有数学程序、试跑、旧 FIRST 重算或新的计算目标。

## 2. 全部真实定义

三个邻点记为 $i=A,B,C$，非邻活动点为 D。原值归一为

$$
v_i=U_i/(2m),\quad e_i=v_i^2-v_i,\quad v_D=0,
$$

同一三次

$$
p(X)=\prod_i(X-v_i)=X^3-X^2+2nzX-z,
\qquad \xi=-zR/2,\quad R=2n-1.
$$

所有 $p'(v_i),v_i,v_i-1,\xi$ 都有当前原图的普通付款。已刊三矩给完整 Frobenius 身份及其未取商误差

$$
F_i:=a_i e_i p'(v_i)-\xi.
\tag{2}
$$

$F_i$ 各自有原矩和三次系数误差的有限普通来源，不是新增加的活动 mean。

真实五点帧仍为

$$
\bar v(t)=v_{\rm hom}(1-t,\rho-st).
$$

记 $\bar v_5=[t^5]\bar v(t)=-v_{\rm hom}(1,s)$。实际 D 列是

$$
u_D=\gamma_D'\bar v_5,\qquad \gamma_D'=-\gamma_D,
\tag{3}
$$

$\gamma_D'$ 是原活动尺度单位。原物理 Gram 记为 $G^{\rm phys}_{ij}=K(u_i,u_j)$。

旧 $\gamma$ 是 **实际 D 行在同三个 $v_i$ 上的二次插值最高系数**：

$$
D_\gamma:=\gamma-\sum_i\frac{G^{\rm phys}_{iD}}{p'(v_i)}.
\tag{4}
$$

这是实际原定义差。若定义环已经直接写入 (4)，则它字面为零；保未取商时仍按 $D_\gamma$ 返回。不能将 gamma 替换成某个自由 Gram 参数。

沿既刊真实向量

$$
E_*=\sum_i a_i e_i u_i,\qquad
H(t)=K(E_*,\bar v(t)),\qquad H_j=[t^j]H(t).
\tag{5}
$$

全部原低系数及 $H_4$ 的付款已给；$\eta$ 按真实定义保

$$
\epsilon_\eta=H_5-\eta H_4.
\tag{6}
$$

(5) 的共同倍数不可以任意改变。若从 theta 显式恢复进入，真实 $E_*/H_4$ 的完整匹配误差仍按该稿返回。

## 3. 第五系数的字面原恒等式

由同一个实际 D 列 (3)，直接有

$$
\gamma_D'H_5=K(E_*,u_D)=\sum_i a_i e_i G^{\rm phys}_{iD}.
$$

将 (2)、(4) 代入，得到**未取商**普通身份

$$
\boxed{
\gamma_D'H_5-\xi\gamma
=\sum_i\frac{G^{\rm phys}_{iD}}{p'(v_i)}F_i-\xi D_\gamma.
}
\tag{7}
$$

这一步没有用某个原 N 节点评价，也没有倒 $G^{\rm phys}_{iD}$ 或其和。只除同三个真实邻值差形成的 $p'(v_i)$。

若保持完整四活动定义的
$E_*^{\rm full}=\sum_{i=A,B,C,D}a_i(v_i^2-v_i)u_i$，
额外 D 项与 $u_D$ 的配对仍字面为零，因为固定原曲线满足 $K(u_D,u_D)=0$。因此本条不存在被遗漏的 D 自极项。其它恢复中的 $v_D$ 误差继续按原定义回填，并不由本式删除。

再用 (6)，令

$$
Q_\eta=
\sum_i\frac{G^{\rm phys}_{iD}}{p'(v_i)}F_i
-\xi D_\gamma-\gamma_D'\epsilon_\eta.
$$

则

$$
\boxed{\gamma_D'H_4\eta-\xi\gamma=Q_\eta.}
\tag{8}
$$

当前 $\gamma_D',H_4,\xi,\gamma$ 都是已刊真实单位，所以得到完整普通付款

$$
\boxed{
1=\frac{\gamma_D'H_4}{\xi\gamma}\eta
-\frac{Q_\eta}{\xi\gamma}.
}
\tag{9}
$$

(9) 是原局部化理想的普通身份。它保持整个 eta=0 的幂零厚度，不是仅在每个几何点上说明 eta 非零。

因此原商中

$$
\eta^{-1}=\frac{\gamma_D'H_4}{\xi\gamma}.
$$

该显示逆不含未知范数，不使用一个新纯位置分母头，也没有把两行的 $\mathsf B$ 或 $\mathsf D$ 单独付款。

## 4. 与 theta 共同尺度和 D 恢复的精确一致性

记录这一付款在已刊形状参数中的同一表达，避免错用 gamma 的平方。

令

$$
\kappa_i=K(\bar v_0,\bar v(t_i)),\quad
\tau_i=\frac{K(\bar v(t_i),\bar v_5)}{\kappa_i},
\quad
T_i=v_i\tau_i,
$$

$$
g_D=\sum_i\frac{T_i}{p'(v_i)}.
$$

已刊形状模型给

$$
\lambda_{\rm sc}=\frac{2\gamma m}{\gamma_w^2},\qquad
\delta_{\rm sc}=\frac{\gamma_w\gamma_D'}{2\gamma m},\qquad
\Gamma_D=\delta_{\rm sc}g_D,
$$

$$
\gamma-\lambda_{\rm sc}^2\gamma_w^2\Gamma_D=D_\gamma.
\tag{10}
$$

(10) 正是原 (4) 的恢复，不是新的尺度条件。整理只用旧单位，得到完整误差

$$
\boxed{
g_D-\frac{\gamma_w}{2m\gamma_D'}
=-\frac{\gamma_w}{2\gamma m\gamma_D'}D_\gamma.
}
\tag{11}
$$

所以原定义商中的 $g_D=\gamma_w/(2m\gamma_D')$ 及其旧单位证明与 (9) 完全同源。

另一方面，设已刊真实 $\ell_i=c_i\kappa_i$，
$\sum_i c_i\bar v(t_i)=E_*/H_4$，并用 theta 的已付二次头
$\mathcal J$、差头 $\mathcal L$。同三根的恢复给

$$
\ell_i p'(v_i)=\frac{\mathcal L^2}{\mathcal J}v_i.
$$

把各未取商误差记作

$$
E_i^{\rm sc}=\ell_i p'(v_i)-\frac{\mathcal L^2}{\mathcal J}v_i.
$$

它们由原共同尺度和已刊邻值有限差商返回。真实 $E_*$ 匹配给

$$
E_D^*:=\sum_i\ell_i\tau_i-\eta
$$

的普通向量配对误差。于是准确

$$
\boxed{
\frac{\mathcal L^2}{\mathcal J}g_D-\eta
=E_D^*-\sum_i\frac{\tau_i}{p'(v_i)}E_i^{\rm sc}.
}
\tag{12}
$$

因此原商中

$$
g_D=\frac{\mathcal J}{\mathcal L^2}\eta.
\tag{13}
$$

再由真实 $H_4=(2\gamma m\xi/\gamma_w)\mathcal J/\mathcal L^2$，
(11)–(13) 给

$$
H_5=H_4\eta=\frac{\gamma\xi}{\gamma_D'}.
\tag{14}
$$

(14) 的分子是 gamma 的**一次**，不是平方；它与原 Gram 的定义 (4)、(7) 一致。

式(12)保所有原误差。不能因为仅有位置向量的比例关系，就把它提前当成未取商的字面等式。

## 5. 后继使用范围

原整个分歧图现可使用 eta 的真实普通逆。相应 $H_5$ 与 $C_5=\eta C_4$ 也都是旧单位乘积（保持 $C_5-\eta C_4$ 的原误差）。

若进入整个 eta 两行有限位置商，可以再按这个真实付款局部化 eta；有限位置长度不会增加。它仍然不消去邻值 theta、三个位置根的排序、真实权、全部 mean、二十七 H/P 系数或共同三次尺度。

本篇不能把 eta 的付款移到没有真实 D 插值 gamma 付款的抽象位置模型，也不能移到未施零点分歧的一般 u0 图。所有结论都来自同一真实列、(2) 的同点矩身份和(4)的原定义。
