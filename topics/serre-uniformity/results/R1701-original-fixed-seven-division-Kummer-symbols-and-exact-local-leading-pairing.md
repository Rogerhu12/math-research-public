# R1701　原楔积的固定七分函数、无惰素余度分母的全轨 Kummer 读数和本位导子首项

2026-12-01，全文纸证。沿 R1689、R1692、R1698、R1699，$K=\mathbf Q(\sqrt{-3})$，$p\equiv11\bmod12$ 充分大，保留固定权四 Weston 例外，$O=W/p^2W,\ \kappa=W/pW,\ M=p^2$。$D_j=K((p^j))$，$\Delta_j=\mathrm{Gal}(D_j/K)$，$d=2p^2+1$，$\lambda=\psi/\psi^c\bmod p^2,\ \vartheta=\omega/\lambda$。在 $G_{D_2}$ 用 R1689 同一 $\zeta_M$ 把 Kummer 值标为 $O(\lambda)$，模 $p$ 用 $\zeta_p=\zeta_M^p$。保指定 $B_s$、$\ell_0$、原有理共同根及两个完整 whole 输入所需的 R1687.(24) 深度和分离条件。§1–3 不需两端分离；其全局切向仍保 R1689 前提。

## 1. 同一反向角色可以固定非实辅助素

取 $\iota=\sqrt{-3}$，$\zeta=(\iota-1)/2$，$\alpha=2+\iota$，$\mathfrak a=(\alpha)$ 的范数为 $7$。这里 $\alpha$ 采用原正 CM 嵌入。R1689 的算术理想特征给
$$
 7-\bar\vartheta(\mathrm{Fr}_{\mathfrak a})
   =7(1-(\alpha^c/\alpha)^3)=126\iota/\alpha^3\ne0\pmod p .       \tag{1}
$$
R1689 §3 在 $D_1$ 给某个允许平滑 $\mathfrak a_*$ 的本原投影。Viguié §3.(3.1) 的两次平滑关系在无挠的 $\vartheta$-tame 投影中准许在特征零消去共同指数 $12p$。因此原始 $u_1(\mathfrak a)=\psi(1;(p),\mathfrak a^{-1}(p))$ 的投影也本原：等式的左端是 (1) 的单位提升乘 $e_{\bar\vartheta}u_1(\mathfrak a_*)$，右端是某个整群环标量乘 $e_{\bar\vartheta}u_1(\mathfrak a)$。同一平滑有 $N_{D_2/D_1}u_2(\mathfrak a)=u_1(\mathfrak a)$。采用此固定 $\mathfrak a$ 后 R1689 的整 Kummer 类 $\mathfrak u_7$ 为同一自由秩一模的基。与 $c_{\rm phys}$ 比较的单位在所有指标共同，R1692 的 $a_{\ell_0}=1$ 整规范使该单位抵消。这里角色是 $\vartheta$；R1698 对 $\lambda$ 采用固定 $(5)$。

在 $E_\circ:y^2=x^3+1$ 取与 R1698.(2) 同一微分和 CM 正作用，$[\zeta](x,y)=(\zeta x,y)$。模 $\mathfrak a$ 有 $\zeta=2$。若 $T\in E_\circ[\alpha]-0$，$[2]T=[\zeta]T$，且 $x(T)\ne0$；$y(T)\ne0$ 因阶为 $7$。倍点式 $x(2T)=x(T)(x(T)^3-8)/(4(x(T)^3+1))$ 给
$$a_7=(8+4\zeta)/(1-4\zeta),\qquad
 \prod_{T\in(E_\circ[\alpha]-0)/\pm}(x-x(T))=x^3-a_7.             \tag{2}$$
三个 $x$ 互异，被 $\zeta$ 循环。$1-4\zeta$ 的范数是 $21$，在本文所有惰好素上为单位。取相容的原始射线点 $P_j$，以格齐次缩放对应到 $E_\circ[p^j]$。Oukhaba–Viguié §3.(1),(3),(5) 给
$$u_j(\mathfrak a)=\delta_\alpha V_j,\qquad
 V_j=(x(P_j)^3-a_7)^{-1},\qquad
 \delta_\alpha^{12}=\Delta(E_\circ)^6/\alpha^{12}.                 \tag{3}$$
