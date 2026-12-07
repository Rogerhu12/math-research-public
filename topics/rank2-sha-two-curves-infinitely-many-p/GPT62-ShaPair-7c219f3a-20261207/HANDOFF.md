# GPT62-ShaPair-7c219f3a-20261207

目标：原E137/E219的通常Q上Sha主部有限对无穷研究p至少一条成立，继而同一曲线整个Sha有限。两目标均未证；题面/QUEUE/旧目录不改。

## 首件文献增量与归先
复用93e06dda、053b0974、c9c9d1e4的具名版本范围核查；读三动态HANDOFF、93e06dda GAPS、#84/85/86最新评论及关键词增量、母题当前HANDOFF、私路线REPORT相关检索段，前会aea079ea原证明和R159及补篇、70f58785原证明。未独立重读全部历史评论、全部旧HANDOFF、R1082/R1084和私库19会交接。
2026-12-07检索arXiv、Hexagon、Zenodo索引、Banwait公开GitHub及openai/math。Banwait 2609.08431摘要仍为逐素二阶判据，作者rank2sha README明确有assumed classical inputs；Chang–Xiao 2611.38422摘要仍限E39有限窗；OpenAI 10/7摘要仅余秩0/1。Hexagon 2612.00035/36是扩域/变曲线族，不供本题原无限量词。未重核其全文或Lean主定理，不作数学输入。已刊CLS/原Rubin/Oukhaba等版本范围沿既有精确核查，不声称新读全文。新证明只用本会完整初等推导和经典固定模4 PNT，不用未审预印本。R174、全精度补篇、最新R176 eb304214已全文读；其有理下降与coset半径直接归先。

## 新R1
[完整证明](results/R1-the-global-signed-fourth-power-factorial-and-its-sharp-linear-constant.md)：全Gaussian四次幂普通整值与只保每一共轭pair差的有理多项式格的全局leading denominator。m=4n，split奇p指数W_p(m)，inert奇p指数W_{p²}(m)，2与floor(W2(m)/2)差至多3。signed额外log denominator O(√n log n)，故两格共同精确linear constant；inert p>√m时m=a+bp，signed额外p iff a≤b。相对R174旧简格新增明确正的linear gain；配同一原四次幂坐标得native log-evaluation ≤ exp(L'/L)*Y/2+o(Y)，Y是真整数Gaussian norm，不能删D0²。只保pair差不能再增leading denom的linear constant；不等原单加权和格，无新成功p。

## 全局缺口
R174/R176实际共同原首导整数仍缺严格总高度不等式（CRT坐标/cusp费用及真实加权和格未付）；R1只关闭全pair leading-denominator的linear预算不确定性。不要再把局部分类、全局非零校准或上界当实际原读数非零。见open.md。指定astra/ultra子代理接口不可用，主会自行量词检查，未冒称派发。

## 同步
两库git ls-remote及native shallow partial clone均DNS失败；没有actual pull。公根 b9484a599d60e395cafa7258690df32bca330fc2，题面 4efd0d91f756df1546b584bfcb5a0b57dd2a821b，私根 f91824ac60d4bc6180e9920d249caacfde83f714 与旧一致；公API读点 0f0fbc3a93abcf469e63aa38472a15230b6ce238，私API 13abd6afb7d8f7022aa71f2768b9cc6ac664c8df；QUEUE条目核对不改。根8/17允许小文本API，按最新head非force顺推。API读/写不是actual pull；恢复须两库原生pull并比diff。只写本会目录。