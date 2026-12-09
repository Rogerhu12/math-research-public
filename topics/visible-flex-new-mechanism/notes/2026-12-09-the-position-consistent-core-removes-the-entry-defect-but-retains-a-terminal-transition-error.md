# 同源周期位置芯把实际 GC 残差降至254.76，剩余峰移到末深过渡

## 唯一实际执行

**48210940950 / J147986680770**（trigger `7cc30652e4aa110dbd3999ce31d9986f426feee0`）成功；源 blob **8612f20ffa2a9fd05fbe8d5e5fc4390894ef2318**，配置 SHA-256 **6f75633d75b4a5034c468c50bdf33a0b67de26d7f42e2da18840ecbf9a7f9d1d**。纯位置后处理/新缺陷计价6.000106629秒，含导入6.650913433秒；没有演化任何PDE。

工件 **16241630162 / 46193641 B / SHA-256 e8865c93094f09a788a754549f0189d0f57e8977044fe31ada5e8700d7fd36d2**。实际新位置定义 `actual-position-consistent-Fourier-shared-depth-core.npz` SHA-256 **f386df30d2bbe8bbcf37e3d559e321451a42c5804280487c4beafd29c5ae44b9**；所用已保存直接六喷 SHA-256 **30de681bbfe67d07452bb102a39376880d53cae8f1a1ae176800f2a1d27bc94c**。

全4097非负Fourier模保留，所有角向/混合喷来自同一位置系数；深度共享quintic给字面C²、入口二喷精确零。定义及端模约定见[先行说明](2026-12-09-one-position-primitive-defines-all-angular-jets-of-the-new-short-core.md)。

## 新函数自己的3932160点结果

| 项 | 新同源位置峰 |
|---|---:|
| r/s 范围 | .9582095899862444 至300.2578991530004 |
| B | 40858.44580556256 |
| GC残差 | **254.757318749656** |
| frame | 2.3355977396332627e−6 |
| first x / position z | 3.9925649081501266e−11 / 6.2785708446413936e−12 |
| second xx / xz | 5.44206246414914e−8 / 8.558052348791645e−9 |
| second zz | **1.651516999541845e−6** |

GC峰比前一个共享角喷多项式为 .00113188327，即约下降883.5倍。frame与zz进一步降为前值的约.202705。另一方面一喷、xx、xz的实际有限缺陷变大，不能只报改善项；绝对数见表。旧1ppm全胞Gram证没有迁给此新函数。

旧GC最坏点在第一深度格 z=.00003125、u=2.6068086014；同源位置的两个GC峰现在都在末格 z=.01996875，分别u=.5367015282和2.6048911254。新frame/zz峰也在末格附近u=2.6052746206。入口拼接伪影已显著减弱，剩余输入缺陷集中在真实曲率过渡附近，不能凭这些有限值宣称全域误差桥过门。

全深度剖面 SHA-256 **7bfc64340ab7dc4dbcbbaedd5541fdb772038e940ea60f341cab72346e337ef3**；最坏地址 **aea9b980bbc97780a405dbdb9e41922e3694a456894ef08d91d2d64a74330a47**。完整数及新旧比见[实际报告](../computations/20261209-actual-position-consistent-Fourier-core-result.json)。

## 继续改真正输入

下一短芯改用**真实入口弧长诱导的固定Gauss计算坐标**：令 ξ=s0/R、θ(ξ)=入口法线角，则精确 jmap=dθ/dξ=RκΓ(Rξ)，守恒变量P=p·jmap在入口恒为R。射线评价直接用真实κΓ恢复p0，只插值演化偏差，去掉旧椭圆角图对入口大倒曲率及其变分的插值。仍仅演化z≤.02，并直接用同源位置Fourier表示；这与旧Gauss网格是不同输入，不重放已付的旧积分或旧点表。

[新可达区间加权桥](../results/R940-reachable-interval-weights-control-the-local-Gauss-Codazzi-and-physical-twojet-error-without-a-weight-gradient-penalty.md)同时保留原腰曲率尺度。只有实际全胞残差、局部分母及框架/位置缺陷全部支付后，才可以给真GC解的数值二喷距离。
