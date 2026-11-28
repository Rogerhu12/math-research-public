# R1067续：原完整矩的下降及两变量比较

本卷从§128续接[§§121–127](R1067-original-ordinary-witt-traces-and-mixed-serre-tate.md)，沿用同一原曲线、Robert单位、全域坏条件、周期与全部真实标记。只在各节所证精度内使用，不将局部有限层自由性改写为未经证明的全域I幂包含。

## 128. 三层模 $p^2$ 与真循环下降

沿R1067 §§104、105、114、123。固定惰性大素数 $p$，$\Phi=K_p$，$\pi=-p$，$q=p^2$，并取一个已付原盘 $R\in E[2\delta]$。以原 $e_+$ 张量 $U$ 及其真实 $\pi$ 塔点 $Q_j$ 定义
$$
 u_j(w)=U(R+[w]Q_j).
$$
在原准许的盘上，可依 §114 原样换回完整 $M_\theta$。$K_j=\Phi(E[p^j])$；若需一个固定素于 $p$ 的驯标记扩域，则一切群在同一基变换下取，保留真实系数作用。以下写单位张量为加法群，使用 $K_j^\times/K_j^{\times p^k}$；需要构造乘法单位时，在 $\mathcal O/p^k$ 的 $\mathbf Z/p^k$ 基逐分量取整数代表。

原野基取 $\exp(p e_i)$，$e_1,e_2$ 为 $\mathcal O_\Phi$ 作为 $\mathbf Z_p$ 模的整基。写 $w=\omega(w)\exp(p(z_1e_1+z_2e_2))$。完整逆群环元的六行用
$$
 P_\alpha(z)=\prod_{i=1}^2\binom{-z_i}{\alpha_i},\qquad |\alpha|\le2.
$$
另一嵌入时所有逆Tate标量同时共轭。全部结论在原通常全 $\Sha[p^\infty]$ 无限所给的BU下成立；原平滑单位及实际几何尺度沿已核来源搬运。


为 $w_0\bmod p^2$ 选择与 $\Delta=\mu_{q-1}$ 相容的提升 $\widetilde w_0\bmod p^3$，$z^0=z(\widetilde w_0)$。令 $h=h_1e_1+h_2e_2$，$h_i=0,\dots,p-1$，写 $w=\widetilde w_0(1+p^2 h)$。于是 $w^{-1}=\widetilde w_0^{-1}\bmod p^2,\ z(w)=z^0+ph\bmod p^2$。原CD7给
$$
 \sum_h u_3(\widetilde w_0(1+p^2h))=u_2(w_0).
$$
$G_3$ 每坐标阶 $p^2$，模 $p^2,I^3$ 低两次的群环系数自由。真正三层源给
$$
  L+p\sum_i C_i=0\pmod {p^2}, \qquad
  L=\sum_{w_0}\widetilde w_0^{-1}P_\alpha(z^0)u_2(w_0),
$$
$$
  C_i=\sum_{w_0,h}
      \widetilde w_0^{-1}\partial_iP_\alpha(z^0)\,h_i\,
                      u_3(\widetilde w_0(1+p^2h))\pmod p .    \tag{CQ1}
$$
改变提升所引入的一阶项在两处以相反号出现，原等式不依赖提升。$L\bmod p$ 已经是已付的二层原行，故 $L\in p(K_2^\times/K_2^{\times p^2})$。$K_2$ 由 Weil 配对含 $\mu_{p^2}$，从而 $L/p\bmod p$ 在 $K_2$ 内唯一。

每个 $C_i$ 其实已由原低阶条件从 $K_2$ 下降，甚至此步不使用(CQ1)的新二位等式。记 $H=\operatorname{Gal}(K_3/K_2)$，取坐标子群 $H_1,H_2$，固定 $i$ 并以 $j\ne i$ 记另一方向。把 $\widetilde w_0^{-1}\partial_iP_\alpha(z^0)\bmod p$ 在剩余域基逐分量取整数代表 $b_{w_0}$，并在下段回到乘法记号。设
$$
  A=\prod_{w_0}u_3(\widetilde w_0)^{b_{w_0}},\qquad
  K'=K_3^{H_j},\qquad v=N_{K_3/K'}A .
