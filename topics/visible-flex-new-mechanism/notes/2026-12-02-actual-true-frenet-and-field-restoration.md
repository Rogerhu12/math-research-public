# 真正闭Frenet过门、连续接触反例和两条有限族的实际返回

本页记录公开Actions的实际数据，不把作业退出码当数学通过。完整闭曲面、全时共同g、宏幅及reach的联合完成标准仍未达到。

## 新精确连续带的严格证书

[run 46918772533 / job 143594043439](https://github.com/Rogerhu12/math-research-public/actions/runs/46918772533/job/143594043439)使用源git blob 5a91c02210e09cc19ccdb6b12eab5cbdef540684，源SHA256 ff99b9f8922e9dbbc1c76bbbd06d7baffff6891090a56a560e08ddea3cfc14fc。它为新的200节点共享Hermite曲率，具有开放常曲率走廊和端点偶延拓，并非把原浮采样当成严格闭曲线。

真实两修正中心为[-1.4456315594080484e-08,-1.0624811958192807e-07]，盒半径2e-12，Krawczyk严格内含，算子范数上界2.78731212356748e-10。精确四分之一长度6954530356246491/4503599627370496，spec NPZ SHA256为2e45ef2cb0f618e8687ef64b8564db770aafea385fed7637030f722f5182aab8。后继直接读取这个原件和盒，不重新Newton搜闭合。

真实相移2318176785415497/2251799813685248下，扣平移及O3的两个行列式分支材料下界分别2827742269/4294967296与6037823071/8589934592，最小约.6583850525785238。整条|u|≤.015窄带嵌入已经证出：κ绝对上界3.22839972522216，近点切向投影余量>.9578579，远点平方距离下界>.0132660而要求仅<.0024308。证明与完整实际推论见[闭Frenet定理](../results/validated-Frenet-quarter-closure-and-O3-ribbon-witness.md)。

同一个真根同时否定了旧四个大辅助球心的连续接触。站点840、841、842、843在明确真实标签处的接触slack上界均严格负，约−2.3792143e−5或−2.3797644e−5。旧有限点集上的等号/小正值不能转移到中间标签。844–851的这组探针为正只是不构成反例，不是全域兼容证明。下一计算在全部连续标签上给每个q²上下界，只能用经过该界的权定义新skin并另证全reach；此前有限12心精确证书仍对其原对象有效。

summary 6184字节/SHA256 58e42bef4b9727835b7eabe0c9f78967de39a24ecfcdd227b35b7e9a4a7b40ad；artifact 15626755746，10073字节，ZIP SHA256 df180ac28abec2fac47bba5635792c28bd044fecb28fdeb531430b74a656c30d。实际外层科学时间2536694886ns；内部1315706564ns包含其中，不相加。

## 真空间富集的恢复守卫

[run 46918773481 / job 143594046418](https://github.com/Rogerhu12/math-research-public/actions/runs/46918773481/job/143594046418)源180ac15f960b3720340a2f0113f50c629819b90e/SHA256 4c3e69069b02b3485460dd1326685e776d3435bb853fff7509c94a236e376143，读取原已审入口与控制NPZ，new_entry_searches=0。真实三阶场尺度[32.00010692546597,10256.831317710763,1269397.6818424535]；新增列对X/U/T/UU/UT/TT的重构审计完成，第三场最大绝对误差7.450580596923828e−9。极C2修正和独立差分原始误差已明列在紧凑状态。

但恢复检查报告“restored material profile or original radial knots differ”，在任何新有限拟合之前退出。不能认定新的有限族通过或失败，也不能删守卫掩盖不同g。下一只定位原summary和原NPZ到底哪个参数或radial对象不同，恢复必须使全部原场及导数一致。新的physical字段亦须保存，以免接口失败导致反复积分。

外层实际科学时间4194381978ns。部分summary4057字节/SHA256 74e2ba57806f26e41ffc2d198c9c4aaf154340c70b990d8a81cdb491efd5c8ea，artifact15625776559/2065字节，ZIP SHA256 4caea7a458e26177e4b4b64d8b2d77c21ae925d8a8bb064ffc29fd150ce099f7。

## 冻结ring已取得真实BVP场，当前旋转种子发生经度折叠

[run 46918773442 / job 143594047356](https://github.com/Rogerhu12/math-research-public/actions/runs/46918773442/job/143594047356)使用7fb4133b89f08c3836fc7d1a47a255ac89a11589与05fa5a37eaf972a58cfb4dd469d9dde6258e9eaa。源SHA256 bf0d3aff2e651d104c0790f5c948e0164cb7a723a22e9bdfc589bd82ce468304。先前两个数组接口错误已消除。768/12/112实际二三阶物理BVP准备态已写入gauss-quadratic-cubic-fields.npz，后继必须使用--prepared身份核恢复。

实际第五极系数8538.715474014927，真二阶frame误差≤2.48e−14、三阶≤2.89e−9。第一旋转最大2.0008067901624957，完整首速误差约1.9515e−5；中心首速误差在84/112网由1.55e−6降至1.33e−7，但标量线性化最大值由.0127948升至.0407208，不得据中心收敛宣布全部首模正确。

在84×96与112×120两个同g网，以及.025/.05两个非零load，开始求解即报“seed longitude ceases to be a material circle coordinate”。这次是实际种子坐标可用性失败；没有优化后的全标量/Gram/宏幅数据。后继从保存W2/W3诊断哪个纬度/哪阶旋转致折，固定原非零load和g，改变高阶种子的构造并独立审计极限取消项；不盲重原二三阶积分。

外层科学时间9192107038ns，内部8099737125ns包含其中。summary16881字节/SHA256 074bd007f743438e55fa8450ec4d062f296f33a541270221831216c86cf9968c；artifact15625503522，10208272字节，ZIP SHA256 868fa007054bf527b5c126ec96763d5732c10face666ccfd1d0343a041e70b96。10MB准备档只在artifact，不入git；必要身份/hash和精简诊断入git。

## 已核证明和真正后继

[全域support与12个aux cap](../results/directed-continuous-ribbon-support-diameter-and-all-auxiliary-jets.md)和[所有原始点对jet](../results/whole-continuous-ribbon-rolling-jets-by-a-local-normal-extension.md)给完整连续标签的有向检验，均读取已证真根；后一将全部近对角线用局部法管证明，余下四维参数胞以整数两片树和二阶余项穷尽，不用采样替代结论。实际运行紧随本页。

[全阶零模式及四到五阶jet](../results/R938-the-mean-polar-mode-at-every-order-and-the-fourth-to-fifth-waist-jet.md)由真实闭腰单值性消除常模式附加条件，非共振时补全四阶形与球盘；第五I5仍是真障碍。对应新实际脚本冻结原数值cubic材料，独立积分真实第四形和两种第五诊断，然后只探两个新的valley邻域，不重908根扫描。

[闭球null叶与时间表示限制](../results/R935-complete-null-geodesics-and-the-time-dependence-of-the-closed-sphere-second-form.md)证明解析空间系数下有限时间多项式II必常；严格星形参考下单时间谐波II也必全等。光滑开零集、更多时间频率和一般光滑族不在排除范围。冻结ring本身是否严格星形须用原实际profile_a检查，尚不套该结论。

公开最近原生pull15:46:45 UTC，检查到b574cd3c4aa8c957cf5e3e83682649e34caf6b54；私库15:46:43 UTC/2b344c8ee2e21d49aede7a8a620af0437e479dbd。46918687756原生推5c59b04045a447f6912c0c7e409106019205c091已成功；根／题／私根README未变，QUEUE仍本会话进行中。
