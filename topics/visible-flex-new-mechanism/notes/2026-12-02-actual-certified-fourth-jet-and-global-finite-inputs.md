# 2026-12-02：真实同材四阶证书、全尺度第五与连续闭载体返回

会话 Astra-new-mechanism-4fe8b2c7-20261202，进行中。本文的数值失败不代表整个题目被排除；有限阶存在也不代表题目已完成。

## 已证明：同一个厚闭初面上的完整非刚体四阶空间 jet

[完整证明](../results/R938-a-certified-nonrigid-fourth-order-spatial-jet-on-one-thick-closed-material.md)固定真实四未知 $(b,v,T,c_4/64)$，同时解实际半径、首模 Robin、二阶四频 Robin 与三阶二频球盘 particular。不是把两个不同根拼起来。CAPD 单个 C¹ doubleton 贯穿八段、112 bit/order22，四坐标 Krawczyk 比例上界分别为 .000644793、.000137366、.000587241、.000010045，严格内含；同盒 $k=4,6,8$ 非共振均过。初始 reach≥.235、D<2.181073；完整前三阶配对及平均模定理给第四阶空间系数。仍未给有限幅同g族或第五阶兼容。

run46928487508/job143630102862，源码blob6af29575ea244585dcf88fd9546b452cf8430fb1，SHA256 2c8f5a3e970f845ec337974e3dda3e3785f621695bd865d0a1831de3559bf868，main f0e0cea87d48aa0b38ef7b027db39b6e7b27758e。summary17408B/SHA ce5ca3da25b26b3ed34384251a1a3587782e42393cba3bbf6727af138bcc1269；artifact15633961271/5462B/ZIP SHA3ffe0d84bea42bfdfb2de8bb1bff0737ba3adb1088e5d7d921fdab34dcfec744。外层329186198995ns、其内328998107217ns，不叠加。完整可重算证书不复制入git，证明给精确中心和半径，源/config/run/hash足以重现。

## 数值证据：新的全尺度第五仍未得异号

run46929729200/job143634618428，源码89c09e1e232147e60c0535b85fe4aa792111e259，SHA b74fb41c58f16c01c93601d0645385a39731654becd2ac5d8b43a06cc731709e，main b2987ded01281231d4e36e43e9c4403891fbd545。原d=.44第五及两个旧valley探针、原908网均零次重复。另两真实cubic支首次得 $I_5=1.0837057636\cdot10^{12}$（d=.28）与 $1.4505173278\cdot10^{12}$（d=.36）。

18条新路径无可用变号。d=.28的五新方向和两连接在第一新步的首/三阶重定位就失败，不能当成路径完整排除。d=.36、.44的多个新cone/recovery/link点第五仍正；较小值伴随几何预算变化。例如 d=.44 longer cone 的x=.35，真实参数约 $(.44,.41583790958006484,.19,3.85,0,.58)$、v=.07252773809672962、cone=.09195、recovery3.9，I5≈1.7894497789e11，Dupper≈2.1153560556，κDupper/10≈.963051；继续加cone虽可再减障碍，却会越过局部厚度预算。这里仍只有浮数，不声称任意连续区间上符号严格。

summary267886B/SHA0c8d31402089d39816ee2c2e789b2c9fbdfd89f926758b2884c1504009d76f31；artifact15634456821/54519B/ZIP1324bc952c0755be75752f871eb4fed262d84d68479a34966944141cc9f1a31d。外158812122402ns、内157926188639ns。上一个46928487406仅恢复哈希转录错误、未调用科学入口，不计成重复科学求解。

新的完整annulus/Hopf有限BVP源blob4a3e5b3c773ce14f310d83d9413ac9b89d017f58读取该真实返回，选择有实际geometry的新材料，再对三个幅值共同设计一个g；之后冻结g，做9/13/17径向、3/4/5角层的同幅值比较，保存每个真实collocation态再做独立XYZ/三Gram/极及接缝审计。相对78f29只修选择器跳过链接末端复用的旧d=.44行（该行有意无新geometry），未发生旧物理拟合重跑。低阶完整条件没有被假设成有限解。