$V_j$ 在原射线域：改变 CM 生成元所引入的 $\mu_6$ 固定 $x^3$；亦可由 (3) 和原 Weber 函数互反。$\delta_\alpha$ 与 $12\iota/\alpha$ 仅差十二次单位根，因为 $\Delta(E_\circ)=-432$。十二次根单位的 $p$-张量为零，基常数在 (4) 的非平凡 tame 角色加权和中为零。因而可用 $V_j$ 取代 $u_j$ 作 (4) 的完整投影。两原点选择用同一嵌入；未单独变换某个 $\ell$ 的分母。参见 [Oukhaba–Viguié，§3.(1)–(5)](https://arxiv.org/pdf/1311.3565#page=3) 及 [Viguié，§3.(3.1)](https://www.numdam.org/item/10.5802/jtnb.808.pdf#page=8)。

## 2. 在实际 Frobenius 取 corestriction

取 $\mathrm{Kum}_{V_2}\in H^1(G_{D_2,S},O(\lambda))$，局部以固定 $\zeta_M$ 读 Kummer。若改用原 $\delta_\alpha V_2$，未投影时个别坏位可先扩大 $S$，投影后回到原集合。也可一开始在全 Galois 群取下式。R1689.(4) 的唯一下降严格为
$$
 \mathfrak u_7=|\Delta_1|^{-1}
            \mathrm{cor}_{D_2/K}\mathrm{Kum}_{V_2}.                 \tag{4}
$$
确实限制 (4) 到 $D_2$ 给 $\sum_{\tau\in\Delta_2}\tau\mathrm{Kum}_{V_2}/|\Delta_1|$。$O(\lambda)$ 上的 $\tau$ 搬运为 $\lambda(\tau)$，普通 Kummer 根单位的搬运为 $\omega(\tau)$。故等于 $\mathrm{Kum}_Y$，其中 $Y=|\Delta_1|^{-1}\sum_{\tau}\vartheta(\tau)^{-1}\tau V_2$ 是原整幂类。限制单射由 R1689 §3 有 $\lambda(\tau_0)-1$ 可逆的 tame 中心元给出。扩大 $S$ 后同样单射，而原构造在 $S$ 外未歧，故 (4) 也在原域。分母只有 $|\Delta_1|=(p^2-1)/6$。

对惰好素 $\ell\nmid6p$，取与 R1689.(5) 同一算术 $s=\mathrm{Fr}_\ell$ 和上位；$\mathfrak l=(\ell)$ 在 $K$ 的范数 $q=\ell^2$。记 $\sigma=s^2|_{D_2}$、$f=\operatorname{ord}_{\Delta_2}\sigma$，$v_\ell$ 是所取 $D_2$ 上位。$\lambda(s^2)=1$、$\omega(s^2)=q\bmod M$，且 $D_2$ 含 $\mu_M$，故 $M\mid q^f-1$。用 $\log_{\bar\zeta_M}$ 表示有限剩余域中相对于同一 $\zeta_M$ 约化的离散对数，$\bar\zeta_M$ 的阶仍为 $M$。定义
$$
 C_\ell=\frac{B_s}{|\Delta_1|}
 \sum_{\tau\in\Delta_2/\langle\sigma\rangle}
 \vartheta(\tau)^{-1}
 \log_{\bar\zeta_M}\!
 \left(\operatorname{red}_{v_\ell}(\tau V_2)^{(q^f-1)/M}\right)
 \quad\in O.                                                       \tag{5}
$$
每项只在 $\mathbf F_{q^f}$ 对一个非零元取幂。可直接取原 $P_2$ 在好曲线的约化，$\sigma$ 在点上由 $[-\ell]=\mathrm{Fr}_\ell^2$ 作用，核的六次单位已由 $x^3$ 消去。$\tau$ 对应原算术理想代表 $[a]$ 时，$\tau V_2=1/(x([a]P_2)^3-a_7)$；选 $a$ 须连同固定的 $P_2$ 和上位。所有 $p^2$-点在 $\ell\ne p$ 的好纤维上仍具原阶，既不落 $E[\alpha]$ 也不落 $O$；$\ell=7$ 分裂，不在 (5) 内。$x([a]P_2)$ 的实际坐标或需更大域，但立方有理函数已属所列剩余域。

证明 (5) 为 $\mathfrak u_7$ 的实际 $B_s\mathfrak u_7(s^2)$。在 $\ell$ 对 (4) 作限制与 corestriction 的双陪集分解。每条 $\langle\sigma\rangle$ 轨在 $K_{\mathfrak l}$ 的未歧扩域次数为 $f$。$\lambda$ 在整个此分解群平凡，故该局部项于算术 $\mathrm{Fr}_q$ 的群转移是 $\mathrm{Fr}_q\mapsto\mathrm{Fr}_{q^f}$；直接在 $1,\mathrm{Fr}_q,\ldots,\mathrm{Fr}_q^{f-1}$ 的陪集代表上计算，前 $f-1$ 项为单位，最后一项为 $\mathrm{Fr}_{q^f}$。这里取的是 $H^1$ 对同态的转移。对 $M$ 次 Kummer，剩余域上的这个值正是 $(\operatorname{red}\tau V_2)^{(q^f-1)/M}$ 的离散对数；$O(\lambda)$ 的搬运相对普通 Kummer 多 $\vartheta(\tau)^{-1}$。更换 $\tau$ 为 $\tau\sigma^j$，对数多 $q^j$、权多 $q^{-j}$，所以每条轨的读数独立。最后乘原 $B_s$ 即得 (5)。这也与 R1689 的交换子读数相同，因为 $\mathfrak u_7([s^2,\tau_0])=(1-\lambda(\tau_0))\mathfrak u_7(s^2)$。全式没有 $1/f$，特别允许 $p\mid f$。

## 3. 全部原奇槽的加权剩余符号

对分裂好素令 $C_\ell=0$。记 $a_N$ 为原 CM 特征的未变形好 Euler 系数，同权行列式为 $\ell^d$。对于与 $6p$ 互素的奇指标 $N$，若有恰一个惰素 $\ell$ 以奇重数 $2j+1$ 出现，则
$$ \mathbf b_N^{(7)}=(j+1)(-\ell^d)^j C_\ell\,a_{N/\ell^{2j+1}}.    \tag{6} $$
若不满足此条件则 $\mathbf b_N^{(7)}=0$。这是因为惰素处 $a_\ell=0$，局部 Euler 生成函数的一阶项是 $C_\ell X/(1+\ell^dX^2)^2$。分裂处一阶项为零；不止一处惰奇因子时余积的零阶已零。$3,p$ 倍的原奇槽仍为零。在 R1699 相同整标定 $\ell_0$ 上 $C_{\ell_0}\in O^\times$，因固定新平滑仅把全套 $b$ 乘一个共同单位。

取 $L=9m-4$、R1699.(12–13) 的全部整 $\rho_N^{-}$。对 $\ell\le L$ 惰好素写
$$ M_\ell=\sum_{\substack{N=\ell^{2j+1}h\le L,\ (h,\ell)=1\\
          N\ {\rm odd},\ (N,6p)=1}}
         \rho_N^-(j+1)(-\ell^d)^j a_h .
$$
若 $h$ 含别的惰奇因子其 $a_h$ 自动零。在 R1699 的同一实际输入，
$$
 \mathcal J_-=\sum_{\ell\le L} M_\ell C_\ell/C_{\ell_0},\qquad
 \mathcal J_+=\sum_{N\ {\rm odd}\le9m+4}\rho_N^+a_N(F_{\mathsf K}),
 \quad\mathsf K=2p^2+2.                                             \tag{7}
$$
因此真实两行的有号整数分子，在 $O$ 中就是
$$
 H(x)=\widehat K_\diamond
  \bigl(\hat x_+\mathcal J_+ C_{\ell_0}+\hat x_-\sum M_\ell C_\ell\bigr)
        -p\,\widehat{x_+G_{\star,+}+x_-G_{\star,-}}\, C_{\ell_0}.    \tag{8}
$$
在 whole 共同根、分离支，$H(x)\in pO$ 且 $H(x)/(p C_{\ell_0})=-(x_+N_++x_-N_-)$。整个有限域和要到模 $p^2$，尤其不能逐个对 (5) 或单个 $\rho_N^-$ 除 $p$。$\ell_0$ 可保以前选择，若采用 R1699.(15) 则可在该窗内取到。两 $G_\star$、$12d_T^{\mathsf K}$、三个 CM、$I$ 内原来的总整除条件及同一公共数字仍在；取 $(-D_-,D_+)$ 读负楔。

## 4. 同一七平滑在本位的第一非零项

令 $L_v=K_v(U)$ 为 R1698.(2) 的实际整 Lubin–Tate 点域，$U^{e}=p,\ t=U^\nu,\ e=p^2-1,\ \nu=3(p-1),\ a=e/\nu$。于是 $L_v/F_{1,v}$ 次数为 $\nu$，$L_v$ 含 $\mu_p$。模 $p$ 后 R1689.(4) 限制回 $D_1$ 的 Kummer 类恰为 $Y_1=e_{\bar\vartheta}V_1$：在 $D_2$ 上限制值是该一层值（整和过 wild 子群正是实际范数），两者取同一下降到 $K$，因限制核的 tame 中心投影为零。更具体在 $D_1$ 的 Kummer 限制核为 $\operatorname{Hom}(\mathrm{Gal}(D_2/D_1),\mu_p)$，该项只具 $\bar\omega$ 作用，$\bar\vartheta\ne\bar\omega$ 排掉。在 $L_v$ 以两剩余嵌入 $\varepsilon_0,\varepsilon_1$ 表示对应的直和项。

$\bar\vartheta=\omega_0^{4p-2}$，其共轭幂为 $p^2-2p+3$。令 $s_0=4p-2$，为其最浅正幂，$s_0<6p$。剥去 $V_1$ 中的 $U^6$ 和基单位（因 $\mu_e$ 为零张量，$[U]$ 属平凡角色），倒数的规范分母
$$ R_7(z)=z^6(x(\phi(z))^3-a_7)\in1+z^6W(k)[[z^6]] $$
只含 $6$ 倍次。模 $U^{s_0+1}$ 时 $p=0$，$\log(1+x)$ 在 $U^6$ 的理想上只需小于 $p$ 次，故给真实群商的整加性坐标，不需在 $L_v$ 评价整个非收敛指数。投影只在次数 $s_0$ 留 $\varepsilon_0$ 项，更高的一切仍保在 $U^{s_0+1}$。R1698 的严格整同构至次数 $e-1$ 准许以规范 $\wp$ 的系数读取 $R_7$。

在复格 $L_\circ^{\rm per}$ 上，$x^3-a_7=\sigma(\alpha z)/(\alpha\sigma(z)^7)$。说明其椭圆归一：$[\zeta]$ 保格给 $\eta(\zeta v)=\zeta^{-1}\eta(v)$，其中 $\eta$ 为 Weierstrass zeta 的准周期。其在格的实线性延拓故反线性，$\eta(\alpha v)\alpha=7\eta(v)$。两个 sigma 准周期指数相消，可能的符号以平方消去；和 $x^3-a_7$ 的除子相同，平方之比在紧椭圆曲线上为常数，再由两者首项 $z^{-6}$ 确定原比为 $1$。以 R1698.(7) 同一二次对数微分，且 $\alpha^{s_0}=\bar\vartheta(\mathfrak a)\bmod p$，得到
$$
 Y_1 \equiv 1+A\,\varepsilon_0 U^{s_0}\pmod {U^{s_0+1}},\qquad
 A=\frac{\bar\vartheta(\mathfrak a)-7}{6}\,
                 [z^{4p-4}]\wp(z)\pmod p .                          \tag{9}
$$
这里主单位同余按 $O$ 张量及其 $p$-幂类理解，(9) 取上述投影给的实际代表。$s_0(s_0-1)\equiv6$，且没有 R1698 的 $m$ 因子，因为当前在一层整个 Ray 域只作 $\vartheta$ 投影，不对有理标量作范数。规范 $z^2\wp$ 给所列系数的整性。

固定 $d_p=\operatorname{red}((\zeta_p-1)/U^{p+1})\in k^\times$，故 $d_p^{p-1}=-1$。在算术互反规范写 $(v,w)_p=\mathrm{Art}^{\rm arith}(w)(v^{1/p})/v^{1/p}$。若 $v=1+x$, $w=1+y$ 的首项为 $A'U^{s_0},B'U^{e-\nu}$，两阶和为 $p(p+1)$。由 Steinberg 关系
$$ (1+x,1+y)_p=
  \left(\frac{1+x}{1+x+xy},-x(1+y)\right)_p. $$
首参数是 $1-xy/(1+x+xy)$；令 $\Pi=\zeta_p-1$，则它为 $1+\Pi^p b$，$\bar b=-A'B'/d_p^p$。$(1+\Pi z)^p=1+\Pi^p(z^p-z+\cdots)$，约化 Artin–Schreier 式 $z^p-z=\bar b$ 给未歧扩张（或分裂），Hensel 因导数 $-1$ 为单位。算术剩余 Frobenius 将根平移 $\mathrm{Tr}_{k/\mathbf F_p}\bar b$，故上式的离散对数为 $-s_0\mathrm{Tr}(A'B'/d_p^p)$。其中第二参数赋值是 $s_0$；若首深更高，则第一参数深于 $p(p+1)$，已为 $p$ 次幂。$O$ 张量时此式双线性延伸，在两个 $\varepsilon_0$ 分量取 $\sigma_0$ 一项。由 R1698 的 $U_d=\varepsilon_0t^{a-1}$、从 $F_{1,v}$ 到 $L_v$ 的 norm–inclusion 为 $\nu$，原下降类的精确本位尺度为
$$
 \boxed{\quad
  \nu\,\bar{\mathfrak u}_7(U_d)
       =-\frac{s_0 A}{\sigma_0(d_p)^p},\qquad
   [z^{4p-4}]\wp(z)\not\equiv0\pmod p .
 \quad}                                                            \tag{10}
$$
将 R1698 的 $U_d$ 由对数送回实际主单位，首项保持；高阶对 (10) 无贡献。$\bar{\mathfrak u}_7$ 与 R1692 原非晶体切向差单位，(1) 又为单位，故 (10) 的不消失成立。给定任何 R1698.(11) 的真局部代表 $u'$，$\bar{\mathfrak u}_7(u')=\bar{\mathfrak u}_7(U_d)(u_d-6\bar G_d u_s/\bar G_s)$，因 R1698 的全局单位正是该泛函的核。对 $u_\circ'$ 取同式为 $\bar C_{\ell_0}$，与 (7–8) 共用一个校准。

## 5. 判定范围

(5–8) 给真正指定 $\mathfrak L_{\hat y}$ 的全有限域幂剩余，无须在野层除惰性剩余度，也无须先主化各个 $\mathfrak L\mid\ell$。(9–10) 给其实际校准泛函在固定深轴的单位，和 R1698 的浅全局单位线使用不同角色。指定共同根仍要证明 (8) 对原测试组合的商非零，或当两导皆零时至少一整行非零。该结论不随 (1)、(10) 的两个单位自动推出。所有未分离支保有 R1674 的整组合和原公共数字约束。全文未运行数学程序。

## 独立审校记录

O2独核§4真一层输入、截对数、准周期、临界Steinberg号及norm–inclusion；global全文及Robert原互反式独审。root全文终审：固定α=2+√−3的平滑单位、真实corestriction及Mackey的λ/ω搬运、每条轨代表不变性、惰Euler的一阶全权、原整ρ及G★逐项核清。根审另核顶层Artin–Schreier的负号、实际ζ_p/U^(p+1)相位与ν，而未从两个校准单位推出指定有限加权和非零。全文无数学程序。
