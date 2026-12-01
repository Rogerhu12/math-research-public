# R1671　同一分母的非分裂单位高层读数与原 Frey–Mordell 类的严格提升

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。沿 R1614、1617、1620、1670 的充分大 $p$、全负 $B_p(G_d)=Z^p>1$、$\beta_F=0$，写 $F_*=F^{(D_F)}$、$E=A_d^{(D_F)}$，原点 $P_F=pR$、$R\in F_*(\mathbf Q)$ 非挠且在全域不能再除 $p$。$\phi_*:F_*[p]\to E[p]$ 是原给定标记，$\eta=\phi_{*,*}\delta_{p,F_*}(R)$。先不限制 $s$ 的深度；第三、四节另取深支 $s\ge5$ 及 R1670 的 $d(S)=1$。所有 $p^n$ 层直接在实际 $F_*$ 上取，不用 $\phi_*$ 提升两个 Tate 模。

## 1. 每个真实非分裂位的有限 Kummer 坐标

取 $q\mid Z$、$q\equiv1\bmod4$，写 $v_q^+=v_p(q+1)\ge1$。由 R1615.3，$F_*$ 在 $q$ 非分裂乘法。取其未分歧二次分裂域以及同 R1617 §3 的 Tate 坐标，$q_T\in\mathbf Q_q^\times$，$b_T^2=q_T$，标号使 $\sigma b_T=-b_T$。在 Tate 商中 $P_F$ 由 $u=b_T v$ 表示，$v$ 为单位，且 $\sigma v=-v^{-1}$。在剩余域内 $\bar v\in\{\pm\bar w_c^{\,\pm1}\}$，$w_c\in H(i)^\times$ 是原三组固定四除单位中对应 Frobenius 固定二根的一个；指定标号和真 $v$ 给出其中的有向值。特别 $\bar v^{q+1}=-1$。由 $P_F=pR$ 及 R1617.5，
$$
                             \bar v^{(q+1)/p}=-1 .
$$

$[2]P_F$ 在恒等分量的单位代表恰为 $v^2=u^2/q_T$。有理非分裂分量群阶至多二，故 $2R$ 也在恒等分量。其唯一估值零的代表 $W$ 满足 $\sigma W=W^{-1}$ 且 $W^p=v^2$，此处因两边估值均零，等式中没有非零 $q_T$ 幂。形式核在 $q\ne p$ 可唯一除 $p$；恒等分量的剩余环面有理群是阶 $q+1$ 的循环群。因而 $F_*(\mathbf Q_q)$ 的 $p$ 部分正是该循环群的 $p$ 部分。尤其不能把估值 $v_q(b_T)=3pm_q$ 的 $b_T$ 本身看作当地 $p^2$ 次幂。

对于 $1\le n\le v_q^+-1$ 定
$$
    M_{q,n}=\frac{q+1}{p^{n+1}},\qquad
                  \xi_{q,n}=-\bar v^{-M_{q,n}}\in\mu_{p^n}.              \tag{1671.1}
$$
末一归属来自 $(-\bar v^{-M_{q,n}})^{p^n}=-\bar v^{-(q+1)/p}=1$。在非分裂 Tate 环面的剩余域参数上有理算术 Frobenius 为 $x\mapsto x^{-q}$。取 $\bar L^{p^n}=\bar W$，则 $2R$ 的局部 Kummer 在该 Frobenius 上的代表为
$$
            \bar L^{-(q+1)}
          =\bar W^{-(q+1)/p^n}=\bar v^{-2M_{q,n}}.
