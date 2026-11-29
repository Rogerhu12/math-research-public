# 首次完整输入：λ=−µ 的 D=0 整八次常数代数与十二原来源

作者：Astra-ISP-8542378f-20261127，与 stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。  
状态：源与本输入首次登记前，数学执行为 0；仅做静态 AST 与文件哈希。

## 1. 固定新目标及资源

本次只处理三邻、原 m 非零、完整活动 K4、零权和 n=0、λ+µ=0 支中的原头闭面 D=0。D 是已刊
$$
C=A-3D\rho
$$
原线性组合的系数；此前始终未倒 D。本次不重跑全 λ 的泛 QQ(b)[k] 投影目标、不处理 κ0 的 C41 尾，也不取某个 C8 根。

来源为：

- [完整原 mean/节点恢复](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-lambda-minus-mu-full-original-mean-and-node-recovery.md)，blob ca36c520f0a58741bf66842bf59639ccfb889500。
- [j 单位及普通 rho 投影](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-lambda-minus-mu-second-linear-head-unit-and-ordinary-rho-projection.md)。
- [D0 完整八次必要覆盖](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-lambda-minus-mu-rho-leading-zero-entire-degree-eight-cover.md)。
- 十二真原函数的共同定义与已执行整源 808eaf2d97c4bae1a2a976a26649cc97c3706275；本次只复用其原 K3/完整四点定义，不复用泛投影消元尾。

本次完整源名：
2026-11-29-three-neighbor-nzero-lambda-minus-mu-Dzero-whole-C8-twelve-originals-first-8542.py。

精确源 Git blob d0fd434fbae853bad97a5dfc956e7e0d302c1304，27764B；SHA-256
91d15b66235007904663bb793ba5f55608c3a264a26023b51b7fd483f4c7acc6。
静态 AST 成功，204 个顶层节点；没有 import、pilot、因子或数学预执行。

唯一固定 120 秒、地址空间 1 GiB、外层 135 秒。时钟和限制在 FLINT 导入前设置，必要原输入、全部常数域、所有原返回共享预算。Python 3.12.14、python-flint 0.9.0 由唯一 driver 固定。失败只记录真实返回阶段；不增时、挑域或另换来源继续同一尾。每个新稿和纯证明可以独立推进。

## 2. D0 的全部原单位和线性恢复

记
$$
q_b=18b^2+27b+7,\quad d_1=72b^3+132b^2+66b+13,\quad
D=d_1k-4q_b.
$$
已刊普通整数身份为
$$
(12b^2-1)q_b-(3b-1)d_1=6,
$$
$$
d_1[(12b^2-1)k-4(3b-1)]-(12b^2-1)D=24.
\tag{1}
$$
所以整个 D0 原商内 d1 为单位，且
$$
k=4q_b/d_1.
\tag{2}
$$
原 k 已付，故 qb 也为单位。这是实际原线性商；没有删去 d1=0 的补面，因为 (1) 已直接排该面。

旧参数 b、ρ、k 为单位，且 h=b−1/2、j=b+1/2 已有原普通单位来源。只另使用旧 Lx：
$$
L_x=6\rho+4b\sigma+k(2b^2+b+1)-4b-2,
$$
$$
\sigma=\frac{4b+2-k(2b^2+b+1)-6\rho}{4b}.
\tag{3}
$$
所有模型函数均在 QQ[b,ρ] 的仅 b、qb、d1、ρ 支持局部化中生成。先用 (2)、(3)，保持全部 b 与 ρ 的原纤维和幂零厚度；回到未商环的误差通过普通差幂分别带回 D、Lx。新近另证的 α 单位不加入本源支持。

定义
$$
w=k^2\rho,\quad \mu=bk,\quad\alpha=k\rho\sigma,\quad
p=\mu-w/k,\quad q=\alpha+p,\quad F=\mu/2,
$$
$$
g=2-(b+1)k/2,\qquad d_0=4/k-1-2b,\qquad q_*=2b\sigma+1.
\tag{4}
$$
q* 的单位来自真实 $Q=-k^2\rho q_*/2$，并非新的消元头。

## 3. 同一完整四点代数与十二真来源

真正三点代数的基为 1,x,e，且
$$
x^2=2x+e,\quad xe=w+ke,\quad
e^2=w(x+k-2)+k(k-2)e.
\tag{5}
$$
实际三点迹取 x 系数；加入第四个 D 点后，四向量迹为第二坐标加第四坐标。四点乘法前三坐标按 (5)、第四坐标逐项相乘。

