# R1400　同指标标量一迫使相邻分母实现近线性多个不同的射影剩余斜率

2026-11-29。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume。**已证明。** 取 [R1396](R1396-original-adjacent-primitive-divisors-and-two-global-roots.md) 的同一四域、同指标完幂 $B_p=Z^p>1$ 及真实非零标量 $c=1$。记 $m=(p+1)/3,\ e_q=v_q(B_m)$。对充分大的 $p$，在 **同一个** $B_m$ 的本原素因子中，有 $\gg_d p/\sqrt{\log p}$ 个不同的有理素数 $q$ 同时满足 $q\equiv1\bmod p$ 且在固定 $H=\mathbf Q(A_d[2])$ 完全分裂。更强的是，这些素数实现 $\gg_d p/\sqrt{\log p}$ 个不同的 $\mathbf P^1(\mathbf F_p)$ 斜率；对任一条预指定直线，分配给它的全部素数的有权质量皆为 $O_d(p\sqrt{\log p})$。下文规定剩余斜率的标记与零向量的处理。没有假设相邻项是完幂，也不需要四半点的两个单位标量为一。

## 1　同一真实点及每个素数的斜率

沿 R1396 §§1–2 选同一三同源原像 $Q$，令 $\alpha=\lambda(-Q)$、$\beta=\mu(-Q)$，两者是固定 $H$ 的全单位且 $\alpha+\beta=1$。有惟一真实 $U,V\in H^\times$ 满足
$$
 \alpha U^p=\lambda([p]Q),\qquad \beta V^p=\mu([p]Q),\qquad
 \alpha U^p+\beta V^p=1,\qquad h(U)+h(V)\ll_d p.                    \tag{SL.1}
$$
R1396 §1 还从原 $B_p$ 的素位赋值证明 $U,V$ 的像在 $H^\times/\mu(H)$ 乘法独立。特别 $U^p\ne1$；亦可直接看若 $Y([p]Q)=Y(-Q)$ 则 $[p]Q=[-\zeta_3^j]Q$ 对某个 $j$，与非挠矛盾。

对 $q\mid B_m$ 中 $q\equiv1\bmod p$ 且完全分裂于 $H$ 的素数，仅略去 R1396 §2 的固定坏集。每个 $q$ 任取一个 $H$ 位 $w_q$，可独立任取其剩余域 $\mathbf F_q$ 中的本原 $p$ 次根 $\xi_q$。R1396 §2 的原有向三核和单位微分证明
$$
 v_{w_q}(U^p-1)=v_{w_q}(V^p-1)=e_q,\qquad
          (\bar U,\bar V)=(\xi_q^{i_q},\xi_q^{j_q}).
$$
非零向量 $(i_q,j_q)$ 张成的线 $\Lambda_q$ 与 $\xi_q$ 的选择无关。零向量可分配到任一条线；实际上这些素数的总质量为 $O_d(p)$，因为它们使 $v_{w_q}(U-1)=e_q$，而 $U\ne1$ 且 $h(U-1)\ll_d p$。下列逐线界对任意这种分配、任意上述 $w_q$ 同时成立。若连标记也只保到 $S_3$ 作用，每个轨道至多六条线，最终数量下界只损固定因子。

## 2　斜率子群、真正商曲线及有界极阶函数

在 $H$ 上取光滑射影平面曲线 $\mathcal F:\alpha u^p+\beta v^p=z^p$。在 $z\ne0$ 仍以 $u,v$ 表示仿射坐标。它有两个实际点 $B_0=(1,1),\,P_0=(U,V)$。给定直线 $\Lambda=\langle(i,j)\rangle\subset\mathbf F_p^2$，取对角子群
$$
          D_\Lambda:\ \mu_p\longrightarrow{\rm Aut}(\mathcal F),
            \qquad \xi\longmapsto((u,v)\mapsto(\xi^i u,\xi^j v)).
$$
群概形及像均在 $H$ 定义，换生成向量只预合成 $\mu_p$ 的自同构。等价地，添 $\mu_p$ 后全体几何群元素受 $\mathrm{Gal}(\bar H/H)$ 的同一圆分标量作用，故每条线确实下降。取其不变函数域的光滑射影曲线 $C_\Lambda/H$ 及原商映射 $\pi_\Lambda$。令 $x=u^p$，则 $\mathcal F\to\mathbf P_x^1$ 几何群为 $\mu_p^2$：$u^p=x,\ v^p=(1-\alpha x)/\beta$，在 $0$ 及 $1/\alpha$ 的两个简单零给独立根式。故 $x:C_\Lambda\to\mathbf P^1$ 次数 $p$，至多在 $0,1/\alpha,\infty$ 分歧，各分歧处恰全分歧。Riemann–Hurwitz 给 $g(C_\Lambda)\le(p-1)/2$，包括三个可能的属零商。记 $B=\pi_\Lambda B_0,\ P=\pi_\Lambda P_0$。二者均在 $H$ 定义，$x(B)=1$ 不是分歧值，$P\ne B$ 因 $x(P)=U^p\ne1$，且两点均不在无穷纤维。

取 $D=2x^*(\infty)$，$\deg D=2p$。$\pi_\Lambda^*D$ 为平面曲线无穷远超平面截面的 $2p$ 倍，因为 $u^p$ 在该曲线上每个无穷远点有恰 $p$ 阶极。$L(D)$ 在原曲线上的拉回有如下 $H$ 基
$$
   u^a v^b,\quad a,b\ge0,\quad a+b\le2p,\quad b<p,\quad
                            ia+jb=0\bmod p .                           \tag{SL.2}
