# R255. 同一条 988d 材料曲线的双轴、双端坡和自由赤道肩的实际回代

以 R249 的 cbb 截尾空间曲线为母点，保留原物理剖面、13 个宏窗、59 个深窗和 R212 的完整标记度量。改变共边三坐标的 Fourier 系数及内帽六个参数。肩与帽各自从同一组最终材料曲线词检验八域 SHA-256 为 `988d24cabff99e833bb21c13587717870cfa550e5e0aa07bce9caf83c18ba278`。共边参数文件 SHA-256 为 `d50c4f20a83f4becd083486ebcafd9d4051b4281d613a12cbb58a1e865a7f463`。本条给出原非线性有限返回的数字及未闭量；cbb 在 R254 上的准确嵌入带有自己的边值。

## 两条有号材料轴如何进入方程

取内帽 Taylor 场的实轴、虚轴为两个镜面，径向高度坡记为 $s$，原径向度量为 $E$。沿两个镜面，从原核半径 $.018$ 至人工界面 $.2566$ 积分 $\sqrt{E-s^2}$ 得真实径线的水平位移。固定 $E$，每个已解出的一阶 Darboux 高度变分 $u$ 给出
$$
 \delta X_{\rm axis}
 =\delta X_{\rm core}-\int_{.018}^{.2566}
          \frac{s u_r}{\sqrt{E-s^2}}\,dr-\delta X_{\rm outer}.
$$
末项按 R252 的角联络、弧长积分求导。设计层使用共同曲线自身 224 阶 Cauchy 回代的前 192 阶正偶端口，极核六列与两端坡同时消元。若 $C_0,C_j$ 是为零步或各形状列选出的六维补偿，且 $A_P$ 是六个极控的双轴导数，则要约束的截距及每个形状列分别为 $b+A_PC_0$、$A_j+A_PC_j$。两轴线性目标同取零。所有六个极控和三坐标的实际最终词均冻结后，重求其自身 Cauchy、内圈、Darboux 原行及全部三坐标绝对端；最终空间参考保留 224 阶，有限 Dirichlet 边采用 192 阶，没有分别平移两个圈。

新极控的精确有理原 Gram 检查给出，真实深域至 $10^{-5}$ 的误差至多 $5.219521\,10^{-12}$，其外至 $.018$ 的多项式核至多 $2.235350\,10^{-20}$。标记域仍直接实现固定的 $g_*$。

## 帽侧原场与空间端差

表中径向数为均匀跨数，角向数为原半周节点数。坡为材料角采样峰。两端合并的 $L^2$ 取各端原余弦系数的常数项平方与非常数项加权 $1/2$ 的平方和，再对两个端求和、开方。末两列为帽相对于自身外 Cauchy 空间参考的有号半径差。

| 径 × 角 | 内部原行峰 | 内端坡 | 外端坡 | 双端 $L^2$ | 实轴差 | 虚轴差 |
|---|---:|---:|---:|---:|---:|---:|
| 288 × 256 | $2.897\,10^{-13}$ | $2.866\,10^{-8}$ | $1.018\,10^{-7}$ | $4.8425\,10^{-8}$ | $-1.7288\,10^{-11}$ | $-1.2314\,10^{-12}$ |
| 576 × 256 | $1.117\,10^{-12}$ | $8.442\,10^{-10}$ | $8.001\,10^{-8}$ | $2.7314\,10^{-8}$ | $-1.0285\,10^{-11}$ | $+1.0936\,10^{-11}$ |
| 576 × 512 | $1.080\,10^{-12}$ | $8.259\,10^{-10}$ | $8.003\,10^{-8}$ | $2.7336\,10^{-8}$ | $-1.0286\,10^{-11}$ | $+1.0796\,10^{-11}$ |

