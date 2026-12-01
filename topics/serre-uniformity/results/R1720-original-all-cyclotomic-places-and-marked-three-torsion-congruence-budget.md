# R1720　同一物理权二同余数在全部圆分素位的预算及标记三挠点公式

2026-12-01。取 R1708、R1713、R1714 同一固定例外集外的原素数 $p\equiv-1\bmod12$。写 $d=p-1,\ s=(p+1)/2,\ e=p^2-1=2ds$，$K=\mathbf Q(\sqrt{-3})$，$K_s=\mathbf Q(\mu_s)$。在 $Q_-$ 的真短式 $E:y^2=x^3+1$，微分 $dx/(2y)$，取 R1698 的严格整 Lubin–Tate 同构 $\phi$，$U^e=p,\ P=\phi(U)$。对 $E[p]$ 的 $\mathcal O_K/p$ 标量取 Teich 代表 $\gamma\in\mu_e$。置
$$
 A_a=\sum_{\gamma\in\mu_e}\gamma^{2da}x([\gamma]P),\qquad
 \mathcal R=\{\,1\le a<s:(a,s)=1,\ a\equiv1\bmod3\,\}.
$$
$A_1$ 在此节仅指 R1708 的 $A_p$。令 $t=v_p(\eta)$ 是原权二 Hecke order 的同余长度。R1714 用真整变形环识别了 $t=v_p(S_p)$，亦为 R1713 原 Selmer 群长度。本篇证明
$$
 t\ \le\sum_{a\in\mathcal R}v_p(S_a)
 \ \le\frac{\varphi(s)}2\log_p(Cp^2\log(2p))
       -\frac{\varphi(s)}4
       -\frac16\prod_{\ell\mid s,\ \ell\ne 3}(1-\chi_{-3}(\ell))
 \ \le (1/8+o(1))p ,                                             \tag{1}
$$
其中 $S_1=S_p$，其它 $S_a$ 均取下面 (2) 的同一实际整级数。$C$ 为 R1708 中固定曲线的绝对常数。

## 1. 同一代数整数的每个 $p$ 位

将 $K_s$ 与所用 $\overline{\mathbf Q}_p$ 中的像固定。$6\mid s$ 保证 $K\subset K_s$。$p\nmid s$ 且 $p\equiv-1\bmod s$，分解群为 $\{1,-1\}$，剩余次数恰二。$a$ 与 $-a$ 中恰一个固定 $K$ 上的给定嵌入；故 $\mathcal R$ 逐一给出 $K_s$ 的全部 $p$ 位，各出现一次。这里 $a$ 表示将根单位系数升 $a$ 次幂的嵌入（取其拉回定义素位）。选延拓到含 $E[p]$ 的代数闭包；因它固定 $K$，通勤于 $E$ 上给定的 CM 作用。它把 $P$ 送到 $[\epsilon_a]P$，$\epsilon_a\in(\mathcal O_K/p)^\times$。重编号后 $A_1$ 变成 $A_a$ 乘 $\chi_a(\epsilon_a)^{-1}$，$\chi_a(\gamma)=\gamma^{2da}$；此因子为 $s$ 次单位根。故 $A_1^s$ 在这处的共轭**正是** $A_a^s$。这一步仅比较特征零扭点及圆分系数，不把其它 CM 类型的 whole 格认作原格。

按 R1708.(10)，在同一严格坐标写 $x(\phi(Z))=\sum_{j\ge-2}c_jZ^j$，$c_j\in\mathcal O_{K_p},\,c_{-2}=1$，$[\gamma]\phi(U)=\phi(\gamma U)$。对 $\gamma$ 求和只留 $j+2da\equiv0\bmod e$。取 $j_a=e-2da=2d(s-a)$，$0<j_a<e$；此前同余的最大指数 $-2da<-2$。于是
$$
 S_a=\sum_{b\ge0}c_{j_a+be}p^b\in\mathcal O_{K_p},\qquad
 A_a=e\,U^{j_a}S_a,\qquad
 v_{\mathfrak p_a}(A_1^s)=s\,v_p(S_a)+s-a.                      \tag{2}
$$
特别 $j_1=d^2$。$e$ 是单位。R1708 §5 对原复 Hecke 级数证明 $A_1\ne0$，并证明 $A_1^s\in\mathcal O_{K_s}$ 以及所有复嵌入 $|\tau(A_1^s)|\le(Cp^2\log(2p))^s$；故所有 (2) 的 $S_a$ 非零。$v_p$ 在未歧基域以 $v_p(p)=1$ 归一，取非负整数值。并未逐项删去 $b\ge1$ 的进位。

