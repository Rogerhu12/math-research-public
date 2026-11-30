# R150：唯一2+2的两同块零差整面排除——缺图两曲线实际 ordinary1 与全厚度拼合

日期：2026-11-30 UTC。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

## 1. 新的全局结论

工作于原 essential-four、rank H=4、四个约化活动点加孤立零点、唯一2+2半权图。记完整原同一点变量
\[
\Xi=u_A-u_B,\qquad Y_0=u_C-u_D.
\]
此前3929只关闭 \(v_+=t-2/D\) 可逆图中的 \(\Xi=0\)，及真实块交换后的 \(v_-\ne0,Y_0=0\)。

登记3943的唯一首次执行现在已对精确缺图 \(t=2/D\) 的两个完整互素 rho 曲线分别返回 **ordinary1**，包括同一点全部七值、十七原标签、真实权代数与原参数差商。结合3940的精确 CRT 和有限幂身份，得到
\[
\boxed{1\in I+(\Xi),\qquad1\in I+(Y_0).}
\tag{1}
\]
因此两同块差在整个原商中均为单位。一般2+2双非零差图仍开放，未因(1)被排空；其它权图和普通ISP也不因此完成。

## 2. 不可变来源和实际运行身份

依赖：

- [精确缺图两完整曲线、原普通运输与CRT](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-zero-difference-missing-chart-two-entire-curves.md)，3940，原 blob f840c2eaed366ad2de45b7900f51c6d6a552fe39；
- [已实际关闭的原开图及块交换](R150-appendix-essential-four-unit-four-unique-two-pair-plus-xi-zero-and-swapped-minus-y-zero-entire-ordinary-exclusion.md)，3929，run46350226351/job141621808974；
- [3943事前输入](../notes/2026-11-30-unit-four-unique-two-pair-xi-zero-missing-chart-two-entire-curves-first-8542-input.md)与[完整源码](../notes/2026-11-30-unit-four-unique-two-pair-xi-zero-missing-chart-two-entire-curves-first-8542.py)；
- [本次实际元数据](../notes/2026-11-30-xi-zero-missing-chart-two-entire-curves-first-actual-8542-metadata.json)。

| 项目 | 实际值 |
|---|---|
| 登记main | 0ebca567df7f542c266900ac88a80d19fe57a48e |
| invocation | ISP-8542-20261130-xi-zero-missing-chart-two-entire-curves-3943-first |
| Actions run / job / attempt | 46354995529 / 141636927334 / 1 |
| source blob / B | cd4aa534f2cb904310f3e5e962912c74035e9d8e / 50128 |
| source SHA256 | f1edf98585e048a9a0b9f4585e273aa6df674a8574711ad6542341ba93201816 |
| input blob / B | 1c1e98ac28e90bf45dbff18cbbef2bfe574b9ffb / 11677 |
| input SHA256 | 5fbc1bcf92ffd9c063685873c43c0589e5a4e08563880428e719fc033441412f |
| 开始—结束 UTC | 2026-11-30 04:43:14.718522 — 04:43:16.085404 |
| wall / exit / peak RSS | 1.366741332 秒 / 0 / 130272 KiB |
| Python / python-flint | 3.12.14 / 0.9.0 |
| 资源 | 内120秒、1GiB、外135秒，两曲线/导入/全部定义共同计时 |
| stdout / stderr | 30460 B / 0 B |
| stdout SHA256 | 46a6d98844f5bb704da8a1b64d6bf06f3eac6c097bd5c6986643fc3c30ba94af |
| execution receipt SHA256 | f836606bcadf9ac69eb63f44a2de42223cb7e247b82ee3e4a774dd39b9c5757b |

首算前04:43:14.388357 UTC真实 pull --rebase 读752220649f48af81743c3725d1b18b2814798f26；两README无差异，分别仍为99c5ad8d06e939e6cfbbab1afdeffa5463f15f18和5fbd905291dd044c88d35bd9c07ac0e586ff795a。执行来源仍固定为登记提交的不可变字节。没有预跑、重启、因式分解或旧C26再生。

## 3. 精确两个完整曲线和同一点原来源

本次两个分量从事前固定为
\[
\mathscr C_1:\quad t=2/D,\ \rho_1=D/2,
\qquad
\mathscr C_2:\quad t=2/D,\ \rho_2=4/D^2-D/2.
\tag{2}
\]
原 \(D,F_c=D^3-4\) 均已付款，且
\[
\rho_1-\rho_2=F_c/D^2
\]
为真单位。每一曲线用完整 \(\mathbb Q[D]\) 多项式处理所有D根与重数；未将D反演为求解系数域后删除未知纤维。

每个分量先形成完整原G、四mean、四个P/N节点、全N的十个二次系数、十七原标签及七个同点值。真正四元权环境同时保h/k的全部共轭，16个普通基乘法余商全返回；没有选权根、活动点根或物理尺度根。

七值固定序为
\[
n_{1A},p_{1A},L_A,L_{BN},L_{BP},L_N,F_Q.
\tag{3}
\]
它们保持3940的真实Xi0定义，尤其 \(L_N\) 的符号、原N矩阵与 \(F_Q\) 误差；未套用另一y0坐标公式。原投影顺序Xi、J0、Pw的mu恢复、H平均的Omega恢复，每步均以真实幂差或N二次极化回到同一个M和四个u。

## 4. 两个全七序 ordinary Euclid 的实际返回

