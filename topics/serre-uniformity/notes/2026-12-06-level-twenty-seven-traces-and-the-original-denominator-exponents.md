# 二十七级真迹与原有理 j 分母指数

设 $E/\mathbf Q$ 非 CM，$J=j(E)$，$p>37$ 异常，$K$ 为其真非分裂 Cartan 正规化子的二次商域，$d$ 为 $K$ 的绝对平方自由被开方数。设 $D_2$ 为原二挠置换号域的绝对基本判别式（平凡时取 $1$），定义
$$
 U=\prod_{\substack{q\ge5,\ v_q(J)>0\\3\nmid v_q(J)}}q,\qquad
 V=\prod_{\substack{q\ge5,\ v_q(J)<0\\27\nmid v_q(J)}}q .
$$
有绝对常数 $A,C$ 使所有原对满足
$$
 p^2\le C(6D_2UV)^A .
$$
若 $p\equiv1\bmod4$，同式可用 $d$ 代替 $D_2$。例如 $p\equiv1\bmod12$ 时 $U=1$（R15）；若原分母是二十七次幂，得到变化真商域的幂下界 $d\gg p^\delta$，不限制原分子或 $t$ 的立方类。Faltings 版本有无效的绝对常数；文末给把最后固定例外消去的作者计算来源。

## 一、好约化、三挠与分歧

写 $W=D_2$ 或允许时 $W=d$。取 $H=K\,\mathbf Q(\mathbf P E[27])$，则 $[H:\mathbf Q]\le2|\mathrm {PGL}_2(\mathbf Z/27)|=34992$。$K$ 的奇分歧素数在二挠号域也分歧（Zywina 的真实惯性引理，R1318）；此处 $W=d$ 时直接按定义处理。对 $q\ge5$、$q\nmid pWU V$，潜乘时原 Tate 参数的赋值 $-v_qJ$ 被 $27$ 除，故项目 $27$ 惯性平凡。潜好时惯性阶只可能 $1,2,3,4,6$。$3\mid e$ 时 $3\nmid v_q\Delta$，因而 $q\mid U$；$4\mid e$ 时生成元平方为 $-1$，模 $2$ 必非标量（$I+2A$ 的平方模 $4$ 为 $I$），故 $q\mid D_2$。若 $W=d$，$q$ 在 $K$ 未分歧会把有限惯性放进阶 $p+1\equiv2\bmod4$ 的范数一群，同样排掉阶四。于是有原同 $j$ 好二扭，项目表示未分歧。$p$ 本身若已除 $WU$，结论平凡；否则原潜好超奇异，$3\mid e$ 同样排掉。$W=D_2$ 排掉 $e=4$，$W=d$ 时 $p\equiv1\bmod4$，而只有 $J\bmod p=1728$ 才允许阶四，该 $j$ 在该 $p$ 普通。故在 $p$ 也有好二扭，$H$ 在 $p$ 未分歧。这样 $H$ 仅在 $6WUV$ 处分歧。次数有绝对界，局部不同指数界 $v_q(|D_H|)\le [H:\mathbf Q](1+\log_q[H:\mathbf Q])$ 给出 $|D_H|\le(6WUV)^{A_0}$。

项目三像是 $S_4$ 或非分裂正规化子 $D_8$。由 Lemos 的有理同源与分裂 Cartan 正规化子定理，原另有 $p>37$ 异常，故三像既不保一点也不保无序二线。它在四线传递，有真复共轭换位。$S_4$ 的传递子群分类即得上述两项。在 $D_8$ 情形记 $K_3$ 为真 Cartan 号域，另一行列式号域为 $\mathbf Q(\sqrt{-3})$。

## 二、保同一 Frobenius 的二十七级检验

