# unit211：真实三 mean 与 B 均值差普通支付另一 simple 权的半权头

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**纯证明；数学程序、数学 import、AST 执行次数均为 0。**

范围仍是同一固定 K、general-trace、exact-e2、HB、整 $\Phi_R\equiv0$ 原图。本篇给一条完整未取商多项式身份，其目标是已付单位 $2b^2R_b^2\omega$，从而普通支付
$$
\boxed{1-2c.}
$$
这里 c 是原 simple C 权。既有 $1-2b$ 付款不能通过换字母自动替代本结论，因为当前 marked 支是 HB。

本篇不依赖新的 x=p 边界证明，也不依赖新的 Tlow 一次迹稿。没有反演任何新 K、L、u 或未知头；未取商身份直接保全部厚度。

## 1. 同一实际来源与支持

使用：

- [原 J 支付 B 行值及三个真实 mean 排除相等行值面](R150-appendix-unit211-marked-cubic-entire-zero-original-J-B-row-value-units-and-equal-row-value-exclusion-by-three-means.md)，blob **1d8f409cd1fecb9e998728b66004c48968c4b03f**。
- [两个真实 mean 产品与实际三参数恢复](R150-appendix-unit211-marked-cubic-entire-zero-two-B-trace-value-difference-units-and-original-weighted-trace-compatibility.md)，canonical blob **beafd81fa116074175a26b351f53c325230c3d64**，其 §2–4 给原产品及 q 的 ordinary 逆，§5–6 给完整实际恢复。
- [原 B 节点与 rest 总均值](R150-appendix-unit211-marked-cubic-entire-zero-original-B-node-rest-total-mean-and-quadratic-factor-units.md)，blob **8bfd42686d6fdc9b8e7b9830ab40e42fcf1e24b5**，尤其真实加权 mean 组合。
- [完整原 N/mean 与六 Gram](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，blob **a5be88d5ad766175a70d02ef6157b602a98308e7**。

沿原单位 p,d 的同一实际运输，省横线：
$$
G=\begin{pmatrix}
0&0&1&q\\
0&r&w&t\\
1&w&0&l\\
q&t&l&0
\end{pmatrix},\qquad
\tau=(a,1;b,c),\quad a+b+c=1.
\tag{1}
$$
设
$$
\begin{gathered}
n=1-b,\quad R_b=1-2b,\quad x=a+w+cl,\quad z=2x-1,\\
h=l-1,\quad v=l-z-1,\quad u_*=2z+v,\quad
s=aq+t,\quad \omega=cq,\\
\Lambda=r+2cs,\quad \nu=\Lambda-2\omega,\quad
\alpha=1-2c.
\end{gathered}
\tag{2}
$$
$u_*$ 只是本篇短记，绝不取逆。b、c、$R_b$ 和 $\omega=cq$ 的单位都来自上述同图原来源。目标中只使用这些单位。

所有 fixed K、A²、原 P/N 全系数、实际活动/confluent mean 及尺度关系仍保留在原理想 $\mathcal I$ 中。

## 2. 三个完整 mean 源

原 value mean 与完整 B 梯度给
$$
\boxed{
F_A=E_A+2bG_0
=bR_bz+2\omega(\Lambda-s)+\alpha c q^2,
}
\tag{3}
$$
$$
\boxed{
F_C=E_C+2bG_C
=-a\alpha q^2+2(s-q)(\Lambda-s)-bR_blv.
}
\tag{4}
$$
实际 rest 总均值为
$$
\begin{aligned}
M={}&aE_A+E_{A1}+cE_C-b(1+4b)E_B+8b(1-2b)J_B\\
={}&2\Lambda^2-8\Lambda\omega-4cs^2
 +4(1+2c)\omega s-2a\alpha c q^2.
\end{aligned}
\tag{5}
$$
这些都是完整原源，不需要新增某个外部点 mean。

记
$$
T=\frac{M-2cF_C}{2}.
$$
前篇实际乘积恒等式精确给
$$
\boxed{T=(\Lambda-2cs)\nu+bcR_blv.}
\tag{6}
$$
另由原 J 和 B mean，
$$
\boxed{
Q_g=E_B+4J_B=ch^2-\frac{z^2+R_b}{2},
}
\tag{7}
$$
$$
\boxed{
E_J=2J_B-bQ_g=ch\,s+w\omega-\Lambda(x-1).
}
\tag{8}
$$
实际定义还给
$$
w=\frac{z-R_b}{2}-ch,\qquad h=z+v,\qquad l=z+v+1.
\tag{9}
$$

## 3. 保完整 alpha 误差的两个低源

定义以下实际多项式：
$$
\begin{gathered}
K=\Lambda+s-4\omega,\qquad
L=z\nu-lv\omega,\qquad
d_s=\Lambda-s,\\
C_M=s^2-2\omega s-acq^2,\\
E_K=cq^2K-2\omega C_M,\\
E_L=bR_blv\omega+\nu\omega(q-2s).
\end{gathered}
\tag{10}
$$
K 与 L 都不被取逆，也不要求它们非零。

从 (5) 逐项得到
$$
M=2d_sK+2\alpha C_M.
\tag{11}
$$
由 (3) 和 $\omega=cq$，
$$
\boxed{bR_bzK=F_AK-\omega M-\alpha E_K.}
\tag{12}
$$
第二式使用 $\Lambda-2cs=d_s+\alpha s$，所以 (3)、(6) 给
$$
\boxed{bR_bL=\nu F_A-2\omega T-\alpha E_L.}
\tag{13}
$$
两式均在完整原环成立。特别这里没有先令 c=1/2，再把所得等式错误抬回原环。

## 4. 真 JB/Qg 的位置低式

由 (8)、(9) 和 $2c=1-\alpha$，准确
$$
\boxed{
2E_J=\omega(v+2-R_b)-\nu(u_*-1)+hK+\alpha h(\omega-s).
}
\tag{14}
$$
它只是一条实际 J 坐标恒等式。令
$$
C_*=z(v+2-R_b)-lv(u_*-1).
$$
利用 (7)，有
$$
vu_*=R_b+2Q_g+\alpha h^2,
\tag{15}
$$
$$
\boxed{C_*=2bu_*-2hQ_g-\alpha h^3.}
\tag{16}
$$
为核对 (16)，只需用 $vu_*=h^2-z^2$；没有约束 $u_*$ 的头，也没有反演它。

把 (14) 乘 z，用 $z\nu=L+lv\omega$，再使用 (16)，得
$$
2b\omega u_*
=2zE_J+2\omega hQ_g+(u_*-1)L-zhK
-\alpha h\{z(\omega-s)-\omega h^2\}.
\tag{17}
$$
再乘 v，并以 (15) 替换 $vu_*$，得到
$$
\boxed{
2b\omega R_b
=2zvE_J+2\omega(hv-2b)Q_g
 +v(u_*-1)L-zvhK-\alpha C_\alpha,
}
\tag{18}
$$
其中
$$
\boxed{
C_\alpha=vh\{z(\omega-s)-\omega h^2\}+2b\omega h^2.
}
\tag{19}
$$
这一步没有除 z、h 或 v。

## 5. 最终单条 ordinary 单位目标

把 (18) 乘 $bR_b$，再直接代入 (12)、(13)。用 $2T=M-2cF_C$ 收项，得到完整未取商多项式恒等式
$$
\boxed{
\begin{aligned}
2b^2R_b^2\omega={}&
2bR_bzvE_J+2bR_b\omega(hv-2b)Q_g\\
&+v\{(u_*-1)\nu-hK\}F_A
 +v\omega(1-z)M+2cv\omega(u_*-1)F_C\\
&+\alpha\{vhE_K-v(u_*-1)E_L-bR_bC_\alpha\}.
\end{aligned}
}
\tag{20}
$$
这里 $h-(u_*-1)=1-z$，所以 M 的系数也保正确。

右侧前两行全部属于原 $\mathcal I$：F_A、F_C 来源是 (3)、(4)，M 来源是 (5)，$E_J,Q_g$ 来源是 (7)、(8)。没有未知系数、未给费用的 scalar 或未执行的成员判断。$E_K,E_L,C_\alpha$ 在 (10)、(19) 中都是 actual 多项式。

因为 $2b^2R_b^2\omega$ 是旧原单位，(20) 给
$$
1=\alpha\,
\frac{vhE_K-v(u_*-1)E_L-bR_bC_\alpha}
     {2b^2R_b^2\omega}
+\text{上述明确的原 }\mathcal I\text{ 组合}.
\tag{21}
$$
所以 $1-2c$ 在原商普通可逆。该身份保 c=1/2 的所有 nil 厚度，不依逐点空性或额外幂提升。

## 6. 范围及去重

此前 9352372d 的 §1 明确没有预付 $1-2c$；其 $c-1/2$ 恢复只在 $U_C=0$ 的对应厚面中使用。本篇在已经保留 $U_C$ 单位的整个当前图上，使用真实三 mean 和 q 的新 ordinary 来源支付另一权头，不能用旧 UC0 结论替代。

本篇没有用 B/C 名称交换把 HB 改成 HC，也没有移动任何实际支撑位置或改固定 K。原 p,d 的运输对 trace/Gram/mean 均按第一篇已证明的实际尺度保留，c 本身不随该运输改变。

当前整个 $\Phi_R\equiv0$ 图仍须满足全部 P/N、三 mean、A²和同 K 的共同相容。本篇只给上述一个新的全图旧支持后果，不宣称整图有限或为空。