$$
确实全部总次 $\le2p$ 的多项式张成该平面极界的截面，此由平面超曲面限制列及 $H^1(\mathbf P^2,\mathcal O(p))=0$，或对其首一仿射方程消元得到。把 $v^p$ 换成 $(1-\alpha u^p)/\beta$ 不增加总次，$b<p$ 后各单项式在函数域中独立，因为 $v$ 在 $H(u)$ 的次数是 $p$。在添根单位后按对角特征取不变部即剩 (SL.2)，这些基已在 $H$。有限商下，不变函数在上层满足拉回极界当且仅当下层属于 $L(D)$，由每位的分歧指数同时乘到函数及除子的系数可见。

## 3　同时对整条斜率有效的一个截面

取整数 $1\le t<p$。有
$$
                 \deg(D-tB-P)=2p-t-1\ge p>2g-2 .
$$
因此 Riemann–Roch 使 $L(D)\to\mathcal O_{C_\Lambda,B}/\mathfrak m_B^t$ 满射，亦使 $L(D-tB-P)$ 比 $L(D-tB)$ 恰小一维。特别存在在 $B$ 消失至少 $t$ 阶而在这个真实 $P$ 不消失的截面；下面构造**张成**全部这类消失条件的整向量组，以同时控制所选非零值的高度。

以 $s=x-1$ 为 $B$ 的局参。(SL.2) 单项式在 $B$ 的形式幂级数为
$$
       (1+s)^{a/p}(1-\alpha s/\beta)^{b/p}.
$$
两个根取常数一，对应原平面点 $B_0$，故没有不确定的分支因子。对第 $h$ 个 Taylor 系数行，$0\le h<t$，乘 $p^h$，各项得
$$
 p^h\sum_{k=0}^h \binom{a/p}{k}\binom{b/p}{h-k}(-\alpha/\beta)^{h-k}
                       \in\mathcal O_H .                                \tag{SL.3}
$$
在每个非 $p$ 有限位，两个上参数为相应 $\mathbf Z_\ell$ 元，全部二项系数整（非负整数逼近与连续性）。在 $p$ 位，$h<p$ 给 $k!, (h-k)!$ 是单位，展开两分子逐项乘 $p^h$ 恰清分母。$\alpha/\beta$ 是全单位。对每个复嵌入，$0\le a/p,b/p\le2$，二项系数的绝对值至多 $3^h$（例如逐个因子取上界），且 $\alpha/\beta$ 的共轭固定。因此 (SL.3) 的绝对值 $\le(h+1)(C_d p)^h$，统一于两指数和斜率。

此 $t$ 行矩阵满行秩。取任意可逆 $t$ 列，依次添另一列，以这 $t+1$ 列的带号极大子式作核向量，其余坐标置零。它们在 $H$ 上张成整个核，因为每个新列对应坐标都等于同一非零行列式。所有系数为整元，每个在全部无穷嵌入的 $\log^+$ 至多 $C_d t^2\log(2p)$：直接按行相乘展开行列式，另计 $t!$。由上段余维一，至少一个这样的核截面 $F$ 满足 $F(P)\ne0$。**对整条 $\Lambda$ 只选这一个 $F$**；它可依实际点，但不依该线内的素数。它至多有 $t+1$ 项，故由各有限位的整系数及总次 $2p$，在通常绝对对数 Weil 高度下
$$
 h(F(P))\le 2p\bigl(h(U)+h(V)\bigr)+\log(t+1)
                  +C_dt^2\log(2p)\ll_d p^2+t^2\log(2p).                \tag{SL.4}
$$
这里用的是逐位最大值的多项式评价界，没有将每个单项式的高度再乘项数。

## 4　每条斜率的总质量与本原个数

若 $q$ 分配给 $\Lambda$，就在先选的同一个 $H_{w_q}$ 内取 $\bar U,\bar V$ 的 $p$ 次根单位 Teichmüller 提升。它们组成 $D_\Lambda(H_{w_q})$ 的元素，因为 $q\equiv1\bmod p$ 且线关系从剩余域同构提升到 $\mu_p$。把 $P_0$ 的两个坐标各除以这两个提升，得到两者都约为一的同一商点 $P$ 的代表。$s(P)=U^p-1$ 的深度恰为 $e_q$。在这里每个单项式的全部 Taylor 系数均整，因为 $p$ 是当地单位且 $\alpha/\beta$ 为单位；幂级数在 $s(P)$ 收敛，其常数一的两根恰由 Hensel 唯一性选中。$F$ 的前 $t$ 项准确为零，整系数遂给 $v_{w_q}(F(P))\ge t e_q$。这一步对 $h\ge t$ 只在剩余特征 $q\ne p$ 使用整性；没有把 (SL.3) 的 $h<p$ 结论外推到 $p$ 处的整条尾项。

对同线所有 $q$ 同时用乘积公式、$F(P)\ne0$ 和 (SL.4)，得
$$
       \sum_{\Lambda_q=\Lambda} e_q\log q
               \ll_d \frac{p^2}{t}+t\log(2p).
$$
每个有理 $q$ 只分配一个位和一条线，剩余次数一。取 $t=\lfloor p/\sqrt{\log(2p)}\rfloor$ 得逐线总界 $O_d(p\sqrt{\log p})$。R1396 §4 已对同一 $B_m$ 证明，上述完全分裂正一类的**本原**素数总质量 $\gg_d p^2$，固定坏位与零向量的一切贡献分别为 $O_d(\log p)$ 及 $O_d(p)$。据此至少有 $\gg_d p/\sqrt{\log p}$ 条真实非零斜率，各需一个不同的有理本原素因子。没有得到同一 $B_m$ 的相反一致上界；$c\ne1$ 与一般指数仍另行保留。全文纸证，未运行数学程序。