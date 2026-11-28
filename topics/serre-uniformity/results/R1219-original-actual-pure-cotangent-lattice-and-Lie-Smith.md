# R1219：原指定最高纯商的准确余切格与实际微分 Smith 因子

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；root / global_route / o2_high_coefficient。

**已证明，沿用 [R1218](R1218-original-one-p-cuspidal-model-and-special-BT-Frobenius.md) 构造的那一个实际模型与两向映射。** 原全部最高惯性角色的整投影格，经同一实际商的余切拉回，恰乘 $\pi_0^{2m}$。这里是格等式；所用原像来自 R1211 的整个 $\Gamma_{\rm all}$，所用两向映射来自 R1218 的实际 Serre tensor / abelian image，而不是把有理 $q$ 当成整个 BT 群的整投影。

对原两个非平凡 deck 部分，实际商微分的非零 Smith 指数为 $p-1$ 共 $2n$ 个，另有 $p$ 一个。这个最后多出的一次 $\pi_0$ 正是 R1215 付过的实际中心方向，不能删掉。

## 1. 只使用同一个实际模型

沿用
$$
p=12g-1=6n+5>37,\qquad m=3n+2=(p-1)/2,\qquad
a=m^2,\quad e_0=m(p+1)=2a+2m,
$$
$$
R=W[\pi_0],\quad \pi_0^{e_0}=p,\qquad
\sigma(\pi_0)=\xi\pi_0,\quad \sigma|_W=1,\qquad
\Lambda=H^0(\mathscr X,\omega_{\mathscr X/R}).
\tag{1219.1}
$$
R1211 的实际算子与格是
$$
E=E_m,\quad U=p\,q,\quad U^2=pU,\qquad
\Gamma_{\rm all}=\{x\in E\Lambda:\sigma^*x=\xi^a x\},
$$
$$
P_{\rm all}=q\Gamma_{\rm all}\subset\Gamma_{\rm all},\qquad
\Gamma_{\rm all}=P_{\rm all}\oplus(1-q)\Gamma_{\rm all}.
\tag{1219.2}
$$
这里保留全部 deck 部分；不将其维数提前换成 new 部分的维数。

[R1218](R1218-original-one-p-cuspidal-model-and-special-BT-Frobenius.md) 构造一个实际纯最高 BT 群 $\mathcal H$ 及实际映射
$$
f:\mathcal G\longrightarrow\mathcal H,\qquad
i:\mathcal H\longrightarrow\mathcal G,\qquad
i\circ f=U,\quad f\circ i=[p]_{\mathcal H}.
\tag{1219.3}
$$
该文由同一特殊晶体上的两张 Hodge 图、Smith 指数和 $V$ 像证明：**这个指定模型**的特殊 Hodge 权全部是 $-a$。本篇不把此权结论推广到任意同源模型。

在余切上，复合的正确顺序是
$$
f^*i^*=U^*,\qquad i^*f^*=p.
\tag{1219.4}
$$
以下 $U$ 就是 R1211 已固定的 cotangent 对应算子；没有把这两式改写成协变名字后交换方向。

## 2. 真正的特征基与全 $\pi_0^{2m}$ 整除

tame 阶 $e_0$ 是 $p$-单位。对 $\omega_{\mathcal H}/\pi_0$ 取一组基，任意提升后再以真实 character average 投到 $-a$，仍给一组 $R$-基。令它们的 $W$-张成为
$$
H_{-a}=\{\eta\in\omega_{\mathcal H}:\sigma^*\eta=\xi^{-a}\eta\},
\qquad \omega_{\mathcal H}=R\cdot H_{-a}.
\tag{1219.5}
$$
准确等号来自 $R=\bigoplus_{j=0}^{e_0-1}W\pi_0^j$ 及上述特征基。特别
$$
\{\eta\in\omega_{\mathcal H}:\sigma^*\eta=\xi^a\eta\}
=\pi_0^{2a}H_{-a},
\qquad 0<2a<e_0.
\tag{1219.6}
$$

