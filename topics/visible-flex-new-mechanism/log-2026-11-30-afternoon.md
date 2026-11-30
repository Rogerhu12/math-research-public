# 2026-11-30 午后研究日志

接 [前一续卷](log-2026-11-30-continuation.md)。因单文件100KB上限另起本页；已刊结果与原始运行链接保留，不增加前置流程。

## 2026-11-30 13:53 UTC｜两静帽的真实初始位置与全壳同材料变化

H12从真实H9累计44态独立启动：固定800b材料，γ(y)/a(y)同时释放两静帽初始yaw/轴向位置，完整六迹及帽点/法向/实际D随候选一致改变；在每个时间族中H仍逐点不动。两工作网/50×57独立网，全半转有限空间对双序法球，原坏点、同源两色宏观及新的双内球半径必要门一起读。每条单变量有限Gram双支真实求交、共同系数凸行和实际全壳再测；G逐纬不变不代表E/F已解。尚无实际新接受，不授全域资格。

源码9dbdde6d/63db708a/11f7e7d5/e5b79ba3，实际44态恢复7ae6600e及全时算子e31b9a53；参数478d329b、公开visible-r935-free-stationary-grip-poses-and-the-whole-sphere.yml。只恢复H5/H6/H8/H9的已保存真实系数，不重跑父求解。完整数学见[双静帽同轴布置](results/R935-releasing-the-stationary-grip-positions-on-a-common-rotation-axis.md)。

## 2026-11-30 13:54 UTC｜B真峰恢复、C三次联合变化与倒数径向后继

**R940B：同一单硬帽/自由下端材料。** [真峰修复与三耦合步](notes/R940B-the-actual-whole-ring-curvature-repair-and-three-coupled-updates.md) run46426894514/job141876055618已成功：全圈宽.24/gain.65修复旧4.663峰，κτ1.37477→.86945；再三空间+图步.085/.085/.22，合4空间3图/1721470912236ns。官档15384814333/1973038B/SHA510b9870af577866a6731633cff7ddfd4513836760c8a02aa202073f0eb6ac88。8全网/149邻点η≤.30070201，D10.18818058、κτ.87003808、两序全时有限球−1.2310541e−8、held3.07136049、partner+.18395728。连续reach/度量仍未证；下一大分布Cartesian二阶场直接用此实际态，不再复跑原峰。

**R940C：独立宽帽和收腰固定新g。** [首实返](notes/R940C-first-three-physical-and-three-material-changes-on-the-new-fixed-metric.md) run46430081435/job141887193521：3空间3图/124547156377ns；官档15384133116/13533B/SHA3f1b6f2e968d92c25e9ef62020f13df9e5606a923b409d6488cbafe70dca32cf。49×101 η.492374，D10.19052343、held3.15853242=.309948D，κτ1.12145466、球+.0007575662，仍厚度失败。固定D(t)=2.37+.5(1−S7)−.9sin⁴、v=1+sin⁴/20、m²=v²+D′²；精确闭参照宏动0，新g不借B资格。下一倒数径向真实空间场已投：保旧49×101/137峰/上肩(.45,0)→(.35,0)真内球弦，新59×151；同中心支撑、二形矩阵/全部三Gram与本态D/宏动一起测。

[共同星心法向管](results/R940-a-common-star-center-for-the-entire-two-sided-normal-tube.md)已证明：C²浸入S²若全域h>r、r|κ|<1，径投影为单叶覆盖，平行壳径函数随s严格递增，故嵌入/reach≥r。真实Y=c+(X−c)/u有精确支撑SOC和二形仿射矩阵充分行；有限格仅其标签，不能授连续资格。

新源码9861098d/5118f1d1/ec7aa536，公开visible-r940c-true-inverse-radial-shape-and-normal-support.yml；只恢复C三步官档及原B物理供体，新增科学只在该公开运行。
