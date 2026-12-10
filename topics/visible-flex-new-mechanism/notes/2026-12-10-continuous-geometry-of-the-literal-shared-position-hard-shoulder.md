# 对6047883f字面共享位置补全新的连续几何

本项只检查已经保存的单个位置；不重新运行Gauss–Codazzi积分，也不重做[硬区百万分之一三Gram证书](../results/R940-the-refined-angular-primitive-chiral-shoulder-has-a-continuous-one-ppm-gram-certificate-on-every-shared-position-cell.md)。理想Cauchy解的几何与有限Hermite位置的几何属于两个对象，不能混用。完整外帽、全时间族及冻结共同g后的精化仍独立未付。

实际输入仍是run48434208481/art16348082076中成员angular-primitive-single-position-chiral-shoulder.npz，SHA-256 **6047883fbb4a351256aacd25f6f429eca1841bfe4a18a35b98bded1aa2ecc91b**；ZIP为367582aaf2d76b83cdcec8e656464659e3b23b942256852470e80719fa8e9ed4。它的12288个角胞、96个深度胞、字面二进制节点、精确间距2π/12288及(141/500)/96均保持。非零腰控制或非零初行位移二喷会立即拒绝。

## 同一个位置的六喷包络

写X=Γ(u)+(.025+ℓ)e_z+D(ℓ,u)。每个胞的D是原六乘六端点Hermite数据给出的同一个双五次位置。程序将每个完整世界导数D、Dℓ、Du、Dℓℓ、Dℓu、Duu转换到各自的Bernstein基。所有控制系数的最小最大值包住该导数的整个胞。变换矩阵在192-bit有向球中建立，再给双精度两次六项收缩支付系数舍入和64ε绝对乘积界。没有单独插值第二形。

真腰Γ沿用旧证明确的有理转角参数和三角函数；T=Γ′、κ、κ′所需界为|κ|<3.15、|κ′|<141、|T‴|<25000。一个角胞长h。胞中点的T、κT的转法向用有向球计算，整个胞的逐分量余量分别可取3.15h/2及(141+3.15²)h/2。Γ用同一三个真切向节点的二次多项式积分；其T替代误≤25000h³/96，因此全前缀、半胞积分及半周中心修正的累计位置余量≤(5π/2)25000h³/96。再给胞内弧长h/2。这是积分的连续误差界，不把有限Gauss求积的值当精确导数。

最后加入固定e_z与κ转法向，得到每个真实胞上X,U=Xℓ,V=Xu,H00,H01,H11的分量中点与半径。初行零二喷给原柱的C²接合。中间柱用同一完整Γ角胞、z∈[−.025,.025]直接检查，南硬肩由世界反射取得同一界。

## 从六喷的误差到几何不等式

设U0,V0为包络中点，欧氏误差不超过eU,eV。记n0=−U0×V0，法号负来自(ℓ,u)的方向。叉积误差可取

e_n=|U0|eV+|V0|eU+eUeV。

验证e_n<|n0|后，N0=n0/|n0|与真实单位外法向的差≤2e_n/|n0|。两个切向列的矩阵误差≤(eU²+eV²)^(1/2)，故真实第一形的最小特征值至少为[σmin(U0,V0)−(eU²+eV²)^(1/2)]²，前提为方括号严格正。

令b0,ij=N0·H0,ij，e_b,ij=e_H,ij+e_N|H0,ij|。于是

|κ_i|≤[||b0||op+(e_b,00²+2e_b,01²+e_b,11²)^(1/2)]/λmin(g)。

这是全胞上界；分子不是采样的曲率。程序同时验证同一正矩阵A=diag(1,1,.01)的横截量s=N·A(X−ρN)。若X中点为X0、误差为eX，则

s≥N0·A(X0−ρN0)−|A(X0−2ρN0)|eN−eX−eNeX−ρeN²。

另有2|X|≤2(|X0|+eX)。ρ取143/500；有限浮点操作在收缩误差之外还有显式放大与绝对余量。每个不等式必须逐实际胞通过；程序保存未解胞数量与地址，未通过不视作严格证书。

若之后整个外帽也证得相同法号、全域秩、ρ|κ|≤1及s≥0，就可直接使用[已登记正线性流定理](../results/R940-two-world-jets-and-a-single-positive-linear-flow-give-a-continuous-polynomial-test-for-the-reach-of-a-closed-sphere.md)推出同一完整闭球面的reach≥ρ。当前硬区和柱的覆盖不单独推出整闭体的reach，也没有把理想肩的界迁移给本有限位置。

## 原生执行

源码：[实际位置完整几何](../scripts/r940_bound_the_complete_geometry_of_the_actual_shared_position_hard_shoulder_and_its_cylinder.py)，Git blob 25eef1c1b39d2684a16e783ad20e987ac8347f78。参数只指定同一成员、64角胞批量和2.86径规。新执行不重复旧科学步；实际回执与未解地址将在本页续记。


## 已完成的字面位置全胞回执

Run48485968673/J148944795885（触发e440bdc2c4234801c3507c15d28b83af17b26538）完整检查1191936胞，零未解。ρ|κ|<.911832044、正流支撑>.184234348、2|X|<2.794007321、第一形最小特征值>.992618721。新科学核26.892597814s；art16371034908、2323B，ZIP1068fb597dac5de5016559de71893d46c549ab183d50954cd035b987d35798f8。完整正式结论见[同一硬肩与柱](../results/R940-the-literal-shared-position-hard-shoulder-and-its-cylinder-have-complete-continuous-focal-and-positive-flow-bounds.md)。只付该固定区域，外帽与冻结共g闭族仍欠。
