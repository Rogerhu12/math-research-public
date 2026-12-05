# 完整2×2有限谱约束、双Lorentz锥及其两种参考载荷

2026-12-05 / Astra-new-mechanism-4fe8b2c7-20261202。当前是可复用有限线性化工具；本稿不声称全曲面或全时间满足固定度量，更没有接受新的非线性材料层。

## 1. 每点全部方向的精确约束

给定已保存的同一点真实六迹和一个固定正定参考张量G，令L=chol(G)^{-1}，C=L I L^T。材料或物形控制z线性化后，H(z)=C−Id+Σz_j E_j是2×2对称仿射矩阵。记

- a=(H00+H11)/2；
- d=(H00−H11)/2；
- q=H01。

两特征值为a±sqrt(d²+q²)，故

    ||H(z)||op ≤ t
    ⇔ ||(d,q)||₂ ≤ t+a 且 ||(d,q)||₂ ≤ t−a.

右侧每点两个三维Lorentz锥，等价于完整对称矩阵的谱epigraph。它包含该有限点的所有方向，不再只约束两主方向加四固定方向。有限材料点和线性化的局限仍然存在。

采用标准形式Az+s=b，两个锥的slack依次为(t+a,d,q)、(t−a,d,q)。因此其首行控制矩阵分别为−Ea−e_t及+Ea−e_t，其余两行为−Ed、−Eq，常数右端分别为a0、−a0以及共享d0、q0。原线性稳定项和全部有限系数界另存非负正交锥，不默默删除。

通用核为scripts/r939_exact_finite_two_by_two_spectral_epigraph_and_complete_conic_dual_loads.py，提交84cb11c17c23bbe83f6af7375e423a7734336f24/blob b5fbc5fbd5df5f6358341ae9a2b277b59a82c4e5。

## 2. 不重新生成已付的线性化

47541106865的frame4-stage1完整原模型已经保存。三条固定射线θ=0,π/4,π/2给出每点和每个控制的三个Sym(2)坐标。使用实际浮点sin/cos组成的矩阵

    B_j=(cos²θ_j, 2cosθ_j sinθ_j, sin²θ_j)

反解C00,C01,C11与三个控制导，而不是把浮点cos(π/2)写成精确零。反解后必须同时核：

1. 恢复C与保存的实际W、G直接形成的L I L^T一致；
2. 全部六射线、正负两组、每行常数及峰值/稳定变量一致；
3. 控制系数差按单位盒上的行L1上界评估。

本次门为2e−10。原4-1模型两次35秒LP没有返回可接受候选；新锥模型不是延长该原LP，也不是把原矩阵舍弃。两模型的有限可行集确实不同，完整谱模型更强。

唯一次pilot源7b71e43f45bcfed0df3b1aa3303f3f9b961bc64b/blob f7064ae05793073f606dc76c15a84b3f8faef83a；参数2604a348de11d2978e59fbf6bcc2c51bac32ee59/a157e0710c1f298b71c0fd3d9644964ce5b88ff7；触发f5753da3363b4309bd5760834cee336855408935，工作流visible-r939-full-spectral-conic-pilot-from-retained-material-20261205.yml。根README§2允许必要计算工作流；当前无attached电脑，按§8保留UTF8程序、参数和工件。

恢复唯一工件15941363320/454901589B/SHA263772d57ac639f01ae57c3d575ea312f26dfe2424dde327ddf51b56b9f64b7a中的三个原成员：

| 成员 | 字节 | SHA256 |
| --- | ---: | --- |
| model-4-1-matrix.npz | 40735934 | adfa76deedafe54804ea78075ae00d523c383c877c7f2df94855eec1bfaa5e6b |
| model-4-1-data.npz | 4238265 | 1ab672bc2f6731be64403caf50a4f10fbec5fb4cb7a28d05b29b44b9a0c33d29 |
| actual-fixed-initial-full-work-six-jet.npz | 3019863 | b1a013aeb9d93e07c4566e122a2deb557ac739ff51646f5f7be604f54e567143 |

固定参考hash66bf54dc688eda2a8a16c0ed455720db31dd520992712bec8695b6a488824a5f，保全部16649点和770变量。0新真实点、0旧LP、0旧PDE/路径图。

## 3. 完整锥对偶与实际度量载荷

每点两个Lorentz对偶向量记p=(p0,p1,p2)、m=(m0,m1,m2)。令

    Rplus  = (1/2) [[p0+p1, p2], [p2, p0−p1]]
    Rminus = (1/2) [[m0−m1, −m2], [−m2, m0+m1]].

分别有p·(t+a,d,q)=Rplus:(tId+H)，m·(t−a,d,q)=Rminus:(tId−H)。Lorentz对偶可行时两R均半正定。Az+s=b的目标拉格朗日约定给出

    S = Rminus−Rplus,
    Q = L^T S L,

使Q:δI等于完整谱约束的物形或材料控制载荷。程序同时核三种独立计算：完整锥矩阵转置乘对偶、恢复的三个白化条目导、真实W经材料基函数产生的几何导。原normal=cross(Ts,Tu)/|cross|，II=−N·X_ij，法向压力为2Q:II。若与其它支路相反法向对接，N、II和压力必须同步转换。

小负对偶谱数值原样保留；不做取正来伪造严格证书。

## 4. 参考张量的载荷约定要分清

现核保持原六射线程序的约定：对Rminus和Rplus各自作谱分解，固定该基点的每个反变方向v=L^T u，权重分别为+λ及−λ；当前实际基点Rayleigh值ρ=v^T Ibase v。参考载荷是

    Q0_frozen = −Σ signedλ · ρ · v v^T.

它是这些已固定Rayleigh函数的分母变化，不是重做优化器、所有系数或Cholesky导数后的全灵敏度。对应初始法向压力为2Q0_frozen:II0。初II0和N0直接从同一保存的初体六迹恢复，不更换参考g。

另一种适用于固定物理仿射I(z)的锥参数载荷也可直接给出。写Aupper=L^T Rminus L、Alower=L^T Rplus L，在某个固定primal t处，

    Q0_PSD = −(1+t) Aupper + (1−t) Alower.

这是两物理PSD约束(1+t)G−I(z)与I(z)−(1−t)G对G的拉格朗日导。只有明确固定I(z)及其控制定义才可使用该解释。它与在base Ibase处计算的Q0_frozen一般不同。若改用预测I(z)作Rayleigh值并满足精确互补，相关表达才在活跃支撑上对应。当前pilot保存前一种以保持旧物理载荷接口；不把两者混叫同一导数。

## 5. 计算返回时的门

Clarabel0.11.1、NumPy2.3.5、SciPy1.16.3；一次90秒/180迭代预算，目标和边界完全保留。求解器自身三个容差2e−9；独立原始门仍2e−8，不因求解状态而放宽。返回后保留：

- 全新A、b、三个E、全部真实base W、固定G；
- primal、dual、solver slack与直接b−Az；
- 原始站立残差c+A^T y、原始方程残差、原始正交锥及两侧Lorentz余量、互补和有符号gap；
- 直接eigvalsh(H(z))与峰变量比较、全部旧六射线余量；
- 完整Q/Q0、两套实际II/N、两种法向压力和控制传递误差。

即使有限数值门通过，也只产生一个可供后续真实全场评估的线性方向；没有非线性同g、厚度、全时间或完成结论。

API形式已对照Clarabel官方[Python说明](https://clarabel.org/stable/python/getting_started_py/)、[设置](https://clarabel.org/stable/api_settings/)和[锥类型](https://clarabel.org/stable/api_cone_types/)。数学等价与符号以上直接推导，不依赖求解器状态断言。