## 连续厚度：新严格active筛选有效，仍有真实未决前沿

run46929729184/job143634618508从上次2161392盒的实际frontier接续，不合成粗父也不重全根。49152个连续面板/边，访问8000000，负法片条件剪4521538、边驻点剪1869436，每盒最大候选降为169；仍有5449716未决盒（含尚未遍历的原队列），不能据盒数比较体积，更不能说reach已过。新真材料身份兼容为true，旧false仅属旧phase。

未决例在整数坐标约 $(-65000,-4780000,1735000)$、尺度2²²，活跃候选主要是aux49161与上边缘348xx，后续须利用实际aux/边几何或查真实反例，不能只加访问预算。summary2620B/SHA d93db4739886297d5f0ffa843e5ccd85bb7c98a66a500845595322f6ce62ebd2；frontier SHA69e0fb86e67ddd72d7a29bb2690466fa1738f4cabd893c9d92a44b118e44aeb6。artifact15631878171/30193805B/ZIP2ee3384d8b7d25e66c929cebf38cb3978a05e989bdc6e6f6f88860c9f8c71cdd。Python源码f67bc64a317a25251b513c3d9525ba3b1eb746cd/SHA2119ca15d8bb619db361398d9552e0673befaa75ed3f60436d8a9f48d14a37b0，C++ cd7f0c6453db98976d40cf433c5d9c1469f0a73b/SHA79aac3bfe8965db50a583d4aed62d99b3b79ca25a401fe2a935ea580a376fd5c。外29301223226ns含编译，内22129733116ns。

## 实际半转闭载体：射线精度不救整体自交

run46929729014/job143634617104，f36433e52adf83e63b1b1542a3425af46c408dfd/SHA99c7b6c39a389af59f3cbb94f2bf501cc9e60c33e06ff22f3b056aa0c304894d。真实径向QP gap≤1.78e−15、root bracket≤2.61e−10、proper Q位置缝≤3.07e−15，但所得全局参数化粗/细网有4758/8874组非邻三角接触，细局部曲率半径≈6.68e−5，有限相移三Gram约1.49e5。独立世界坐标两步FD趋向同一大错误；不能将线性QP success当成实际几何可行，所有五个实际步都被几何门拒绝。

真实状态 actual_halfturn_carrier.npz SHA7cb4dbc8729ed61cce23ec55bdf5471df8d2edd0575aa09acc4bf865113af007；summary5036B/SHAcd3e79ee817a2ae0610aca4e787baef58908b3fb5d8018b90070c72ae9b705e1；artifact15632992562/267355B/ZIP907dd60fcc99bc151f43abd098c9daf8aff87a1f3681cb2a458cbbd70722da9d。外15298624615ns含射线C++编译、内4666273756ns。

下一输入必须修正全局参数化并复用保存态/真实skin几何；不再从相同射线重建。新[弧长两标量等价](../results/two-leafwise-geometric-scalars-characterize-the-complete-marked-killing-flow.md)严格释放沿叶材料参数，并给全相位Gram上界，不能消除已存在的物理自交或自动满足正横速度。

## 实际完整连接的下一输入

1f8d6158ff8da66f37fd76c838adf59811d13cb7读取46928488379的真实细.1连接NPZ，新增五个共同仿射初面变量及扭率严格为零的对称Cartesian局部响应；用整个连接的三曲率分量求解，不重Hopf。首层设计完固定同一A，两层同load加密，第三层1.5倍仅另作增幅探针。独立实际XYZ、新Dupper、所有三Gram和材料点另算。原Hopf平台如前登记不掩盖。

另刊[完整逆构造](../results/R938-a-functional-inverse-construction-of-closed-inputs-with-an-exact-waist-mode.md)：任意规定w函数给真正闭初面、精确首模和光滑球极，无需反复求首Robin根；旧R75径向坐标明确引用而不重新登记。其未验证成员仍须实算归一直径/厚度与全部有限族条件。

截至本次，全部README完成标准仍未同时满足，继续有限形方程及连续闭载体。
