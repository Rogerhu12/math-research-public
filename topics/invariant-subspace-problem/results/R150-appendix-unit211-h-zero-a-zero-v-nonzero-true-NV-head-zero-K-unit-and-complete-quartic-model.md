# unit211 的 a=h=0、v 非零图：完整 NV 的真 t 头、头零面上的 K 单位与同点四次环境

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。

**状态：完整纯证明；没有数学程序执行。** 本篇在真实 simple-$B$ 分歧的同一 $a=h=0$ 原图研究 $v=cp+bq\ne0$。[整 $v=0$ 已由唯一实际八值、十六原终端排除](R150-appendix-unit211-h-zero-a-zero-entire-v-zero-complete-eight-value-sixteen-original-unit-exclusion.md)，因此下文使用的 $v$ 单位现已在同一原图付清。本篇不重新运行该源或任何旧多列、联合投影尾。

本篇给出完整 $NV$ 关于原 $t$ 的一次式及其普通原标签。其新头的整个零面没有提前删除。在该零面内，本篇进一步以原三矩、$E_0,F_N,F_P,NV$ 排除 $k+1-2\lambda=0$，最后返回非零常数 $101305$。由此得到一个真正首一四次的同点 $u$ 环境，并保留全部八个剩余原值。该结论没有证明整个新头零面为空，也没有把额外物理位置、尺度及完整 $P/N$ 系数省去。

## 1. 范围、原式与已付单位

使用以下已刊原来源：

- [原 U 值图](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)；
- [simple-B 分歧的真实 A1、t 单位](R150-appendix-unit211-special-simple-activity-cusp-original-A1-t-units-and-double-value-layer.md)；
- [完整 dual N1 与三矩的 T0 单位](R150-appendix-unit211-h-zero-a-zero-complete-dual-N1-three-moments-T0-unit.md)；
- [完整 N1、mean 与三矩的 u 单位](R150-appendix-unit211-h-zero-a-zero-complete-N1-means-three-moments-u-unit.md)；
- [整 v 零面的两条 NV 头及同点模型](R150-appendix-unit211-h-zero-a-zero-entire-v-zero-two-original-NV-head-units-and-complete-one-parameter-model.md)，仅引用其中在施加 $v=0$ 之前的原定义与三矩恢复。

trace、真实 dual 乘法及同点 Gram 为
$$
\tau(y)=y_1+by_B+cy_C,\qquad b+c=1,
$$
$$
G=
\begin{pmatrix}
0&0&p&q\\
0&A&r&s\\
p&r&0&t\\
q&s&t&0
\end{pmatrix},
\quad
g_0=(0,0,p,q),\quad g_1=(0,A,r,s),
$$
$$
g_B=(p,r,0,t),\qquad g_C=(q,s,t,0).
\tag{1}
$$
这里 $A=A_1$。以旧单位 $p-q$ 同时规范全部 Gram 坐标，以下取 $p-q=1$；没有取 $t=1$。

记
$$
B=bc,\quad d=c-b,\quad u=bp+cq,\quad
p=u+c,\quad q=u-b,\quad T=B-u^2,\quad P_0=\frac{Bd}{2}.
\tag{2}
$$
本篇新开图是
$$
v=cp+bq=u+d\ne0.
\tag{3}
$$
原 $b,c,d,p,q,u,T$ 已付单位；本篇在 (3) 上另局部化 $v$。原 $\lambda,k,k-2\lambda,w,t,A$ 等仍按同一已刊物理范围使用。下文的 $\mathcal H,\mathcal K$ 不属于此旧清单，不预先取逆。

令 $\mathbf d=D_G\mathbf1$，$F=\tau(\mathbf d)=2f$。完整原多项式固定为
$$
P(y)=\frac12\{\tau(y^3)-3\tau(y)\tau(y^2)+2\tau(y)^3\},
$$
$$
N(y)=\frac12\tau((\mathbf d-f\mathbf1)y^2)
-\tau(y)\tau(\mathbf d y)+f\tau(y)^2+\frac14\tau(yD_Gy).
\tag{4}
$$
特别 $4N$ 中 $\tau(\mathbf d y^2)$ 的系数是 $+2$。

