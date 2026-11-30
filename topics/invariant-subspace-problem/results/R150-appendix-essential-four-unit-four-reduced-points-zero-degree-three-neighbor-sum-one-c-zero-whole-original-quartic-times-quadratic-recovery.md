# R150：u0 的 c=0 整面上原 D 一次恢复与完整四次乘二次代数

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**范围。** 本篇只在一般三邻、原 m 非零、完整活动 K4 的 u=0 原图上加入
$$
c=3-2n=0.
$$
不再假设 beta=0，也不删除 alpha、beta 或任何未知头的零面。原两条 D 节点给唯一 z 一次恢复；恢复后的原 PD 是首一 alpha 四次，第三条真 mean 是首一 b 二次。因此得到同一个完整八维代数，基环为 QQ[beta]，所有定义方程的系数只有数值有理分母。

这里尚未排空整个 c0。全文纯证明，数学程序执行0次；没有重新运行旧 beta0/c0 子面。

## 1. 真原定义与 c0 的数值权

引用：

- [u0 完整三 mean 与真实 D 节点](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)，第2–6节；
- [一般 n 非零完整原矩阵](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)；
- [完整原五点梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)。

c0 精确给
$$
n=\frac32,\quad d=-\frac12,\quad R=2,\quad
a=-\frac d{2n}=\frac16,\quad \lambda=Ra=\frac13.
\tag{1}
$$
这些恒等式只在此闭面使用。回到原环时
$n-\frac32=-c/2,\ d+\frac12=c/2,\ R-2=-c$，所以全部替换差都有原 c 的普通标签。

仍令
$$
T=\alpha+\beta v+e,\quad e=v^2-v,\qquad
\mu=\frac{3\alpha+\beta}{2}.
$$
旧原 Nw、ED 恢复的准确误差是
$$
\lambda-\frac13=-\frac{4N_w^0}{3z},\qquad
J-\beta b-\omega=\frac{E_D}{2},
$$
$$
\omega=\frac z2+\alpha(3\alpha+2\beta-\tfrac16).
\tag{2}
$$
本篇先在这两条原源的商中书写；回填(2)用有限差商，不删除原厚度。

## 2. 两个真 D 来源的线性 z 组合

一般 u0 的原量在(1)中精确化为
$$
Q=\frac z2+\frac{3\alpha^2}{2}+\alpha\beta,\qquad
\kappa=-6z,\qquad
\Delta=6z\alpha+3z\beta^2+9z^2.
\tag{3}
$$
因此
$$
\begin{aligned}
d\Delta-4nQ\kappa
&=-3z\alpha-\frac32z\beta^2-\frac92z^2+36zQ\\
&=\frac{3z}{2}
(36\alpha^2+24\alpha\beta-2\alpha-\beta^2+9z).
\end{aligned}
$$
旧完整源同时给
$$
d\Delta-4nQ\kappa
=\frac{8n}{R}(N_D-dP_D)=6N_D+3P_D.
$$
故有准确原恒等式
$$
\boxed{
Z:=36\alpha^2+24\alpha\beta-2\alpha-\beta^2+9z
=\frac{4N_D+2P_D}{z}.}
\tag{4}
$$
这里只除旧原单位 z，不除任何新头。

定义唯一恢复值
$$
\boxed{z_0=
\frac{\beta^2+2\alpha-36\alpha^2-24\alpha\beta}{9}.}
\tag{5}
$$
原全部误差是
$$
\boxed{z-z_0=\frac{4N_D+2P_D}{9z}.}
\tag{6}
$$
(4)的系数9为真常数，故(5)保整个 c0，未只取泛参数图。

## 3. 同一个原 PD 的首一四次

原 PD 在(1)中为
$$
\boxed{
P_2:=2z^2+z(\alpha-2\beta^2+\beta)+\alpha^2(\alpha+\beta)
=\frac43P_D.}
\tag{7}
$$
证明是把旧
$$
-4P_D/R=-2nz^2+
z(3d\alpha+3\beta^2-\tfrac32\beta)
+d\alpha^2(2n\alpha+3\beta)
$$
逐项代入(1)：右边为 $-\frac32P_2$，左边为 $-2P_D$。

