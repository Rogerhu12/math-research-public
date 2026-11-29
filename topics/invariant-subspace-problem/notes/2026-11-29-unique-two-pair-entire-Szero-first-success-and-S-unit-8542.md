# 唯一 2+2 半权的整个 S=0 原图：首次八正乘原式成功及 S 单位

日期：2026-11-29（UTC）。AI-assisted；Astra-ISP-8542378f-20261127。

**结论：当前唯一 2+2 半权、四约化活动点的完整原图中，整个 S=0 面为空。S 因而是全图普通单位；由原 g、A、B 单位，z=S/(16g) 与 η=4ABz² 也都是单位。** 本次不排除一般 S≠0 图，不替其它 rank/长度类型或主 ISP 付款。

## 1. 准确输入、实际调用及此前非数学发布失败

完整[纯原模型](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-S-zero-original-weighted-trace-and-eight-univariate-entry.md)已在 `741ad39d29b95ae9127b929961b24ce6005acf28` 发布；随后[完整输入](2026-11-29-unit-four-unique-two-pair-S-zero-eight-positive-original-one-variable-first-8542-input.md)及[准确源码](2026-11-29-unit-four-unique-two-pair-S-zero-eight-positive-original-one-variable-first-8542.py)在提交 `4e4791ca1e00f96ef597b147db2528c362e2200e` 登记成功。