$$
$K'/K_2$ 是循环 $p$ 次扩张，设 $\sigma$ 是对应第 $i$ 个单位基向量的生成元。低层范数
$$
 N_{K'/K_2}v=\prod_{w_0}u_2(w_0)^{b_{w_0}}=b^p
$$
确有 $b\in K_2^\times$，因为 $\partial_iP_\alpha$ 是已付原 $j=2,k=1$ 的至多一次行的线性组合。这里仅使用真实Kummer $p$ 次幂，不假定已知点点的代数函数根。置
$$
 W=\prod_{a=0}^{p-1}(\sigma^a v)^a .
$$
其在 $K_3$ 的限制就是 $C_i$ 的该分量。直接换标给 $\sigma W/W=(v/b)^p$。因 $N(v/b)=1$，循环Hilbert 90给 $k\in K'^\times$ 满足 $\sigma k/k=v/b$。于是
$$
 c_i=W/k^p\in K_2^\times,\qquad
 c_i\equiv (N_{K'/K_2}k)^{-1}\pmod {K_2^{\times p}}.        \tag{CQ2}
$$
末式来自 $W=b^{p(p-1)/2}k^p/Nk$。若需不依赖存在性的场内表达，取任一 $\xi\in K'$ 使下式非零，设置
$$
 k=\sum_{a=0}^{p-1}
 \left(\prod_{t=0}^{a-1}\sigma^t(v/b)\right)^{-1}\sigma^a(\xi).
$$
Dedekind 域自同构线性无关保证可在任一 $K_2$-基中找到这样的 $\xi$。该配方以 $b$ 为输入；它本身没有计算原物理 $p$ 次根。

由(CQ2)，所有 $C_i$ 与 $\ker N^F_{K_3/K_2}$ 中的真形式点的Tate/Wiles配对都为零，包括非挠积分代表。其原因是完整单位已下降，而不只是对若干单项test的截断。真正新二位内容是在 $K_2$ 内读取
$$
                 L/p+\sum_i e_\vartheta c_i=0\pmod p,        \tag{CQ3}
$$
其中 $c_i$ 重新合成原系数张量，$\vartheta=\omega$ 或共轭 $\omega^p$ 为原Teich源角。实际上(CQ1)先给(CQ3)的限制为零。通胀限制识别该限制核为 $\operatorname{Hom}(H,\mu_p)$；$\Delta$ 在 $H$ 上共轭平凡，在 $\mu_p$ 上由 $\omega^{p+1}$ 作用，这与上述两角均异。故原角中的限制单射。选择根 $b$、Hilbert 90 的 $k$、整数lift等使同一 $C_i\bmod p$ 得到的两个下层代表相差限制核或 $p$ 次幂，原投影后没有歧义。变更 $\widetilde w_0$ 时应同时运输 $L/p$ 与 $C_i$，而不能对其中一个单独宣称不变。

此结论给原三层首次矩的真正下层类，不改变原 $\omega,\omega^p$ 等型。它没有将该类识别为 R1073 §43 的权三Miller张量，也不由形式范数核上的全部配对为零推出下层类为零。主目标所需的完整原源比较继续保留。

## 129. 四层模 $p^3$ 的真实双项

在 $j=3$ 的原群环内 $(1+U_i)^{p^2}-1$ 模 $I^3$ 先给 $p^2 U_iU_j=0$，再给 $p^2U_i=0$。因此正次数行不能在该层读出 $p^3$ 精度。真正可用的是原 $j=4,k=3$。对 $w_0\bmod p^2$ 选相容 $\widetilde w_0\bmod p^4$，写
$w=\widetilde w_0(1+p^2h+p^3h')$；$h,h'$ 各含两个整数数字。则
$$
 w^{-1}=\widetilde w_0^{-1}(1-p^2h),\qquad
 z(w)=z^0+ph+p^2h'\pmod{p^3}.
$$
简记对应的实际单位为 $u_4(w_0,h,h')$、$u_3(w_0,h)$、$u_2(w_0)$，保留 $\sum_{h'}u_4=u_3,\ \sum_h u_3=u_2$。令
$$
 D=\sum_{w_0}\widetilde w_0^{-1}
 \left(Pu_2+p\sum_{h,i}\partial_iP\,h_i u_3\right).
$$
这里 $P=P_\alpha(z^0)$，偏导同处取值。$D\bmod p^2$ 已为(CQ1)的完整已消行，故 $D$ 在 $K_3$ 是 $p^2$ 倍；$K_3\supset\mu_{p^3}$ 使 $D/p^2\bmod p$ 唯一。不能把第一个零阶项及一次修正分开各除 $p^2$。$j=4$ 群环的两坐标关系在模 $p^3,I^3$ 不影响这些系数。完整三位等式为
$$
 \operatorname{res}_{4/3}
 \left(\frac{D}{p^2}+
 \sum_{w_0,h}\widetilde w_0^{-1}
 \left(\tfrac12\sum_{i,j}\partial_{ij}P\,h_i h_j-P h\right)u_3\right)
 =
 -\sum_{w_0,h,h',i}\widetilde w_0^{-1}\partial_iP\,h_i' u_4
 \pmod p.                                                    \tag{CR1}
$$
$h$ 在 $-Ph$ 中是 $\mathcal O$ 值；共轭逆Tate嵌入使用相应的共轭值。原始混二次行必须保留 $h_1h_2$ 全项。对右边各第三数字首次矩再用同一循环Hilbert 90下降，所需总范数是 $\sum_{w_0}\widetilde w_0^{-1}\partial_i P\,u_2\bmod p$ 的已消原行。因此右边也可投原角下降到 $K_3$，限制核同样只有 $\omega^{p+1}$ 角。若单取 $K_4/K_3$ 的真范数核作test，(CR1)左边的合并项与 Hessian 同时不可见。要读取双项，须保留其真正下层配对。

这给同一原单位在真 $j=4,k=3$ 层的必要等式。$D/p^2$、全部Hessian、逆Tate补偿及第三数字首次矩必须同时保留；本节不把其中任何单项认作 R1073 的完整曲率。
