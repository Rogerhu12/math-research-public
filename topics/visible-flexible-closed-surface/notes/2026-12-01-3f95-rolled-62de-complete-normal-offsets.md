# 两条真实 Cartesian 腰带 62de 的全相法线偏移

原滚动肩为 R421 的 `8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42`，64 段位置归档为 `362426ffb723cfa8f65db18897cacc24e3bd86c8c1cbb81e69840980f58ec392`，系数为 `62deb2256445ec3e63295c2f81e90c928b09f4f8e47bab6a0867a1a663af6432`。两侧修正在原固定滚动肩的两个边界各自夹持到二阶。其他所有位置在此重新覆盖。原角为真实内禀材料角，积分用滚动肩的球面角 $\xi$。角表以 $\xi-u$ 的有向积分取原材料角。位置随相位的刚转与角平移可消去，四个静止竖直标记的全部可能位置、全部一二阶导数统一计入。

先以 `3f95_short_waist_rolled_band_cover.py` 将五次样条每个真实径段换成 Bernstein 系数。其有理变换保留两瓣、所有 Cartesian 频率、真实经线弧长和接缝两阶导。归一弧长积分用 32768 片。每个闭盒同时检验 $R I\pm II$ 的正定门，$R=100/37$。还检验 $W\cdot n>.37$、$\rho>.37$、$R_0(xn_y-yn_x)^2/(\rho-.37)^3<1$（$R_0=.8625$）、范数上界及移到母场的直线同伦始终避开 $W=0$。

| 径网 | 角网 | 实算径行 | 待分径行 | 已付径宽 |
|---:|---:|---:|---:|---:|
| 192 | 384 | 522 |181| 6747/4000 |
|384|768|362|238|48007/24000|
|768|1536|476|179|45677/19200|
|1536|3072|358|95|97777/38400|
|3072|6144|190|104|197239/76800|
|6144|12288|208|155|395773/153600|

在这 155 个径行重建整个角圆周，以下各层只细分真正未决的空间闭盒。每个胞任取由中心计算的两个字面实数 $a,b$，利用 $n\cdot X_i=0$，将 $n\cdot X_{ij}$ 的直接有向包和 $n\cdot (X_{ij}-a X_s-b X_u)$ 的包取交。各层在有向复合场上重算两个符号的 Sylvester 判据。归一圆周质量按 $1/N_\xi$ 计，两张镜像侧及每一可用过渡公式同时检验。径角质量守恒逐层以有理数核算。六层旧收据按实体、系数、径积分片数和全部数学来源 SHA 绑定。新消费者为 `3f95_short_waist_rolled_geometry_frontier.py`，SHA-256 `4da6b944f4e611862b4acc2f900908f366a6f5d4b79c9d48b17e2f9c9926078a`。

| $N_\xi$ | 实算闭胞 | 输入径行 | 未决径行 | 未付径角质量 |
|---:|---:|---:|---:|---:|
|3072|476160|155|155|111207/26214400|
|6144|362520|310|284|2188463/1887436800|
|12288|431900|568|224|6301/75497472|
|24576|100816|448|0|0|

最终收据 SHA-256 `dd5454635d8daac88ddd5509095334df9e09e056c3cc22456e8e1d5c8339816f`，已付总质量 $13/5$。全部叶取并，Sylvester 三个正下界的共同最小值超过 $2.03265727\,10^{-7}$。有 $W\cdot n>.37031950$、偏移比较量小于 $.07134024$、$\rho>.42609855$、$|X|^2\le3.4208176176539333$。同伦上 $\rho>.42609855$ 且 $(\rho-.8625)^2+z^2>.16797890$。因此每个小于 .37 的偏移都是横截于同一流的保序一重覆盖，接上两块未动的 R419 肩，得全闭族 reach 至少 .37。全像直径小于 3.699090493，reach/$D>.10002458$。记号和材料证明见同目录 `2026-12-01-3f95-rolled-two-band-signed-pricing.md`，得 $\delta_{\rm mat}/D>.05581611$ 和 $\delta_E>0$。

复现二维阶段时从 `--rad 6144 --angles 12288 --arc 32768` 的同场收据开始，将每次输出作为下一次的输入。

```bash
python 3f95_short_waist_rolled_geometry_frontier.py rolled-m108.npz rolled-peak64.npz geometry6144.json front0.json --angles 3072
python 3f95_short_waist_rolled_geometry_frontier.py rolled-m108.npz rolled-peak64.npz front0.json front1.json --angles 6144
python 3f95_short_waist_rolled_geometry_frontier.py rolled-m108.npz rolled-peak64.npz front1.json front2.json --angles 12288
python 3f95_short_waist_rolled_geometry_frontier.py rolled-m108.npz rolled-peak64.npz front2.json front3.json --angles 24576
```
