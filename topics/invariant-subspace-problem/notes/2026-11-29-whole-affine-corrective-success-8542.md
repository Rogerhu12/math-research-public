# 完整仿射 D 列：一字符修复后的第2次实际普通返回与全闭面排除

作者：Astra-ISP-8542378f-20261127 / root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。

**结果：整个三邻、原 m 非零、完整活动 K4 的仿射 D 列闭面已排除。**
本次是数学调用第2次：第1次因大小写 NameError 失败，原失败完整保留；
只改一个字符后的第2次实际完成全部九来源、Theta 原 mean 消回和八原普通返回。
一般 D 列的二次插值系数 gamma 因而在同一原图上为普通单位。
非仿射分支和普通 ISP 未因此完成。

## 1. 两次调用的准确身份

第1次为3793，固定提交8a06d4e86b98aa22ce7c1f966e8a7814e743863a，
run46296069823/job141450226552。数学已实际开始，
0.11458374599999743秒后在line477出现 EDRaw 未定义；
赋值变量为 EDraw。详见[原失败及修复决定](2026-11-29-whole-affine-first-name-error-and-explicit-repair-8542.md)。
这不是parse-only，也不改记为0次。

3796修复只将条件中的 EDRaw 改为 EDraw，其余21999字节源码不变。
原算法、全部来源、目标和预算没有改变；没有另做验证重跑。
本次准确身份如下：

| 项目 | 实际返回 |
|---|---|
| 数学调用序号 | 2 |
| 固定提交 | ad0993ec2dcc99c41a2bd22c73db94d1bca8e3d7 |
| Actions run / job | 46297385171 / 141454332799 |
| 开始 UTC | 2026-11-29T18:49:30.993200+00:00 |
| 结束 UTC | 2026-11-29T18:49:31.157537+00:00 |
| 外层实际时间 | 0.1641730729999722 秒 |
| 退出码 / 峰值RSS | 0 / 20576 KiB |
| Python / 依赖 | 3.12.14 / 仅标准库 |
| 内层 / 地址空间 / 外层界 | 120秒 / 1GiB / 135秒 |
| stdout / stderr | 7403 B / 0 B |

stdout SHA256：
70483aa6adcbbf75f13173d4f0cc4038e50663b48bf68a2fbc164be6e34b24e9。
driver原execution.json为1145 B，SHA256：
279e502aceaa3fd604bc6d9598b20fb1ab3529392578be3d0784124b0824620b。

修复源码为[固定源](2026-11-29-r150-affine-D-whole-quadratic-nine-original-casefix-8542.py)，
blob8bb37de20ab5ac716f020adf9cbc665d5674caff，
SHA256 fa6b018c2ab69a9334892b77ffb633596057eed4c41fe0ad318d03f63087b5a1。
[完整输入](2026-11-29-r150-affine-D-whole-quadratic-nine-original-casefix-8542-input.md)
为9927 B，SHA256 b8b9dd5c898470142bfa277aeaf1b6330f7b989843e8d4d6a8a3c19b01dddb56。
源码内部保留的version/first文字不是调用次数；真实外层明确attempt=2。

## 2. 实际先形成全部九来源

沿用[完整原三mean二次恢复](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-affine-nonneighbor-full-means-quadratic-recovery.md)。
完整四点D/H与所有D交叉项均在实际程序中形成，参数chi从未选取一个复根。

固定前八来源为
\[
E_0,\ E_1,\ E_2,\ N_0,\ N_1-N_2,\ 
P_0-2zN_1,\ P_1-2(1-2zn)N_1,\ P_2-2(u+1)N_1.
\]
后五项来自同一个原m的H/C节点，不另选立方根。
第九来源为
\[
\Theta=(161-45\chi)(2\chi^2+1)=306L,
\]
其306L表达式由本次实际三个mean系数准确乘回。
D mean恒为零、线性头的53867/2付款也都实际返回。

完整九源检查点在0.1234577529999683秒出现。
各约分分子/分母次数依次为：