实际 Gram、内部矩阵及 D 矩阵为
$$
H=\begin{pmatrix}0&1&0\\1&2&0\\0&0&w\end{pmatrix},\quad
H^{-1}=\begin{pmatrix}-2&1&0\\1&0&0\\0&0&1/w\end{pmatrix},
$$
$$
\mathsf A=
\begin{pmatrix}
p&-(1+2b)w+2w/k+2\mu&wg\\
-\mu&-w/k-\mu&wh\\
h&1+2b-(b+1)k/2&2w/k
\end{pmatrix},
$$
$$
\mathsf D=
\begin{pmatrix}\mathsf A&(\alpha,\mu,1)^{\mathsf T}\\
(\mu,\alpha+2\mu,w)&0
\end{pmatrix}.
\tag{6}
$$
源形成并回乘 H/H逆，确认同一原核 $\mathsf AH^{-1}$ 对称。真节点行为
$$
G_x=(wd_0+px+ge,\ p-\mu x+he,\ g+hx+2e/k,\ \alpha+\mu x+e),
$$
$$
G_D=(\alpha,\mu,1,0),\quad
d_{\rm vec}=\mathsf D1=(q,0,j,\mu).
\tag{7}
$$
前三个坐标在同一 x 代入后对角值为零。

完整二次与三次为
$$
N(X)=\tfrac12\tau((d_{\rm vec}-F1)X^2)
-(\tau X)\tau(d_{\rm vec}X)+F(\tau X)^2+\tfrac14\tau(X\mathsf DX),
$$
$$
P(X)=\tfrac12\tau X^3-\tfrac32(\tau X)\tau X^2+(\tau X)^3.
\tag{8}
$$
原 mean 是 $\varepsilon-2\mathsf Dd_{\rm vec}-2d_{\rm vec}^2+4Fd_{\rm vec}$；其中 ε 由完整四点行的平方迹生成。

写 $N(G_x)=N_0+N_xx+N_ee$、$P(G_x)=P_0+P_xx+P_ee$。固定十二原函数 Ji：

| 序号 | 完整原来源 |
|---|---|
| 0,1,2,3 | E0,Ex,Ee,ED 四 mean |
| 4,5 | 完整 D 节点 ND,PD |
| 6 | 原 N((x,0)) |
| 7,8 | N0，Nx−2Ne |
| 9,10,11 | P0−wNe，Px−4Ne，Pe−(k+2)Ne |

后五式分别由原同一个 m 的 H0、Hx−2He、C0−wHe、Cx−4He、Ce−(k+2)He 普通回填；因为 $x^2=2x+e$、$x^3=w+4x+(k+2)e$，没有独立选三组立方根。源始终保留真实零标签及全部实际分母。

所有十二 Ji 先形成，确认它们的原分母仅在 (1)–(4) 支持上，才能做任何 C8 因式或域运算。

## 4. C8 的普通必要输入必须实际返回

完整原缩放 mean/PD 为
$$
E_x=k^2\rho L_x,\quad E_e=kL_e,\quad E_0=k^2\rho L_0,\quad
2P_D=k^3\rho L_D,\quad 4N_D=2P_D.
$$
源从 (8) 独立生成并返回全部这些桥。它使用
$$
C=12b(1-6b)L_0-12(6b+1)L_e+4(1-6b)L_D+18b(1-6b)L_x.
\tag{9}
$$
令
$$
A_2=-3(b+1)(6b^3+17b^2+9b+2),\quad
A_1=4(36b^2+30b+7),\quad A_0=-32(3b+1).
$$
则 $A=A_2k^2+A_1k+A_0$。完整
$$
C_8=-3(b+1)(6b^3+17b^2+9b+2)q_b^2
+(36b^2+30b+7)q_bd_1-2(3b+1)d_1^2
\tag{10}
$$
次数为 8、常数为 5、首项 −5832。在 D0 上精确有
$$
16C_8=d_1^2C.
\tag{11}
$$

源显式将 (9)、(11) 回写十二 Ji。只有位置 0,1,2,5 的初始标签可能非零，分别为
$$
\frac{d_1^2}{16}
\left(
\frac{12b(1-6b)}{k^2\rho},\
\frac{18b(1-6b)}{k^2\rho},\
-\frac{12(6b+1)}k,\
\frac{8(1-6b)}{k^3\rho}
\right).
\tag{12}
$$
写 Ji=ni/di，把 (12) 除每个实际 di 后取真实分母 lcm Kold。先证明 Kold 的原支持付款，再实际展开核验
$$
\boxed{K_{\rm old}C_8=\sum_{i=0}^{11}L_i n_i
=\sum_{i=0}^{11}(L_i d_i)J_i.}
\tag{13}
$$
(13) 在任何域运算前输出完整小元数据。它保 C8 原多项式，而不是某个平方自由部分。

## 5. 唯一固定原支持与完整常数域