定义
$$
F_N=N(g_0)-\lambda P_0,\quad
F_P=P_1-3wP_0,\quad F_1=N_1-2\lambda wP_0,
\tag{5}
$$
其中 $P_1=[z]P(g_0+zg_1)$，
$N_1=N(g_0+g_1)-N(g_0)-N(g_1)$。三个简单 mean 与真实 dual mean 均来自
$$
E(y)=\tau(y^2)-2\tau(\mathbf d y)-2\tau(y)^2+2F\tau(y).
$$
具体 $E_0=E(g_0),E_B=E(g_B),E_C=E(g_C)$，而
$$
E_1=2\tau(g_0g_1)-2\tau(\mathbf d g_1)
-4u\tau(g_1)+2F\tau(g_1).
\tag{6}
$$
式 (6) 是 dual 的交叉系数，不是简单行 $g_1$ 的平方。

本篇保留的十二原值是
$$
E_0,E_1,E_B,E_C,F_N,F_P,F_1,\,
P(g_B),N(g_B),\,
P(g_C)-k^3P_0,\,
N(g_C)-\lambda k^2P_0,\,
N(V),
\tag{7}
$$
其中 $V=(1,w,0,k)$。

## 2. 三矩及完整仿射恢复

原三矩是
$$
M_1=w+ck-\lambda,\quad
M_2=2w+ck^2-2\lambda^2,\quad
M_3=3w+ck^3-4\lambda^3.
\tag{8}
$$
令 $A_{\rm m}=M_2-kM_1$、$B_{\rm m}=M_3-kM_2$，则
$$
(2-k)B_{\rm m}-(3-2k)A_{\rm m}
=\lambda(k-2\lambda)K_{\rm m},
$$
$$
K_{\rm m}=2(1-\lambda)k+4\lambda-3
=2(1-\lambda)(k-2)+1.
\tag{9}
$$
此外
$$
2A_{\rm m}-B_{\rm m}
=w+2\lambda(1-\lambda)(k-2\lambda).
\tag{10}
$$
因此沿用原单位付款后，三矩给同一权恢复
$$
\lambda=\frac{2k-3}{2(k-2)},\qquad
c=\frac{2k-3}{2k(k-2)^3},\qquad b=1-c,
$$
$$
w=ck(k-1)(k-3).
\tag{11}
$$
这些只重述本篇所需的必要定义及普通来源，不重新计算旧目标。

置
$$
z=r-s,\qquad H=ps-qr=br+cs-uz.
$$
于是 $r=zp+H,s=zq+H$。完整原身份为
$$
E_0=2u(A+H-udt)+T(1-2z-2dt),
$$
$$
\frac23F_P=Bd(z-w)-TA,\qquad
4F_N=-TA+2Bd(z+vt-\lambda).
\tag{12}
$$

为在未取矩商时也保完整标签，以下定义 $C=ck$，并置
$$
A_*(t)=\frac{2Bd(C-vt)}{T},\qquad
z_*(t)=\lambda+C-2vt,
$$
$$
H_*(t)=udt-A_*(t)-\frac{T(1-2z_*(t)-2dt)}{2u}.
\tag{13}
$$
由于 $M_1=w+C-\lambda$，准确有
$$
\delta A:=A-A_*=
\frac{4F_N-(4/3)F_P-2BdM_1}{T},
$$
$$
\delta z:=z-z_*=
\frac{4F_N-(2/3)F_P}{Bd}-M_1,
$$
$$
\delta H:=H-H_*=\frac{E_0}{2u}-\delta A+\frac Tu\delta z.
\tag{14}
$$
所以这三条仿射恢复有普通双向来源，分母只为旧单位。

