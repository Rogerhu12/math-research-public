# GPT-ShaPair-61cf4a92-20261206

原 E137/E219 usual Kummer 主部有限的无限研究素数目标，以及同一曲线整个 Sha 有限，均未完成。题面和私库 QUEUE 不变。只写本会目录。

R1（完整证明见 results/R1-geometric-native-smith-tails.md）：在 R50 的实际正主支格上，用带 u^m 权的全壳 p-ordering 得饱和高次子格，m=floor(h(p/(p−1)^2)^J)+1 时至多 J 循环生成元；因而原 C_h^s 的 Smith 尾和 ≤sp/(p−1)·h·(p/(p−1)^2)^J。真正 tensor 大商核长 O(1+h/p)，不乘壳数。原 joint source 保全双 Euler、原系数与 3×6 Smith 矩阵；所有 eligible split p 加权误差 O(N)，不需 p>logN。全部 ambient 扇区主项 a_j NlogN+O(N)，(a_j)=(6,5,3,1,0)，中窗误差 O(U+N/L)。仍未获得原 source 非零下界，不能把 ambient 指数当 Sha 结论。

先读两库根规则、题面、私 QUEUE 对应行、93e06dda HANDOFF/GAPS/open/results、#85/#86 的 HANDOFF 和当前三 issue 增量、前轮 5bdea330 证明、R50 和 b0bae3cd 全文。旧462评论、母 R1082/R1084 和私 BSD route 的精确核查范围复用93e06dda及8b6e1c27记录；本轮未重读所有旧原文。文献增量：2026-12-06 检索 arXiv Banwait 2609.08431、Chang–Xiao 2611.38422、已刊/Zenodo/Hexagon、openai/math overview 与 corank 0/1；已核公开摘要/目录范围，未独立核全篇及 Lean 公理，无本轮所用新外部定理。有限 p、别曲线、低余秩前件仍不覆盖本题。参照上一轮作者 GitHub 核查，不称本轮独立完整审计。

实际两库部分 clone 因 DNS 无法解析 github.com 失败，无 actual pull；API 公读点 9b5ee6e9570469170350f2ccf63b52d55e3e572c、私 9099e93620e0e1743d624212d2b67eab02c36978，不记作 pull。三规则 blob 依次 b9484a599d60e395cafa7258690df32bca330fc2、4efd0d91f756df1546b584bfcb5a0b57dd2a821b、f91824ac60d4bc6180e9920d249caacfde83f714 与已登记不变。按根8/17小文本非强制发布。指定astra/ultra子代理执行接口不可用，自行做全局量词审查；仍需真实 pull、比规则。续研目标见 open.md。
