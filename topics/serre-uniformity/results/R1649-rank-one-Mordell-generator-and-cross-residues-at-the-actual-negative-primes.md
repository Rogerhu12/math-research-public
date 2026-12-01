# R1649　同一全负分母上的秩一原点、逐素 Frobenius 与交叉幂剩余

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。取 R1647 的 $s=4$、$\beta_F=0$ 原完幂分支，另假 $h_0\in p\mathcal O,\ \mathfrak B_4\ne0$。记
$$
 E=A_*=A_d^{(D_F)},\quad V=E[p],\quad D=K(E[p]),\quad
 N=\{\ell:\ell\mid Z\}=N_{\rm sp}\sqcup N_{\rm ns},\quad B\subset N_{\rm sp}.
$$
$B$ 是原 $\eta=\phi_{*,*}\delta_{p,F_*}(R)$ 的非零 Tate 惯性集。$N_{\rm sp},N_{\rm ns}$ 按 $F_*$ 之真实乘法符号划分。$S$ 是原满导子 Robert 单位 $u_\chi$ 及其共轭的全域单位幂类空间，取 R1647 §4 的同一个 $\iota:S^\vee(1)\simeq V$，正规化为相应有理类 $z$ 满足 $z_p=\eta_p$。未把两种曲线的整 Tate 模作全球识别。

## 1. 同一有理点实现本位和全部原负位

在上述支上，
$$
  \operatorname{ord}_{s'=1}L(E/\mathbf Q,s')=\operatorname{rank} E(\mathbf Q)=1,
  \quad \#\Sha(E/\mathbf Q)<\infty,\qquad \Sha(E/\mathbf Q)[p^\infty]=0.   \tag{1649.1}
