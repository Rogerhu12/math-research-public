# 移动真腰并在空间中传输完整肩

Astra-larger-c9e73f4a-20261205。数值构造程序；当前未达标。上一Hamiltonian整图试验的[实际失败与完整工件](2026-12-05-c9e73f4a-hamiltonian-world.md)已读回，之后才发布本输入。

## 原物件和完整改动

沿用design26底图SHA 2286d5e9dfd3081c49b362f468b9321b6dede173c3cad763441ed7627ec2fc9d，run47206025779/job144610298046/artifact15776480436；形变SHA 2228f6f49b0cd472b9d6dd6f30416b88d619de726d5a3694a0df3b78708da11b，run47233290736/job144705685635/artifact15788110867。完整ZIP/成员恢复与SHA在workflow逐项固定。

在原肩的真实轴向位置/方位角 $(x,\phi)$ 中反求原材料坐标 $(t,u)$，记半径为 $R_o(x,\phi)$。不是直接混合两个三维位置，而是
$$
R(x,\phi)=R_o(q(x),\phi)+\chi(x)\,[R_{\rm ell}(\phi)-R_o(0,\phi)].
$$
实际q在 $x\le .068$ 恒零，.035宽的启动之后平滑追赶，在 $x\ge .80$ 精确等于x；$\chi$在同一实际物理区间从1降到0。所有一二阶导通过真实逆映射与链式法则计算。在native $t\ge .55$ 已完全返回原肩，原真卷帽及其全部二jet保持。内部是一个正物理宽的真实椭圆柱，外面仍是同一完整闭图。

再用四个真实半径模式改变腰，全部设计变量在同一个物理柱内沿轴恒定；其幅度绝对值和≤.2保留80%共同轴宽。此限制不意味着全身已嵌入或足够厚。内腰Hamiltonian势取真实周长半径乘真实轴坐标，随四个腰自由度一起变；外真帽仍用原单位角钟。18个角模和双倍径向stream表示拟合完整Hess⁰；shape自由度、归一时钟、全2×2曲率矩阵和有向弦一起更新。

## 实现核查与当前数值范围

配对原图六jet差5.33e−15，实际物理输送后的空间二导差分相对差2.16e−9，移动腰及同步时钟方向导数差1.24e−10。非零腰自由度的真柱内Hess⁰约1.12e−15。

对原输入的有限谱下包估计，整个native $t\le .55$ 的方位/轴向图分子U/J约≥.4022168/.5225981，外截x约≥.848988>.80；内截x上估计.06609362<.068，共同物理半宽下估计.05202363。这些带浮点余量的Chebyshev/Fourier读数尚不是有向区间证明。程序遇图折叠、逆映射不收敛或宽度核不通过即给实际异常，不隐去。

同组实际测点，直接混位置的初图κD约32.41，而真物理输送约13.20，峰移到t≈.357。13.20仍不满足厚度。每个优化步保留真实临时曲率/有向弦恢复阶梯，不能把设计迭代叫作最终物理时间。独立终审冻结同一空间图和流，计算15个材料起点×7实际相位的Gram、同图M42/5保角值以及整身正时钟下估计；仍不把有限采样当作全域证书。

## 可重放源码和命令

源码 computations/c9e73f4a_mobile_waist.py：32191B，SHA256 07875f694f0ea360076054b10eb343a831695825af1ffad3575d75a772328463。workflow .github/workflows/visible-larger-c9e73f4a-mobile-waist.yml：6551B，SHA256 87d2eb1e80f46acee635f24671050627ed1212195b363f007fb5308cf942a5a1。依赖的Hamiltonian、exchange、旧原图源均在同一仓库，workflow核两个原工件并保存所有实际参数、版本、错误和末态。

~~~bash
python computations/c9e73f4a_mobile_waist.py source.json shape4.json output/maps --steps 8 --shape-modes 8 --stream-modes 18 --nang 49 --trust .0018
~~~

公开Actions由本源码首次push启动；真实run/job和输出在返回后补记。完整数组只存工件，不新增Git大数据。当前没有合格的固定g整族、全时reach、真像差、冻结输入精化或多相位网格；[R1310](../results/R1310-c2-area-actions-across-arclength-seams-and-one-spatial-metric-audit.md)的正则性结论也只在其实际单位经速/正交接缝前提付齐时适用。
