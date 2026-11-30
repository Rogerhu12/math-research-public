# R1445 — 固定复乘曲线的有理准周期斜率及同一 Frey 曲线的交替互反

**状态：已证明（固定 CM 斜率、同一 Frey 互反必要式及最高形变项相消；主目标仍 OPEN）。**

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126。全文为纸证，不运行数学程序。

取 R1441 的四固定曲线、共同好超奇异模型及同一非 CM 完幂假设。写固定曲线为 $A:Y^2=X^3+aX+b$，$\omega=dX/(2Y)$，$C_A=D^{p-1}X,\ V=D^{p-2}X$。R1441 §4 的 $BV=X^p+b_0,\ DV=C_A$ 均用这个微分。以下各个差在原三二挠标记上取值，列视为模共同常数。

## 1　固定的有理斜率

令 $k=\mathbf Q(\sqrt{-d}),\ \alpha=(1+\sqrt{-d})/2$，选使 $[\alpha]^*\omega=\alpha\omega$ 的标号，$\bar\alpha$ 为共轭。其范数 $n=5,11,17,41$ 都奇。对 $\gamma=\alpha,\bar\alpha$ 写
$$
 H_\gamma(P)=\frac2\gamma\sum_{\{T,-T\}\subset A[\gamma]\setminus\{O\}}
           \frac{Y(P)}{X(P)-X(T)},\qquad
 c_\gamma=\frac1\gamma\sum_{T\in A[\gamma]\setminus\{O\}}X(T).
$$
这两个量随 Galois 一起交换 $\gamma$ 与 $\bar\gamma$。$H_\gamma$ 是奇函数；$H_\gamma\omega$ 只在核有单极，在每个非零核点留数 $1/\gamma$，在 $O$ 留数 $1/\gamma-\bar\gamma$。故 $D H_\gamma+\gamma X\circ[\gamma]-\bar\gamma X$ 无极为常数。按 $\omega=dt,\ X=\wp(t),Y=\wp'(t)/2,\ \wp(t)=t^{-2}+O(t^2)$，每个和项的展开为 $-t^{-1}-X(T)t+O(t^3)$，给
$$
 D H_\gamma=-\gamma X\circ[\gamma]+\bar\gamma X-c_\gamma . \tag{C1}
$$
特别
$$
 L_d=\frac{c_\alpha}{\alpha-\bar\alpha}\in\mathbf Q .
$$
确实，对 $\beta=\bar\alpha$，比较
$H_\alpha\circ[\beta]+\bar\alpha H_\beta$ 与 $H_\beta\circ[\alpha]+\bar\beta H_\alpha$。在每个几何点，其相对于 $\omega$ 的留数都是
$(\alpha\beta)^{-1}\mathbf 1_{[\alpha\beta]P=O}
-\overline{\alpha\beta}\mathbf 1_{P=O}$；这同时处理两核相交点。差函数只可能有单极且奇，故恒零。对该式施 $D$ 并用 (C1)，得
$(\beta-\bar\beta)c_\alpha=(\alpha-\bar\alpha)c_\beta$，所以 $c_\beta=-c_\alpha$。未来改换两个 CM 嵌入也不改有理 $L_d$。

除固定有限素数使上述模型、核和函数好约化。在 $p$ 惰于 $k$ 时 $\gamma^p=\bar\gamma$（此处及下式 $\alpha$ 等作剩余类）。在同一特纤维有精确恒等式
$$
 V\circ[\alpha]-\alpha V=H_\alpha^p .                             \tag{C2}
$$
局部核点用平移的不变切向一参数 $u$，R1441 的 $V=u^{-p}+O(u)$。在非零核点处 $u([\alpha]P)=\alpha u+O(u^2)$，故左边唯一主部 $\alpha^{-p}u^{-p}$；右边由留数亦为此主部。原点时左边主部 $(\alpha^{-p}-\alpha)u^{-p}$，右边为 $(\alpha^{-1}-\bar\alpha)^p u^{-p}$，两者相同。其余处均正则，奇性锁差为零。这个主部论证在残特征 $p$ 取 $p$ 次幂，故不存在未计的 $u^{1-p},\ldots,u^{-1}$ 项。