R1217 (1217.12) 已对同一实际映射支付
$$
f^*\omega_{\mathcal H}\subset \pi_0^{2m}\Lambda.
\tag{1219.7}
$$
因此可以整地定义
$$
D=\pi_0^{-2m}f^*:H_{-a}\longrightarrow\Lambda.
\tag{1219.8}
$$
其像的角色为
$$
-a-2m\equiv a\pmod{e_0}.
$$
同时 (1219.4) 给 $U f^*=p f^*$，故 $q$ 固定这个有理像；并且 $E$ 固定它。于是
$$
\boxed{\quad D(H_{-a})\subset P_{\rm all}.\quad}
\tag{1219.9}
$$
此整性使用的是 R1217 的全部实际拉回，不是仅在某个尾上除 $\pi_0^{2m}$；也不需要预先把 $P_{\rm all}$ 的 $R$-张成认作环境饱和格。

## 3. 用原整分裂支付满射，而不假设指数为单位

任取 $v\in P_{\rm all}$。按 (1219.2) 在同一个 $\Gamma_{\rm all}$ 中取 $x$ 使 $qx=v$。原实际 $i^*$ 保持 tame descent，故 $i^*x$ 的权为 $a$。由 (1219.6) 有唯一
$$
y\in H_{-a},\qquad i^*x=\pi_0^{2a}y.
$$
现在保留全部尺度及复合次序：
$$
pv=Ux=f^*i^*x
=\pi_0^{2a}f^*y
=\pi_0^{2a+2m}Dy=p\,Dy.
\tag{1219.10}
$$
原格无挠，故可以消 $p$，得到 $Dy=v$。这证明 $D$ 满射。

若 $D\eta=0$，则 $f^*\eta=0$，再用 $i^*f^*=p$ 得 $p\eta=0$，所以 $\eta=0$。因此不需另作秩猜测：
$$
\boxed{\quad
D:H_{-a}\xrightarrow{\ \sim\ }P_{\rm all}
\quad\text{是实际 }W\text{-格同构}.
\quad}
\tag{1219.11}
$$
取 $R$-张成得到
$$
\boxed{\quad
f^*\omega_{\mathcal H}=\pi_0^{2m}\,R P_{\rm all}.
\quad}
\tag{1219.12}
$$
原 $P_{\rm all}$ 本身已经在最高角色内。一个 $W$-特征基也是其有理纯空间的 $R$-独立基：具体地，将任何 $R$-线性关系的系数按 $\pi_0^j$ 展开，再投到互异的 $a+j$ 角色，就得到每个 $j$ 的 $W$-线性关系；原 $W$-独立性使其全为零。因此这里的 $R$-张成是同秩自由格，没有把张量中的潜在关系略过。

还有同一反向映射的准确式子
$$
\boxed{\quad
i^*x=\pi_0^{2a}D^{-1}(qx)
\quad(x\in\Gamma_{\rm all}),\qquad
i^*\Gamma_{\rm all}=\pi_0^{2a}H_{-a}.
\quad}
\tag{1219.13}
$$
它只对显示的最高角色格作断言；一般 $E\Lambda$ 还含其他惯性角色，不能不加分析就把 (1219.13) 当成整个 $i^*\omega_{\mathcal G}$ 的像。

## 4. 之后才取真实 deck；正方向仍保额外中心

原 $\delta$ 与 $U$ 交换，因而在实际 abelian image 及选定 BT 因子上都有诱导作用，(1219.3) 保持它。阶三是 $p$-单位，可以在等式 (1219.12) 后作整 deck 投影。采用自然曲线拉回的两个非平凡角色，得
$$
\boxed{\quad
f^*\omega_{\mathcal H,\pm}=\pi_0^{2m}R P_\pm,
\qquad P_\pm=q\Gamma_\pm.
\quad}
\tag{1219.14}
$$
旧 deck 部分同时由 (1219.12) 支付，未被丢弃。

R1215 给原正部分实际基
$$
P_+=\bigoplus_{j=1}^{n}W\Omega_j\oplus W\Omega_A,\qquad
H_A=\Omega_A/\pi_0,
$$
$$
L_{\rm sat,+}=\bigoplus_{j=1}^{n}R\Omega_j\oplus R H_A,
\qquad
L_{\rm sat,-}=R P_-,\quad\operatorname{rank}_W P_-=n.
\tag{1219.15}
$$
$\bar H_A=db/u$ 是全部特殊纤维上的真实中心方向；这不是任选补空间。故 (1219.14) 准确为
$$
f^*\omega_{\mathcal H,+}
=\bigoplus_{j=1}^{n}R\pi_0^{2m}\Omega_j
 \ \oplus\ R\pi_0^{2m+1}H_A,