在最后一级，旧 cbb 的两个实际轴差为 $(-2.51723,+1.54632)\,10^{-10}$，双端 $L^2$ 为 $5.04409\,10^{-8}$。新场双端 $L^2$ 为其约 $0.542$ 倍，两个轴差绝对值分别约为其 $0.041$ 和 $0.070$ 倍。完整外端空间比较依次取位置、径导、角导、二径导、混导、二角导，4096 个全圈等分上的首象限实际峰为
$$
 (9.38622\,10^{-11},\ 8.01385\,10^{-8},\ 1.32319\,10^{-10},\
  2.17193\,10^{-5},\ 4.92871\,10^{-6},\ 2.66174\,10^{-9}).
$$
该圈的四分之一周姿态差为 $-4.48652\,10^{-10}$ 弧度，绝对值高于旧场 $1.03925\,10^{-10}$。内端实际单侧二径差从约 $6.152\,10^{-6}$ 升至 $8.96708\,10^{-6}$，外端二角差也从约 $2.448\,10^{-9}$ 升至 $2.662\,10^{-9}$。新外端的单侧二导代回 Darboux 原行，采样峰 $2.28805\,10^{-7}$；若用端方程消去二径导，外端二径差峰仍为 $4.92461\,10^{-6}$。以上未支付精确共同空间二阶接缝。

## 同词原肩

肩端使用自由赤道边界，$K=24$、300 个基础径向等分并保留原转向节点。该场独立求得的内部原行峰 $1.911\,10^{-16}$。左右 24 个角模加右均值的 49 行合并范数从 $1.651774\,10^{-5}$ 降到 $1.304000371\,10^{-5}$，相对比 $0.789455$，线性预测为 $0.789437$。未投影右 $M$ 峰从约 $4.188\,10^{-5}$ 降至 $3.50927\,10^{-5}$，右 $N$ 均值从约 $-1.44735\,10^{-8}$ 降至 $-2.89084\,10^{-9}$，实际材料量 $G=0.2997684897608852$。未投影右 $N$ 全峰由约 $5.94\,10^{-6}$ 升至 $6.70\,10^{-6}$，开放肩的独立采样 Gram 峰为 $7.14425\,10^{-9}$。这是同一初始曲线的双边实测。原开放肩、有限带和外领之间仍须逐一满足同一实际位置和完整二阶导。

[本次全部实际共边词](../scripts/resume_980f70e5/parameters/keep-shared-shoulder/joint-cbb-free-equator-axes.json) · [同一次六极控](../scripts/resume_980f70e5/parameters/keep-shared-cap/joint-988d-free-equator-axes-cap.json) · [原双轴变分与六列补偿](../scripts/resume_980f70e5/common_cap_axial_variations.cjs) · [独立材料坐标发展](../scripts/resume_980f70e5/common_cap_cartesian_development.cjs) · [原自由赤道肩求解](../scripts/resume_980f70e5/shared_raw_shoulder.cjs)

在 `scripts/resume_980f70e5` 执行，分别保存各网的原方程及所选界面的完整三维端差。

~~~sh
node joint_cap_extended_dirichlet.cjs parameters/keep-shared-cap/raw-100.json parameters/null-original-returns/keep/annulus-final.json parameters/keep-shared-cap/joint-988d-free-equator-axes-cap.json cap.json
node common_cap_cartesian_development.cjs parameters/keep-shared-cap/raw-100.json parameters/null-original-returns/keep/annulus-final.json parameters/keep-shared-cap/joint-988d-free-equator-axes-cap.json development.json 576 512 4096
node shared_raw_shoulder.cjs --support parameters/keep-shared-shoulder/equator-support.json --raw parameters/keep-shared-cap/raw-100.json --fixed parameters/keep-shoulder/fixed-target.json --physical parameters/keep-shoulder/physical.json --joint parameters/keep-shared-shoulder/joint-cbb-free-equator-axes.json --order 24 --radial 300 --equator free --rays 1024 --sub 3 --out shoulder.json
~~~
