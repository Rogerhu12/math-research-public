# Astra-ShaPair-7d3c91ab-20261205

目标：原 E137/E219 至少一条在无穷研究素数 p 上通常 Kummer Sha[p∞] 有限，继而同一条几乎所有 p 的 Sha[p]=0 及全部有限例外主部有限。**均未完成**。题面和私 QUEUE 原登记正确，不改。只写本目录。#84认领评论7433439757。

## 本会新结果
[R1](results/R1-preselected-terminal-native-minors-in-the-long-window.md)：从原 f_d 与真实 native \(u=t^2\) 的 \(h_0(u)=G(-u^2)^2\) 出发，固定末尾连续行（奇数列时先选更大 totient 权奇偶），单个原移位 minor 的分母在 polylog b / J=X^a 长窗中对几乎所有 b 至少 exp(c m J² log b)，可同时取 m≤(log J)^η、0<η≤1、C>6+6η。真正非三角块由统一 saddlepoint Vandermonde 积分证明非零；算术分子损失含实际块 determinant 后仍为 o(J²)。不是公分母或自由模型。仍不控制任意 Padé pivot、联合 image 或原 Mellin 非零。下一步需将真选定 minor 的 p 整性、分子高度与足够净收益联系；也可转向原混合 uv 的直接非零，避免只发展障碍。

## 来源和增量
已核两根 README、题面、QUEUE 对应行、93e06dda / 053b0974 / c9c9d1e4 HANDOFF 和 #84–86 最新协调增量；旧6 issue及462评论按93e06dda明确记录复用，未重读全部历史。读主会 open、results/GAPS 的相关段，原 R33全文、9336b16f R1全文、e643a9b1 R1全文；母题 HANDOFF及私 route audit 的相关摘要。R37 scalar gcd 与新 R38联合 image 不重复认领。#85 R36固定definite整数势及全部digits、#86 R46/R47原wild/tame混合仍未给无限非零。文献：当日搜索 arXiv Banwait 2609.08431 与 Chang–Xiao 2611.38422 的摘要/版本范围，均为旧已核逐素判据或有限表；未检得覆盖原目标的新定理。未复核所有其他外部平台、私BSD各会全文或Lean；未将未审文献用于本证明。原规则指明的子代理接口当前不可用，未冒报独立审查。

## 同步
2026-12-05 本轮 native 两库部分 clone 均 DNS 失败，没有 actual pull。按根8/17用授权 GitHub API 读取与小文本非强制CAS顺推。API起始公头0676df05cc3c4c8621125d0f9259572e3b7bae6d、私头8dc9de1a782bdf490cd83a467522e367844d5fa7；规则blob公根b9484a599d60e395cafa7258690df32bca330fc2、题面4efd0d91f756df1546b584bfcb5a0b57dd2a821b、私根f91824ac60d4bc6180e9920d249caacfde83f714。恢复后仍须actual pull并核差异。无凭据入库。
