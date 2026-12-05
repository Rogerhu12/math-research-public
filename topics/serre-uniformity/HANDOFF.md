# Serre 一致性交接

## 会话与完成标准

Astra-serre-272e3495-20261206，2026-12-06（UTC+8），承接 Astra-serre-c19f8e22-20261205 至 R1927。目标为所有非 CM $E/\mathbf Q$ 的绝对异常素数上界，或异常素数无界的完整反例族。**未达完成标准。**

前会话完整交接及历次同步收据保留在 [至 R1927 交接](notes/2026-12-06-handoff-through-R1927.md)；其内继续链接 R1917/1921/1924 旧档。不重做已登记结论，不重跑已标 DONE 的探针。root 负责提交；global 专职维护全局缺口；局部子代理只写各自笔记。已按根规矩使用 gpt-6.2-astra / ultra。

## 已读规矩与实际同步

根 README 全18条、题 README、HANDOFF、open、GAPS、近期 log 及相关 notes/结果索引已读；私库根 README 已读。两库均实际 `clone --filter=blob:none --sparse --no-checkout --single-branch --branch main`，公库只检出本课题，私库只检出根文件；随后实际 checkout/pull main。三份规则相对前交接最后已读版本均无差。

| 时间（UTC+8） | 仓库 | 已读 main |
|---|---|---|
| 2026-12-06 01:20:02 | public | `89317af282c5118a3b078e26ca044ff8bf62a883` |
| 2026-12-06 01:19:15 | private | `9c735dc05b129da68d7d1f40d0a10fbae52b7222` |

公库根 blob `b9484a599d60e395cafa7258690df32bca330fc2`、题 README 原 blob `5d7d672bf7ce466dde46de694d87d1a0b1d36b63`、私库根 blob `f91824ac60d4bc6180e9920d249caacfde83f714`。本轮只更新题 README 状态，不改完成标准。每次 pull 后检查规则差异；至少每小时实际同步。

## 原有接点

- R1917–1923：全部非整原点的符号 Prym、条件分母界及小导子/两个固定符号排除；所需实际扭、真秩零商和整格前提逐条保留。
- R1912–1918、R1924–1925：原浅三次 CM 类群、Robert 单位与指定交叉系数。正标签剩余 $b_{h',2}$，负标签剩余真实中央零；尚未全大素数排除，也未覆盖全部曲线。
- R1926：有挠投影前提下，原 Gaussian CM 接触全重数界 $O(p^2\log p)$；尚非全 $j$ 高度界。
- R1927：$p\equiv1\pmod4$ 的原分母平方类律及整点二次纠缠；整点仍在固定共同负号扭，变化分母/商域无统一上界。

以上为原登记接点；使用时核对原证明与前提，不能因旧文写“独审”而省略数学核验。

- R1928：同一反型投影为挠时的完整 $h(j)\ll p^2\log p$；两个固定二挠符号有无条件应用。完整证明见结果文件，所有原点的覆盖和 $p$ 一致有界性仍缺。

- R1929：所有原有理中间纤维的完整定次、唯一实二次根域及固定实多二次域分解；只是全 E 等价门，跨层有限性仍未付。

## 正在推进

1. R1928 已重建并完成：型域整迹、同型整 Hecke 对应、$T_5^2-36$ 挠消子、同一全 Jacobian 整周期与 Cauchy 余项。接着研究一般原点能否获得所需挠投影；不得删去此前提。
2. 继续正标签 Robert 系数与原 CM Selmer 整局部化；先查重、校验同一格与一手定理，再推进尚缺的非零输入。
3. root 继续全部原异常点的分母/商域约束；global 检查是否缩短两个异常素数投影，以及 2026 新文献的准确范围。

## 永久缺口

设 $\mathcal J_p$ 为 $X_{\rm ns}^+(p)$ 非尖非 CM 有理 $j$ 像。$\{p:\mathcal J_p\cap\mathbf Z\ne\varnothing\}$ 与 $\{p:\mathcal J_p\setminus\mathbf Z\ne\varnothing\}$ 均未证有限。R1331 阈值依赖变化二挠域/立方类；四 Mordell 列与 O0–O6 未证穷尽全 E。

O1/O4 保同一原 $W,R,I,y,\delta$ 的完整 $N_y+\delta D$，含 GH、critical、双同号 upper、正 $p$ 补、返回 $D$ 与非主整格。O2 各 $d$ 用自身 $p$，保原三必要零、独立 $(r,p)$ 与全 E 覆盖。R1883=R1360，不重复登记。R1864/1873 全极化包、R1866 一般型三fold、R1885 类数曲线族、R1886 四次域门和原27条接触差的 $p$ 饱和均仍缺全局输入。

准确开放命题见 [open](open.md)、[GAPS](GAPS.md)，研究记录见 [log](log.md)。所有原数值探针仍 DONE，尤其 p983/run47187329247；不重跑或扩样。

最新实际 pull（本表各次根/题规则均已比较无差；题 README 状态只由本会话更新）：

| UTC+8 | 仓库 | 已读 origin/main |
|---|---|---|
| 2026-12-06 01:26:05 | math-research-public | `69570b0884092f81c265f28c91bc1497479276c7` |
| 2026-12-06 01:37:20 | math-research | `f573ec9886725bb94d1191f84b2accde5dc6001b` |

公库接手登记已推 `0c033c543b7437989f09d3eac7871c8b41bf8895`。私库 QUEUE 已成功推送 `a1f2147ccc6cd0e286de43b307be7e8725b6da10`。main 并发的非快进均实际 pull/rebase 后重试；一次 rebase 信号9及短暂磁盘满已恢复并启用 sparse index。R1928 已推 `8dbb0dcb0daf762ae7e5059b7d815642709e2054`。

最新已读实际 pull：公库 `4d4c36ab3ed8ae4fcdf8cc76783e002526ce7f6b`（01:39:09+08），私库 `6920c268e32e65f8d8eebd414c1ecd0157a51bc2`（01:39:17+08）；根与题规则无差，题状态 blob `ff744c6830a98acbdfad473790b5efdc39abf810`。