写
$$
A_*=A_0+a_1t,\quad z_*=z_0-2vt,\quad H_*=H_0+h_1t,
$$
$$
A_0=\frac{2BdC}{T},\quad z_0=\lambda+C,\quad
H_0=-A_0-\frac{T(1-2z_0)}{2u},
$$
$$
a_1=-\frac{2Bdv}{T},\qquad
h_1=2uv-2B-\frac{Bd}{u}+\frac{2Bdv}{T}.
\tag{15}
$$
这里 $H_0$ 是 Gram 小行列式的常数项，不是下文的新 NV 头。

## 3. 实际 F 的一次系数是旧单位

在同一仿射线，实际 $F=2f$ 为
$$
F_*(t)=F_0+f_1t,\qquad
F_0=-A_0+2uz_0-\frac{T(1-2z_0)}u.
$$
由 (15) 直接相加，
$$
f_1=a_1-4uv+2h_1+2B
=2B\left(\frac{dv}{T}-1-\frac du\right).
$$
又 $pq=ud-T$、$v=u+d$，故
$$
\boxed{f_1=\frac{2Bvpq}{uT}.}
\tag{16}
$$
本篇范围内 (16) 是已付单位，不使用任何 NV 新头。

未取恢复商时，实际差仍有普通来源：
$$
F-F_*=-\delta A+\frac{2B}{u}\delta z+\frac{E_0}{u}.
\tag{17}
$$
因此 $F$ 可以作为这条真实仿射线的坐标，
$$
t=\frac{uT}{2Bvpq}(F-F_0).
\tag{18}
$$
这不是把 $f$ 变成额外自由参数；(17) 保留它与全部 Gram 坐标的原定义。

## 4. 完整 NV 的真头与未取矩商标签

定义三个纯权式
$$
\ell=1-2\lambda,\qquad
\mathcal K=k+\ell,\qquad
\mathcal L=\ell+C\mathcal K,\qquad
\mathcal E=1-2C\mathcal K.
\tag{19}
$$
为缩短常数项，再记
$$
\mathcal B=\mathcal K z_0+w,\qquad
\mathcal M=z_0\mathcal L+w(1+\ell+C).
\tag{20}
$$
$\mathcal B,\mathcal M$ 都只是显示的普通权多项式，不是新单位。
在 $M_1=0$ 商中还可写
$\mathcal M=(1+2\ell)\lambda-C+C\mathcal B$；本篇的未取商公式始终采用 (20)。

先直接从 (4) 展开。置
$$
\mathcal D_V=\tau(\mathbf dV)=d_1+wu+ckd_C,\quad
d_1=A+br+cs,\quad d_C=s+bt,
$$
$$
\Xi=4F\lambda+2FM_1-4\mathcal D_V.
$$
完整未取商身份是
$$
\begin{aligned}
4N(V)={}&(1+2\ell)A+2\mathcal LH
+2z(\ell u+C\mathcal K q)\\
&+2Bk(\mathcal K-1)t
+2w[(1+\ell)u+Cq]+M_1\Xi-FM_2 .
\end{aligned}
\tag{21}
$$
例如 $\tau(V)=\lambda+M_1$、$\tau(V^2)=2\lambda^2+M_2$；(21) 的最后两项正是这两个原误差的完整贡献。

将 (13) 代入 (21) 的前五项，得到
$$
4N(V)=V_0+V_1t
$$
模 (14) 及三矩，其中
$$
\boxed{
V_0=\frac{2BdC\mathcal E}{T}
+\frac{\mathcal L T(2C-\ell)}u
+2\mathcal M u-2bC\mathcal B,
}
\tag{22}
$$
$$
\boxed{
\frac{V_1}{2B}
=\mathcal K(bk-1)
+v\left(2k\mathcal K-\frac{\mathcal L}{u}
-\frac{d\mathcal E}{T}\right).
}
\tag{23}
$$
因此新头的全普通分子是
$$
\boxed{
\mathcal H=\frac{uT}{2B}V_1
=uT\mathcal K(bk-1)
+v(2kuT\mathcal K-T\mathcal L-ud\mathcal E).
}
\tag{24}
$$
没有反演 $\mathcal H$。