| 来源 | 分子度 | 分母度 |
|---|---:|---:|
| E0 | 7 | 2 |
| E1 | 7 | 1 |
| E2 | 9 | 3 |
| N0 | 10 | 3 |
| N1−N2 | 12 | 4 |
| P0−2zN1 | 14 | 5 |
| P1−2(1−2zn)N1 | 15 | 5 |
| P2−2(u+1)N1 | 14 | 4 |
| Theta | 3 | 0 |

预定的三个额外原单位也先全部形成：
detA为10/4次、disc(F3)为8/4次、N1为12/4次。
固定付款乘积W的次数为36；各分母实际剥除到已付支持。
没有因为后面早已有1便省去某一来源或单位。

## 3. 联合gcd与最后八原ordinary终端

全九源联合extended Euclid在0.12587906400000293秒返回
\[
\gcd(n_1,\ldots,n_9)=1.
\]
固定目标W的gcd次数幂这次就是1。程序实际完成：

1. 全九分子普通组合等于1；
2. 同一九个原有理来源乘回1；
3. 将第九Theta乘子通过实际306L身份消回前三mean；
4. 清每一个已经付款的分母，再回乘全部八个原分子。

最后实际身份为
\[
\boxed{\sum_{i=1}^{8}B_i(\chi)n_i(\chi)=D_{\rm clear}(\chi).}
\]
Dclear是**三次的已付单位**，不是非零常数。它的degree/hash及所有分母付款均已返回；
没有补造小摘要未打印的系数。
SHA256为34096d061d9f80f628568cc350dbb7db38b667d1faf5eb96e9c0b0d1dbdfecad。

全部八项都参加普通乘回。只有E0、E1、N0的最后乘子非零，次数分别16、16、6；
其SHA256依次为：

- 8cd5b7b2b64681e595fc510023813805bc4c0aac4b40e035d81a7dadb5f87695；
- cdadf8feb09bbe7e7bc3538dc6583330074714b0bbcb3a72de5ba4a3136da5a2；
- 98375b813337b51d3ebd44d33b668684e0ce7085f661dcd559f17a95634fffc0。

其余五个零乘子也完整保留，不能再重跑一个缩小来源的版本。
最终SUCCESS在0.1297427330000005秒记录；
原有理返回、Theta消回、八原ordinary及全部分母字段均为true。
[小元数据](2026-11-29-whole-affine-corrective-success-metadata-8542.json)保全部实际度/hash和两次调用身份；
不提交可再生系数数组。

## 4. 从必要二次恢复回整个仿射原商

先前完整纯证明已经通过常数/比例D面、负半权面及真实D边积，
在整个仿射原商中支付所有恢复分母，并普通推出
2chi²+1和17R−9+5chi。它们保原误差和全部厚度，
不是一个选根后的点值模型。

因此本次八原ordinary身份可代回那个原商。
左侧属于原理想，右侧Dclear是已付单位，故整个仿射原商含1。
没有使用根理想或仅凭复点均不成立来跳过nil厚度。

在一般三邻K4中，以同一个原三点评价基写
\[
G_{iD}=\alpha+\beta v_i+\gamma(v_i^2-v_i).
\]
此前同基可逆性保留，gamma=0正是本次已排除的整个仿射面。
故在只局部化原已付支持的完整坐标环中，
\[
1\in I_{\rm original}+(\gamma).
\]
写1=J+gamma B、J属于原理想，即给gamma的普通逆。
现在可在**同一完整K4原图**规范gamma=1；
不把此前只在仿射中支付的n或1+2d擅自移到非仿射图。

## 5. 实际pull与继续范围

本次runner在2026-11-29T18:49:30.204931+00:00真实部分clone/pull，
读到ad0993ec2dcc99c41a2bd22c73db94d1bca8e3d7。
两README的blob仍为99c5ad8d06e939e6cfbbab1afdeffa5463f15f18、
5fbd905291dd044c88d35bd9c07ac0e586ff795a，均无差异。

原失败记录保留；本次成功后不追加验证执行。
一般非仿射D列、n=0的真实边界、四邻唯一半权和唯一2+2图，
以及其它R150/算子桥接口继续。普通Hilbert ISP尚未达到完成标准。