$$
$$
f^*\omega_{\mathcal H,-}=\pi_0^{2m}L_{\rm sat,-}.
\tag{1219.16}
$$
因此
$$
\boxed{\quad
\frac{L_{\rm sat,+}\oplus L_{\rm sat,-}}
{f^*(\omega_{\mathcal H,+}\oplus\omega_{\mathcal H,-})}
\simeq
\bigl(R/(\pi_0^{2m})\bigr)^{2n}
\oplus R/(\pi_0^{2m+1}).
\quad}
\tag{1219.17}
$$
它是同一实际拉回相对于其饱和像的余核，非一个单独有理空间的形式指标。

## 5. 同一实际商微分的准确 Smith 因子

对有限自由模的实际映射
$$
f^*:\omega_{\mathcal H,\mathrm{new}}\longrightarrow
\omega_{\mathcal G,\mathrm{new}}
$$
取 Smith 基。其饱和像正是 (1219.15) 两部分的和；目标中其余基方向构成自由补模。式 (1219.17) 因而给所有非零 Smith 因子。

对偶就是同一个实际 $df$：
$$
df:\operatorname{Lie}(\mathcal G)_{\mathrm{new}}
\longrightarrow\operatorname{Lie}(\mathcal H)_{\mathrm{new}}.
$$
它的余核是挠模，准确具有
$$
\boxed{\quad
\operatorname{coker}(df)_{\mathrm{new}}
\simeq
\bigl(R/(\pi_0^{p-1})\bigr)^{2n}
\oplus R/(\pi_0^p).
\quad}
\tag{1219.18}
$$
这里 $2m=p-1$。这是真实群微分的指数，不再是把环境 Hodge 饱和格本身冒认为 Néron 格的比较；也没有把一条非闭嵌入的特殊 $i$ 称为无损包含。

同样可用 (1219.13) 读取 $i^*$ 在**纯环境饱和交**上的限制：在正基 $\Omega_j,H_A$ 上的指数分别是 $2a$（$n$ 次）和 $2a-1$（一次），负部分均为 $2a$。这里只是该限制，不能据此指定整个 mixed $\omega_{\mathcal G}$ 的 $i^*$ 余核。

## 6. 单位运输的范围

(1219.11) 把 R1205、R1214 所构造的真实 $P_\pm$ 基及其模 $p$ 坐标，运输到这个指定 $\mathcal H$ 的真实余切格；$D$ 是整同构，故这里没有额外未知 $p$ 指数。R1215 的额外中心方向则准确反映在 (1219.17)–(1219.18) 中。

仍须保留两个不同的比较问题。第一，$\mathcal H$ 含同最高型的全部实际成分；把它再投到原指定半秩 $C$ 或完整 non-CM/MW 饱和格，需要相应真实映射和整分裂，不能只凭有理同源身份。第二，一个形式在 $P_\pm$ 上给单位，不因此自动消掉整个 MW；指定 $C,\beta$、Hecke 平衡型、极化和原 CM log 列仍须按同一来源比较。本篇没有把 $S_+$ 或 $A$ 认作实际 CM 线，也没有关闭原两 jet 或 whole-disc 问题。

Serre 主目标仍 OPEN。全文纸面证明，没有数学程序执行。

## 来源与独立核验

- [R1218](R1218-original-one-p-cuspidal-model-and-special-BT-Frobenius.md)：实际有限几何系数、Serre tensor / abelian image、两个 Néron 延伸、$fi=p$、$if=U$，以及该指定模型 Hodge 全 $-a$。
- [R1217](R1217-original-pure-quotient-cotangent-divisibility.md) (1217.12)：全部实际余切的 $\pi_0^{2m}$ 整除；不只对 new 或某个尾成立。
- [R1211](R1211-original-whole-highest-character-projector-integrality.md) (1211.7)：全部 deck 的原最高角色整投影与准确 $\Gamma_{\rm all}$。
- [R1215](R1215-original-highest-cuspidal-ambient-Hodge-saturation.md)：正方向的真实 $\Omega_A/\pi_0$、准确饱和基和负方向的饱和性。
- root 给出 (1219.10) 的同源原像及完整尺度；o2 独立核准 contravariant 复合方向、$q$ 固定像、全部 deck 的整性、特征基与满射/单射。Smith 对偶由显示的实际基直接计算，不使用经验窗口。
