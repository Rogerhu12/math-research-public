# R1248：首个二级整点的二阶极、实际谱读数及下一位的短源

日期：2026-11-28。**已证明。** 保持 [R1247](R1247-original-regular-prime-blocks-and-prefix-carry.md) 的字面 $A_s,B_s,S_s,T_s$、块系数 $a_q,b_q,h_q$，以及 $m,\ell,k,N,F,F_B,c,\mathcal A,D$。固定素数 $p=6N+5\ge41$。设
$$
K_*:=Np+5N+4=(p^2-1)/6,\qquad L:=(N+1)p-1=K_*+N.
$$
本篇先读取整个有理数序列在 $K_*$ 以前的整性，再分析实际首极和末端，不把局部首极的非零性传给 $L$。

## 1. 首极以前全部整点及实际二次分母

R1247 §3 已证明前 $N$ 个完整块内每个 $A_s S_s$ 和 $T_s$ 都 $p$ 整，其 (1247.1) 包含第 $N$ 块的真实初始进位。现在取 $q=N$，此时 $a_N,b_N$ 为单位。直至 $s=5N+3$，R1247 §2 的低段模 $p^2$ 展开与第一段求和仍适用：尚未穿过 $q+5/6=p/6$ 的二次分母，$q+1/3,q+1/2,q+2/3,q+1/6$ 全部是单位。故
$$
S_{Np+s}/p\equiv b_N(N+1/3)[F(s)-c]\qquad (\ell\le s\le5N+3).
$$
尤其 $4N+3\le s\le5N+3$ 时 $S_{Np+s}\in p^2\mathbf Z_{(p)}$。$A$ 的首单位、两次一阶极及其间整区的赋值仍同 R1247 §3；$s=m$ 的一阶极乘上 $p$ 前缀，$4N+3\le s\le5N+3$ 的一阶极乘上 $p^2$ 前缀。更早的 $s<m$ 上两者整。故**全部** $0\le t<K_*$ 的 $T_t$ 都整，且 $S_{K_*-1}\in p^2\mathbf Z_{(p)}$。

令 $y_0=5N+4=-k$ 于 $\mathbf F_p$。到 $K_*$ 时出现两个真实分母
$$
(Np+5N+3)+7/6=p(N+5/6)=p^2/6.
$$
R1243 §1 的 Laurent 首系数比较在此处必须多提出两次 $p$。$B$ 的起点含 $b_N$，首个零的比例为 $N+1/3=-1/2$，后来的二重零比例为 $(N+2/3)^2=(-1/6)^2$。最后的二重分母去掉 $p^2$ 后，每一份比例是 $1/6$。与此对应，$F_B(y_0)$ 正则且为单位，所以字面 $B_{K_*}$ 的赋值是 $-1$、准确为
$$
pB_{K_*}\equiv b_N(N+1/3)(N+2/3)^2\,6^2F_B(y_0)=-b_N F_B(y_0)/2.
$$
$A$ 在此处无新的分母异常，R1247 §3 的比例给
$$
pA_{K_*}\equiv a_N\frac{N+1/6}{(N+1/2)(N+2/3)}\operatorname{Res}_{y_0}\mathcal A
=-12a_N\operatorname{Res}_{y_0}\mathcal A.
$$
两者均为单位。由 $T_{K_*}=T_{K_*-1}+A_{K_*}(S_{K_*-1}+B_{K_*})$，已证前缀的赋值较高，遂有
$$
\boxed{\displaystyle p^2 T_{K_*}\equiv 6h_N(\operatorname{Res}_{y_0}\mathcal A)F_B(y_0)\ne0.}
\tag{1248.1}
$$
$K_*$ 确为这个字面序列的**首个** $p$ 极，且其阶恰为二。

## 2. 全部二级末区及完整端点的最高极系数

写 $y_j=5N+4+j$，$0\le j\le N$。此块不到 $p$ 的下一整数倍，末区内每个实际移位比的分子分母均为单位。故刚所得两个比例分别保持为 $-12a_N,-b_N/2$，后者累加 $F_B=F-F(\cdot-1)$ 时从 $F(y_0-1)=c$ 开始，得到
$$
\boxed{\displaystyle
p^2T_{K_*+j}\equiv6h_N\sum_{i=0}^j(\operatorname{Res}_{y_i}\mathcal A)[F(y_i)-c].}
\tag{1248.2}
$$
R1243 §3 的全末区留数因此给
$$
\boxed{\displaystyle p^2T_L\equiv-6h_N(T_N+D)\pmod p.}
\tag{1248.3}
$$
$(1248.1)$ 的非零首项在这里可能被同一末区后面的项消去。