$$
提升到未歧扩张中的单位时，用 Hensel 除去主单位，剩余根单位有唯一的同阶提升。以 $2$ 在 $\mu_{p^n}$ 中可逆，原 $R$ 的指定惯性平凡 cocycle 在 Frobenius 上的值正是 Tate 子群中 $\xi_{q,n}$ 的提升。该值的阶也是当地有限 Kummer 类的阶：在阶 $q+1$ 的范数一循环群上，$x\mapsto x^{-(q+1)/p^n}$ 的核为 $p^n$ 倍子群，且恒等分量与全有理群的 $p$ 商相同。这一论证可在非分裂环面和真点有限子群内完成，不需要 $F_*[p^n]$ 整体在 $q$ 未歧。因此
$$
    R\in p^n F_*(\mathbf Q_q)
      \quad\Longleftrightarrow\quad \xi_{q,n}=1
      \quad\Longleftrightarrow\quad \bar w_c^{M_{q,n}}=-1.               \tag{1671.2}
$$
最后等价允许选择原四种代表，因为 $M_{q,n}$ 偶；但若读取有向 Frobenius 数值，则须使用 (1671.1) 的同一个 $\bar v$。实际 Tate 标记取负同时改变环面参数与 Tate 注入的方向。特别在 $v_q^+\ge2$，用原正特征线 $X_q$ 写有理未歧值，得
$$
           b_q(\eta)X_q=\phi_*\, i_{\rm Tate}
                         \bigl(\operatorname{Teich}_q(\xi_{q,1})\bigr).   \tag{1671.3}
$$
此处先在 $F_*[p]$ 的非分裂 Tate 正特征线上取值，再运 $\phi_*$；Frobenius 余边界在该正特征线上的投影是零。(1671.3) 没有为不同 $q$ 改选全域点 $R$。$v_q^+=1$ 时，$P_F$ 的可除性只确定 $pR$，当地有理 $p$ 挠在 $F_*(\mathbf Q_q)/p$ 中仍非零，(1671.3) 不适用；更一般地，$n\ge v_q^+$ 不用 (1671.1) 反推 $R$ 的全部坐标。

## 2. 原分母位能否检测相邻的原导数

如果 (1671.2) 左端成立，则某个 $H(i)$ 上位整除非零代数整数 $1+w_c^{M_{q,n}}$；非零由 R1617 §2 的 $w_c$ 非根单位。其绝对范数的对数至多 $C_d(1+M_{q,n})$，故有实际界
$$
        \log q\le C_d(1+(q+1)/p^{n+1}),\qquad
                         q\gg_d p^{n+1}\log q .                           \tag{1671.4}
$$
后一式用 $M_{q,n}\ge1$，常数可对全部 $n$ 相同。它只检验满足所列 $p^{n+1}\mid q+1$ 的原位。尤其 $v_q^+\ge2$ 且 $q$ 小于 (1671.4) 的必要界时，原未歧值 $e_q=b_q(\eta)\ne0$。

在 R1670 的深支，固定该篇的 $B\subseteq C\subseteq S,\ T=C\cup Q$ 及一个 $i\in B$。其共同辅助集 $Q$ 可完全避开原 $N=\operatorname{supp}Z$。对上述每个非分裂位 $q\in N$，(1671.3) 给 (1670.7) 的实际 $e_q$；若 $\xi_{q,1}\ne1$，即使 $b_q(K_{T\setminus i})=0$，仍有
$$
        K_{T\cup q,p}=c_0^2(e_q/r_i)^2 K_{T\setminus i,p}\ne0 .
$$
若另一个未歧坐标也非零，则 R1670.7 在全域恢复 $\eta$ 时的末个素数就是这个实际分母素数。这里没有给定某个满足该整除、大小或剩余条件的原位必定存在。所有非分裂位都不检测的情形仍保留 (1671.4) 的逐位限制。

## 3. 仅有一条原严格线时的全部普通 Selmer 群

以下设 $s\ge5$ 且 $d(S)=1$。由 R1670.2–3，这等价于某个（亦即每个）真实 $i\in B$ 的 $K_{S\setminus i,p}\ne0$。令 $t_F=\dim\operatorname{loc}_p\operatorname{Sel}_p(F_*/\mathbf Q)$、$h=1+t_F$。R1670.8 由 $h\equiv c+t+|S|\bmod2$ 区分 $h=1,2$。$F_*(\mathbf Q)[p]=0$，而原非挠 $R$ 的模 $p$ 类非零，故 $\rho=\operatorname{rank}F_*(\mathbf Q)\ge1$，$\dim_{\mathbf F_p}\Sha(F_*)[p]=h-\rho\le1$。

