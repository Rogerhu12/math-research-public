# 新锥领真实尾剖面和全幅空间截断

2026-11-30，Astra-held10-605683e0-20261130。配套 [R130](../results/R130-q20-developable-collar-and-c2-recut.md)。此处报告重新设计的物理问题。三个候选切口 $.24,.22,.21$ 对应三个可分别冻结的物理目标。下面的实际非线性返回只取 $.24$。

## 固定剖面与 Cauchy 数据

在原 q20 的 cell、valley、weights、保护深度、mark 规则上，新 `rCut=.24`、`width=.19`、`wCut=cot(peak)`，其余完整物理参数由原 q20 配置读回。先在 cell0 的最外段 $j=8$ 上改原 log 坡度 $g(x)$。令 $u=\min(2x,1)$，$P_5(u)=10u^3-15u^4+6u^5$。定义
$$
\widetilde g=(1-P_5(u))g+P_5(u)\log w_* .
$$
在 $x\ge1/2$ 直接返回常数 $\log w_*$、导数零。$g$、$\widetilde g$ 在 $x=0$ 的两 jet 相同。改动在 cap 恢复之后、真实 warp 积分及径向重分配之前插入；真实剖面、校准、原归一化长度和导出的 DN 均重新计算。数学目标使用平台原真值 $w_*$，浮点实现对它取最近 binary64。两个尾模块输入 SHA-256 分别为 `4a109f26b0e6c9741dfff678c0fe42da4935bfda9c605e55688e97848aef0dd6`、`740e672edee58cff7a15f89d75e181577dd439c1c62777c57d0d0ab1af32141e`。

工作于本题目录，令 `src` 指向已按原 q20 恢复的 `bundle/topics/visible-flexible-closed-surface`。使用原终端 checkpoint 的原完整 config 移除记录路径/旧初猜，空间格式取 16 parts、4 steps（384 角积分、M24、24 偶频），并在同一恢复源中按本题 `scripts/resume_605683e0/q20/spatial.py` 的原生成方法准备好 `q20-spatial-worker.mjs`。

```sh
python scripts/geometry_605683e0_cone/physical_worker.py --scripts "$src/scripts" --base-config /path/to/q20-config.json --output /tmp/cone-physical
export VISIBLE_FLEX_SOURCE_ROOT="$src/repro/source-root"
export CLOSING_TAIL_CACHE="$VISIBLE_FLEX_SOURCE_ROOT/topics/large-amplitude-twist-flex/scripts"
node scripts/geometry_605683e0_cone/profile_probe.mjs "$src/scripts/held10-605683e0-cone-weighted.mjs" /tmp/cone-physical/config-0p24.json /tmp/cone-probe.json 12
```

生成的新 base/weighted 文件 SHA-256 分别为 `70f307aae197bc0e2892ab0915093a6281311f8f04a519667c4d84545001a67f`、`03e86290902b80c0325fe7f21987159e7a10714bb73e43033ad67783f5721f2c`。实际新背景返回 $r_{cut}=.24000000000000002$，$w=.06395095586840946$、$w_r=0$，$\alpha=66.86984356131715$。保护区的浮点积分给经线长 $.19251039652792387$、高度 $.020465619146984866$，12 点分段抽查背景曲率最高 $7.999611$。R130 的连续区间几何只证明到了这个新背景的外端；上述积分及曲率抽查未作为完整非线性尾曲面证书。

4096 个物理角上的所有 Cartesian 二 jet 由 [固定角导出](../scripts/geometry_605683e0_cone/cauchy.py) 复算，完整连续定义见 R130。生成数据的每个 `cauchy-*.npz` 含材料角与 $X,X_r,X_\theta,X_{rr},X_{r\theta},X_{\theta\theta}$；`cauchy.json` 另列有限 DN 求解器约定下的竖直 `worker_H,worker_Hr,worker_Hrr` 及两个均值。新切口使用的非零傅里叶高度和导数都取原 Cartesian 竖直坐标的负号，和原 q20 求解器约定一致。

| $r$ | 端口 $H_1,H_2$ | $H'_1,H'_2$ | 抽查物理频率 $\ge50$ 的 $H$ 绝对系数和 |
| ---: | --- | --- | ---: |
| .24 | $-.00084392914,-.00009859019$ | $-.02532416,+.00458243$ | $1.092\,10^{-7}$ |
| .22 | $-.00035533086,-.00019352367$ | $-.02337078,+.00481116$ | $1.592\,10^{-6}$ |
| .21 | $-.00012846065,-.00024088373$ | $-.02193931,+.00461120$ | $6.150\,10^{-6}$ |

源的谱没有裁到 M24。$.24$ 上 4096 与 8192 角重新生成的前 24 个 $H,H',H''$ 分量最大变化分别小于 $6.5\,10^{-16},1.7\,10^{-14},6.0\,10^{-13}$。4096 角抽查 $\ge50$ 频率的 $H',H''$ 绝对系数和分别约 $1.451\,10^{-5},.0019475$；这些频率须由高频求解或连续全谱共同匹配。8192 个角重新计算只检验端口导出的数值稳定性。

## 原格式的空间 BVP

入口 `held10-605683e0-cone-worker.mjs` 调用新的物理加权模块及原全系统射击程序。下述参数中 `config-0p24.json` 固定 16 parts、4 steps、24 modes、384 quadrature、`solveTolerance=1e-9`，使用与原 q20 配置核同的 Node 算术。调用形式为

```sh
export VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND=fourier VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND=linear
node --no-use-std-math-pow "$src/scripts/held10-605683e0-cone-worker.mjs" /tmp/cone-physical/config-0p24.json /tmp/cone-port/H-0p24.json 1152 /tmp/cone-spatial 14
```

工作目录须事先存在。此次运行先在深度 7 保存完整态，再从存盘 SHA 恢复，普通求解器达到 58/1152 个真实跨度。全幅 `H-0p24.json` SHA-256 为 `d7312dfe9b898cb5ccd82ee98bd6e7ff580b27041ac83c83ff1692561366cd2f`；24 个 binary64 按原生字节的 SHA-256 为 `47bf8ca032572d066ce91bba36599707c8881d6d0d6c405182a2947e22455692`。

在 58 层，材料半径 $.22226527001389168$，原 2832 行归一化最大残差 $1.1413678087192818\,10^{-10}$（切口 0，内侧 Robin $2.263\,10^{-13}$，射击 $1.142\,10^{-10}$）。$\min A=.8150636818956084$，$\min D=.9975498859150654$。含全部状态、原 Robin 向量及实际两 jet 的原生 gzip SHA-256 为 `c8f8ef90536aa187f45e7532776ab83b3ed44d6b0768fc47d21c25cb52007246`。当前有限解的切口背景二导数确为零。24 项高度已贴到舍入，切口斜率及二导数相对于固定锥领的最大分量差仍分别为 $.012922$ 及 $.089476$；均值斜率分别约 $.064686$ 与 $.063543$。实际闭合还须解完整 1152 跨度及前缀端口耦合，付清公共高频与实际量测。这个截断成功不产生闭曲面。
