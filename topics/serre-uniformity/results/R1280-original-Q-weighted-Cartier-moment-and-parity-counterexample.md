# R1280：原含 Q 的 Cartier 余核矩与半数素数恒零猜测的纸面反例

日期：2026-11-29。**已证明。** 本文只排除原 O4 标量的一条拟议恒零分支；不主张该标量对全部素数非零，也不替代原整 Hecke 族的 mixed CM 最后 jet 判据。全部计算为下述有限恒等式及手工模 $47$ 算术，未运行数学程序，未重跑或扩展 $59,71,83$ 的公开探针。

## 1. 固定原含 Q 的标量

沿 [R1229](R1229-original-CM-Cartier-primitive-and-Frobenius-trace.md) 与 [R1205](R1205-original-cuspidal-deck-multiplicity-and-Cartier-kernel.md) (1205.4)，置
$$
p=6n+5,\qquad m=3n+2,\qquad
\ell=2n+1,\qquad a=\ell+1=2n+2,
$$
$$
Q(B)=Q_0\sum_{j=0}^n
 \frac{(-n)_j^2}{(4/3)_j j!}B^j,
\qquad Q_0=\binom mn,\qquad A_1=-Q_0.
\tag{1280.1}
$$
原负返回的余核泛函是
$$
\mathfrak c(S)=[B^\ell](1-B)^a Q(B)S(B).
\tag{1280.2}
$$
保留 [R1273](R1273-original-integral-Abel-jets-and-period-ideal-last-CM-column.md) 中原 CM Taylor 截断的同一归一：
$$
g(X)=\sum_{i=0}^n
 \frac{(1/2)_i^2}{(4/3)_i i!}X^i,
\qquad
S_0(B)=A_1g(1-B).
\tag{1280.3}
$$
等价地，$S_0$ 是原 $A(b)=bQ(b^3)$ 在 $B=b^3=1$ 处的 $n$ 次 Taylor 多项式，$b=(1-(1-B))^{1/3}$ 取原首项 $1$ 的分支。式 (1280.2) 中的 $Q$ 全程保留；本文不计算删除 $Q$ 后的另一个矩，也不把 $S_0$ 改成 $-(1-B)^n$ 或原 $T_A$。

## 2. 同一标量的 Cauchy 差分恒等式

令
$$
d_j=\frac{(-n)_j^2(2/3)_j}
           {(4/3)_j(j!)^2},
\qquad
C(x)=\sum_{j=0}^n\frac{d_j}{x+j},
\qquad
C_n=\frac{(2/3)_n}{n!}.
\tag{1280.4}
$$
因 $-n=5/6$ 于 $\mathbf F_p$，这正是 [R1236](R1236-original-marked-jet-separated-triangular-source.md) (1236.1) 的原函数，无额外缩放。记 $\Delta C(x)=C(x+1)-C(x)$。则
$$
\boxed{\displaystyle
\frac{\mathfrak c(S_0)}{A_1}
=-Q_0a
 \sum_{i=0}^n\binom mi^2\,(-1)^i\Delta^i C(1).}
\tag{1280.5}
$$

证明先逐项展开 (1280.2)。因 $\ell$ 为奇数，
$$
\mathfrak c((1-B)^i)
=-Q_0\binom{a+i}{\ell}
 \sum_{j=0}^n
 \frac{(-n)_j^2(-\ell)_j}
      {(4/3)_j j!(i+2)_j}.
\tag{1280.6}
$$
在原有限域中有
$$
-\ell=2/3,\qquad a+1=4/3,\qquad -m=1/2.
$$
因此乘入 (1280.3) 的第 $i$ 项系数后，右端的 $(i,j)$ 项准确变成
$$
-Q_0a\,\binom mi^2 d_j\,
       \frac{i!j!}{(i+j+1)!}.
$$
最后用字面有限差分
$$
(-1)^i\Delta^i\frac1{1+j}
=\frac{i!j!}{(i+j+1)!}
$$
即得 (1280.5)。所有阶乘指标至多 $a+n=m<p$ 或 $i+j+1\le\ell<p$；所有 Cauchy 取样分母 $1\le x+j\le2n+1<p$。所用反除均合法。

## 3. 原一阶递推给出的八个精确值