## 3. 下一位不丢失的有限短源

在 $\mathbf Q$ 中取两个固定超几何项
$$
A_j^\circ=\frac{(2/3)_j(1/3)_j(5/6)_j}{(7/6)_j(4/3)_j^2},\qquad
B_i^\circ=\frac{(1/6)_i^2(1/2)_i}{(5/6)_i(i!)^2},\qquad
V_t^\circ=\sum_{0\le i\le j\le t} A_j^\circ B_i^\circ.
$$
它们在 $i,j\le N$ 均为 $p$ 单位（此处只说各项）。因 $K_*=-1/6+p^2/6$，R1240 的相邻项比 $\alpha(K_*+i),\beta(K_*+i)$ 对 $0\le i<N$ 均可**模 $p^2$** 换成 $\alpha(-1/6+i),\beta(-1/6+i)$，所有被除数在这段均为单位。后两者正是 $A^\circ,B^\circ$ 各自从 $i$ 到 $i+1$ 的真实项比。因此归一到 $A_{K_*},B_{K_*}$ 后可以逐项相乘，得到模 $p^2$ 相等的短和。

更明确地，$p^2T_{K_*-1}\in p^2\mathbf Z_{(p)}$；$p^2 A_{K_*+j}S_{K_*-1}\in p^3\mathbf Z_{(p)}$。保留实际字面单位 $(pA_{K_*})(pB_{K_*})$ 而不先将其约化，遂得
$$
\boxed{\displaystyle
p^2 T_{K_*+j}\equiv(pA_{K_*})(pB_{K_*}) V_j^\circ\pmod{p^2}\qquad(0\le j\le N).}
\tag{1248.4}
$$
于是 $T_L$ 整当且仅当 $V_N^\circ\in p^2\mathbf Z_{(p)}$；若 $v_p(V_N^\circ)=1$，则 $T_L$ 恰有一阶极。这里只把下一位准确压成了短源，没有假定原 $e$ 或第四 jet 的一次模 $p$ 读数控制 $V_N^\circ/p$。

## 4. 短源的第一位确是原谱 companion

R1194 (HC.19)–(HC.21) 的原 $t_r$ 满足
$$
(r+1/6)t_r-\frac{(r+5/6)(r+2/3)}{r+4/3}t_{r+1}=-\frac1{36(r+1/3)},\qquad t_N=-1/12.
$$
这里在 $r<N$ 使用两项递推。令 $H_r=(4/3)_r(1/6)_r/((5/6)_r(2/3)_r)$，在 $0\le r\le N$ 为单位。直接除以 $(r+1/6)H_r$ 得
$$
\frac{t_r}{H_r}-\frac{t_{r+1}}{H_{r+1}}=-\frac12 A_r^\circ\quad(r<N)
$$
因为 $1/[H_r(r+1/3)(r+1/6)]=18A_r^\circ$。$r=N$ 处 $ (N+1/3)(N+1/6)=1/3$，故 $t_N/H_N=-A_N^\circ/2$，无须定义 $H_{N+1}$。原 R1194 的 $u_r$ 恰给 $u_rH_r=B_r^\circ$，有限换序得到
$$
\sum_{r=0}^N u_rt_r=-V_N^\circ/2\pmod p.
$$
由 HC.21 的原完整三角和 $W_N=-12\sum u_rt_r$、HA.1 的 $w(-1/2)=K\sum u_rt_r$，无条件有
$$
\boxed{\displaystyle W_N\equiv6V_N^\circ\pmod p,\qquad w(-1/2)=-K V_N^\circ/2.}
\tag{1248.5}
$$
第二个 $K$ 是 HA.2 的单位归一常数。因而 (1248.4) 的最高极端点自真实谱读数读取；在原 $e=K_4=0$ 时有 $v_p(T_L)\ge-1$。当前尚无 $V_N^\circ/p$ 在这个条件下的已证消失或非零值。$(1248.5)$ 只将两个字面序列在标记处作模 $p$ 比较，没有令 $W_K=6V_K^\circ$ 在特征零的自由下标成立。全文为纸面推导。
