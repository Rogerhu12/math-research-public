# R5：首层整点的真实四次下降与研究素数的局部条件

**已证明（中间结论）。** 沿用 #14 R67 共同 800 的两个具名收缩 $F_d,G_d$，$I=\mathbf Q(i)$。本会 [R4](R4-first-odd-shell-and-the-two-primitive-mordell-weil-spaces.md) 的首奇层点在几何四次同构下可以送到 $E_d(I^{\rm ab})$，但这并不指定其基域 Artin 角色。要在未分歧于固定坏素的高斯环类圈中作 Kolyvagin 下降，须另外计算这批点的有限 Artin 特征。

记 $A_r:y^2=x^3-rx$，$\nu_r(g)=g(r^{1/4})/r^{1/4}\in\mu_4$；$[i](x,y)=(-x,iy)$。写 $a_0=d,r=5$ 对应原分子，$a_0=b,r=5bd$ 对应参考。R67 对应的有限单位特征为 $\xi_0^{-1}=\chi_{a_0}\theta_r$。当有限单位作用改写为 $g=\operatorname{Art}_I(t)$ 时，该特征在真实收缩后的 $A_r$-点上即
$$[\chi_{a_0}(g)\nu_r(g)^\epsilon],\qquad \epsilon\in\{1,-1\}.$$
确言，R67 §1 由对 $E_1\to A_r$ 的固定正四次根几何同构证明 $\theta_r$ 是 $\nu_r$ 或其逆，选择由同一固定 $\bar\psi_1$ 复乘嵌入确定。换初始 $E_b$ 给 $\bar\psi_b$ 只乘二次 $\chi_b$，不交换复乘嵌入；换 Artin 取逆或同时共轭环面也只统一改变 $\epsilon$。原两行在 $5$ 指定同一分裂分量；在参考 $r=5bd$，整数 $bd$ 素于 $5$，所以 $\nu_{5bd}=\nu_5$ 在该处惯性上一致。R4 中已核的整塔有理同态已保证有限向量的此单位特征在实际 CM 点上成立，可先在模挠点空间工作。全部标记、复乘收缩与共轭同步运输。[R67 §1](https://github.com/Rogerhu12/math-research-public/blob/208c62251d6a3cd0f38da25b5365d21ac55a9a62/topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R67-original-central-ratios-from-two-adjacent-elliptic-periods.md) · [共同 800 的两行、同一 $5$ 处分量及第 0 权点](https://github.com/Rogerhu12/math-research-public/blob/47adac30ba2eaa924a740072094e506bbb5ce2ba/topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md)

在 $I^{\rm ab}$ 上取 $A_r\to E_a$ 的同构 $\lambda_a$ 为以 $\beta=\sqrt{a}/r^{1/4}$ 缩放 $(x,y)\mapsto(\beta^2x,\beta^3y)$。所规定 $[i]$ 下的确切几何特征为
$$g(\lambda_a)=[(g\beta/\beta)^{-1}]\lambda_a=[\chi_a(g)\nu_r(g)]\lambda_a.$$
利用参考点可校准两种符号。只需取 $b=1,d=137$，其真实 $G_d(O_b)$ 非挠。$I$ 类数一，有限单位 idèles 映满 $\operatorname{Gal}(I^{\rm ab}/I)$（复无穷位联通），参考最大序 CM 点的所有有限 ray 变化恰由这些单位给出。若 $\epsilon=-1$，取 $a=b$ 后 $\lambda_bG_d(O_b)$ 的像在模挠有理点空间中被 $G_I$ 完全固定。这个像处于有限阿贝尔扩域中；取有限 Galois 迹除以次数，说明它来自 $E_b(I)\otimes\mathbf Q$。但 $E_1(\mathbf Q)$ 秩零，$(-1)$ 次扭与其为同一有理模型，故 $E_1(I)$ 秩零。这与参考点非挠矛盾。于是上述固定约定实际为 $\epsilon=+1$。如果只使用校准的 $5$ 处分量，$b=1,d=137$ 此处已同时确定两条 $A_5$ 分子行的方向。

因此分子行取 $a=d$ 后，在不作用于 $q$-子线的固定单位上仍带角色 $\nu_5^2=\chi_5$。在 $5$ 的一个分裂位取非平方单位的 Artin 元，它在所有导子与 $5$ 互素的高斯环类域上平凡，在分子点像上作用为 $-1$；因为 $q$-Hecke 代表只有 $q$-分量，在每一个第一壳节点上都是相同符号。于是任何整群环差分或导数 $D_q$ 与该符号作用交换。在奇研究素数 $\ell\mid q+1$ 的通常 $E_d[\ell^j]$ 系数上，把这些类向未分歧于 5 的高斯环类域作平凡 Hall 投影均为零。若改取 $a=a_0r$（平方自由部分），则 $\chi_a=\chi_{a_0}\chi_r$，在固定有限单位上角色消去；具名两行均给 $E_{5d}$。等价地，在保留 $\chi_5$ 的固定层上取反号投影，是对 $E_d$ 的二次扭 $E_{5d}$。这里没有从 $L$ 因子分解臆选第一个表示。试换外系数共轭 $f_1-[i]f_2$ 时，共同 800 原文已经计算其在同一标记分量为常值、模尖点挠点为零；其基于中心的一阶点系统亦为零。

研究素数本身的通常局部下降可以直接核对。若 $L_w/I_v$ 是导子 $q\ne\ell$ 的有限高斯环类局部扩张、$v\mid\ell$，则这是未分歧扩张，绝对分歧指数一（排除固定例外）。超奇异或普通好约化下，形式群对数把约化核等变识别为 $\ell\mathcal O_{L_w}$，未分歧整数环有正常整基，故其 $H^1$ 为零。剩余有限域点群的 $H^1$ 也由 Lang 定理为零。约化正合列给 $H^1(\operatorname{Gal}(L_w/I_v),E_d(L_w))=0$。因此已知在上层为通常点 Kummer 的下降类在研究位也是通常有限的。上述固定 $5$ 处反号发生在这个测试之前，仍须为 $E_d$ 找到一批能取到非零平凡投影的原始点。[#55 R3 的同一研究位下降计算](https://github.com/Rogerhu12/math-research-public/blob/main/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-83a984dc-20261204/results/R3-two-original-integral-genus-classes-in-one-ring-class-tower.md)

两秩二曲线在 $I$ 上有 $\mathbf Z[i]$-秩二。这里的有限角色计算说明，仅把这批一阶点的模 $\ell$ 不可除性或半深度估价接到原 $E_d$ 的通常群是不成立的：平凡固定 $5$ 处投影已经为零。#55 R3 构造的是另一 Heegner 域中真正的原 $E_d$ Hall 类，须按其完整标记使用。本结论不改变 R67 的原二次积分与原通常群的已证比较；待证量仍可是真正的次级读数。