置
$$
\boxed{
q_\alpha(\alpha,\beta)=\frac1{32}
\left[2z_0^2+z_0(\alpha-2\beta^2+\beta)
+\alpha^2(\alpha+\beta)\right].}
\tag{8}
$$
因为 $z_0=-4\alpha^2+(2/9-8\beta/3)\alpha+\beta^2/9$，式(8)的 alpha4 头为 $2\cdot16/32=1$。其余项均在 QQ[beta,alpha]，没有参数分母。

为把恢复前的普通原来源写全，令
$$
L_z=2(z+z_0)+\alpha-2\beta^2+\beta.
$$
则准确有限差商给
$$
\boxed{
q_\alpha=\frac{P_D}{24}
-\frac{L_z}{32}(z-z_0)
=\left(\frac1{24}-\frac{L_z}{144z}\right)P_D
-\frac{L_z}{72z}N_D.}
\tag{9}
$$
(9)只先在 Nw=ED=0 商中写出；其余误差依(2)返回。当完整四点模型已经使用 z0 时，真原 PD 满足更短的
$$
q_\alpha=P_D/24.
$$
后继程序若使用此短式，须从同一真实算子形成 PD 后再实际乘回。

## 4. 第三条完整 mean 的首一 b 二次

在(1)中，来源论文的三条 mean 保完整原组合
$$
\mathcal M_0=E_0+\frac32E_D,\quad
\mathcal M_1=\frac{E_v}{2},\quad
\mathcal M_2=\frac{E_w}{2}+\frac{3zE_D}{4}.
\tag{10}
$$
尚未代 J 时，它们分别精确为
$$
\mathcal M_0=
72J^2-48bJ-\frac{4z}{3}-6\alpha^2-4\alpha\beta,
$$
$$
\begin{aligned}
\mathcal M_1={}&12J^2-6bJ+(\beta/2-z)b-J/2-\alpha/12\\
&+\frac{\alpha(\alpha+\beta)}2
+z(\beta/2-\tfrac1{12}),
\end{aligned}
$$
$$
\boxed{\frac{\mathcal M_2}{z}
=-6b^2-b+4J-\alpha+\frac{\beta^2-\beta}{2}-z.}
\tag{11}
$$
这些是完整三个 mean，特别最后一式没有丢掉第四点或 h2 型项。

用(2)恢复 J 后，在 ED=0 商中，
$$
\boxed{
\frac{\mathcal M_2}{z}
=-6b^2+(4\beta-1)b+z+12\alpha^2+8\alpha\beta
-\frac{5\alpha}{3}+\frac{\beta^2-\beta}{2}.}
\tag{12}
$$
现在才按(5)恢复 z，并令
$$
\boxed{
q_b=b^2-\frac{4\beta-1}{6}b
-\frac16\left[z_0+12\alpha^2+8\alpha\beta
-\frac{5\alpha}{3}+\frac{\beta^2-\beta}{2}\right].}
\tag{13}
$$
因此
$$
\boxed{q_b=-\frac{E_w}{12z_0}}
\tag{14}
$$
在完整恢复后的原模型中成立。它是真首一 b2，系数也只有数值有理分母。可直接写成
$$
q_b=b^2-\frac{4\beta-1}{6}b
-\frac43\alpha^2-\frac89\alpha\beta+
\frac{13}{54}\alpha-\frac{11}{108}\beta^2+\frac{\beta}{12}.
\tag{15}
$$
(13)与(15)的各项逐一相同。

恢复前，在 Nw=ED=0 商中，(12)对 z 的系数为1，所以完整普通误差为
$$
\boxed{
q_b=-\frac{E_w}{12z}+\frac{z-z_0}{6}
=-\frac{E_w}{12z}+\frac{4N_D+2P_D}{54z}.}
\tag{16}
$$
若回到尚未恢复 ED 的原环，J 的有限差商和(10)共同带回原 ED；不能把(16)直接当成无 ED 误差的全环等式。Nw和c的误差也同样保留。

