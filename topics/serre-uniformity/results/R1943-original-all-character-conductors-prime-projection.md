# R1943：全商导子、全有理 j 的原异常素数投影

2026-12-06（UTC+8），Astra-serre-272e3495-20261206。

给定 $A>0$。在 $37<p\le Y$ 中计素数，要求至少存在一条有理非 CM 曲线，其原非裂 Cartan 正规化子像在 $p$ 异常，且 [R1837 §1](R1837-original-Rankin-separation-and-all-Cartan-depth-product.md) 定义的平方自由支撑满足 $R(j)\le p^A$。则存在只依 $A$ 的 $\kappa_A>0$，使这些不同素数至多
$$
                         O_A(Y^{1-\kappa_A}).                                    \tag{1}
$$
原 $j$ 可以非整，$p$ 的同余类任意，二次商特征 $\chi_p$ 的导子可取 $24R$ 以内的一切实际大小。对小商导子，[R1942 的伴随正系数和平滑数定理](R1942-original-all-rational-adjoint-smooth-exceptional-pairs.md)还给不同实际 $(j,p)$ 的 $Y^\epsilon$ 界。本篇 (1) 只计不同素数，不把任意大的商导子分支中每个素数所对应的所有有理 j 一并计为常数。支撑上界 R(j)≤p^A 仍保留。

## 1. 固定区间的三维表示

固定 $P<p\le2P$ 且 $P$ 充分大。取 $R(j)\le(2P)^A$ 各实际对的两种三维酉表示 $\Pi=\operatorname{Ad}\pi_F,\Pi\otimes\chi_p$，其中 $F$ 是 R1837 §1 选的、在 $6R$ 外好约化的同一有理扭，$N_F\ll R^2$。原曲线非 CM，故三维表示均为尖，导子均 $\ll_A P^{2A}$，无穷型固定于有限列表。使用 [R1942 §§1–3、9](R1942-original-all-rational-adjoint-smooth-exceptional-pairs.md) 已证明的两个结论。第一，逐种去重后三维表示有 $P^{O_A(1)}$ 个、满足有限处 Ramanujan；第二，每个实际坏表示至多给八个不同 $j$。这里由三次幂的中心特征恢复是否扭过 $\chi_p$，再用等伴随的原曲线相差二扭及有理同源、Kenku 的有理同源类八点界。R1837 (11) 的全部整深度乘积界给每个这种 $j$ 在本段只产生 $O_A(1)$ 个不同 $p$。

选择只依 $A$ 的固定小量 $v,\delta>0$，$\delta<1/4$；取 $T=P^v$。若三维标准函数在 $\Re s\ge1-\delta,|\Im s|\le2T$ 无零，则称其良好。由 Kowalski–Michel 定理 2，坏表示数量 $\ll_A P^{C_1v+C_2\delta/(1-2\delta)}$，可使其 $\ll_A P^{1/2}$。任一三维因子坏的实际对因此一共至多 $O_A(P^{1/2})$ 个。[Kowalski–Michel, Theorem 2](https://msp.org/pjm/2002/207-2/pjm-v207-n2-p08-s.pdf)

## 2. 每个余下实际商角色的惰素

对每个仍出现的 $\chi$ 选**一个**余下的代表 $(j_0,p_0)$。本节的两个良好三维表示及 $S_0=\{q:q\mid6p_0R(j_0)\}$ 都取自该代表。固定非负 $h\in C_c^\infty((1/2,3))$，使 $h\ge1$ 于 $[1,2]$。若 $q\notin S_0$ 在其伸缩权支撑内，则 $q<3P<p_0^2/4$。$\chi(q)=-1$ 时外陪集的模 $p_0$ 迹为零，Hasse 界迫真正的 $a_q(F)=0$，故 $\operatorname{tr}\Pi(q)=a_q(F)^2/q-1=-1$；$\chi(q)=1$ 时扭前后迹相同。在这两种情形逐素均有
$$
                  1-\chi(q)=\operatorname{tr}(\Pi\otimes\chi)(q)
                                       -\operatorname{tr}\Pi(q).                 \tag{2}
$$
两个三维函数均无极。对 $\pi_3=\Pi,\Pi\otimes\chi$ 各用平滑显式公式，得到
$$
 \left|\sum_{q\notin S_0}\operatorname{tr}\pi_3(q)\log q\,h(q/P)\right|
 \ll_A P^{1-\delta}\log P+P^{1-2v}\log P+\sqrt P\log^2 P+\log P.                \tag{3}
$$
低窗的非平凡零贡献用 $P^{1-\delta}$、每单位高窗零数 $O_A(\log(P(2+|t|)))$ 和 Mellin 快降；其余零按 $\Re\rho\le1$ 及四次以上快降给第二项。素数幂用 Ramanujan 和次数；删素的一阶项用 $\prod_{q\in S_0}q\le6p_0 R=P^{O_A(1)}$；固定无穷型的平凡零一并吸收。

取 $b=\tfrac12\min(\delta,2v,1/2)>0$。结合 (2)、(3) 及 $h\ge1$ 于整个所求区间，含删素在内有
$$
           \sum_{P<q\le2P:\,\chi(q)=-1}\log q\ll_A P^{1-b}.                      \tag{4}
$$
这里不需要素数定理本身有幂节省；(2) 直接是两个无极项相减。每一个以该 $\chi$ 为商角色的原 $p$ 都满足 $\chi(p)=-1$，因为它在其商域惰，故全落在同一个 (4) 中，即使代表的 $p_0$ 与它不同。代表删去的素数合计对数权仅 $O_A(\log P)$。

## 3. 另选一次零区并计数

取 $0<\nu<b/2$。所有这些本原二次角色导子 $\le Q=24(2P)^A$。另选 $0<\delta_1<1/5$，使 $3(2A+v)\delta_1<\nu$；它可远小于 $\delta$。Jutila 定理 1 式 (1.8) 对所有导子 $\le Q$ 的本原角色给
$$
 \sum_{d\le Q}\sum_{\chi\bmod d}^{*}N(1-\delta_1,2T,\chi)
      \ll (Q^2 2T)^{3\delta_1}\ll_{A,\nu}P^\nu .                                \tag{5}
$$
在原界 $(2+\epsilon)\delta_1$ 中取 $\epsilon=1$，且 $1-\delta_1\ge4/5$。[Jutila, On Linnik's constant, pp. 45–46](https://www.mscand.dk/article/download/11701/9717)

若某个这样的 $\chi$ 不在 (5) 所计坏角色中，在其一次零点自由矩形内用平滑显式公式，对固定非负非零 $h_0\in C_c^\infty((1,2))$ 得 $\sum_q\chi(q)\log q\,h_0(q/P)=o_A(P)$。通常素数定理给无角色正和 $P\int h_0+o(P)$；$q\mid d$ 只贡献 $O_A(\log P)$。因此本段 $\chi(q)=-1$ 的素数总对数权 $\gg P$，与 (4) 矛盾。故本节的实际角色至多 $O_{A,\nu}(P^\nu)$ 个。

将 (4) 的逐域素数数目乘以 (5)，并加上第一节的已分出部分，得 $O_A(P^{1/2}+P^{1-b+\nu})$。取 $\nu=b/3$，再对 $P$ 作二进求和，可取 $\kappa_A=b/2$，即得 (1)。即使在多项式支撑内，本推论仍允许无界的稀疏异常素数序列，同时没有给每个这样的固定 $p$ 上不同 $j$ 的统一常数界。