$$
R1647.9 及其后给 $\operatorname{Sel}_p(E/\mathbf Q)=\mathbf F_p z$，$z_p\ne0$。这条有理 CM 曲线在 $p$ 的约化确实是好超奇：R1614(M3) 在 $s=4$ 给 $v_p(D_F)=-12$，取出有理局部平方后是原 $A_d$ 的未分歧单位扭；$p$ 在 CM 域 $K$ 惰且 $A_d$ 好。Burungale–Skinner 的原 Corollary A.2 直接以好超奇 CM、$\operatorname{Sel}_p\simeq\mathbf Z/p$、有限局部化非零为假设，给两个秩各一，Remark A.5(ii) 同时给整个 $\Sha$ 有限。原证明利用无本位有理 $p$ 挠和 Cassels–Tate 奇偶将有限层条件升到 Cor. A.2 所需的 Theorem A.1；此处直接用有限层推论。因此 Kummer 序列给 $\Sha[p]=0$，任何非零 $p$-primary 群必有阶 $p$ 元，遂得 (1649.1)。[Burungale–Skinner，*A p-converse theorem for CM elliptic curves*，Alpöge–Bhargava–Shnidman 论文之附录 A，Cor. A.2、Remark A.5(ii)，印 p.48，证明 pp.49–50](https://people.math.harvard.edu/~alpoge/papers/integers%20expressible%20as%20the%20sum%20of%20two%20rational%20cubes.pdf#page=48)。

取任一在 $E(\mathbf Q)/E(\mathbf Q)_{\rm tors}$ 中原始的有理生成元 $W$。$E(\mathbf Q)[p]=0$，故 $W$ 的 $p$-Kummer 类生成普通 Selmer 群，且 $\delta_pW$ 在 $p$ 非零。存在**同一个** $\lambda\in\mathbf F_p^\times$ 满足
$$
              z=\lambda\,\delta_{p,E}W,\qquad
                 \lambda\,(\delta_{p,E}W)_p=\eta_p .                  \tag{1649.2}
$$
$\lambda$ 由第二式唯一决定。更改 $W$ 的整体号使 $\lambda$ 反号；加有理挠点既不改变类，也不改变下节各余点的 $p$ 主分量。$\iota$ 及 $\lambda$ 的尺度对所有地方相同。

## 2. 原负位的整 Frobenius 与 Mordell 点读数

对任一 $\ell\in N$ 都有 $E/\mathbf Q_\ell$ 好约化，$\ell$ 在 $K$ 惰。确实 R1614(M2) 在实际好 $A_d$、乘法 $F$ 的局部最简模型上给 $v_\ell D_F=6p m_\ell$ 偶，故 $\ell\nmid 2dp$ 的扭未分歧。$\ell\equiv-1\bmod p$，$F$ 的 Tate 惯性指数 $6pm_\ell$ 被 $p$ 除尽，原共同 $p$ 标记的算术 Frobenius 在剩余层有不同的 $\mathbf F_p$ 特征值 $1,-1$，未分歧扭不改这个无序对。如果 $\ell$ 在 $K$ 分裂，这个矩阵属于满非裂 Cartan，后者中有 $\mathbf F_p$ 特征值的元素必为标量，矛盾。已知惰性后，在**整** $T_p E$ 上 Frobenius 对 $\mathcal O\!_K\otimes\mathbf Z_p$ 半线性，作用为非平凡共轭。其在二次 $p$ 进域上的形式为 $x\mapsto c\,x^\sigma$，故 $\mathbf Q_p$ 迹严格等于零。好约化的特征多项式于是为 $X^2+\ell$，在实际约化曲线上算术 Frobenius 自同态 $\Phi_\ell$ 有
$$
             \Phi_\ell^2=[-\ell],\qquad \#E(\mathbf F_\ell)=\ell+1.
$$
可由 Cayley–Hamilton 及 $\mathrm{End}(\bar E)\to\mathrm{End}(T_p\bar E)$ 单射获得。没有从剩余矩阵迹零直接提升整数迹。$D_w/\mathbf Q_\ell$ 是未分歧二次，$\mathbf F_\ell$ 的有理点 $p$-Sylow 循环，因为 $\Phi_\ell$ 在模 $p$ 固定维数恰一。

置 $k_\ell=(\ell+1)/p$，$\bar W_\ell$ 为好约化群中的原 $W$，允许等于 $O$。取 $[p]\bar Q=\lambda \bar W_\ell$，其中 $\lambda$ 取任一整提升。由好约化和 $p\ne\ell$，Kummer cocycle 的未分歧值可以在特纤读。用 $E[p]\simeq\bar E[p]$ 的同一专化，任意 $w\mid\ell$ 有
$$
 \boxed{\quad
 z_D(\mathrm{Fr}_{w})=\Phi_\ell^2\bar Q-\bar Q
     =-\lambda[k_\ell]\bar W_\ell
     =\iota\left(v\longmapsto
                \widetilde{\bar v_w^{(\ell^2-1)/p}}\right) .\quad}     \tag{1649.3}
$$
$\mathrm{Fr}_w$ 为算术 Frobenius，$v\in S$ 取真实全域单位代表；$\iota$ 的右侧经同一专化。$D$ 上 $V$ 平凡，换 $\bar Q$ 不改这个值。换 $\lambda$ 的整提升亦不改，因为 $[\ell+1]\bar W_\ell=O$。回 $\mathbf Q_\ell$ 的有限 $+1$ 线坐标是上式的一半；$(1+\Phi_\ell)$ 在该线上为二。$[k_\ell]\bar W_\ell=O$ 等价于 $W\in pE(\mathbf Q_\ell)$，这是循环 $p$-Sylow 与好形式核 $p$ 可逆的直接结果。所有 $v_p(\ell+1)>1$ 处均保留整个整数 $k_\ell$。故在 $B$ 内，要么这些实际倍点全为零，要么至少两处非零，由 R1620.6 的同一带权正交行给出；非零的各项可以逐点读 (1649.3)。

## 3. 只用同一个 $B$ 的交叉幂剩余读取

令 $\varepsilon\in\mathbf Z[C]$ 为 R1647 自然角色本底幂等元模 $p$ 的任一整群环提升，$C=\mathrm{Gal}(D/K)$。由于 $c=0$，$e_\chi(\mathrm{Cl}(D)/p)=0$。对任意 $w\mid\ell\in B$，存在 $x_w\in D^\times$ 使
$$
        \mathrm{div}(x_w)\equiv \varepsilon[w]\pmod{p\,\mathrm{Div}(D)} .
$$
这里 $[w]$ 在等式右侧表示素除子。先在普通理想类群中取 $\varepsilon[w]$ 的一个 $p$ 除类，用分式理想代表，减去其 $p$ 倍的除子后才能选主元；没有假定 $p\nmid h(D)$。对每个 $v\mid\ell'\in B$ 定义
$$
 R_v(x_w)=\widetilde{\overline{x_w(\ell')^{-v(x_w)}}^{\,((\ell')^2-1)/p}}\in\mu_p .