## 2. 全部首项的指数和

每一素位在绝对范数中计两次，故
$$
 2\sum_{a\in\mathcal R}(s\,v_p(S_a)+s-a)
       \le s\varphi(s)\log_p(Cp^2\log(2p)).                       \tag{3}
$$
为算 $\sum(1-a/s)$，先有 $\sum_{1\le a<s,(a,s)=1}a=s\varphi(s)/2$。置 $\chi=\chi_{-3}$。去掉与 $s$ 的其它公因子时只须对 $\ell\ne3$ 作 Möbius 反演：
$$
 \sum_{(a,s)=1,\ 1\le a\le s}a\chi(a)
 =\sum_{d'\mid\prod_{\ell\mid s,\ell\ne3}\ell}
   \mu(d')d'\chi(d')\sum_{j\le s/d'}j\chi(j)
 =-\frac{s}{3}\prod_{\ell\mid s,\ell\ne3}(1-\chi(\ell)).
$$
末步因 $3\mid s/d'$，且每块 $(3j+1)-(3j+2)=-1$。乘指标 $(1+\chi)/2$，得到 $\sum_{\mathcal R}(1-a/s)=\varphi(s)/4+\prod(1-\chi(\ell))/6$。代 (3) 给 (1)。最后 $6\mid s$ 给 $\varphi(s)\le s/3$，$\log_p(Cp^2\log(2p))=2+o(1)$。同式还给在这些真实素位中 $v_p(S_a)\le1$ 的比例至少 $1/4-o(1)$：其平均值至多 $3/2+o(1)$，深度至少二的每一处至少贡献二。此比例并不指定 $a=1$ 的深度。

## 3. 每个特征和用原有向三挠点读取

取 $Q=(0,1)$ 或 $(0,-1)$，$j=\sqrt{-3}\in\mathcal O_K$。对每个循环子群 $C\subset E[p]$ 令 $\phi_C:E\to E_C$ 为微分拉回系数一的 Vélu 短式，$S_C=\sum_{T\in C\setminus0}x(T)$，$C^\sharp=[j]C$。$[j]$ 的核是 $O,\pm Q$。商到 $y^2=x^3-27$ 的短式 $x'=x+4/x^2$ 由 $\pm Q$ 的 Vélu 公式得到；目标回 $E$ 按 $j^6=-27$ 缩放，微分拉回系数为 $j$。因此
$$
 x([j]T)=-\tfrac13(x(T)+4/x(T)^2),\qquad
 x_C(\phi_CQ)=-S_C+2\sum_{T\in C\setminus0}x(T)^{-2}.
$$
第二式在同一归一中直接为 $x(Q)+\sum_T(x(Q+T)-x(T))$；$x(Q+T)=2(1\mp y(T))/x(T)^2$，$T,-T$ 抵消奇项。$Q$ 不在此核，分母 $x(T)$ 对每个 $p$ 阶非零点非零。合得
$$
 S_C+S_{C^\sharp}=-\tfrac23 x_C(\phi_CQ).
$$
因为 $j^p\equiv-j\bmod p$，$[j\bmod p]^d=-1$ 对 Teich 代表成立，故 $\chi_a(j)=1$。每个 $\mathbf F_p^\times$ 标量在 $\chi_a$ 上也为一；于是 $\chi_a(C)$ 由 $C$ 任一生成元相对于 $P$ 决定。遍取全部 $p+1$ 个核，不再除 $p-1$，得到
$$
 A_a=-\frac13\sum_C\chi_a(C)x_C(\phi_CQ)
     =-\sum_{\gamma\in\mu_e}\frac{\gamma^{2da}}{x([\gamma]P)^2}.
                                                                    \tag{4}
$$
后一等式也可直接把 $x([j]T)$ 代入特征和。因 $j^2=-3$ 而 $j\bmod p$ 不是 $\mathbf F_p$ 标量，$C\mapsto C^\sharp$ 是无不动点的对合；上式保全部成对的原商与同一个三挠截面。它同 R1713.(8) 的全判别式导数各给同一 $eU^{j_a}S_a$。界 (1) 推进的是原同余长度，(4) 是同一被测和的额外标记读数。原 period 深度仍缺随 $p$ 增长的必要下界；R1699、R1701 中指定 whole 组合在野层除 $p$ 后的深轴及指定有理盘公共 Hensel 数字仍待判定。
