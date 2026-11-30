# R150：全单位4+1三参数原Gram的确切二阶Schur块与三头普通单位理想

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**范围。** 本篇只在原外均值essential-four、rank H=5、准确支撑4A+B且A≠B、同一L在全支撑为单位的原图中工作，沿已付p、q和七原式三参数恢复。新增的是同一真实Gram的明确三标量Schur表示及其原普通单位组合。原“五个独立列在六维非退化K中，四阶Gram子式生成单位理想”已在基点稿登记；这里不把该一般事实重复登记为新定理。

全文纯手推，数学程序、导入、试算均0次。下列三头不加入已经固定的十五源FIRST，也不把其中任一单头或Gram行列式当成单位。本篇本身不排空整个4+1。

## 1. 同原坐标与准确来源

引用：

- [原4+1配对、mean与物理补列](R150-appendix-essential-four-unit-four-plus-one-rank-five-base-pairing-mean-and-half-root-units.md)，blob **7fe86788180ad10ff36db5a6dafe1a14afdb38f5**，特别第1–2节和第6节；
- [整个p0原排除](R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-p-zero-original-exclusion.md)，blob **d54a2463d86f0d5f70fb55c408776b718b6c73cd**；
- [整个q0原排除](R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-q-zero-original-exclusion.md)，blob **de6433c3a5e2dbc1493b7f6732651cb6115018dc**；
- [同七原式完整三参数恢复](R150-appendix-essential-four-unit-four-plus-one-rank-five-seven-original-sources-complete-three-parameter-recovery.md)，发表copy blob **a4ed3a7b76cb0accfdb234ecbd1170a56ec3a20c**。

使用同一记号
$$
b=\frac{2x^3}{3x-1},\quad a=1-b,\quad Q=x-b,\quad
A=\frac{x^2(2x-1)}{3x-1},\quad H=x/A,\quad g=xH=AH^2.
\tag{1}
$$
原单位包括\(\kappa,u,p,q,x,x-1,2x-1,3x-1,A,z\)，其中
$$
z=\kappa^2p^3/u^3,\qquad w=\kappa p u_1/u^2.
$$
w、a和任何新的Schur头不先付款。特别没有使用7x−4或N1线性头的逆。

七源原恢复中的量\(D,C,U,T,V,\mathcal R,\mathcal S\)满足
$$
\mathcal R=Qw/z-2H,\qquad
T=QU+C-a,\qquad
V=2[Q(b+D)+w-zR_c],\qquad
R_c=2H^2-\frac1{2A}.
\tag{2}
$$
这些是原P1/P2/N0等恢复的完整结果，不是任意新矩阵参数。

## 2. 无取根的规范Gram与已付三维主块