字面已付原支持固定为
$$
S=b\,q_b\,d_1\,\rho(2b-1)(2b+1)\operatorname{num}(q_*).
\tag{14}
$$
不加入 α、未付行列式、节点值、后算 gcd 或 D。本源在 D0，不能将 D 当支持单位。

对完整 C8 在 QQ 作一次全部因式分解
$$
C_8=\zeta\prod_\nu f_\nu^{m_\nu},
\quad \zeta\in\mathbb Q^\times,
\tag{15}
$$
首一因子按固定次数／系数次序排序，整个乘积必须实际回乘。无根或复嵌入选择。

每个因子都在完整域 $K_\nu=\mathbb Q[b]/(f_\nu)$ 上处理；先形成全部十二 ni、全部十二真实 di 及 S 在 $K_\nu[\rho]$ 中的值。若 S 恒零，直接以普通 $S=f_\nu B$ 返回该整个原单位闭面，不逆某个零分母。

否则全部 di 必须在该域中非零，按固定序号 0,…,11 做带十二标签的生成。所有原分子都已形成；达到常数后可保余下零标签。每个域标量逆由完整 QQ[b] 扩展 Euclid 回乘，所有 rho 除法及标签身份也精确回乘。

若 gcd 非恒数，只从中剥除 (14) 的支持，逐次返回字面 $S^e$。若有未付部分或全部输入为零，实际返回普通必要关系并保整个 $f_\nu^{m_\nu}$；不挑另一个根、换序或切换目标。

## 6. 每个域的完整原返回与原重数 DAG

域内有支持幂证书时，先把十二域内标签 lift 为 b 次数小于 deg f 的普通多项式，实际展开并精确返回
$$
S^e=\sum_i a_i n_i+Bf_\nu
=\sum_i(a_i d_i)J_i+Bf_\nu.
\tag{16}
$$
模子 B 由实际普通整除求出；只有 (16) 完整返回后才能宣布该域的 base identity 成功。

原重数 m 不省去。置 $T=S^e$，用显示有限式
$$
G_m=\sum_{j=0}^{m-1}T^{m-1-j}(Bf_\nu)^j
$$
得到完整普通证书
$$
\boxed{S^{em}=\sum_i(a_iG_m)n_i+B^m f_\nu^m.}
\tag{17}
$$
实现把全部叶、加法、乘法和非负幂记录为有限 DAG。每个叶 (16) 已展开核对，(17) 的正确性由确切的差幂恒等式给出；不另展开巨大厚化乘子。

累计粘合同样用准确普通恒等式。若
$$
S^E=\sum_i A_i n_i+B_0F,\qquad
S^e=\sum_i a_i n_i+B_1f^m,
$$
则明确设
$$
A_i^{new}=S^eA_i+B_0F a_i,\quad
B^{new}=B_0B_1,\quad F^{new}=Ff^m,
\tag{18}
$$
得 $S^{E+e}=\sum_i A_i^{new}n_i+B^{new}F^{new}$。全部新标签和因子都作为 DAG 节点保存。

日志明确分别报告“base 普通身份已展开实际核验”“原重数及全乘积的完整普通 DAG 已定义”“巨大厚化／总乘子未展开”；不以最后一项未做而冒称数值展开已经完成。

## 7. 最后 C8 原证书回填及严格结论范围

令所有成功域的完整原幂积为 Fclosed，全部未付域的完整原幂积为 Fopen。源先实际验证
$$
\zeta F_{\rm closed}F_{\rm open}=C_8.
$$
由 (17)、(18) 有完整 DAG
$$
S^E=\sum_i A_i n_i+B_0F_{\rm closed}.
$$
再代已实际返回的 (13)，不做任何新参数反演：
$$
\boxed{
K_{\rm old}F_{\rm open}S^E
=\sum_i\left(K_{\rm old}F_{\rm open}A_i
+\frac{B_0}{\zeta}L_i\right)n_i.
}
\tag{19}
$$
每个原 Ji 的最终标签再正乘其实际 di。仅除非零有理常数 ζ。

若 Fopen=1，(19) 右侧给已付原单位，整个 D0 原图闭合；经 (1)–(3) 的普通差幂与旧单位清分母回原环，得到 $1\in(I_{\rm orig},D)$，从而 D 可在 λ=−µ 整支上付款。若 Fopen 非常数，只登记 (19) 的完整剩余必要覆盖，不能宣布 D 单位。

任何异常或资源中止时，只记录实际返回的 checkpoint；域内 gcd1 不替代 (16)，没有基底 checkpoint 不替代厚化 DAG。主 λ 支、n0、rankH4 与普通 ISP 均不由本源登记本身宣告完成。只有实际完整 FINAL 的准确作用域可作为下一输入。
