# 新实际 whole-MW 成对 Cartier 与 CM 旗标探针

日期：2026-11-28。数学程序仅在本公开仓库既有 `serre-current-exact-research.yml` Actions 执行。

## 对象与固定边界

本次只读 R1233 新定义的完整 actual whole-MW 法向及其成对 odd-Q 族，固定 p=59,71,83，不扩素数窗口。此前 actual CM cross-Gram run46195606859 已完成，不再调用其 one_prime、不重读旧交叉值，不重跑旧 SS log、jet 或 WZ。复用该脚本的通用有限域/多项式函数只为记录同一原基；import 时其主程序不会执行。

原数学来源为 R1220/23 的主拟极化、first-PD 与 canonical Gram，R1224 的完整 MW 消去，R1229 的实际两块 Cartier，R1233 的完整 period、两deck相对号、成对 n 步界及同盘判据。这里不以一个component的非零取代whole法向。

## 完整读取与交叉检查

1. 用原 Q 构造 K0=(1−B)^(4n+2) Q^(p−3)，读取 A_C/B_C，核已证秩、TA核。穷举原 Fp² 中全部简单SS根，保 canonical Bs²、Frobenius s→s^p。
2. 构造两个完整 Gram 块，核对称、可逆、Frobenius固定及 G+B_C=A_CᵗG−。每个基输入、每个SS根另以原 first-PD Q 公式核 Cartier块，不能由同一矩阵自证。
3. 完整原周期 L 的两个独立读法：有限 Lagrange 系数式，以及 Y=X(G/F)^3 的逐阶反演和直接复合。核两个已付源校准值，但不把这称新单位结论。
4. 解原两块 t±，同时迭代两个相应 Q² 块。只将完整 b²t−−t+ 的 D-return 取 b=1 的 n jets；另外记录各分量是否零以发现抵消，不从单分量推出结论。
5. 取 j=0..n−1 的完整矩阵，输出秩及最后基向量是否入像。多取一列只核已付 paired n 步界，不扩到无界搜索。接受零秩、目标不在像、完整首法向轮廓零等结果。

## 运行与输出

标准CPython，无依赖安装、网络或文件写入；110秒硬时限，workflow wrapper 120秒。脚本无参数，只固定三个素数。新脚本及所import的辅助脚本均由workflow SHA256核；两个README亦核。数学MD及本方法的SHA仅是请求元数据 pins，因为既有sparse checkout不含这些新MD，不能称runtime核。

标准输出只含五行JSON：固定范围、三个素数的小摘要、elapsed。数组仅驻运行内存并生成摘要SHA256，不上传raw、artifact或Release。退出零须所有结构/独立周期检查通过。探针只能提供有限范围证据；即使最后列入像，也不外推全p或Serre完成。