## 5. 全部八维代数，没有参数根选择

(8)、(13)给出整个
$$
\boxed{\mathcal A=
\mathbb Q[\beta,\alpha,b]/(q_\alpha,q_b).}
\tag{17}
$$
其基为
$$
1,\alpha,\alpha^2,\alpha^3,\ b,\alpha b,\alpha^2b,\alpha^3b.
$$
因为两个定义头均为常数1，(17)是 QQ[beta] 上秩8的自由模。先首一除 b2，再首一除 alpha4，保全部商与余式即可取得真正 ordinary 表示。

任何 beta 值都不使这两个头消失。没有只取某个四次根、二次根或平方自由商，也没有倒它们的判别式或共轭 norm。alpha=0、beta=0与其他零纤维都在这个代数里保留；先前某些子面已闭不作为跳过它们的算法理由。

原恢复中的 z0 仍必须作为旧 z 的真单位，而不是忽略其零点；后继可将实际 z0 支持与所有原物理单位保留为字面正幂目标。

## 6. 完整原四点模型与十二来源

在这里使用固定(1)、z0及
$$
\omega_0=\alpha^2+\frac23\alpha\beta+\frac{\beta^2-\alpha}{18},
\qquad J=\beta b+\omega_0.
\tag{18}
$$
(18)由(2)、(5)直接得到。原三点代数仍是
$$
v^2=v+e,\quad ve=z_0-3z_0v,\quad
e^2=-z_0+z_0v-3z_0e,
$$
$$
\tau1=3/2,\quad\tau v=1/2,\quad\tau e=0.
$$
原矩阵保持一般 u0 的真实形式
$$
A=\begin{pmatrix}
a-b&a+b-2J&-z_0Ra\\
2nb-2da&-a-b+4nJ&-RJ\\
J/z_0-d&a+J/z_0&2b-4nJ
\end{pmatrix},
$$
$$
D_{\rm full}=
\begin{pmatrix}
A&d(\alpha,\beta,1)^{\mathsf T}\\
\mu&(\alpha+\beta)/2&-z_0R/2&0
\end{pmatrix}.
$$
其原行是 $(1,v,e)AH^{-1}(1,w,e(w))^{\mathsf T}$ 加实际第四点值
$T(v)=\alpha+\beta v+e(v)$。必须用同一个完整原 N/P/mean 字典形成全部
$$
\boxed{
N_w^0,E_D,P_D,N_D,E_0,E_v,E_w,\
N_0,N_v-N_e,\
P_0-2z_0N_v,\
P_v-2(1-3z_0)N_v,\
P_e-2N_v.}
\tag{19}
$$
同 m 关系 $N_v=-4m^3$ 完整保留，不能独立取根。

已恢复的 Z=0 只表示 $N_D=-P_D/2$，并没有使两个节点分别为零；二者仍保原标签。两个首一方程分别以(9)、(14)返回(19)，其原分母只有数值常数及已付 z0。

物理支持还可使用原 m、全部 K4 边和邻值差给出的
$N_v,\det A,\det M_T,\mathcal D_v$ 的实际约分分子。它们的原分母先付，再取分子；不把定义方程的 norm 当成这些付款。

后继若取全部十二来源乘全部八基，就有固定96列。任何固定 S8 目标都必须先完整形成全部原来源、分母、首一商和96 ordinary 返回；不能只看余式或只挑必要 quartic 的一根。本篇不执行这个后继目标。

## 7. 结论边界

新增的是整个一般 u0/c0 的真实 Z 一次恢复，以及同一个常数头四次乘二次八维原代数。与旧 beta0/c0 排除相比，它保留任意 beta 和全部相关厚度。

整个 c0 的原联合条件尚未由本篇排空。一般 u0、h0、原三邻完整图及普通不变子空间问题均仍须按各自已付范围继续；本文没有数学执行、试算或重放旧目标。