再定义完整常数分子
$$
\boxed{
\mathcal J=uTV_0
=2BdC\mathcal E\,u
+\mathcal L(2C-\ell)T^2
+2\mathcal M u^2T-2bC\mathcal B\,uT.
}
\tag{25}
$$
(24)–(25) 都是 $u$ 的普通多项式，系数在原权环中。

为完全显示原标签，令
$$
\mathcal X=uT\Xi-2Bdu\mathcal E
-2T(B\mathcal L-bC\mathcal K u).
$$
由 (14)、(21) 直接得
$$
\boxed{
\begin{aligned}
4uT\,N(V)={}&\mathcal J+2B\mathcal Ht
+T\mathcal L E_0
+u\mathcal E\left(4F_N-\frac43F_P\right)\\
&+\frac{2T}{Bd}(B\mathcal L-bC\mathcal K u)
   \left(4F_N-\frac23F_P\right)
+\mathcal X M_1-uTFM_2 .
\end{aligned}}
\tag{26}
$$
乘 $3Bd$ 后，(26) 是未约化原环中的全普通多项式身份。它保留全部 Gram 坐标、原矩误差与完整 $N(V)$。

## 5. 新头的全部系数与两张真实图

将 (24) 按 $u$ 展开：
$$
\mathcal H=-2k\mathcal K\,u^4+h_3u^3+h_2u^2+h_1u+h_0,
\tag{27}
$$
$$
h_3=k+2\ell-dk\mathcal K,
$$
$$
h_2=2Bk\mathcal K+d(\ell-1+3C\mathcal K),\qquad
h_1=-Bh_3-d^2\mathcal E,\qquad
h_0=-Bd\mathcal L.
\tag{28}
$$
(27) 保留全部降头，特别在 $\mathcal K=0$ 时不能继续把它当四次首一式。

在 $\mathcal H$ 非零开图，(26) 给同点恢复
$$
t=-\frac{\mathcal J}{2B\mathcal H}
\tag{29}
$$
模原恢复式与三矩。所有原值仍须在同一 (29) 上代入；原 $t$、$r$ 等实际单位的像仍保留，不由未知 norm 自动反演。

在整个 $\mathcal H=0$ 闭图，(26) 给
$$
\mathcal J=0
\tag{30}
$$
的完整原来源。该图的 $t$ 没有被丢弃，仍可用不依赖 $\mathcal H$ 的 (18)。以下证明 (30) 与原三矩足以排除其中的 $\mathcal K=0$ 降头面。

## 6. Hcal=K=0 上的真实原低次化

本节只在 $\mathcal H=\mathcal K=0$ 的整商中工作，不选择根、不取 radical。

由定义 $\mathcal K=k+1-2\lambda$，
$$
K_{\rm m}=(k-2)\mathcal K-Q,\qquad Q=k^2-3k+1.
\tag{31}
$$
故 $Q$ 有 (9) 的原来源。另有准确恒等
$$
k(k-2)(c-\lambda)
=M_2-2M_1-\lambda(Q+\mathcal K).
\tag{32}
$$
由于 $k,k-2$ 已付单位，(31)–(32) 及 $M_1$ 给
$$
c=\lambda=\frac{1+k}{2},\quad b=\frac{1-k}{2},\quad
d=k,\quad B=\frac{1-k^2}{4},\quad w=2B,\quad z_0=2c^2.
\tag{33}
$$
此时 (24) 精确成为
$$
\mathcal H=kv(T-u).
\tag{34}
$$
$k,v$ 均为本篇已付单位，因此 $T=u$。
若记
$$
q_u=u^2+u-\frac{2-3k}{4},
$$
则在 (33) 下
$$
\boxed{q_u=-(T-u)-\frac Q4.}
\tag{35}
$$
所以 $q_u$ 也是完整普通原结果，而不是另添的二次假设。

