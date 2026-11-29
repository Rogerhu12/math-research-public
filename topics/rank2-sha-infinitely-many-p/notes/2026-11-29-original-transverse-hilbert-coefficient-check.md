

# 原惰性横向 Hilbert 配对：八项形式恒等式的独立核验源

本次只核验 R1067 原惰性局部 Hilbert 配对化简中的四个双线性系数行及外层 Frobenius；数学证明按同编号正文继续登记。核验输入为 p=11,17,23，保留 A、B 的每个自由 Cartier 原始系数以及其共轭为不同变量。旧零种子为 k=0,1,2,3,p+1,p+2,2p+1,p²+p+1，最后一项等价于已证的 A_{p,p+1}=0；不把本次待核输出加入旧零。

源文件 [check-original-transverse-hilbert-convolution.py](../scripts/check-original-transverse-hilbert-convolution.py) 为 5879B，SHA256 14c034e61dbf6866b8f18471f1cf3e960a038e941c2bc6dea0fb902969a5001c。它从完整截断 Lubin–Tate 加法律的二项式卷积直接建立双线性系数字典，与八项表达比较；再在真正非平凡的二次域坐标中核对外层 Frobenius。根会话已独立手核八项的 Lucas/Hasse 系数；本地仅作文本、AST 语法与源哈希检查，未运行任何数学。

公开工作流 .github/workflows/rank2-sha-original-transverse-hilbert-coefficients.yml 仅允许手动 dispatch；采用原已固定 Sage 10.6 镜像，单作业，4CPU/16GB，容器数学进程硬限300秒，禁网络、只读根、临时盘256MB。派发前核账户全部运行作业≤19，加入本作业后≤20。此刻仅已提交源，尚未派发或取得结果。

收到真实 Actions 日志后，只登记 run/job、源提交、结论与返回 JSON 的 SHA256；不提交可重算数据、日志或矩阵。即便核验通过，也只证上述形式恒等式，不证实际原 M 的剩余系数非零、跨 p 非零或 usual full Sha 主目标。
