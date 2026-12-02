# 全闭五阶场的25个角向量与共同角积分的八网续算

五阶壳在真实世界坐标可分解为 $X(y,u)=\sum_i a_i(y)W_i(u)$。角5时原空间有17个谐波向量；母线的纯径向和竖直两项并入原零模。其余8个固定角函数是两条柱腰差和两端的 $D_3,D_4,D_5$，各自具有自己的显式径向权重。故全壳仅25个角向量。这个代数表示和各实际系数、非圆双腰及三至五阶真实迹完全一致。

定义常矩阵 $H_0=\langle W_i\cdot W_j\rangle,H_1=\langle W_i'\cdot W_j'\rangle$，后者是含框架转动的真实世界角导数。对同一角积分，
$$
 e=a'{}^TH_0a',\quad e'=2a''{}^TH_0a',\quad g=a^TH_1a,\quad
 g'=2a'{}^TH_1a,\quad g''=2(a'{}^TH_1a'+a''{}^TH_1a).
$$
这些恒等式对相同任意固定角求和规则也准确成立。因$W_i$与径坐标无关，直接逐径微分，不需在离散角规则上假设分部积分精确。各位置系数对$a,a',a''$的导数均为对应径基/导数与其角通道插入矩阵之积，故真实共同矩与所有204列只需小矩阵乘法。分离计算的六个物理jet与原数值场直接累加最大偏差 $1.07\cdot10^{-14}$，204列的直接核对最大偏差 $2.85\cdot10^{-14}$。在11个含接缝及真实热点的径纬，将固定32阶H同原32阶直接全二jet规则比，五矩最大差 $1.60\cdot10^{-14}$，全列最大差 $2.46\cdot10^{-12}$，内禀曲率最大差 $1.12\cdot10^{-15}$。固定20阶H另比较得 $4.27\cdot10^{-14},2.38\cdot10^{-12},1.56\cdot10^{-15}$。此为浮点核，不把有限求积当有向全域界。

同一项32阶H用于全部空间组装、约束和所有独立观察网。父为统一规则的第二接受步 0c7311f7a04ac302d57209088292f2956a749dfc8dbc1b4c6c20dd0a962222e6；命令见前稿。保留五个先前物理网（其中133×81为先前独立网），两个共同积分观测网（其中99径为先前独立网），加一组87径/高次角新网，共8网。先重算父的Gauss差、双主方向冲突、Gram谱误差、主曲率绝对值联合峰为1.0536081319078547、.05587357513755352、.04657397875315817、2.7127702029309675。三次真实线搜索走$1/8,1/2,1/8$，前两步系数为 8afafa5fbe13c40ffc5ce9d56a94a099494e0e6cd85392bfefd95f0c8b063e73、eb4dcb9ec3c19d23871ef487ef5b98f4a94056958776e6ad5d4938ad3a0afaa5；末为 57d8d5adfd221dd295bd5d22c60742e1270e46f1ab06e60d797522a0f4cc80f3。八网后两主目标降到 .9593364971734963、.05306441570409254，Gram回升。第九新151径、89均匀角加11阶物理角规则，四峰分别为 .9589758329068423、.06238169337937384、.04882571019207993、2.7271080632196805，75个正内禀纬中3个仍方向混号。自身全法管、连续真等距与固定几何加密均未付。

| 源文件 | SHA-256 |
|---|---|
| two_cuff_angular_gram.py | a2316e436113a02262a5ca86460fb9ee2358716710b69c77eaf6c20227409bb5 |
| two_cuff_fast_field.py | 9a463226a09736b8b8ae3c2c917c23918b6376ba00f9ac44924c338723081f41 |
| two_cuff_joint.py | 59e56fc15d1e9dd601f7744c4ca55bb3658475953efc7b9f214b615a7187e03a |

一线程，依次运行 two_cuff_angular_gram.py restored5.npz、two_cuff_fast_field.py restored5.npz 与 two_cuff_joint.py --parent common-checkpoint.npz --output joint204.npz --steps 3。common-checkpoint.npz 就是前稿 --steps 2 的同一输出，只按此名命名。所有8网与第9网逐网数值均从最后一命令的终行输出，不保存可再生数组。

## 完整生产源与后续空间

下列源全部位于 `Astra-visible-flex-fdae9923-20261202/two-cuff/`，以相邻导入保持完整。新增396双极化生产器已实现并验证其JVP；本条已接受位置链止于57d8，396实际步在后续单独登记。所有自由新增角通道仍六阶端零，两端真实圆弧与标记保留。

| 源 | SHA-256 |
|---|---|
| `two_cuff_contact.py` | `996d438cf5d7f9289bd2391b4d00954d2d03aabc8f473edbe3577827408c68b1` |
| `two_cuff_moments.py` | `ea8b507340b15fd00c8a52924f32b0e3019137501d45999beacd90185c5eb64a` |
| `two_cuff_forms.py` | `a077b2006443701097df2b053a2fb79f483528f60bb77ade9d48b7947dab2bab` |
| `two_cuff_common_contact.py` | `7279abab50f25e597c5bae7a7fcc17a774484b32ccbc1c4420aab8a76afe03d2` |
| `two_cuff_angular_gram.py` | `a2316e436113a02262a5ca86460fb9ee2358716710b69c77eaf6c20227409bb5` |
| `two_cuff_fast_field.py` | `9a463226a09736b8b8ae3c2c917c23918b6376ba00f9ac44924c338723081f41` |
| `two_cuff_joint.py` | `59e56fc15d1e9dd601f7744c4ca55bb3658475953efc7b9f214b615a7187e03a` |
| `two_cuff_open_field.py` | `281cb0798407c242b3d55e7d6c643d1482a86422ead4bf5ef026e19b664fc858` |
| `two_cuff_open_solve.py` | `8bea02e494cdd7631c34e5f76954d38f5446ef120f9e3551f81386ab9b75ebd4` |
| `two_cuff_diameter.py` | `729ff79bcce10551fde329ef5d80aec1638e8ed979a609f98af6b64ac62a553e` |