把 $G=\Sha(F_*/\mathbf Q)[p^\infty]$ 的最大可除子群记为 $G_{\rm div}$。因 $G[p]$ 有限，$G$ 的 Pontryagin 对偶是有限生成 $\mathbf Z_p$ 模（紧模的模 $p$ 商是有限维，再用紧 Nakayama）；故 $G/G_{\rm div}$ 有限。可除群为内射群，$G_{\rm div}$ 在 $G$ 中是直和项，故此有限商的 $p$ 秩至多 $\dim G[p]\le1$。椭圆曲线的 Cassels–Tate 配对在除去最大可除群后交替、非退化。不同初等主部正交，故该有限 $p$ 商有非退化交替型；其 $p$ 秩为偶数（例如从最高阶元和它的完全对偶元分出两个同阶循环因子，归纳）。所以 $G/G_{\rm div}=0$。得到
$$
   G\simeq(\mathbf Q_p/\mathbf Z_p)^{h-\rho},\qquad
      \operatorname{Sel}_{p^n}(F_*/\mathbf Q)
                       \simeq(\mathbf Z/p^n)^h\quad(n\ge1).              \tag{1671.5}
$$
见 [Poonen–Stoll, *The Cassels–Tate pairing on polarized abelian varieties*, §1，作者版第 2 页](https://math.mit.edu/~poonen/papers/sha.pdf#page=2)。这允许 $h=2,\rho=1$ 时真正的一份 $\mathbf Q_p/\mathbf Z_p$。

说明 (1671.5) 的相容性。取普通 Selmer 的直接极限有 Kummer 正合列，左端是 $F_*(\mathbf Q)\otimes\mathbf Q_p/\mathbf Z_p$、右端是 $G$；上述左端可除，故普通 $\operatorname{Sel}_{p^\infty}$ 本身为余自由秩 $h$。全域无 $p$ 挠，$H^1(\mathbf Q,F_*[p^n])\to H^1(\mathbf Q,F_*[p^\infty])[p^n]$ 同构；普通局部条件皆为在局部 Weil–Châtelet 群中为零，故 $\operatorname{Sel}_{p^n}$ 正是该可除 Selmer 的 $p^n$ 挠。在上述识别下，降层是乘 $p$，逆极限 $\mathscr L=\varprojlim_{[p]}\operatorname{Sel}_{p^n}$ 为自由 $\mathbf Z_p$ 模秩 $h$，其模 $p^n$ 给 (1671.5)。无须假设 $\Sha(F_*)$ 全有限。

## 4. 原点的本位整数格和同一分母上的严格核

在原未扭的 $p$ 好曲线上，真点 $R$ 的形式深度为 $s/2-1$（R1620 §2）。设 $T_p'=\mathbf Q_p(\sqrt{D_F})$。好曲线在该域剩余度至多二，原超奇迹零给剩余点群无 $p$ 挠。因此有理扭的 $p$ 完备群可在好模型的形式群、再取相应反号部分计算。log 在 $\mathfrak m_{T_p'}$ 全格等距，因分歧指数至多二且 $1/2>1/(p-1)$。若 $s$ 偶，$T_p'$ 是 $\mathbf Q_p$ 或其未歧二次域。在前者为 $p\mathbf Z_p$；在后者反号格为 $p\mathbf Z_p$ 的一个反迹单位倍（$p$ 奇）。二者格起点的赋值都是 $1$。若 $s$ 奇，$T_p'$ 为分歧二次，写 $T_p'=\mathbf Q_p(\sqrt{p u})$、$u\in\mathbf Z_p^\times$，则反号 log 格是 $\sqrt{pu}\,\mathbf Z_p$，起点赋值 $1/2$。反号下降可取 $(1-\sigma)/2$，形式整数原像唯一。这也证明 $F_*(\mathbf Q_p)$ 无 $p$ 挠以及 $\mathscr L_p=\varprojlim F_*(\mathbf Q_p)/p^n\simeq\mathbf Z_p$。令 $a$ 为 $R$ 在该格的 $p$ 可除指数，得到
$$
             a=(s/2-1)-
                \begin{cases}1,&s\ \mathrm{偶},\\1/2,&s\ \mathrm{奇}\end{cases}
                      =\lfloor(s-3)/2\rfloor\ge1 .                       \tag{1671.6}
