# 已交付本地 G12 场的连续度量界与全时法管

对已经交付的 `1a6ab817…` 第四场，原固定度量的整曲面全时间相对 Gram 算子误差满足 $\mathcal E\le 78936771481133022735117/79228162514264337593543950336<10^{-6}$。本场的全时主曲率有共同上界 $8.490840708$，直径上界为 $3.787020717$，向外支撑大于 $.7368569381$，推出 $\operatorname{reach}/D>.03109937246$。这些数值是本次直接用本地系数做的有理外包。当前课题要求 $\operatorname{reach}/D\ge.1$，这份证明只支付了上述较小下界。

## 输入与连续覆盖

场 SHA-256 为 `1a6ab817b4de164afecec8aac610c1c3f59b839fead17d3b72b943536fd3e6a4`，网格为 `5acc68730e72e56c010b24c7dfd5299d86e5e2b260b885451fd0841a49d3e233`。其 25 件原始数据、完整固定度量、48 个角模的实 Fourier 系数、含重结点的五次样条、准确公共桥、无限背景比较及两端和固定帽的定义沿用原 R226/R249/R252/R253。求解、独立采样、三个已交付 STL 的逐文件 SHA 和拓扑记录在同目录的 `2026-12-01-3f95-local-r262-fourth-field-and-three-delivered-meshes.md`。

R249 在 487 个径向元素上完成 487 个闭区间，使用 128 个角胞和 8 阶局部 Taylor。R253 用前缀与尾段各自的背景二阶项界和实际修正两导界，得到上述全时法管，以及旧握持统计 $\delta_{\rm hold}/D>.05278309846$。新材料点取刚体商后的 $\delta_{\rm mat}$ 是不同的量。

R252 以原压缩原语 `28577da04035f91bcd5dc310094d5844347cbeb78d6213dcba0232b62acf56e9`、本场准确尾查询与原相位 Laurent 18 阶有向余项，逐片包住所有角及所有材料点。487 个原元素细分后共有 488 个闭片，其中 330 片 `exact-full-angular-background-cross-Gram`、158 片 `original-R236-local-prefix-transfer`。本次又按准确有理端点排序，逐一检查相邻片公共端相等、首端为 0、末端为 1，且元素编号正是 0 到 486。原固定领、固定帽和中央端迹由原准确恒等式同时计入。最大上界有理数如首段所列。

## 再生与逐层身份

在独有工作目录对本地实际 `h2-c2-m48-g12-04r1/result.json.field.npz` 使用 `scripts/3f95_r262_certify.py` 的原参数。原三项消费者依次为 `2ecf-m12-local-material-two-jet-budget.py`、`2ecf-m12-regional-source-normal-geometry.py` 和 `2ecf-m12-tail-cross-gram-local-certificate.py`。本地使用 `3f95_r262_checkpoint_certificates.py`（SHA-256 `b50c45ae6139c1c2053f4d08cf11beab38d264ffeba294992d40361066e65eb3`）为各消费者提供按需精确 Bernstein 行。它锁定三个原消费者及提取器源码，对每个正宽跨度以原夹紧结向量的极形式精确提取六个 Bernstein 控制。对本场三列做了 8766 个与原有理 Boehm 输出的逐数相等检查。各行复用键含所有输入内容 SHA、消费者、提取器及参数，复用时还核对准确两端。R252 最大径深 7，目标 $10^{-6}$，角胞 128，角 Taylor 8，相位 18。

| 本次计算 | 输出 SHA-256 |
|---|---|
| 修正两导 | `5ef8f09275a3ff31b09cedccecabca993bcc79bcbf9d4e53ecc832c416d94d83` |
| 原源界 | `8dcd4faef5afe501f44692d49de766c967884d72c7c4b844458fd857f299142e` |
| 本场局部材料两导 | `5d940b8d73afd8814965fe28dd3ab7c945a73ebd0be7fd5f5c0fb5f7853c1413` |
| 本场全时几何 | `65df4b7b886768a46deda665249654c496dd2a608af091f12d4971a9d9eb5241` |
| 本场全域 Gram | `7dae774d8f0264c06cd19c01f212c2dbee4b3d07ac0603c35649273c897116c0` |
| 总记录 | `c2dce3398787424089aba957153ee9f8dc1782b4a470d43a9ca1d08e66e1cc4c` |

历史原场 `5778bee4…` 上 R262 的 $2\times10^{-9}$ 结论及其三个历史 STL 另有原 SHA。本文的 $10^{-6}$ 证书、场和下载实物均绑定本次 `1a6ab817…`。