$$
则有真正的单个位等式
$$
       \boxed{\quad \lambda[k_\ell]\bar W_\ell=
          \sum_{\ell'\in B} 3m_{\ell'}a_{\ell'}
               \sum_{v\mid\ell'} i_v\big(R_v(x_w)\big) .\quad}         \tag{1649.4}
$$
右边先共用 R1620 的 $\iota_{\mu_p}$ 与原 $\phi_*$ 给各 $i_v$，在 $V$ 中求和后才到 $w$ 专化；与 (1649.3) 的 $\iota$ 是两个各有来源的箭头。

证明用同一差类 $\delta=\eta-z$。在 $p$ 它全零，$D$ 上只在 $B$ 以上允许分歧。在 $v\mid\ell'\in B$，$\eta_D$ 在单位的算术 Artin 值为 $-3m_{\ell'}a_{\ell'}i_v(R_v)$；在有理均匀元 $\ell'$ 的 Artin 值为零，因为 $Z/(\ell')^{m_{\ell'}}$ 是 $\mathbf Q_{\ell'}$ 的单位 $p$ 次幂，且 $p$ 奇给 $(\ell',\ell')_p=1$。$z_D$ 在这些地方未分歧。因此 $\delta_D(\mathrm{Art}_w\ell)=-z_D(\mathrm{Fr}_w)$，这个写法明确指定了分歧处的 lift。把 $\delta_D$ 对 $x_w$ 的全部 Artin 值相加为零。赋值部分因 $\varepsilon$ 的 $\Delta$ 相容作用恰为 $\varepsilon\,\delta_D(\mathrm{Art}_w\ell)=\delta_D(\mathrm{Art}_w\ell)$；其它非 $pB$ 单位值零，$p$ 处的整个值零。$B$ 上单位部分即上列负号的和，得 (1649.4)。两个 $\varepsilon$ 或 $x_w$ 选择的除子差被 $p$ 除尽，商属于 R1638 的虚单位；$z_p=\eta_p$ 给 $t=1$，(1638.2) 迫 $\Lambda_B$ 杀该商，故读数与选择无关。于是所有 $w\mid B$ 的原 Mordell 倍点，可以在同一除域中由原实际负素数和这些理想的幂剩余检测。不保证所得列中必有非零项。

## 4. 同 Mordell 行在另外两条 Tate 系数塔上的深度

经 R1628 原三条标记，把同一 $z$ 放在 $E,\ F_*,\ F'_*=(F_*)^{(-d)}$ 的 $p$ 挠上。记 $T_z=\{\ell\in N:[k_\ell]\bar W_\ell\ne O\}$。在 $E$ 上，$z$ 以 $\delta_{p^n,E}(\lambda W)$ 给整条相容塔。在 $F_*$ 的**全** $H^1(\mathbf Q,F_*[p^n])$ 中，若 $T_z\cap N_{\rm sp}\ne\varnothing$ 则可升最大层为一；若交集空，则每一有限层都可升。在 $F'_*$ 上以 $N_{\rm ns}$ 替 $N_{\rm sp}$，相同结论成立。

确实 $z$ 在原 $N$ 全未分歧。若相应 Tate 扭分裂，其未分歧非零类是 Frobenius 常商 $w_2\ne0\bmod p$。在 R1628(T2) 中 $\epsilon=1$、$1-\ell$ 为单位，先得 $v_2=0$，再得 $\ell(6p m_\ell) w_2=0\bmod p^n$，因 $0<m_\ell<p$ 已在 $n=2$ 矛盾。若未分歧值零，可在该处取零 lift。非分裂时未分歧值只在连通槽，可在 $(T2)$ 取惯性值零、$w_2=0$ 并任选连通坐标提升。原 $d$ 次 CM 同源及扭 $-d$ 将两种符号相互交换，并输送同一个剩余固定线。$p$ 位真整 Tate 格相同；其余位按 R1628 §§1,3，用好位未分歧、有限素于 $p$ 的惯性平均，以及在 $d$ 或分歧二扭处的零类。于是全位 Poitou–Tate 的 $\Sha^2(\mathbf Q,F_*[p^{n-1}])=\Sha^2(\mathbf Q,F'_*[p^{n-1}])=0$ 给所述每一有限层存在性；此处不承诺均不添新分歧或给相容全球塔。

还有有限群层的实际结果。若 $T_z\cap N_{\rm sp}$ 为空，$z$ 属于 $\mathrm{Sel}_p(F_*/\mathbf Q)$：在分裂位它为零，在非分裂位未分歧线即有限线（R1572 §2），其余各处按 R1614、R1628 的同标记有限条件。原有理点 $R$ 的 $F_*$-Kummer 类 $\eta$ 与它独立，因为 $\eta$ 在某 $\ell\in B$ 的惯性不零，而 $z$ 在 $N$ 皆未分歧。因此 $\dim\mathrm{Sel}_p(F_*/\mathbf Q)\ge2$。同理 $T_z\cap N_{\rm ns}$ 为空时，$z$ 在 $F'_*$ 上给一非零普通类。这里没有将这些类均认作原非 CM 扭的有理点；$\Sha(F_*)[p]$ 和所有 $B$ 倍点同时为零的支仍保留。


## 独立复核

主会话全文复核，亲读 Burungale–Skinner 附录 A 的 Corollary A.2、Remark A.5(ii) 及相应证明，逐项核好超奇、有限层普通群与本位非零三假设；回读 R1614、R1572 §2 及 R1628 全文，分别核实际扭曲的全部有限条件与整系数局部提升。global_route 独立复核 §2–4，并回读 R1620.3/.6、R1638.1/.2、R1628 和 Tate 全地方对偶的原文。整 Frobenius 的迹零由 CM 半线性得出，局部类的 1/2 来自真正未分歧二次层；交叉式使用 Art_w(ℓ) 而非分歧处未指定的 Frobenius lift。式 (4) 的自然幂等元只用于该原角色块，不能由 c=0 删除其它类群分量。最后只对另外两曲线宣称每个有限层的全 H¹ 存在性，未把它改成同支撑 Selmer 塔。全文纸证，O0–O6 仍 OPEN。