应用 $B$ 到 (C2)。由实际特征零复乘的微分拉回，$B[\alpha]^*=\alpha^p[\alpha]^*B=\bar\alpha[\alpha]^*B$；R1441 的 $B(f^p)=-(Df)^p$。再用 (C1)，消同一 $[\alpha]^*X^p$ 及 $X^p$ 得
$$
 (\bar\alpha-\alpha)b_0(A)=c_\alpha^p=(\bar\alpha-\alpha)L_d .
$$
这里 $\bar\alpha-\alpha$ 对 $p\nmid d$ 为单位。因此 $b_0(A)=L_d\bmod p$，而 $B_F=B+\kappa D$ 给 $b_0(F)=L_d+\kappa C_A$。这项固定斜率与 $F$ 的第二位没有混同。

固定复准周期原函数 $\zeta_{\rm CM}(t)=\zeta(t)-L_dt$ 满足
$\zeta_{\rm CM}(\alpha t)=\bar\alpha\zeta_{\rm CM}(t)+H_\alpha(t)$：施导数用 (C1)，常数由奇性固定。令
$$
 E_p=[t^{p-3}]\zeta_{\rm CM}(t)\frac{X(t)}{Y(t)},\qquad
 F_p=[t^{p-3}]\frac{\zeta_{\rm CM}(t)}{Y(t)} .
$$
R1441 §4 已给这些系数所需的整截断。真实半周期 $R_e=Y/(X-e)$ 满足
$R_i-R_j=(e_i-e_j)(X+e_i+e_j)/Y$，由此原 (N.4) 的一次列为
$$
 L_i=\frac{(p-3)!}{C_A}\big(E_p e_i^p+F_p(e_i^p)^2\big)+\mathrm{const}.
                                                                    \tag{C3}
$$
两项均由同一固定有理短式与同一有理斜率形成，仍保素数相关的系数读取。

## 2　原 Frey 自配对与第二位

对 $r,s\ge2,\ r+s=p,\ s>(p-1)/2$，在 $L=H_3(\zeta_p)$ 的同一带标号 Frey 曲线取

$
  (U^F_{r;10},U^F_{s;20})_w/(U^F_{r;20},U^F_{s;10})_w .
$

在每个 $\ell\mid Z$，两个非连通低二点 $i,j$ 的差包 $U^F_{a;ij}$ 对所有权 $a$ 都当地为 $p$ 次幂：在 R1441 §1 的真实 Tate 式，每个 $b\ne0$ 的高点主项首先严格浅于两个低横坐标；每个 $b=0$ 的高点又是非平凡 $\mu_p$ 单位参数，两个低坐标均约零而高坐标非零。故逐因子比已是主单位。所需标记扩域次数素于 $p$，由范数下传。因此两个局部标记差同态都只经指标平面的一维商，交替配对零，即使低权 $r$ 不是虚单位。在其余非 $p$ 位两个相比包有 $p$ 倍赋值，驯配对亦零。在 $p$ 上按 R1441 §2 的同位顺序，$s+r=p$ 奇，使 $\mathrm{sgn}^{r+s}$ 完整保留换位负号；两分母 $\Gamma_F^{r+s}$ 与行列式同在负 Frobenius 线，得到
$$
 \det(1,d_r^F(e'_i),d_s^F(e'_i))=0 .                               \tag{C4}
$$
全局的固定 $A$ 低权与 $A$ 或 $F$ 高权也同样给零行列式，因为这时两个包都已是虚单位。$r=2$ 时置 $m=(d^M_2(\xi_i)),a=(d^A_2(e_i)),H_J=(d^J_{p-2}(e_i^J)),E=(e_i^2)$。若 $m\wedge a\ne0$，则 R1441 (N.1) 与刚才的固定 $A$ 低权式迫 $H_A=H_F=0$。由 (N.4)，此时原 $\kappa$ 要么零，要么
$$
              L=-\frac{3\kappa}{16C_A^3}E .                         \tag{C5}
