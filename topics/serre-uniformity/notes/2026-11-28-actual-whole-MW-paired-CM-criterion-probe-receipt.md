# 新 actual whole-MW 成对 CM 判据：公开 Actions 回执

日期：2026-11-28。此为固定三个素数的真实执行证据，不是一般素数结论。数学程序只在本公开仓库 Actions 运行。

## 来源、范围与执行

- 原方法：[完整两deck/period/CM判据](2026-11-28-actual-whole-MW-paired-CM-criterion-probe-method.md)，数学定义及充分条件见 [R1233](../results/R1233-actual-whole-MW-Cartier-period-and-paired-CM-criterion.md)。
- Source commit：`e7241b4274038dbaf7b244b333615fee30a36bc3`。
- [run46199170720](https://github.com/Rogerhu12/math-research-public/actions/runs/46199170720)，job `141147258821`，attempt 1。
- Job于2026-11-28 22:57:04–22:57:12 UTC执行，全部steps success；数学步骤22:57:11 UTC，退出0，脚本自报0.222秒。
- 新script `r1233_actual_whole_mw_cm_flag_probe.py` SHA256：`54f0ddfe59be5caf43a0bea243854486b6bc36c52e774f88da99af6975f213c2`。
- 只import旧script的通用函数，其SHA `bbe1f1ebd43018eddf7175628990d812002c41c52c919078c7ac2e885d926ca0`；未调用旧probe主程序。两脚本与两README均由实际workflow核SHA。
- 方法SHA `0bfc07c93e5bbddb11492cdd4e38d8129be26db5a3abe64efe87d17da1ade0c1`，请求SHA `8710e6008f26c697b3c2c1a0141adde563da891eda9405d9ff23254776058329`。数学MD hashes只为metadata pins，未冒称runtime校验。

## 实际完整读数

| p | n | 全SS根数 | 原Q逐基逐根核对 | paired轨道秩 | 完整CM jet秩 | 最后jet列在像中 | 首whole法向CM次数 |
|---:|---:|---:|---:|---:|---:|:---:|---:|
| 59 | 9 | 28 | 532 | 9 | 9 | 是 | 9 |
| 71 | 11 | 34 | 782 | 11 | 11 | 是 | 11 |
| 83 | 13 | 40 | 1080 | 13 | 13 | 是 | 13 |

每个素数的两Cartier块秩为n，两Gram块秩为n+1与n；原TA核、canonical Bs²/Frobenius、自伴矩阵关系均通过。完整周期的有限Lagrange读取与独立反演/复合全部相等，两个已付源校准值吻合。

两个单独component的首jet列各非零，但实际判据使用它们带原相对号的完整和。成对族 j=0..n−1 的秩及jet秩均为n；额外一列仅核R1233已付n步界。不存在将两个独立轨道任意混合取系数的操作。

R1233的充分条件因此在所列三个素数的同一原c1圆盘得到执行验证。这个结论仅关于该已支付圆盘和完整MW族，不给三个模曲线的所有有理点分类，也不排除一般p的秩退化。主目标仍OPEN。

## 小摘要与可复核性

五行JSON stdout SHA256：`85a9d58eaad193a41af3cb29ed7b198f8d7ac43fa46240b34694add3c1e4794f`。hash只取BEGIN/END之间五行JSON，逐行去掉Actions时间戳，保原JSON字节和行末LF（末行亦有LF，含elapsed=0.222）。不含shell回显、REQUEST或其它步骤日志。

三组有限源摘要（数组只驻Actions内存，无raw文件）：

- p59：`53bfcd7e5e36e3246b34fc542896180c874d49e2b58be79b6e91a8262adda5e6`。
- p71：`25f24c2c2c73a535b92a4569a7b3c351b3c8d0e076bc6bed28783dd5f171df29`。
- p83：`d90c0e1cec5ffa08672119b052df98eb92cfa9648d5e7047ca69b7d1a91e7a6d`。

不上传可重算raw、artifact或Release；不重复本次固定窗口，也不把有限rank当全p单位。继续一般p的真实paired cyclicity与原CM jet非退化证明。