为了核准完整 $N(V)$ 的常数，(21) 在 (33) 下可直接写为
$$
4N(V)=(1-k)A-kF
+2w[(2b^2+c)u-Bk]
\tag{36}
$$
模原三矩。由 (15)、(16)、$T=u$，其 $t$ 系数精确消去。其常数满足
$$
uV_0=2Bkc+ku-4kc^2u(u+1)
+4B(2b^2+c)u^2-4B^2ku.
\tag{37}
$$
在进一步用 $u(u+1)=B$ 时，前两含 $Bkc$ 的合并项准确为
$-2Bk^2c$。

下面保留完整普通余项，避免仅列点上余值。令
$$
A_k=2k+1,\qquad B_k=45k-17,\qquad
R=2A_ku-5B_k,
$$
$$
\Gamma=121-8k-2k^2
-(4k^2+16k+64)u^2
-(2k^3+6k^2+20k+70)u.
\tag{38}
$$
直接将 (33) 的 $b,c,B$ 代入 (37) 后，得到整多项式身份
$$
\boxed{8uV_0=(72-188k)q_u-R+Q\Gamma.}
\tag{39}
$$
例如 (37) 的 $8uV_0$ 在未除 $Q$ 前，三个 $u$ 系数依次为
$$
\begin{aligned}
[u^2]:\;&-4k^4-4k^3-20k^2-12k+8,\\
[u]:\;&-2k^5-4k^3-16k^2-2k,\\
[1]:\;&-2k^4-2k^3+2k^2+2k.
\end{aligned}
\tag{40}
$$
按 $Q$ 普通短除即得 (39) 的显示 $\Gamma$。这里 $V_0=4N(V)$ 模本节全部原恢复式，所以 (39) 把 $R$ 完整返回原来源。

## 7. 普通常数 101305 与条件 K 单位

令
$$
L_k=58269k-22256.
$$
以下两条是全普通整数恒等式：
$$
\boxed{
2L_k=
4A_k^2q_u-R(R+10B_k+2A_k)
-(12k+51565)Q,
}
\tag{41}
$$
$$
\boxed{
L_k(152551-58269k)+3395276361Q=101305.
}
\tag{42}
$$
为显示 (41) 的来源，
$$
4A_k^2q_u-R(R+10B_k+2A_k)
=12k^3+51529k^2-38145k+7053;
$$
除去 $(12k+51565)Q$ 后，余数恰为 $2L_k$。
(42) 则由 $58269^2=3395276361$ 及
$$
58269^2-3\cdot58269\cdot22256+22256^2=101305
$$
直接相乘得到。

将 (39) 代入 (41)，再代入 (42)，所有乘子都是普通多项式；(35)、(34)、(32)、(31)、(26)、(14) 逐步把它们送回相同的原式。没有反演 $2k+1$、$L_k$ 或任何新头。

因此，在本篇的原单位环中，
$$
\boxed{
(M_1,M_2,M_3,E_0,F_N,F_P,N(V),\mathcal H,\mathcal K)=(1).
}
\tag{43}
$$
所以 $\mathcal K$ 是整个 $\mathcal H=0$ 原商中的单位。这是**条件于新头零面**的结论；本篇没有声称 $\mathcal K$ 已在所有 $v\ne0$ 图上为单位。

全部 (31)–(42) 都在普通理想中返回，故 (43) 保持零面的全部幂零厚度。该证明也不使用其余八个原值，更不需要一个数值根或有限域空性。

## 8. 真首一四次环境和完整剩余八值

在整个 $\mathcal H=0$ 原商，(43) 允许使用 $\mathcal K$ 的原逆。因此
$$
q_u^{(4)}
=u^4-\frac{h_3u^3+h_2u^2+h_1u+h_0}{2k\mathcal K}
=-\frac{\mathcal H}{2k\mathcal K}
\tag{44}
$$
是真首一四次规则，其每个系数均有前述原单位来源。