$$
$E$ 是非恒定列（互异三根不可能都有同一平方），故在这个可明确定义的分支至多一个非零 $\kappa$。更一般，只要 $H_A=0$（在指定 $p$ 位的标记差向量为零），R1443 §3 给全球 $F=b_s A$，共同 $\zeta_p-1$ 的参数中两列各带非零因子 $\Gamma_J^{-s}$。故 $H_F=0$，上面至多一个非零 $\kappa$ 的结论仍成立；没有要求 $b_s=0$，也没有要求 $m\wedge a\ne0$。一般在 $\kappa\ne0$ 分支也有 $(m\wedge a)(L\wedge E)=0$。没有断言四个固定模型的所测外积必为单位或所测 $\kappa$ 必非零。

## 3　最高形变项的精确二挠分布

对任一固定非零二点 $T_i$ 的半周期函数取 $G_i(t)=\sqrt{X(t)-e_i}$ 且 $G_i(t)\sim1/t$。其在原周期平移下的符号为与 $T_i$ 的二次 Weil 配对，亦可从标准 sigma 商 $G_i=\exp(-\zeta(T_i)t)\sigma(t+T_i)/(\sigma(t)\sigma(T_i))$ 和 Legendre 周期关系直接算出。故
$$
 G_i(2t)-G_j(2t)=\zeta(t+T_i)-\zeta(T_i)-\zeta(t+T_j)+\zeta(T_j).
                                                                    \tag{C6}
$$
两边均是原格上的椭圆函数；在 $T_i,T_j$ 留数 $1,-1$，其余二挠点无极。原点常数皆零。这给 R1357/R1441 同一 $h_{2r}$ 的准确尺度
$$
 h_{2r}(0;T_i)-h_{2r}(0;T_j)=
 -\frac{D^{2r-2}X(T_i)-D^{2r-2}X(T_j)}{2^{2r-1}(2r-1)!}.
$$
因为 $h_{2r}$ 读取 $tG_i(t)$。具体地，先固定 $r$，再限充分大 $p>2r+2$。略去每列共同非零归一，低列是 $(B+\kappa D)^rD^{r-2}X$，最高项 $\kappa^rD^{2r-2}X$。高列是 $(B+\kappa D)^{p-r}D^{p-r-2}X$。第 $j=r+1$ 项对 $D^{p-1}X=C_A$ 再施正次 $B$，故零；第 $j\ge r+2$ 项含 $D^pX=0$。第 $j=r$ 项除去单位二项系数为 $B^{p-2r}V=(D^{p-2r-1}X)^p$，后一式由 $BV=X^p+b_0,\ B(f^p)=-(Df)^p$ 连用，因 $p-2r-1$ 偶。R1357 的 Kronecker 递推按 R1441 §4 同样的极界消常数（现在只用固定 $l=2,\ldots,2r+1$，排其有限坏素）给模标记常数 $C_A^{2r-1}D^{p-1-2r}X(T_i)=h_{2r}(0;T_i^p)$。再取 $p$ 次幂，三个二点在 $\mathbf F_{p^2}$ 且固定短式在 $\mathbf F_p$，所以得到实际 $T_i$ 行。在固定 $r$ 后的充分大 $p$，这正说明把 (C4) 双列都取最高 $\kappa^r$ 的行列式项恒零；它不提供原特殊 $\kappa$ 的非零读数。余式和全部当地类仍在，特别保 $\tau=0$、高列本位零及所有真实分母位同时分裂。全文为纸证。

## 来源与边界

- [R1441](R1441-original-high-norm-virtual-units-and-integral-deformation-operator.md)：原三标记、所有非 $p$ 位、临界六位迹、整算子 $B$ 与 (N.4) 的全部尺度。
- [R1443](R1443-original-full-Tate-unit-and-fixed-ray-generators.md)：同一个全球标量及共同 $\zeta_p-1$ 参数中的 $\Gamma_J$ 归一，不反除标量或本位列。
- [R1357](R1357-original-fixed-complementary-weights-at-four-Mordell-points.md)：(FW.2–3) 的固定 Kronecker 系数和下一项消常数证明；本篇只在固定有限截断消费。

固定 $L_d$ 的特征零构造、CM 拉回与所有核点的主部由 §1 自足证明；指定 $E_p,F_p$ 或高列并未证明非零。