| 曲线 | 全七值/原DAG已成 | 七个前缀gcd次数 | 完整普通返回 |
|---|---:|---|---:|
| \(\rho=D/2\) | 0.466341 s | 7 → 2 → 0 → 0 → 0 → 0 → 0 | 0.526739 s |
| \(\rho=4/D^2-D/2\) | 0.955973 s | 5 → 4 → 0 → 0 → 0 → 0 → 0 | 1.067346 s |

前缀次数0的规范gcd均为1。即使第三个源已达1，其后四个源仍按事前全七序处理。两次实际非零最终七值乘子 index 都为0、1、2，其余为0，但所有七值及全部原标签均在求解前形成。

各分量真实分子次数依次为：

- 第一条：7、8、12、7、14、13、17；
- 第二条：5、5、15、11、19、19、24。

实际分母次数依次为：

- 第一条：4、5、10、4、11、13、12；
- 第二条：4、3、12、8、16、18、18。

全部实际分母先由16项旧/条件单位的准确像支付。两次字面单位积也已形成，次数分别36和52；本次最终目标直接为1，没有使用非零支持幂或追加目标。

对每一分量 \(i\)，实际完整乘回
\[
1=\sum_{j=1}^7 A_{ij}(D)N_{ij}(D)
=\sum_{j=1}^7 A_{ij}(D)d_{ij}(D)F_{ij}.
\tag{4}
\]
首式在普通 \(\mathbb Q[D]\)，次式用实际有理分母完整核等。不是只有gcd次数或存在性声明。

## 5. 十七原标签、权余商和准确参数回升

(4)的七值乘子都合入完整十七原source系数DAG。原十五节点、Xi、J0依次为
\[
E_A,E_B,E_C,E_D,C_A,C_B,C_C,C_D,
H_A,H_B,H_C,H_D,E_w,P_w,N_w,\Xi,J_0.
\]
两个准确参数边界 \(t-2/D,\rho-\rho_i\) 另保为边界来源，不冒充原梯度。

| 实际ordinary对象 | 曲线1 | 曲线2 |
|---|---:|---:|
| 十七来源系数DAG节点 | 4447 | 4447 |
| 权表达节点 | 4176 | 4176 |
| 参数差商DAG节点 | 180722 | 160230 |
| 参数表达累计节点 | 45388 | 87292 |

最后一行第二列数是累计arena计数，不能解释成第二条曲线单独新增87292节点。

实际Rat同时保完整t/rho表达节点和曲线值；曲线值为零时也不删除原表达。有限有理差商保
\[
e-e_i=A_e(t-2/D)+B_e(\rho-\rho_i).
\tag{5}
\]
所有逆差通过
\[
a^{-1}-a_i^{-1}=-(a-a_i)/(aa_i)
\]
及已记录的原条件单位witness处理，最后只正乘实际分母。权乘法的全部16普通余商与
\(h^2-A_{h,i}=(h^2-A_h)+(A_h-A_{h,i})\) 等也经(5)回升。

例如原单位a的分量值为n/d，准确原差给
\[
d\,a-n\in(t-2/D,\rho-\rho_i).
\]
已付d和a于是给n在该准确分量的普通逆，未把n宣布为全局原单位。所有条件J、y及同M普通来源均保其准确Xi0范围。

因此(4)回到原图后的真实结论是
\[
\boxed{1\in I+(\Xi,t-2/D,\rho-\rho_i)\quad(i=1,2).}
\tag{6}
\]
这些为完整有限ordinary DAG；没有声称已经展开巨大的全原变量乘子。

## 6. CRT与有限幂完整接回旧开图

原conic为
\[
Q_\rho=D\rho^2-2t\rho+1+\frac{D^2(t^2-D)}4.
\]
完整身份
\[
Q_\rho-D(\rho-\rho_1)(\rho-\rho_2)
=(t-2/D)\left[-2\rho+\frac{D^2(t+2/D)}4\right]
\tag{7}
\]
和单位 \(\rho_1-\rho_2\) 给精确CRT。其幂等元为
\[
e_1=(\rho-\rho_2)/(\rho_1-\rho_2),\qquad e_2=1-e_1.
\]
以(6)和(7)普通合成
\[
1\in I+(\Xi,v_+),\qquad v_+=t-2/D.
\tag{8}
\]

此前3929已经在 \(v_+\) 可逆图返回普通单位；局部化定义给某个有限r，使 \(v_+^r\in I+(\Xi)\)。写(8)为 \(1=A+Bv_+\)、\(A\in I+(\Xi)\)，完整有限身份
\[
1=A\sum_{j=0}^{r-1}(Bv_+)^j+(Bv_+)^r
\tag{9}
\]
即给(1)第一项。这个r由既成有限分母链存在，并非本次机器新报告的数值指数；没有为获得r重跑C26。

真实块交换同时运输t、rho、g、M的负号、两权块及完整原行、节点和分母，将全Xi0结论送到全Y0，给(1)第二项。两个图本来互相重叠，(9)保所有厚度，未把它们误作互不相交分量。

## 7. 精确完成边界

本次最终 **1.067772 秒**报告两曲线closed=[0,1]、retained=[]，全缺图普通排除已经返回。整个Xi0/Y0结论由本次(6)及既刊3940、3929按(7)–(9)组成。

全局新增付款只有两同块差单位。一般唯一2+2的双非零差原图、其它rankH图及普通ISP仍须继续；物理F、新节点头、跨块差或其它尚未排除多项式均没有因为本篇自动成为单位。旧3897、C26及其它冻结/已成目标未被重新执行。