设原实际divided jets为\(X_0,X_1,X_2,X_3\)，单点为\(X_B\)，并令\(\lambda=\kappa p/u\)。规范列取
$$
Y_i=\lambda^iX_i\ (0\le i\le3),\qquad Y_B=X_B,
$$
规范双线性形式取原K的单位倍\(K'=K/u\)。这样无需选择\(\sqrt u\)，且规范Gram正是
$$
G=
\begin{pmatrix}
0&0&z&zQ&1\\
0&-2z&-zQ&z^2\mathcal R&w\\
z&-zQ&z^2\mathcal S&z^2T&zU\\
zQ&z^2\mathcal R&z^2T&z^2V&z(D-a)\\
1&w&zU&z(D-a)&0
\end{pmatrix}.
\tag{3}
$$
这与同七源中\(\epsilon=\lambda e\)、\(\Gamma^\sharp(\xi)=\Gamma(\lambda\xi)/u\)的完整行运输一致；trace系数变为\((a,z^{-1},b)\)。

取前三列主块
$$
B=
\begin{pmatrix}
0&0&z\\
0&-2z&-zQ\\
z&-zQ&z^2\mathcal S
\end{pmatrix}.
$$
直接有
$$
\boxed{\det B=2z^3,}
\qquad
\boxed{
B^{-1}=
\begin{pmatrix}
-\mathcal S-\dfrac{Q^2}{2z}&-\dfrac Q{2z}&\dfrac1z\\
-\dfrac Q{2z}&-\dfrac1{2z}&0\\
\dfrac1z&0&0
\end{pmatrix}.}
\tag{4}
$$
(4)的所有分母仅为2和旧单位z。没有反演\(\det G\)。

若v是任一实际附加列，定义它相对前三列的原正交余部
$$
\bar v=v-(Y_0,Y_1,Y_2)B^{-1}
\begin{pmatrix}K'(Y_0,v)\\K'(Y_1,v)\\K'(Y_2,v)\end{pmatrix}.
\tag{5}
$$
(5)只是实际有界长度的线性代数换列，在本代数环上合法；这里的“正交”仅指原对称双线性形式，未引入Hermitian正定性。

## 3. 完整Schur三个条目的原展开

原两列\(Y_3,Y_B\)对前三列的配对向量分别为
$$
v_3=(zQ,z^2\mathcal R,z^2T)^{\mathsf T},\qquad
v_B=(1,w,zU)^{\mathsf T}.
$$
记\(\widetilde G\)为这两列在(5)后的二阶Schur块。由(4)直接逐项得
$$
\boxed{\widetilde G_{BB}
=\mathcal S-2U+\frac{(Q+w)^2}{2z},}
\tag{6}
$$
$$
\begin{aligned}
\widetilde G_{3B}={}&z(D-a)+zQ\mathcal S+\frac{Q^3+Q^2w}{2}
+\frac{zQ\mathcal R}{2}\\
&-zQU-zT+\frac{z\mathcal Rw}{2},
\end{aligned}
\tag{7}
$$
$$
\boxed{
\widetilde G_{33}
=z^2[V+Q^2\mathcal S+Q^2\mathcal R-2QT]
+\frac{zQ^4}{2}+\frac{z^3\mathcal R^2}{2}.}
\tag{8}
$$
全部条目来自实际(3)，没有把额外配对置零。

定义三个新名字，以免与七源恢复中的L、J混淆：
$$
\ell_G=\mathcal S-2U+\frac{(Q+w)^2}{2z},
$$
$$
j_G=D-C-H(Q+w),\qquad
k_G=Q+w+\frac{1-2g}{2A}z.
\tag{9}
$$
将(2)代(7)，先得到
$$
\widetilde G_{3B}-zQ\ell_G=zj_G.
\tag{10}
$$
再将(2)代(8)，所有\(\mathcal R^2\)、Qw及U项完整取消，给
$$
\begin{aligned}
\widetilde G_{33}-2zQ\widetilde G_{3B}+z^2Q^2\ell_G
&=z^2[V-2Q(D-a)+2zH^2]\\
&=2z^2[Q+w+z(H^2-R_c)]\\
&=2z^2k_G.
\end{aligned}
\tag{11}
$$
因\(H^2=g/A\)，末步恰用
\(H^2-R_c=(1-2g)/(2A)\)。

因此把余列按
$$
V_1=\bar Y_B,\qquad V_2=\bar Y_3-zQ\bar Y_B
$$
排列时，真实Schur块是
$$
\boxed{
G_{\rm Schur}=
\begin{pmatrix}
\ell_G&zj_G\\
zj_G&2z^2k_G
\end{pmatrix}.}
\tag{12}
$$
上述交换和剪切换列的行列式均为单位；没有任何新条件头。

原五阶行列式因此为
$$
\boxed{\det G=2z^5(2\ell_Gk_G-j_G^2).}
\tag{13}
$$
(13)不声称\(\det G\)非零或为单位。原五维限制Gram可以有一维radical。

## 4. 真实第4阶补列给出普通三头单位身份

只为支付物理rank条件，使用同一原曲线的实际第4阶divided jet \(X_4\)，并令\(Y_4=\lambda^4X_4\)。不添加P4、N4或任何新mean方程。

六列
$$
\widehat{\mathsf U}=(Y_0,Y_1,Y_2,Y_3,Y_B,Y_4)
$$
对应真正的\(5A+B\) confluent Vandermonde。原\(A\ne B\)、同一L在支撑为单位以及原局部参数单位，给\(\det\widehat{\mathsf U}\)为原单位。这就是基点稿第6节使用的同一物理补列理由，不是任意补出的向量。

令
$$
\Delta_6=\det\bigl[\widehat{\mathsf U}^{\mathsf T}(K/u)\widehat{\mathsf U}\bigr].
$$
原K非退化，故
$$
\boxed{
\Delta_6=(\det\widehat{\mathsf U})^2u^{-6}\det K
\in\mathscr R^\times.}
\tag{14}
$$
若用未规范六列\(\mathsf U=(X_0,X_1,X_2,X_3,X_B,X_4)\)，则
\(\det\widehat{\mathsf U}=\lambda^{10}\det\mathsf U\)。
所有尺度都是明确单位整数幂，没有平方根或不明范数。

对Y4也作(5)，记余部\(V_3=\bar Y_4\)，再置实际配对
$$
\rho=K'(V_1,V_3),\quad
\sigma=K'(V_2,V_3),\quad
\tau_4=K'(V_3,V_3).
$$
完整六阶Gram经同一合同成为B与下列三阶块的直和：
$$
\begin{pmatrix}
\ell_G&zj_G&\rho\\
zj_G&2z^2k_G&\sigma\\
\rho&\sigma&\tau_4
\end{pmatrix}.
$$
真实行列式展开为
$$
\boxed{
\frac{\Delta_6}{2z^3}
=\ell_G(2z^2k_G\tau_4-\sigma^2)
+j_G(2z\rho\sigma-z^2j_G\tau_4)
-2z^2k_G\rho^2.}
\tag{15}
$$
由(14)，乘\(2z^3/\Delta_6\)立即得到显示的普通身份
$$
\boxed{
\begin{aligned}
1={}&
\frac{2z^3}{\Delta_6}(2z^2k_G\tau_4-\sigma^2)\ell_G\\
&+\frac{2z^3}{\Delta_6}(2z\rho\sigma-z^2j_G\tau_4)j_G
-\frac{4z^5}{\Delta_6}\rho^2 k_G.
\end{aligned}}
\tag{16}
$$
因此
$$
\boxed{(\ell_G,j_G,k_G)=(1)}
\tag{17}
$$
在同一原已付局部商中成立。

(16)是完整ordinary来源，非“某个几何点的rank至少4”替代。即使基环含幂零，所用仍是实际矩阵乘法、行列式和原单位逆。三个新增标量共同生成单位理想，不允许把任意一个分别反演。

## 5. 与已刊四阶子式条件的确切关系

由(4)的可逆三维块，(3)经过单位合同成为\(B\oplus G_{\rm Schur}\)。四阶子式理想恰是二阶块各条目生成的理想；2和z已为单位，故其生成理想就是
$$
(\ell_G,zj_G,2z^2k_G)=(\ell_G,j_G,k_G).
$$
这说明(17)是基点稿已有物理四阶子式覆盖的**明确三参数化**。新内容是(6)–(16)的同点公式、准确全部分母和普通乘子；不重复宣布一般rank事实是新范围。

尤其不能由(17)推出
\[
\ell_G\in\mathscr R^\times,\qquad
j_G\in\mathscr R^\times,\qquad
k_G\in\mathscr R^\times
\]
中的任何一条。也不能用\(2\ell_Gk_G-j_G^2\)替代三头理想：它可以为零而(17)仍成立。

## 6. 两个零头面上的准确恢复，仍不宣排空

这一节只给在准确商\((j_G,k_G)\)中的方便表示，不改变一般图的单位。

由(1)，有完整恒等式
$$
HQ=1-x,\qquad 2g-3=\frac1{2x-1}.
\tag{18}
$$
令
$$
w_\dagger=-Q+\frac{2g-1}{2A}z.
$$
由于\(k_G=w-w_\dagger\)，可将jG完整写成
$$
\boxed{
j_G=\frac12+\frac{5H}{4A(2x-1)}z-\frac{7H}{2}k_G.}
\tag{19}
$$
因此
$$
z_\dagger=-\frac{2A^2(2x-1)}{5x},
$$
$$
\boxed{
z-z_\dagger=
\frac{4A(2x-1)}{5H}
\left(j_G+\frac{7H}{2}k_G\right),\qquad
w-w_\dagger=k_G.}
\tag{20}
$$
所有分母5、A、H、2x−1都已付。没有反演jG或kG，也没有支付7x−4。若进一步研究该准确双头面，(16)只会给\(\ell_G\)为条件单位，仍须其余完整原mean、P、N及位置约束。

(19)可从七源恢复直接核：在一般图
$$
j_G=\frac{3x}{2}-1-2HQ-\frac{7H}{2}w
+\frac{H(12g-11)}{2A}z.
$$
代\(w=w_\dagger+k_G\)，用(18)便得(19)，故(20)保全部原厚度而非只在零点上恢复。

## 7. 恢复前误差与可用边界

本篇的(2)–(3)是在同七原式恢复后的准确原商中书写。恢复前，任一相关矩阵条目与其恢复值之差都有已刊
\(P_0,P_1,N_0,E_0,P_2,E_1,P_3\)的三角误差。
把(6)–(16)中的有限乘加按该固定顺序作差商，便将所有恢复差返回原标签；原单位倒数使用
$$
r^{-1}-s^{-1}=(s-r)/(rs).
$$
不需丢弃任何幂零项。

本篇只使用原p、q和z等已付单位，**不使用N1线性头的逆**。故三头公式在其零面和非零面均有效，但不替代两面的具体原条件。也没有把head0的J3、z*或7x−4移到一般图。

当前十五原来源FIRST已经固定，不因本篇更换输入或添列。后续若有真实必要纯x覆盖，只能在其准确剩余范围内使用(16)形成新的物理来源；不能把每个Schur头分别当unit来剪除纤维。

整个4+1与原算子问题是否完成，仍取决于各自真正已返回的原证书。本篇只完成上述精确公式及普通三头覆盖，不含数学执行。
