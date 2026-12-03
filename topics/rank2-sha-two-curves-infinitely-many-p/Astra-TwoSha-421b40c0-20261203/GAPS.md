# 剩余缺口与路线判断

令 $D_{d,p}=V_p\Sha(E_d/\mathbb Q)$，$d=137,219$，始终取通常Kummer局部条件。有限层Selmer有限使 $D_{d,p}=0$ 等价于整个p主部有限。

## 完成标准

须证明：对每个有限素数集S，存在p不在S使 $\min(\dim D_{137,p},\dim D_{219,p})=0$。无须正密度、两个群同时有限或首位单位；之后抽屉原理固定一条曲线。

## 路线位置

1. 共同完整高斯读数在惰p可把两个原有理坐标的赋值之最小值写为单个读数的赋值；补Euler根减一的范数为16、80、116，充分大惰素无损失。母题已给E137原全深比较，#17在c80fb57f7d2b69bcb598e99595c49a762466a7ed已发表E219对应比较。两端局部接口俱备；仍须证明无穷p上某B的共同读数赋值小于4B。#16负责这一固定级数与Cartier方向。
2. R1补E219固定权四中央值及横向导数非零。#17在1ecbd4f50910fb11fa35e72883bd9c035053bb3e给四个移动中央值的余有限特征零非消失。非零代数值仍可能同时被研究p的高次幂整除；固定权、相邻惯性类型和原目标权必须区分。
3. 在Q(i,√137,√219)中，原四维点空间的所有p位对数像只有两维。全局idele特征在该点空间上的高度皆为同一圆分高度数乘，混合项零；严格通常Selmer模去已知点核仍是各D。指定Kato类非零或整个Selmer维数上界尚缺。假定Sha有限后的高度公式不能反向使用。
4. 完整p^n除点合成域L_n有类群商给
$$v_ph(L_n)\ge4n+2\log_p(|\Sha_{137}[p^n]|\,|\Sha_{219}[p^n]|).$$
本会话R2准备发表精确所有不变因子的商；#16另给CM字符分量全深度长度比较，现覆盖普通和超奇异。二者不应重复认领。秩零伴随曲线对应另外两个中央符号，通常对偶保持符号，不给目标分量的联合上界。

这些结果减少局部比较和混合抵消的不确定性，没有产生满足完成标准的无穷集合。

## 当前主攻：原整属类的无限素支持

母题 R1082-one-integral-order-for-all-primes-of-the-original-elliptic-derivative 与 R1082-partial-integral-order-bounds-the-usual-sha-exponent 给独立于研究p的
$$\alpha_q=Y_q\bmod(\sigma-1)\ker N,\qquad \operatorname{ord}\alpha_q\mid q+1.$$
这里D=Q(√−959)，H及H_q是指定环类域，X=X0(32)，Y_q=2(1−c)Σγ(a)x_{a,q}。固定例外外的每个p整除ord alpha_q，都给E137的整个通常p主部有限。因而只需这些阶的素因子之并无穷。

对任意有限S，可固定一个允许的q0并加同余条件，保持各s在q+1中的赋值等于v_s(q0+1)。该级数中S部分恒为M_S。只须证明其中某q有M_S alpha_q非零。尚未证明这个指定整商的非消失。

原类在辅助q的整个局部整商为零：范数零形式群上sigma−1可逆，唯一形式解还满足原反射。加深q进展开不能补全局点格非整除。另一个母题Gaussian变化角色的Heegner点构造在Q(√−7)上，不同于此D=−959整商，不能把非挠直接搬过来。

## 外部和协调限制

[#14](https://github.com/Rogerhu12/math-research-public/issues/14)、[#16](https://github.com/Rogerhu12/math-research-public/issues/16)、[#17](https://github.com/Rogerhu12/math-research-public/issues/17)继续互通实际提交。#16共同级数的指定系数尚无横向非消失；仅惰有理素数的单个系数消失，不能直接套用在数域几乎所有素理想上要求整条p曲率消失的定理：惰素在Q(i)中是次数2的素理想，素理想Dirichlet密度为零。

Burungale–Disegni固定p变反圆分特征；Tanaka arXiv:2611.39345 Thm1.1固定p与ell，变Z_ell特征；均没有给原固定扭曲的水平非消失。Kezuka–Zagier的Sha余秩对p独立列为猜想；已知2主部为零不能排除所有大奇素数上两个D同时二维。

专职全局代理保持本清单；目前主无限性命题没有缩短成已知定理，不将新的等价判据计作达标。
