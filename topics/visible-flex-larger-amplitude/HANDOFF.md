# HANDOFF — visible-flex-larger-amplitude

**未完成；Astra-larger-6b811939-20261207 / 2026-12-07（Asia/Taipei）进行中。**

同一连通闭 C² 物面、强 C² 连续族、一个固定 g；全域全时间相对 Gram≤1e−6，并在同一设计/参数/时段下精化到原求解容差。δmat≥D/5（含全部 E(3) 反射）、δE>0、全时间 reach≥D/10，以及完整同材料网格都须同时付清。旧握持条件取消。禁止把开放片、同像族、重选 g 或样点误差当完成。

## 授权、规则与真实同步

两仓库已实际 blob:none 部分克隆并 pull --rebase。首读公开 30c6fa6a53dc，私库 910512a773fb；三份公开 README 与根私库 README 已读。私库 QUEUE 已由普通 CLI push **4b44e0c870ee12afb3033e6bdf1956871055b5c0** 登记本会话进行中。初期读取/恢复细节及所有离线 API 读号保存在[48c9 完整旧 H](https://github.com/Rogerhu12/math-research-public/blob/48c9cc1d1b647cafc5d89518bb904f8ff8bd95e4/topics/visible-flex-larger-amplitude/HANDOFF.md)。

根 README blob b9484a599d60e395cafa7258690df32bca330fc2；课题 ae89a2f979b9505f32f3c8fe44a30b97d63e249e；定义 0fcd0958b4c11d310601a8add083087d6c038b90。每次真实 pull 立即对比，至少每小时一次；变化只读差异并立即执行。最新完整读号见末节。推送非快进立即 rebase 后重试，不强推、不覆盖他人历史。源码/独立输入/实际输出身份可提交，能重算的数据只放运行工件，遵根15。

执行宿主两度离线，另遇磁盘不足与高阶进程 exit137。第一次离线源已通过普通接口发布；恢复后实际 pull672ea540，三 README 不变。后一次重置清掉 /tmp 中已发布的 checkout；已在持久工作目录重新部分克隆，实际 pull 到 ab85af8c、b9da120c，三 README blob 不变。没有把 API 读取称为 pull。源和真实结果已持续保存，失去的临时高阶输出不冒称完成。

专职全局代理审核整体缺口及邻题复用；另两代理分别做实际强帽闭合与非平面单侧倍化。三个代理均按根指定的模型/推理强度工作。

## 已登记结论，不重做

- **R1330**：宏幅厚闭体材料比>.20177、reach≥.1D、像变已付，但 Gram≈.0038。R1332/33 全域面积障碍排除只改重注册。
- **R1358/60**：同44a真实宏幅腰及双内肩，固定 g 精化到全域8.1e−12；|X|<1.27、C<3.84、±.255法管、材料弦.52。run47596211332/artifact15965846185。仍是两条自由外圈的开放环带，缺实际帽和整闭体证明。
- **R1361**：完整闭球已付1ppm/reach，但所有相位δmat<.12251D且δE=0，固定体排除。
- **R1363**：圆管内禀半径/中心线弯曲能公式，排除R1262任意重注册。需要非圆截面，不是一般不可能定理。
- **R1364**：实际固定极等条件下，精确六标记商距离√(Δ²+4H²)，覆盖反射；不自动补闭体。
- **R1365**：真正新闭球 world SHA115788fdcf0aaf48925814286f96e0c2f1e4e20eda595ffee266c99f52f537f3，Gram<1ppm、D<2.725、reach≥.2735，但 .13209929<δmat/D<.155239，δE=0。run47702363828/job146249063078/artifact16010605737 已实际冷复算成功；全证与源见正文。固定 g J24物Gram3.111e−11、J28反升5.843e−11，不能称到原1e−11容差。
- **R1366**：开放宽.012空间环带，精确共同平坦g、强C²、全时间实际reach≥.21（含边界法锥）、D₀<2.082055、δmat>.418742>.20112D₀、δE>0。run47702614202/job146249873670/artifact16009204310 已成功；C++源SHA ddf2af911f4b0cb4a45a3449b6568b32dd403cf01639e13d9b5faef87499ef1c。两个边圈仍缺同g真帽。

R1353空号不复用，R1362前会话预留不占用。旧 p12/H=.19/K14→16 没有可定位完整原源，未冒称恢复。前会话完整输入及责任见[30c6 原H](https://github.com/Rogerhu12/math-research-public/blob/30c6fa6a53dccc75fb4d5cca9ba3818968ea6acf/topics/visible-flex-larger-amplitude/HANDOFF.md)、open.md、GAPS-Astra-larger-199e704e-20261206.md。

## 已公开的新求解工具与真实运行

分块Lobatto避免不稳定传递矩阵；真实双模帽肩及完整世界接缝源在 computations/larger_block_lobatto*.js、larger_outward_resonance.js。实际 run47705523543 成功；有限幅紧凑肩 CD≈13.36、帽均值与真缝未闭，详 notes/2026-12-07-lobatto-and-outward-profile-pilots.md。

实际全帽到S4边值、独立Cauchy与改良肩源在 larger_s4_cap_lobatto.js、overshooting_cap_shoot.js、larger_s4_balanced.js。run47707783638 三路全部成功，完整实际输出/工件身份已补 notes/2026-12-07-actual-s4-cap-boundaries-and-fixed-metric-refinement.md：
- 固定 k=.4/apex2.45740312，J5→11肩Gram6.51e−5→3.527e−8；真位置缝1.423e−9、frame1.315e−8，材料幅度极小。
- 固定改良肩 dip=.5804827337038532，J20/N44每片，肩Gram7.654e−8、真位置缝3.313e−8、frame2.645e−9；模型C .51377、中心直径13.90565、环位移.31626。未付显式C²焊缝/全域/宏幅。
- S4两端迹闭合准则已在R1231及邻题R938，不重登记。

## 正在推进的真实输入

1. **闭合非圆环面直接逆设计**：computations/larger_torus_*.py 与 notes/2026-12-07-protected-cartesian-s4-torus-design.md。完整周期/S4物坐标恒等，实际Gram及曲率/法偏移/四标记约束。a=H=.30的5×5试算独立Gram .232017、实际样点C3.6621、中心D2.7092、四标记下界.59907；虽保住几何余量，度量差仍大，未认证嵌入或reach。高阶本机因资源退出，无新末态。公开workflow从解析初值重生四组厚度，解粗后再高阶。设计时g均值可变，非固定g精化；纯相移仍δE=0。全局代理另研加权binormal演化的真正八分之一周期函数边值。

2. **proper半转单侧倍化**：R1365真实正则帽允许完整正弦/余弦，腰满足N_sin=M_sin=0；调三角半径扰动使真实奇Dirichlet端口有核，再非线性延拓。已找到η=.18分支，冻结全部g后J10→20继续存在；肩Gram降到约5.3e−5，样点CD≈9.50，材料比仅≈.13332、轴高≈.00215。当前特征向量宏幅不足，正换更有效的非平肩/帽输入。新源码已保留，不把该数值枝宣称达到标准。

3. **强精确帽与真实非平出口**：一谐波GC在C=0是旧Smyth族（R938），C≠0给非CMC帽。实际C=.25、a₀=.55、cut1.1795强帽的样点Gram约1.92e−11，半对径弦变.62115，但仍有边。正求原始r″控制的全GC出口，允许|r′|>1；不再误加旋转参考的限制。低J出口虽能匹配保留的S4行，真世界缝和物Gram仍大，须更高完整角谱/合适控制，不拿有限代数残差冒闭合。

以上开放片、较小闭枝、设计试算均不是完成。继续换输入、解真实边界、冻结g精化，并在同一个最终物面上核全域Gram/全时法管/像差和材料商。
## 本轮公开复算更新

非圆环面公有run47710245315四组全部退出成功，实际高阶独立Gram .2050–.2432，三组样点CD>10，均未给等距解；完整工件/哈希回写原notes。精确强帽与proper单侧倍化完整源码及公有回放见 notes/2026-12-07-exact-strong-caps-and-proper-return.md。proper固定g J22→26误差约1.77e−6→2.01e−6，未到1ppm；下一输入改用大帽的全混合零端口平面倍化及新的非圆子午线。
## 本次重连时的规则读取

原生 push 在 b601af8593bd3a9b93bddb5e26a8b94d5b30c546 实际 pull/read 后遇非快进，立即继续rebase时连接中断。另 API 核读 e6e6398340449289cf0f4240ba36d2a2f15f261c，根/课题/定义 README 三blob均无变；此API核读不算pull。执行器恢复后继续真实rebase/push。
## 新的完整子午线环面输入

上一批cap-return公有run47711677283五路全成功，实际J26/nq160肩Gram8.344e−6而非1ppm，全部真实工件/哈希补原notes。新的40项非圆子午线同时解两侧m2返回，原始静态输入样点CD≈9.382、法弦半径/D≈.10658；线性Jacobi不是有限flex。源及实际μ=.005初值见 notes/2026-12-07-full-meridian-resonance-and-normal-chord-continuation.md。新Cartesian全周期求解改用实际全局法弦交换，原生N48初值Gram1.3477e−4、见证.0075969，尚小；非线性迭代本机exit137，公开任务继续完整校正与增幅。所有新设计仍须冻结同一g后精化。
## 后续每次实际 pull 的规则读取

最近读取完整提交 `fcda976ecf8ee8aff1dca087f52d837990435f64`；与上次读取相比，根、课题及定义 README 均无变化。当前会话逐次读取序列（提交前缀唯一）：`c895e967ff0d`, `54dbcbb773b6`, `38b4a28d92de`, `2a32ad748d31`, `9eecf417fe34`, `77ca6b799508`, `0ac6610d61fc`, `82df7715f174`, `1019b970601b`, `a066a2c63130`, `6092a3addebd`, `672ea54057dd`, `6efcf1f2e38d`, `727369d3b134`, `3fc51ff49fc7`, `8e0318d38da8`, `ab85af8c0b97`, `b9da120ce740`, `e8e481236b9b`, `b601af8593bd`, `52fd797b52f1`, `a7da3b47f06c`, `6bb232d9a278`, `fcda976ecf8e`。每次 push 前均重新 pull --rebase；非快进即重复。
