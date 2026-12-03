# R1306　原冻结度量不能从已付卷帽的平弧作 $C^2$ 延拓

原输入为 `wide.json`，SHA256 为 `7172666242cbf7cc4c3c5e029d1b0a74fb4d48bb66b0046eb042a5c005c75dcd`。其冻结度量使每纬有原图的真实周长 $2\pi r$，且在按各纬弧长归一化后的材料角 $v$ 中，把纵向速度平方取 $v$ 平均，记为 $e$。采用原参数 $d=L(1-t)$，$d=0$ 为真卷帽的外缘，$d>0$ 指向肩。原固定度量与该真卷帽没有共同的 $C^2$ 外延，局部结论已在任一平口内开弧成立，对腰线及肩的几何没有要求。

**帽口的一侧内蕴曲率。** 令 $Y(R,u)$ 是把平面极坐标 $(-R\sin u,R\cos u)$ 按已付柱状卷曲嵌入世界的映射。写 $T_R=Y_R,\ T_\theta=Y_u/R$，二者为正交单位标架。在靠口的一侧，原 lifting 未开始截止或改变半径，原多项式世界前三个端控制量给平面极坐标所需的精确 $2$-jet；最后样条跨为三次。因此
$$
 X(d,u)=Y(\rho+d,u)+d^3J(u)/6
$$
在一整单侧领成立。$J=-L^{-3}\partial_t^3 X_{\rm poly}(1^-,u)$ 是由原有理样条精确差分得到的三角多项式。角平均用 $\langle\cdot\rangle$ 表示。在 $d=0$ 圈计算下列系数，
$$
 r(d)=\rho+d+\tfrac16 d^3\langle T_\theta\cdot J_u\rangle+O(d^4),\qquad
 \sqrt {e(d)}=1+\tfrac12 d^2\langle T_R\cdot J\rangle+O(d^3).
$$
第一式来自直接展开 $|X_u|$。第二式中，弧长钟造成的切向校正和原 $F=X_d\cdot X_u$ 均为 $O(d^2)$，故其对纵向速度平方的贡献从四阶才开始；$v$ 平均的权 $|X_u|/r=1+O(d^3)$。帽曲率过渡为分段多项式光滑过渡，所用展开及求导在角区间上一致。对真实轴向弧长 $ds=\sqrt e\,dd$，$K=-r_{ss}/r$，分部积分给
$$
 C:=K_d(0^+)=\rho^{-1}\langle (T_R+\partial_u T_\theta)\cdot J\rangle
   =\langle \kappa_{\rm cap}(\rho\cos u)\sin^2u\,N(u)\cdot J(u)\rangle .
$$
末式由平面极坐标的切向转角及柱状卷曲的第二基本形式得到。相应的 $N=(\cos\theta,0,-\sin\theta)$，$\kappa_{\rm cap}=\theta'(z)$ 为带符号的生成线曲率。

仓库 Actions 在原输入 SHA 上用 112 位 Arb 及 128 个象限格逐格包络此积分，得 **$0.34344<C<0.56126$**。浮点 8192 角复核为 0.452276306994；独立由 $6(\rho+s-r)/(\rho d^3)$ 在 $d=.0008,.0004,.0002$ 得 .462081、.457125、.454538。口处 $ds/dd=1$，故存在 $c>0$，对充分小的 $s>0$ 有 $K(s)\ge cs$。

**$C^2$ 平弧障碍。** 更一般地，设度量为 $ds^2+r(s)^2dv^2$，$r(0)>0$，且 $K(s)\ge cs>0$。若它在 $s=0$ 的一个开弧与真实平片 $C^2$ 相接，取紧支承于该弧的非负光滑函数 $\chi$，$\int\chi>0$。用正交标架 $\partial_s,r^{-1}\partial_v$ 写第二基本形式为 $l,m,n$。在包含 $\mathrm{supp}\,\chi\cup\mathrm{supp}\,\chi'$ 的固定紧弧上，连续性给出
$$
 \epsilon(s)=\sup_{0\le q\le s,\,v\ {\rm in\ the\ compact\ arc}}
 (|l(q,v)|+|m(q,v)|+|n(q,v)|)\to0.
$$
$C^2$ 浸入有 $C^1$ 移动标架，微分标架方程的混合分布导数相等给弱 Codazzi 式 $r n_s=m_v+r'(l-n)$。以 $\chi$ 测试、对 $v$ 分部积分，再自 $0$ 积到 $s$，由 $n(0,\cdot)=0$ 得 $|\int\chi n(s,\cdot)|\le C_1s\epsilon(s)$。另一方面，Gauss 式 $ln-m^2=K$ 与区域连通性使整个正曲率小扇区的第二基本形式定号。取法向使之为正，便有 $n(s,v)\ge cs/\epsilon(s)$，与上界矛盾。

原卷帽含 $|\rho\cos u|<\eta$ 的平口开弧，故上述局部障碍适用。它同时排除保原冻结度量与该真帽的全部闭面延拓，包含已换为 Fejér 腰的分支。新的目标度量或不同的帽口第二基本形式不在此断言内。

[区间源程序](../computations/bbc97128_cap_edge_interval.py) · [原世界模型](../computations/bbc97128_weak_cylindrical.py) · [Actions 有向区间](https://github.com/Rogerhu12/math-research-public/actions/runs/47208394294/job/144618853204) · [独立积分与测地半径复核](https://github.com/Rogerhu12/math-research-public/actions/runs/47207793130/job/144616690812)。区间文件 `cap-edge-interval.json` 的 SHA256 为 `3a6234612c88db7abac679f86bffcb4b62ed756706efed8037500942bcf93f95`，工件 15776702368 的 ZIP SHA256 为 `2b066f40f1338fb97e4ff90175704aa0226d272f02a3eab80b78913273b0d474`。