先在仅含纯权参数及其已付单位、$\mathcal K^{-1}$ 的系数环上，
$$
\mathcal A[u]/(q_u^{(4)})
$$
确为自由四元环境，基为 $1,u,u^2,u^3$。实际原图仍须在此环境中保留 $u,T,p,q,v$ 等真实单位像，随后保留 $t$ 或与之等价的实际 $F$。这些进一步的局部化不自动保持对整个权基的有限性；本篇只使用未局部化的自由四元环境，以及各固定权纤维中这个 $u$ 环境的长度至多四。连同仍保留的 $F$ 变量之完整模型，尚未付有限性。

(25) 的四次头为
$$
j_4=\mathcal L(2C-\ell)-2\mathcal M.
$$
故
$$
\mathcal J_{\le3}
=\mathcal J+\frac{j_4}{2k\mathcal K}\mathcal H
\tag{45}
$$
是同一普通原组合，且 $u$ 次数至多三。这个三次条件保留整个 (30)，没有把另一个不知是否非零的头当作单位。

全部剩余原值仍按固定顺序为
$$
\boxed{
E_1,\ E_B,\ E_C,\ F_1,\
P(g_B),\ N(g_B),\
P(g_C)-k^3P_0,\
N(g_C)-\lambda k^2P_0.
}
\tag{46}
$$
每一项均由 (1)、(4)–(6) 定义；同时代入 (13) 及 (18)，而不是分别挑选不同的 $t$ 或 $F$。

前三项是完整 true means；$F_1$ 也可使用已刊未取商身份
$$
2F_1-4zF_N-\frac{4\lambda}{3}F_P-AE_0
=2\lambda TA+H(uA+Bd t).
\tag{47}
$$
从 (13) 可见，(46) 的 $t$ 次数依次至多为
$$
2,\ 2,\ 2,\ 2,\ 3,\ 3,\ 3,\ 3.
\tag{48}
$$
由 (16)，换成实际 $F$ 时仍有相同次数界。最后四个值始终采用完整 (4)，包含 $D_G$ 项与真实 $f$，没有仅保 trace 部分。

## 9. 双向原理想、全部头与物理限制

本篇模型的双向运输按以下固定顺序进行：

1. 用原三矩 (8)–(11) 恢复权参数，所有参数误差保原矩标签；
2. 用 (14) 恢复 $A,z,H$，从而恢复 $r,s$；
3. 用 (26) 在 $\mathcal H$ 非零图恢复同点 $t$，在整个 $\mathcal H=0$ 图保留 $\mathcal J$；
4. 在后者上只用 (43) 支付 $\mathcal K$，再使用 (44)–(45)；
5. 如使用 $F$ 坐标，则保留 (17)–(18) 的原定义，并一并运输全部 (46)。

每一个代入多项式的差都用
$$
P(x)-P(x_*)=(x-x_*)\frac{P(x)-P(x_*)}{x-x_*}
\tag{49}
$$
的普通差商返回；分母只来自已经显示来源的单位。反向沿同一式恢复全部未代入原值。因此这里是同一点、同一原理想的运输，不是自由 Gram 模型上的数值相容。

原物理六列、全部二十一 Gram 身份、位置和尺度关系，以及完整最高与二阶多项式未被 (7) 覆盖的系数，全部继续附加在同一点。各旧几何单位的像也继续保留；本篇没有用未知 norm 的逆来删除其零面。

本篇已经完整关闭的是
$$
v\ne0,\qquad \mathcal H=0,\qquad k+1-2\lambda=0
$$
这一真实新分支。整个 $\mathcal H=0$ 剩余图、$\mathcal H$ 非零图，以及它们与全部物理 $P/N$ 系数的相容仍开放。四次环境和 (48) 只给准确的原模型，不冒充原临界概形的长度或整个支的空性。
