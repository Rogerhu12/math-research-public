# unit211 光滑 (1,4) 型：固定 K 的活动四次矩阵、完整 pencil 核及二重位置原回填

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**纯证明；没有数学程序执行。** 本篇以真实活动四次 $g=a_A^2a_Ba_C$ 为输入，给一个固定 $K$ 的 $4\times5$ 线性矩阵。它的核准确恢复原四次 pencil，五个最大子式是显示定义的低次位置条件。全部三阶子式开覆盖、实际无基点条件、原活动标记和无限远都保留。

它与此前四重 ruling 唯一首算使用的固定 $r$ 矩阵有普通对称互易关系，但输入方向不同。本篇没有重算该矩阵、判别式、K16 目标或任何冻结尾。

## 1. 去重与原四列来源

已完整只读核对：

- [光滑 (1,4) 型排双活动参数 0 与无穷远](R150-appendix-unit211-smooth-one-four-type-excludes-zero-infinity-double-activity.md)，当前发表 blob cd382a24b78a82a0731541b319d63b3f24e4acd8：其内容是原 value/first-jet 的精确三次 gcd 与真实 Segre 两截面的 gcd 障碍；
- [原单位锥顶的 quadric 面与三半权 ruling](R150-appendix-unit211-one-four-unit-vertex-quadric-face-and-original-half-weight-ruling-cover.md)，当前发表 blob c79d4ba871ba3cc08b22f612dd02215a001ca58b：其内容是完整长度四限制、原半权覆盖及外部单位值根的平方厚度。

二者给本篇使用的真实 Segre 空间与原节点/germ 来源，没有给本篇以 $g$ 为输入的五个最大子式或完整核回返。

令
$$
g=\sum_{i=0}^4g_iX^iY^{4-i}=a_A^2a_Ba_C.
\tag{1}
$$
所有原活动标记、尺度、位置差及其单位条件仍保留。特别，不能用一个裸四次判别式为零来替代 (1)，因为那会引入未经分类的其它重数。