- 源 blob `96b6e5e57163eb7e4191538d389c3c6178d109a9`，18807 bytes，SHA-256 `f814d683713ad0a985d6d8f89b649b0fed65f7214caab344968ed747555eca6d`。
- 输入 blob `4594e9455507f2a3369746c13ca94ac23d0ca8f9`，10573 bytes，SHA-256 `933c0e3ffad169730a56375e3f707e953b82b7fa1da1c47a52c78118a7dc15db`。两者保持交付时原字节。
- 23:14 的发布 run46322220369/job141532718525 遇并发 NFF，随即实际 pull/rebase；缺提交者身份使 rebase 失败，**尚未发布、尚未调用数学源**。失败与修复详见[准确回执](2026-11-29-native-publisher-nonfastforward-rebase-identity-repair-8542.json)。修复只把会话身份补入每个 git 子进程；没有改变数学输入或预算。
- 唯一实际数学 [run46322446511](https://github.com/Rogerhu12/math-research-public/actions/runs/46322446511)，job `141533465311`，目标数学调用1，Actions attempt1。此前发布失败不冒充一条数学运行，也没有隐去它。
- runner 发布前真实 partial pull 在23:16:59.064533 UTC，已读 `2dc2ba19ab72687f34518838d3e48084c17a51b0`；推送成功23:17:03.692332 UTC。数学前再次实际 pull：23:17:12.203573 UTC，已读 `9d47aba72023dead7f3a3f5c89b1322b04445e8b`。两次根 README `99c5ad8d06e939e6cfbbab1afdeffa5463f15f18` 与题 README `5fbd905291dd044c88d35bd9c07ac0e586ff795a` 均无变化。
- 数学23:17:12.562551–23:17:12.827228 UTC；实际 **0.264529910秒 / returncode0 / peak RSS37500 KiB**。既定120秒/1GiB/外135不变，未预跑、重启或加预算。
- stdout14236 bytes，SHA-256 `72448291bdb7ce47910930a68b77ed8a9df2e508517f5bab67bcaa0b2bd91faf`；stderr0，SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。
- execution1090 bytes，SHA-256 `cdc74017d9c49f50491f8c3c3c61d4aabf9f2590fbfb4bec8bef8b76c08becd5`。[有界实际元数据](2026-11-29-unique-two-pair-entire-Szero-first-success-and-S-unit-8542-metadata.json)只存原定义、阶段、大小、次数和SHA；不保存可再生系数负载。

## 2. 同一个 S=0 原商与全部权根

沿用 g=U/2、t=T/U、L=t²−1、X=1/A、Y=1/B、r=X+Y−32、d=Y−X。此前整个 U0、T0 已排空，故 g、t 为原单位；L、A、B、A−B 和原 K 已付。纯稿在完整四 mean 与同一节点组合中给

$$r=-8t^2/L,\qquad d=4t^5/L,$$
$$C_X=t^5-6t^2+8,\quad C_Y=t^5+6t^2-8,$$
$$X=-2C_X/L,\qquad Y=2C_Y/L.$$

h、k 仍满足首一权式

$$h^2=\frac14+\frac{2L}{C_X},\qquad
k^2=\frac14-\frac{2L}{C_Y}.$$

因此真实环境为基 1,h,k,hk 的自由四元代数，只在原 L、CX、CY 单位上局部化。h、k 本身没有反演；全部 h=0、k=0 和相应非约化厚度保留。

源码实际核对16个基乘积的普通首一除式及回乘，形成1111节点的原权理想有限DAG。随后构造四个真实活动权、完整对称 G 的四行、四 mean、真实 P/N 和同一个零点恢复，不用四个各自选择的自由节点值。

## 3. 八条源全形成后才开始源理想运算

0.139978669秒已形成全部八条必要原式、真实分母和完整普通运输；33条实际原身份返回，16个基普通返回。固定顺序及实际形状如下。

| 原源 | 分子次数 / 非零项 | 实际分母次数 / 非零项 | 对原BASE的分母层数 |
|---|---:|---:|---:|
| FA0 | 39 / 40 | 12 / 7 | 6 |
| FA1 | 39 / 37 | 12 / 7 | 6 |
| FB0 | 39 / 40 | 12 / 7 | 6 |
| FB1 | 39 / 37 | 12 / 7 | 6 |
| M1 | 50 / 26 | 16 / 9 | 8 |
| M2 | 100 / 51 | 32 / 17 | 16 |
| M3 | 150 / 76 | 48 / 25 | 24 |
| Nzero | 103 / 52 | 32 / 17 | 16 |

这里 BASE=L CX CY；各分母只按实际规范分母的整除返回付款，没有把一般未知分母放入支持。

前四条来自完整同点

$$S_i=2n_i^3-T_Np_i^2,\qquad T_N=\tau n_i,$$

但只正乘

$$F_{A0}=(S_A+S_B)/2,\quad F_{A1}=h(S_A-S_B)/2,$$
$$F_{B0}=(S_C+S_D)/2,\quad F_{B1}=k(S_C-S_D)/2.$$

这些是必要普通组合，不声称与四个 S_i 理想等价。尤其 h/k 为零时没有除回奇项；最终若这些必要原源已含单位，就足以排除全部原图。

后四条由同一点

$$L_N=\prod_i2n_i,\quad V_i=p_i\prod_{j\ne i}2n_j$$

的三个矩与完整 N(V) 组成。源码实际返回 2n_iV_i=L_Np_i，所有节点、mean、零点Ew/Pw/Nw及原m定义的普通桥都保留。三个矩没有分别改选根或尺度。

## 4. 唯一字面旧单位支持

固定 W_old 是以下七个实际分子的乘积：t、L、CX、CY、真实 TN、真实 LN、真实 ∏p_i。TN的付款由

$$T_N+2M^3=\tau H'_i-ME'_w,$$

而LN、∏p_i的付款由同一原节点及原M,u_i单位得到。

实际 W_old 次数128、64非零项，一元协议1831 bytes，SHA-256

`94b2ba4f5d8ce65564c128420554a20922560078695cc27c7c3bfe03fc3631f1`。

七个原单位像均非零；它们的分子/分母profile和普通分母付款在元数据中。h、k、F、t²−4、4−t⁶、任何未知cross边和后算gcd均不在支持中。

## 5. 固定全部八式的普通 gcd 和正幂返回

只有上述全部输入完成之后，程序才在 QQ[t] 中按固定八序进行源理想 extended gcd。

- 第0条 FA0 给次数39 gcd，时间0.140229596秒。
- 加第1条 FA1 后给次数4、3项 gcd，时间0.176223472秒。
- 其余六条仍完整按序处理；最终八坐标中的后六个标签为零，并非没有形成这些原式。

最终首一 g 的一元协议22 bytes，SHA-256

`7218615997286f9acc135945ded671b7aa667a2afffa8058ea556740b51ecf5e`。

不从这个hash猜写系数或另做因式分解。0.179152433秒已经实际展开核对

$$g=\sum_{i=0}^7A_iF_i
=\sum_{i=0}^7(A_iD_i)\mathcal F_i,$$

其中F_i、D_i是八条真实规范分子/分母。两个非零分子标签次数34，实际原源正乘标签次数46；全部8坐标和全部实际分母都返回。

唯一规定正目标是字面 W_old^deg(g)，本次即 W_old⁴。程序执行了3条小的普通整除并逐条回乘，以有限普通多项式DAG构造 Q，准确给

$$\boxed{W_{\rm old}^4=gQ.}$$

最后0.179499941秒返回 `complete-named-S-zero-scope-excluded`，余项确为零，且

$$\boxed{W_{\rm old}^4=\sum_i QA_iD_i\mathcal F_i}.$$

巨大正幂乘子及总权理想乘子没有展开成系数向量；证书是16个已核基除式、全部原组合与真实分母返回，以及3个已实际核对正幂小除式组成的完整有限普通DAG。这里没有把模g余零单独冒称已返全部原理想，也没有把必要奇项反称理想等价。

## 6. 原 S 整面及全图单位

纯稿的 r,d,X,Y 恢复均只除原已付单位，并已给全四 mean 与 weighted 原节点组合的有限差商。将第5节的DAG逐层代回，即在只加 S 的完整原商中返回一个旧单位。因此

$$1\in(I_{m original},S).$$

于是 S 在整个当前唯一2+2半权原商中为单位；由原g、A、B单位，z=S/(16g) 与η=4ABz²也为单位。这个推论不把 S=0 面内的任何额外条件单位无来源地外推到一般 S≠0 图。

接下来保一般同点权根与全部原节点继续；一块两权相等 h=0 的新输入保持原冻结字节，仍包括其全部 z=0 厚度，不因本篇成功去修改或重跑旧目标。
