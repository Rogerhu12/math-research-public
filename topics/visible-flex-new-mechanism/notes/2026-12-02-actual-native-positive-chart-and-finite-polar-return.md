# 实际正PL载体与有限双帽返回（2026-12-02 18:08:04 UTC）

本页只记录两次真正执行，完整闭C²宏族仍未完成。根双README未变，最新实际同步见HANDOFF。

**后续范围更正（2026-12-02）：** 本页的“候选剩余0”是浮点筛选后的候选计数。原run的有理后验没有待验对，不能据此宣称已严格证明原PL空间嵌入。[完整独立复核、保留结论与历史简写解释](2026-12-02-native-contact-scope-correction.md)。

## 1. 第一次正确Cartesian闭载体材料图

公开run46933999156/job143650468312，输入提交b117d05867c078c0425bb8084622275f492dfbcb，源git blob de284febe05c6a6231c3619bdb8e3200818ed4e7 / SHA256 4727a2702b67601a16617af4aab992b37778eee20c8e2aeb78a0423600375853。summary9188字节 SHA c68a6bcd985b7607ea8318d72a4ac08beeadae111267c864340d70ddc3c56134。artifact15636177616，2783537字节，ZIP SHA6b63d479f422ffe0b79b7d98fa0c05ed21c4dfb5f84247ea9282330b6af7cbe0。
真实外计50659471131ns含两C++编译，返回内计16156957111ns（finally16159225947ns包含它）；安装/恢复不计，外内不相加。

原生mesh22228点/44456面、connected links/Euler0/无boundary；全部物理面正，非邻三角候选剩余0，未重射线。选择的primitive轮廓667点，至真core max .0013307377700928435、mean .00012668033972812394；另一圈max .5574399758故未选。真纵标调整2.66e−15、blend0。
cut annulus23562点/45790面、Euler0/双rim667，横切99点后disk23661点/45790面、Euler1/单边界。全部UV二进有理定向：45790正、0负、0零，总面积精确1。三份必要状态：
- corrected_native_skin.npz：63fb66a6ddd80c87c0278410c06f50479080c3b4a83658ce23691d270733a805；
- corrected_cut_annulus.npz：477dc7ae7f61af30b1194a4b79d2cd9e1f4a40f433792700e1c185b772c4b5b8；
- corrected_native_material_disk.npz：bcfd6eb2690080233314a1025b3fa24396bfd309ca65c1c342826143706ebe5f。

真标号Dirichlet容量5.404553968619061，weak残差1.14e−12、min面梯度.19394201130597433；23条叶的λ最大/最小比为22.87183656至83.86417507，故完整Killing尚差很远。PL面梯度跳跃、近core切轮廓不是真保护带、旧finite厚度不能转借。
接续c423504的pinned density和d15159的whole PL phase均只读此存态；后者新算这个实际PL动作的直径/材/Gram，不借原窄带的.300025证书，也不把像恒定PL滑动当本题解。前者只作新Dirichlet方程的真实一步形变，保护整polygon rim与.005邻域，并将新参考reach读数标为浮点。

## 2. 有限双帽的配点成功并未给出空间等距

公开run46933999522/job143650469720，源git blob4a3e5b3c773ce14f310d83d9413ac9b89d017f58 / SHA256 f0de95e6aa8eafbc9e3f4753d5e4aa5e873c700ef148276d8fd4b916f81e56db。summary56213字节 SHA ca400d9a96923b8241063427eeddc7e2538413533d6607fde4aab27ccb9056e3。artifact15636878086/69024字节，ZIP c6cea0741966746cfd872a9f112a7e7397756bbdf87222206a7902fd4a86ebeb。外7750464928/内6412774486ns，不相加。

输入是actual global0c8d3140的d44长cone x=.35材料。coarse共同设计在正l图退出，history=[]；三共参仍[.41583790958006484,.07252773809672962,3.9]，未声称完成共同g优化。改进读取的frozen D_upper2.1142703002529024、κupper4.546718777858596只是该数值几何报告，未覆盖严格空间误差。

固定幅度.0005，均以独立实际XYZ的6e−6差分读三Gram：
| 径向/角/盘 | retained residual | 三真实相对Gram | 实际κ |
|---|---:|---|---:|
| 9/3/4 | 6.97109e−13 | .01775484544, .02985209513, 1.81620e−8 | 773.32608 |
| 13/4/5 | 7.43798e−11 | .000174466307, .002914936432, 2.11545e−8 | 109.00577 |
| 17/5/6 | 2.34534e−13 | .000056095713, .000221435243, 1.28352e−8 | 5.22061 |

17阶.0005的真材RMS/D=.000180908068、polar spread5.2674e−7；annulus物理offgrid=.00057650609。其零幅normalized首场offgrid仍.425101225，前9/13为35.09174196/7.67368744；零幅真实F0的Gram约6.6e−9，不能误写成初面不等距。
9阶.003、17阶.0015以positive circumferential chart lost退出；13阶.0015 retained=.7952452236未收敛。正l坐标失效不等于不存在闭嵌入，K<0时l=0可由其他二形分量覆盖。
全部原态已先保存：fixed_9.npz c46cf50a3277ad5fb91a2a1921a80ef4d1ae8025956d4d30276bf57485b5439b；fixed_13.npz 7fb015a5d02ac642ebddbd576ce40fe5bddc06eecdb2a600a7b8b2d9abf61b01；fixed_17.npz 35aae8c13737c41d05497f862566a46afa0fe5fa99ec4b69d3c9d2320b513a3f。
下一入口由actual17复用，扣真DOP首场、完整三二形+Gauss代数、不除l，并用分段Chebyshev积分改善真实空间表示；不重原g拟合或把缩幅当精化。五个原程序中另三个尚未回报，本页不预填结果。