若三像为 $S_4$，选择一个四循环，行列式模三为负、迹模三非零。其像和真 $K$ 可以同时取商号负：若二域相交则唯一二次商是该四循环的符号，若不交则独立。若三像为 $D_8$ 且 $K\ne K_3$，四阶 Cartan 转动行列式模三为负。若 $K$ 已在三项目域内，其余两个非平凡二号在该转动上均负；不在内则独立。两种情形都得到 $H$ 的真元素。

若三像为 $D_8$ 且 $K=K_3$，取实际三adic像中一个提升本原转动的 $u$，置 $g=u^2$，$R=\mathbf Z/27$，$B=R[g]$ 为未分歧二次 étale 代数，满矩阵代数分解 $M_2(R)=B\oplus B\sigma$（$\sigma$ 为非平凡共轭）。相对矩阵迹配对，$B^\perp=B\sigma$。若所有 Cartan 号负、行列式模三正的 $h$ 均满足 $\operatorname{tr}h=0\bmod27$，则 $hg$ 仍在此陪集，从 $\operatorname{tr}(hg)=0$ 得 $h\in B^\times\sigma$。负号正行列式陪集非空；固定一个 $h_0$ 相除得两号正核在 $B^\times$。又 $u$ 与 $g$ 交换故在 $B^\times$，行列式为负，它和上述两陪集生成全部像，于是真项目二十七像在 $N_{\rm ns}(27)$。否则取真实例外 $h$，项目代表变标量不改迹消失与否。其模三外陪集迹零、行列式正，模二十七迹非零。

以上三种见证的整个共轭类可在同一个 $H$ 使用 Lagarias–Montgomery–Odlyzko, Thm 1.1 的无条件定理找未分歧素数 $q\ll |D_H|^{A_1}$；若 $q=2,3$ 或原可能坏处，不可直接假设好。可先在固定有限附域或用 LMO 的避有限集版排掉 $2,3$ 和 $6WUV$ 的支持；等价自足地加入 $\mathbf Q(\sqrt{\pm\operatorname{rad}(6WUV)})$ 使所有这些奇素分歧，再加入 $\mathbf Q(i),\mathbf Q(\sqrt{-3})$，次数与判别式界仍如上，任取见证的延拓。$q\ne p$ 也可直接保证：若 $q=p$ 已有 $p\ll(6WUV)^{A_2}$。潜乘情形三项目的两个本征值之比为 $q\bmod3$：行列式负时迹零，行列式正时迹非零，分别与所选三像冲突。故原同 $j$ 好二扭有真实整数迹 $a_q$。商 $K$ 号负迫 $p\mid a_q$，同一 Frobenius 的三或二十七迹保证 $a_q\ne0$。Hasse 给 $p^2\le4q$。

## 三、固定的二十七级余支

余支给固定 $X_{\rm ns}^+(27)$ 的有理点。几何指数 $243$，尖点九个，无三阶椭圆点。二阶椭圆点十九个：在三级基曲线上 $t=12$ 的内 Cartan 标记只升起一个固定标记；$12\zeta_3,12\zeta_3^2$ 的两个外标记，在每个后续主层按反线性对合的单一正特征轴给三倍固定提升，故各有 $3^2$ 个。也可用 Baran 的非分裂正规化子亏格公式。于是亏格 $1+243/12-19/4-9/2=12$。Faltings 给有限多个有理 $J$，对每个非 CM $J$ 用 Serre 开像定理得到绝对有限的例外 $p$；这已独立完成不宣称有效常数的主式。Balakrishnan–Betts–Hast–Jha–Müller 的精确计算，Theorem 1.3，列出的 $X_{\rm ns}^+(27)(\mathbf Q)$ 全部八个点均为 CM；采用该已给计算即可删除此余支。

主要来源：Lagarias–Montgomery–Odlyzko, *A bound for the least prime ideal in the Chebotarev density theorem*, Theorem 1.1；Baran, *Normalizers of non-split Cartan subgroups, modular curves, and the class number one problem*，DOI 10.1016/j.jnt.2010.06.005；二十七级有理点的 2025 年作者稿 https://arxiv.org/abs/2501.07833 。