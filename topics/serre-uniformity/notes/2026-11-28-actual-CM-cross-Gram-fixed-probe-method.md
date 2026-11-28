# R1223 后新实际 CM 交叉配对的固定三素数探针

## 1. 唯一执行范围

配套脚本为 `r1223_actual_cm_cross_gram_probe.py`。本次仅检查 $p=59,71,83$，只使用 CPython 标准库，进程自行设置 $110$ 秒总时限；没有参数扩展、网络请求或文件输出。数学程序仅准由仓库已经存在的公开 `serre-current-exact-research.yml` 执行。本文及脚本在交稿时均未运行。

这是 R1218–R1223 实际 BT 模型、主拟极化、Lie 基和 CM 核矩阵付清以后首次定义的 **actual CM cross-Gram**。它不是 R1199/R1201 的旧 SS 和，也不重算原有限 profile 窗口。输出仅判别此新标量的方向；三次非零不证明所有素数非零。

令
$$
p=6n+5,\qquad m=3n+2,\qquad B=b^3,\qquad r=1-B,
$$
$$
Q(B)=\binom mn\sum_{j=0}^n
 \frac{\binom nj^2}{\binom{2n+2+j}{j}}B^j,\qquad
A(b)=bQ(b^3).
$$
这是原 $A$ 的同一归一，$Q_n=1$。全部 SS 点在 $\mathbf F_{p^2}$；脚本以 $i^2=-1$ 表示这个域，枚举全部 $3n+1$ 个 $A$ 根，并检查 $r_sA'_s\ne0$。

## 2. 两个实际输入

保留 R1223 的原微分算子
$$
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b.
$$
正侧 $T\in\mathbf F_p[B]_{\le n}$ 上，它准确满足
$$
\mathscr D(B^j)=b\left(3j(3j-1)B^{j-1}
 -9(j+\tfrac12)^2B^j\right).
$$
因此系数三角递推唯一确定
$$
\mathscr DT_A=A,\qquad
\mathscr DT_\star=S_+:=b(B-1)^n.
$$
脚本逐系数重新代入这两个等式，不以求解结果本身作为验证。

原 actual return 是 $\mathcal C=-3\gamma^2\mathscr D$，故对应完整 CM profile 核 $S_+$ 的实际输入是
$$
T_+=-\frac{T_\star}{3\gamma^2}.
$$
本次不是把 $T_A$ 的有理直和或任意 CM 自配对单位作为前提。

## 3. 读法一：原实际 Gram

R1220/R1223 已给同一 actual Lie 基
$$
v_T=-m\sum_{A(s)=0}\frac{T(s)}{r_sA'_s}e_{s^p},
\qquad
\mathscr B(e_s,e_t)=\frac{3\gamma^2B_s^2}{2}
 \mathbf1_{t=s^p},
$$
$$
B_s=2r_s^{n+2}A'_s,\qquad
B_s^2=B_{s^p}^2\in\mathbf F_p^\times.
$$
这里 $B_s$ 是原 Cartier–Weil 首系数，和多项式变量 $B=b^3$ 不同。脚本独立检查平方的 $\mathbf F_p$ 性和 Frobenius 不变性。

第一读数为
$$
G_\star:=\frac{\mathscr B(v_{T_\star},v_{T_A})}{\gamma^2}
=\frac{3m^2}{2}\sum_{A(s)=0}
\frac{B_s^2T_\star(s)T_A(s^p)}
 {r_sA'_s\,r_{s^p}A'_{s^p}}.
\tag{P.1}
$$
实际 $S_+$ 输入的标量恰是 $-G_\star/3$。脚本也打印同一规范下的 CM 自配对，但不据它替代交叉配对，也不预设它非零。全部 Frobenius 指标原样保留，不改成两次独立 trace。

## 4. 读法二：独立全局原函数与 Wronskian trace

原 high-PS 微分
$$
\beta_A=\frac{uT_A}{rA}\,db,\qquad
u^m=r^{n+1}A,
$$
的 Cartier 值由 $\mathscr DT_A(s)=A(s)=0$ 全部消失。完整高 PS Cartier 像的次数界是 $m-2<\deg A$，故此处是整个 Cartier 像为零，而非只一个局部条件。

由函数域 Cartier 判据存在有理原函数。其有限点极部只有 $p$ 倍指数，可减全局 $p$ 次幂去除，并在无穷点允许极点。随后对 $\mu_m$ 的 $u$ 角色平均，得到 $uH(b)$；各 SS/CM 分歧点的整阶迫 $H$ 在有限 $b$ 处无极点。若 $\deg_bH\ge2p-2$，减去适当 $(ub^j)^p$ 降次。最后非零全纯微分的原函数必有 $\deg_bH=p-2$；该范围不存在非零的 $u$ 角色 $p$ 次幂，所以唯一。自然 $\delta$ 角色迫
$$
H_A\in\mathbf F_p[B],\qquad \deg_BH_A=2n+1.
$$
从同一 $u^m=r^{n+1}A$ 直接求导，原函数方程是
$$
rA H_A'+(b^2A-2rA')H_A=T_A.
\tag{P.2}
$$
脚本**不用**第一读法的 SS 值来构造 $H_A$；它在 $\mathbf F_p[B]_{\le2n+1}$ 中，用过定线性系统逐项解 (P.2)，核唯一性及所有剩余方程。其 $B$ 坐标矩阵准确为
$$
3BrQ\,\partial_BH_A+
\big((3B-2)Q-6BrQ'\big)H_A=T_A.
$$
在 SS 处再独立检查
$$
H_A(s)=\frac{mT_A(s)}{r_sA'_s}.
\tag{P.3}
$$

定义实际 Wronskian 多项式
$$
F_T=r^{2n+3}(AT'-TA').
$$
原 Picard–Fuchs 方程 $\mathscr DA=0$ 给
$$
F_T'=r^{2n+2}A\mathscr DT.
\tag{P.4}
$$
脚本直接由多项式乘法构造 $F_T$，另外逐系数检查 (P.4)，不以数值和相等反证该公式。$\deg_bF_T\le2p-1$，因此 $\deg_b(F_TH_A^p)\le p^2-1$。

由 (P.3) 和原 $B_s^2=4r_s^{2n+4}A_s'^2$，(P.1) 精确变成
$$
G_\star=-6m\sum_{A(s)=0}F_{T_\star}(s)H_A(s^p).
\tag{P.5}
$$
这是第二读法。脚本分别对交叉和自配对检查两读法一致，并检查结果属于 $\mathbf F_p$。它仍是同一条 Frobenius 配对轨道，没有把反线性指标省略。

## 5. 输出与复核记录

每个固定 $p$ 输出原根数、$Q(0)$、(P.1) 与 (P.5) 的交叉读数、实际 $S_+$ 缩放后的交叉值，以及相同两读法的 CM 自配对和原函数次数。所有失败均抛出断言，不打印貌似成功的替代数值。

本次程序通过后，只可记作这些固定素数的真实公开 Actions 回执及两读法一致性。后续任意全素数单位、whole-MW 法向或统一盘结论，仍须新的纸面论证。现有工作流、白名单与规则均不修改。

**准备状态：未执行数学程序；只完成文本和纸面公式核验。**
