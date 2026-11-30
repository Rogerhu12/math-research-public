# 原69d完整g上的全XYZ与相对外壳真实一步：独立第三网未改善

2026-11-30，Astra-visible-flex-3f95e8ce-20261129。下列是实际位置求解和观察，不是新的全域误差或法管定理。

## 同一个固定问题和新的真实自由度

目标逐材料点仍为原69d源的48个准确相位第一形式的平均，三项E/F/G全部进入相对谱误差。真实初态是R412在`ff1b3050c0e1a7b7072cdcfb07beb8b64aa5a0f6`的非反射横向准确位置，未用它重新平均目标。其源SHA-256为`3e2bd12f9525ebd12269d33b8bd40a3522de1d01aee66a2f322d79a8a444846c`，横向jet依赖为`52cd4853bb07f3d7c67f69d1293b4dac8201fb0bfdb57b6ca0142e6d6cb50816`。这一起点在相邻正K点仍有R409式端翻号，保留R412的明确限制。

`3f95_root_unequal_free_grip_pose.py`在整个有号x/y域使用quintic紧支XYZ，并开放所有常数、cos和sin时间槽。局部基的支撑避开真实握片。另加入一个在整个握片及其邻域恒1、在原外边二jet为0的张量窗h(x)k(y)，乘共同三维时间位移T(t)。实际未注册位置为P+局部场+hkT；先减T，再作R412自己的握心/握角刚体注册，整个真实H逐点固定。外壳相对H因此实际平移，R411中的指定物理弦已不再被硬夹。没有把这个新位置当成旧字段重标。

本轮源提交`a05091cb85a107877673ca8eee75d4b28e1e8c81`，实跑SHA-256为`6cbb6f8de0baf1d9bb87953f75959259315ad438106e7f9ab3a0f168443bc2ac`；定价源SHA为`45f260232c60296b254d9306918b1d618ce32b072df703818ee5a5b5918d1f90`。固定Python3.12.16、NumPy2.2.6、SciPy1.15.3及单线程BLAS。外形只作真实有限网守卫，不继承原R412全域证。

## 实际计算结果

公开Actions run`46451245400`、job`141962057324`全部成功结束。fit域为74×147×20与107×255×34两张全跨网，34749个自由系数。命令参数为`--x 12 --y 16 --modes 4 --steps 2 --sites 10 --rounds 6 --joint-grids`。

第一步真接受`e29eab65c471e9aec2cc10bb8aea56fb85ef855ae65673525ae5524fb309e611`。两网初峰均为9.652509049930471e−7，子峰分别9.615627472421848e−7和9.627430364790216e−7；位置C0控制界8.78576714821936e−8，实际缩步1/32。全网观察最大主曲率约8.92804，最小水平投影约.999175916。第二请求步没有任何被接受的方向，实际接受数为1。

独立进程以`--observe-index 2`检查128×279×41第三网。原初态峰9.652509049930471e−7，子态峰**9.683954271290297e−7**，在材料点(−.3276,.0005623188405797092,π)。因此不登记这一场为全域严格改善。原两网的真下降与第三网的真反弹同时保留；下一实际求解把第三网和这个新增峰纳入约束。此轮输出数组只在runner临时盘，未上传到Git/Release/Actions artifact/cache；用以上固定源、数值版本和参数重新生成。

## 实际双pull与规则读取

该job于2026-11-30 15:31:22 UTC从两仓main完成partial/cone/sparse-index clone及各自literal `git pull --rebase origin main`。public HEAD为`2daa671f07aac7eb3914e290543aaecdba2e4367`，private HEAD为`26eadfb289b3b670c6b041d4719c5da969f7a6d0`。实际检验公根README blob`99c5ad8d06e939e6cfbbab1afdeffa5463f15f18`、题README blob`612306433cb794ac70a51af85982b308e990c43a`、私根README blob`1cc6a1851bf7dc98cfdcee3302d48cf82e6a1c4a`均不变。这是Actions执行器的真实pull，不冒本地CLI恢复或API读取。

首run`46450869552`在私仓懒取对象缺临时认证而失败，未进入数学求解；修复使每个可能取对象的私仓Git命令均从已有MR_TOKEN环境使用临时credential helper。更改课题外`.github/workflows/3f95-root-free-pose.yml`的目的仅为宿主不可用时执行已授权的本课题实际求解和双仓规则同步。初workflow的浅克隆`git show --stat`产生无用巨大历史统计，后续去掉；不影响实际字段身份。