真实四截面空间为
$$
W_q=\operatorname{span}\{k_A,\ k'_A+\beta_Ak_A,\ k_B,\ k_C\}.
\tag{2}
$$
原第一 germ 的 derivative 尺度为单位；value 加项 $\beta_Ak_A$ 不删除。由固定 $K$ 的评价配对及普通 confluent 除法，
$$
\boxed{
\operatorname{Ann}(W_q)
=K^{-1}\operatorname{coef}\bigl(gH^0(\mathcal O(1))\bigr).
}
\tag{3}
$$
这也是[第二原中心与三阶接触位置模型](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，原 blob c43abc1d8415df4ab1ca01ef0589f3000767de85，式 (4) 的完整原来源。

## 2. 固定 K 与全部线性系数

系数顺序取 $Y^5,XY^4,\ldots,X^5$。固定原核为
$$
K=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{4}
$$
若 $Kn=f$，其常数 inverse 可以不作任何新的运算而按既刊原式定义：
$$
\begin{aligned}
n_3&=(f_0-f_1)/32,&n_2&=f_4/5+f_5,\\
n_1&=-(f_3+4n_2+8n_3)/32,&n_0&=-f_5-n_1,\\
n_4&=(f_2-54n_2+4n_3)/5,&n_5&=5n_4-f_0.
\end{aligned}
\tag{5}
$$
令
$$
u_g=K^{-1}\operatorname{coef}(Yg),\qquad
v_g=K^{-1}\operatorname{coef}(Xg).
\tag{6}
$$
为完整固定本篇模型，将 (5) 的两次线性代入列出：
$$
\begin{aligned}
u_0&=g_3/32+g_4/40+(g_0-g_1)/128,\\
u_1&=-g_3/32-g_4/40-(g_0-g_1)/128,\\
u_2&=g_4/5,\qquad u_3=(g_0-g_1)/32,\\
u_4&=g_2/5-54g_4/25+(g_0-g_1)/40,\\
u_5&=g_2-54g_4/5-7g_0/8-g_1/8,
\end{aligned}
\tag{7}
$$
$$
\begin{aligned}
v_0&=g_2/32+g_3/40-7g_4/8-g_0/128,\\
v_1&=-g_2/32-g_3/40-g_4/8+g_0/128,\\
v_2&=g_3/5+g_4,\qquad v_3=-g_0/32,\\
v_4&=g_1/5-54g_3/25-54g_4/5-g_0/40,\\
v_5&=g_1-54g_3/5-54g_4-g_0/8.
\end{aligned}
\tag{8}
$$
所有分母是非零有理常数，不含未知位置头。$g_4=0$ 或其它系数为零均未删除。

## 3. 新矩阵的准确含义

定义
$$
\boxed{
R_g=
\begin{pmatrix}
u_0&u_1&u_2&u_3&u_4\\
u_1&u_2&u_3&u_4&u_5\\
v_0&v_1&v_2&v_3&v_4\\
v_1&v_2&v_3&v_4&v_5
\end{pmatrix}.
}
\tag{9}
$$
若 $F$ 是任意二元四次，其升幂系数列为 $\mathbf f$，则字面上
$$
R_g\mathbf f=
\begin{pmatrix}
u_g(YF)\\u_g(XF)\\v_g(YF)\\v_g(XF)
\end{pmatrix}.
$$
所以由 (3)，有全模等式
$$
\boxed{
\ker R_g
=\{F\in H^0(\mathcal O(4)): XF,YF\in W_q\}.
}
\tag{10}
$$
这不是自由 Gram 的必要矩阵；每个 entry 和每行来源都由原 $K$ 与同一 $g$ 固定。

定义五个最大子式
$$
\mathfrak d_j(g)=(-1)^j\det(R_g)_{\widehat j},
\qquad 0\le j\le4.
\tag{11}
$$
它们是齐次四次表达式；本篇不计算它们的展开或因式，也不预报个别表达式非零。后续任何首项为零都保在 (9) 中。

## 4. 真 (1,4) 图上的核恰为原两元 pencil

原光滑 $(1,4)$ 类型准确给
$$
W_q=\operatorname{span}\{XF,YF,XG,YG\},
\qquad
\deg F=\deg G=4,
\tag{12}
$$
其中 $F,G$ 无共同根，四列为实际 $W_q$ 的基。故 $F,G\in\ker R_g$。

现在纯普通证明不存在额外核。取 $T\in\ker R_g$，由 (12) 唯一写成
$$
XT=(aX+bY)F+(cX+dY)G,
$$
$$
YT=(eX+fY)F+(hX+iY)G.
\tag{13}
$$
相乘消去 $XYT$ 得
$$
[-eX^2+(a-f)XY+bY^2]F
+[-hX^2+(c-i)XY+dY^2]G=0.
\tag{14}
$$
在任一几何纤维，$F,G$ 互素且次数四，而前面的两式次数至多二，因此两式都零。故
$$
e=h=b=d=0,\qquad f=a,\quad i=c,\qquad T=aF+cG.
\tag{15}
$$

这一结论保完整厚度。具体地，七维系数空间内的六列
$$
X^2F,\ XYF,\ Y^2F,\ X^2G,\ XYG,\ Y^2G
$$
在每个原无基点几何纤维秩六，其六阶子式共同生成单位理想。各子式图的伴随左逆普通返回 (14) 的两个二次系数为零，再以单位理想合成。没有仅由纤维支集零就删去一个未知 nilpotent 余项。

因此
$$
\boxed{\ker R_g=\operatorname{span}\{F,G\}.}
\tag{16}
$$
特别，在完整原 $(1,4)$ atlas 中，
$$
\boxed{
\mathfrak d_0=\cdots=\mathfrak d_4=0,\qquad I_3(R_g)=(1).
}
\tag{17}
$$
最大子式为零也可直接由实际两元核这个 direct summand 得到；它不是只在 reduced 参数点上成立。三阶子式为单位理想表示常秩三，不表示其中某个预选子式已经是全局单位。

本篇没有据此断言 (11) 的全射影零集具有预期维数、某个次数或不可约性。那些是另外的问题。

## 5. 全部四十个三阶图上的普通 Cramer 恢复

四行选五列中的三行、三列，共有四十个三阶子式。取任一个单位子式，按实际行列置换写
$$
R_g=
\begin{pmatrix}
A&B\\
C&D
\end{pmatrix},
\quad
A:3\times3,\ B:3\times2,\ C:1\times3,\ D:1\times2,
\quad \Delta=\det A.
\tag{18}
$$
只在此 $\Delta$ 单位图，两个核列可直接定义为
$$
\mathbf f_1=
\binom{-A^{-1}B_1}{1\ \ 0},\qquad
\mathbf f_2=
\binom{-A^{-1}B_2}{0\ \ 1}.
\tag{19}
$$
为保普通分子，等价使用
$$
\widetilde{\mathbf f}_j=
\binom{-\operatorname{adj}(A)B_j}{\Delta e_j}.
\tag{20}
$$
(11) 的两个带边最大子式正是
$$
\Delta D_j-C\operatorname{adj}(A)B_j,\qquad j=1,2
$$
的置换符号倍。因此
$$
R_g\widetilde{\mathbf f}_j=0
\tag{21}
$$
的前三区块是伴随字面恒等式，最后一行是真正最大子式的普通返回。

反向，任何核向量的前三坐标由后三坐标及 $A$ 唯一恢复，故 (19) 是整个核的两元基，保全部环上厚度。对真实原 $F,G$，两者在 (19) 中的坐标组成一个可逆 $2\times2$ 矩阵；这只改变同一原 pencil 的基。

这里不取新的 norm inverse，也不按某个代数根选择一个核向量。四十个图作为完整开覆盖保留。

## 6. 反向确为实际 (1,4)，而非只有一个必要行列式

从真实活动参数 (1)–(3) 出发，若施加全部 (11) 并位于 $I_3(R_g)$ 的单位图，则 (19) 给整个两元 quartic 核。还必须保留该 pencil 的无基点条件；它不能由五个最大子式自动推出。

在无基点图，$F,G$ 无共同根。四列 $XF,YF,XG,YG$ 均由 (10) 落在实际 $W_q$，且在每个几何纤维线性独立：一个关系
$l_1F+l_2G=0$ 的两个系数只有一次，低于 $F,G$ 的次数四，故全零。相应四阶子式单位覆盖给整模的同一结论。于是四列就是 (2) 的另一个可逆基。

该基的 Segre 恒等式
$$
(XF)(YG)-(YF)(XG)=0
$$
给一个光滑 split quadric；原参数映射是
$$
[X:Y]\longmapsto ([X:Y],[F:G]).
$$
第一因子恒等、第二因子次数四，所以这是实际光滑 $(1,4)$ 曲线。没有额外自由 Gram，也没有任意替换原 first germ。

因而 (17)、完整三阶图和实际 pencil 无基点条件给出此类型的准确原 atlas。若最大子式全零但三阶子式也降秩，或得到的核有基点，本篇保留这些边界，不将它们自动认作当前类型。

## 7. 与既成四重 M(r) 的对称互易

定义固定对称双线性配对
$$
\mathcal B_K(f,h)=\operatorname{coef}(f)^{\mathsf T}
K^{-1}\operatorname{coef}(h)
$$
于二元五次。对任意两个四次 $g,G$，(9) 给
$$
R_g\mathbf G=
\begin{pmatrix}
\mathcal B_K(Yg,YG)\\
\mathcal B_K(Yg,XG)\\
\mathcal B_K(Xg,YG)\\
\mathcal B_K(Xg,XG)
\end{pmatrix}.
$$
因此精确有
$$
\boxed{
R_g\mathbf G=\mathsf P R_G\mathbf g,\qquad
\mathsf P=
\begin{pmatrix}
1&0&0&0\\
0&0&1&0\\
0&1&0&0\\
0&0&0&1
\end{pmatrix}.
}
\tag{22}
$$
只有中间两行交换，符号不另改变。

[精确四重原图已成排除](R150-appendix-unit211-one-four-entire-exact-quadruple-ruling-fixed-K-original-exclusion.md) §5 的固定 $r$ 矩阵，原 blob 2b2b3ed61f44dc66b8dd5625e1f71b23d463a618，准确是
$$
M(r)=R_{(X-rY)^4}.
\tag{23}
$$
故当时的 $M(r)g=0$ 与本篇 $R_g(X-rY)^4=0$ 通过 (22) 普通互易。

这不把两个对象的目标混同。旧首次固定四重 $R$，以其 cofactor 和实际活动判别式建立 K16 目标；该目标已经完成且不重跑。本篇固定一般实际 $g$，恢复其全部两元 pencil，不施四重根，也不执行旧 Cramer、判别或三十二列。

## 8. 接同一个 e2 的固定位置式

在精确二重层，原 kernel 中有
$$
G=a_R^2H,\qquad H(R)\text{ 为单位},
$$
并保整个余二次 $H$。这就是 (9) 对同一个 $G$ 的字面核条件；不选 $H$ 的一个根。

前篇给固定 $n=K^{-1}(f_4a_Z)$ 的
$$
C_n=\upsilon a_RH,\qquad C_n(R)=h(Z,R)=0
$$
及两个 marked 导数单位。再保第二原中心 $\nu$，完整 $P/N$ 给
$$
\mathfrak Q_R=0,\qquad
\mathfrak K_R=0,\qquad
\mathfrak J_R=0
$$
和位置恢复的 $F_{\rm can}$。这些式必须施在本篇同一个实际 $R_g$ 核上，不能在另一个活动四次或另一个选择的残余根上分别求解后拼接。

相位已经由同一点的位置普通恢复；$F_{\rm can},G$ 经 (19) 的实际两元基回到原四列，所有尺度与 germ 的运输有可逆矩阵。随后完整原低阶 $P/N$ 系数、活动节点 mean 及原权重仍须保留，不能把本篇几何矩阵当成全部物理的充分条件。

## 9. 全部边界与准确已成范围

$g$ 在 (1) 中始终是齐次四次；不假设 $g_4$、某个 activity 参数或某个 cofactor 非零。换原参数坐标时，固定 $K$、五次系数配对和所有截面同时作可逆运输，(9) 的核解释与最大子式条件不变。因此活动点或 marked 点在旧坐标为无穷远均包含。

三阶子式开覆盖保护所有非约化厚度；它只在实际 $(1,4)$ atlas 上使用，不将不同 quadric 类型之间的非平坦特化自动拆成互不相交的环。原 $g=a_A^2a_Ba_C$ 的实际标记继续保留，不能以判别式支集代替。

本篇给出了新的完整低次原框架：固定线性 $4\times5$ 矩阵、五个齐次四次最大子式、四十图普通核恢复、真实无基点反向，以及与同一 e2 位置/相位来源的准确连接。尚未计算或排空这些一般位置条件；没有开始数学执行，没有将它们改写成任何旧失败目标的补轮。