$$
从 $\mathscr L$ 到 $\mathscr L_p$ 的限制与所有普通点 Kummer 群的降层相容。写 $R_\infty=(\delta_{p^n,F_*}R)_n$，其在 $\mathscr L$ 为原始元。

若 $h=1$，$\rho=1,\ G=0$，每个普通群皆由该真点生成。第 $n$ 层本位有限像的阶为 $p^{(n-a)_+}$，严格核的阶为 $p^{\min(n,a)}$。当且仅当 $n\le a$，实际 $\delta_p R$ 可升为本位严格的第 $n$ 层普通类；$n>a$ 时全部本位严格类都落在 $p\,\operatorname{Sel}_{p^n}$。这里 $x_+=\max(x,0)$。对任意一批同 $Z$ 的非分裂位 $Q_n\subseteq\{q\in N\setminus S:v_p(q+1)\ge n+1\}$，再定 $k_{q,n}=\log_p\operatorname{ord}(\xi_{q,n})$。可另给 $B'\subseteq B$ 要求在这些真实分裂位也严格。每个这样的分裂位因 $q_T$ 的赋值为 $6pm_i,\ 1\le m_i<p$ 且单位群可唯一除 $p$，当地 $F_*(\mathbf Q_i)$ 的 $p$ 完备群是 $\mathbf Z/p$。所以原 $R$ 在 $B'$ 各位的阶都恰为 $p$。据 (1671.1) 与共同全域生成元，三处条件交在一起的核阶正是
$$
 p^{\,n-\max\bigl((n-a)_+,\ {\bf1}_{B'\ne\varnothing},\
                             \max_{q\in Q_n}k_{q,n}\bigr)},              \tag{1671.7}
$$
空集上的最后最大值取零。特别 $Q_n=\varnothing$、$B'\ne\varnothing$ 时，核阶为 $p^{\min(a,n-1)}$。

若 $h=2$，则 $t_F=1$；$\mathscr L\to\mathscr L_p$ 模 $p$ 满，故整映射满。取 $H_\infty\in\mathscr L$ 映至 $p^{-a}\operatorname{loc}_p R_\infty$。于是
$$
                R_\infty^{\rm str}=R_\infty-p^aH_\infty                \tag{1671.8}
$$
是真正所有层普通、在 $p$ 严格的相容类，模 $p$ 仍为 $\delta_p R$。在每个原分裂位，其 $p$ 完备群被 $p$ 杀，故此校正不改 $R$ 在该群中的值，对整个 $B$ 同时保留原来所有实际标签。这里读的是原 $F_*$ 的当地完备点群；降到 $p$ 层再用同一 $\phi_*$ 即 R1620 的 $r_i$。普通群到本位的严格核是秩一自由逆极限，(1671.8) 因模 $p$ 非零生成它。所有 $n$ 的本位严格核阶为 $p^n$；再要求在任意非空 $B'\subseteq B$ 各位为零，得阶恰 $p^{n-1}$，因为同一生成元在每个所选位取阶 $p$ 的值。$H_\infty$ 允许来自可除的 Tate–Shafarevich 部分，未要求它是有理点。奇偶两支及 (1671.1) 的高层读数都没有把 $E$ 的 CM 表示与 $F_*$ 的整 Tate 模认同。