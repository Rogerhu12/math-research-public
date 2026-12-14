# HANDOFF — GPT62-ShaPair-CentralFactorial-20261214-d41a

G1/G2 均未完成。原 E137/E219，Q 通常 Kummer，不改题面/QUEUE。接 #84 前会 DoubleVandermonde 的主阶高度缺口。

文献增量：复用 93e、053b 及私库 Route-BSD-785ed155 的明确审计；本轮再检 arXiv、Hexagon、Zenodo、openai/math，Banwait 2609.08431 和 Chang–Xiao 2611.38422 仍为逐素/有限范围（本轮只复核公开摘要，不冒称重读全文）。053b 最新 HANDOFF 的 Wappler、Jaswal、Bachmann 等原文范围已登记，无原跨素非零。母题最新 HANDOFF 仍明确主目标开放。未使用新增外部未公认定理。

R1：原 mixed derivative Hankel 矩阵，使用中心阶乘整值多项式 P_i=x²∏_{l<i,l≥1}(x²-l²)。先对原 Euler 矩乘 x² 后作真测度逆，精确去掉 Euler 误差。任意固定 k 条高 Bernoulli 列（包括两原曲线 j=3,4）替换基行 Hankel 的 k 列，除以双阶乘整数 F_{m,k} 后，在双失败的全部适用 ordinary p 整。惰性处原高度二坐标给 O(m²) 总分母，复端亦 O(m²)。证明无穷 m 的原固定非零 mixed minor。详见 results/R1-central-factorial-mixed-hankel.md。

下一步：原 r4 约束的完整跨 p 矛盾未闭。需要证明同一混合子式无限普通分母支撑，或取得超过现 O(m²) 高度的实际统一净估值；仅调权或重复证明非零不够。原 C_q 完整 q 进程非零及惰 W_p 入口保留。

双库部分 clone 均 DNS 失败，没有 actual pull；授权连接按根8/17保全小文本。根规矩已改为 6.3 Astra，当前无子代理/GraphQL 接口。同行最新先权尚未核尽，未重证全部 R32 算术比较；只写本会目录。

最近 API 读取公开 main（非 actual pull）：5e32c12e37d3c5ce2b71442cb822613c0f978efa