R1236 (1236.2) 已证明
$$
(x+1/6)^2(x+1/3)C(x+1)
-x^2(x-1/3)C(x)=C_n/18,
\qquad C(1)=6C_n.
\tag{1280.7}
$$
现在只取
$$
p=47,\qquad n=7,\qquad m=23,\qquad a=16.
$$
令 $c_j=C(j)/C_n$。在 $\mathbf F_{47}$ 中，
$1/6=8$、$1/3=16$、$1/18=34$，所以
$$
(j+8)^2(j+16)c_{j+1}-j^2(j-16)c_j=34,
\qquad c_1=6.
\tag{1280.8}
$$
各步首系数均非零。完整手算表如下：

| $j$ | $(j+8)^2(j+16)$ | $j^2(j-16)$ | $c_j$ | $c_{j+1}$ |
|---:|---:|---:|---:|---:|
| 1 | 14 | 32 | 6 | 43 |
| 2 | 14 | 38 | 43 | 5 |
| 3 | 43 | 24 | 5 | 32 |
| 4 | 13 | 43 | 32 | 0 |
| 5 | 24 | 7 | 0 | 21 |
| 6 | 35 | 16 | 21 | 24 |
| 7 | 5 | 29 | 24 | 5 |

每行代入 (1280.8) 的差均为 $34$，故没有使用另一组初值或自由解。所得
$$
(c_1,\ldots,c_8)=(6,43,5,32,0,21,24,5).
\tag{1280.9}
$$
它的首差分与原权逐项为：

| $i$ | $(-1)^i\Delta^ic_1$ | $\binom{23}{i}^2$ | 两者乘积 |
|---:|---:|---:|---:|
| 0 | 6 | 1 | 6 |
| 1 | 10 | 12 | 26 |
| 2 | 19 | 42 | $-1$ |
| 3 | 1 | 37 | 37 |
| 4 | 18 | 32 | 12 |
| 5 | 17 | 9 | 12 |
| 6 | 21 | 34 | 9 |
| 7 | 10 | 25 | 15 |

因此
$$
\sum_{i=0}^7\binom{23}{i}^2
             (-1)^i\Delta^ic_1
=22\quad\text{于 }\mathbf F_{47}.
\tag{1280.10}
$$

## 4. 恢复全部原常数并排除拟议分支

仍由字面乘积，
$$
Q_0=\binom{23}{7}=5,\qquad
C_7=\frac{(2/3)_7}{7!}=4,\qquad A_1=-5
\quad\text{于 }\mathbf F_{47}.
$$
例如 $C_j$ 从 $j=1$ 到 $7$ 依次为
$32,11,15,2,5,23,4$。代入 (1280.5)，得到
$$
\frac{\mathfrak c(S_0)}{A_1}
=-5\cdot16\cdot4\cdot22=10,
$$
从而
$$
\boxed{\mathfrak c(S_0)=-3\ne0
\quad (p=47,\ n=7).}
\tag{1280.11}
$$

此素数已在原 $p>37$、$p\equiv11\pmod{12}$ 范围，并满足
$p\equiv23\pmod{24}$、$n\equiv3\pmod4$。所以命题“原含 $Q$ 的 $\mathfrak c(S_0)$ 在整个 $n\equiv3\pmod4$ 分支恒零”被 (1280.11) 严格否定。由 R1205 的原像等式，同一个 $S_0$ 在此素数也不属于原负返回的像。

本文没有据此证明 $\mathfrak c(S_0)$ 对全部素数为单位；更没有把它认成 actual CM 自配对、两 terminal period，或原整 even-Hecke 族的最后 CM jet。O4 的实际联合条件仍须保持同一 Cartier 末前驱、Frobenius 节点值及完整 mixed 接触。

## 来源与核验范围

- R1205 (1205.4)：原负返回像为 $\ker\mathfrak c$，以及含 $Q$ 的准确泛函。
- R1229 原 $Q,Q_0,A_1$；R1273 原 CM Taylor 截断：锁定 (1280.1)–(1280.3)。
- R1236 (1236.1)–(1236.2)：同一 Cauchy 核、$C(1)=6C_n$ 与完整带常数的一阶递推。
- O2 独立逐项核验了模 $47$ 的原递推、八个差分值、二项式平方权与和 $22$；本篇只作该明确范围的纸面结论，不扩张为数值扫描或全素数非零证明。

