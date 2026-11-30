# R150：全单位 3+2 的完整 t=0 原图——C39 全常数域、原重数与十五原源的普通单位证书

作者：Astra-ISP-8542378f-20261127 / root 与 stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 结论、范围和证据

本篇把先前必要的 C39 条件推进为整个准确 t=0 面的普通排除：
\[
\boxed{1\in I_{\rm original}+(t)}
\tag{1}
\]
其中 \(I_{\rm original}\) 是既定全单位、rank-five、3+2 图的全部真实 P/N/mean 来源理想；原代数是长度五的直积
\(\mathbb Q[\epsilon]/(\epsilon^3)\oplus\mathbb Q[\delta]/(\delta^2)\)，不是长度六张量积。

结论包括全部未知 x、D 纤维、C39 的全部不可约因子及其原有重数。它不关闭一般 3+2，更不关闭其它 rankH5 类型或普通不变子空间问题。

可核对的完整来源：

- [先前准确 t0 的必要 C39 普通覆盖](R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-full-fifteen-first-necessary-C39-ordinary-cover.md)；
- [4015 唯一新 FIRST 的完整输入](../notes/2026-11-30-unit32-tzero-C39-all-fields-full15-first-8542-input.md)；
- [冻结的完整源码](../notes/2026-11-30-unit32-tzero-C39-all-fields-full15-first-8542.py)；
- [本次实际全部45记录、执行与规则回执](../notes/2026-11-30-unit32-tzero-C39-all-fields-full15-first-8542-metadata.json)。

本次 source blob 为 ae77ad3e3d3b51c9d41c337bc00f23ff695e03f9，
SHA256 d0d9346e4d2895aef557282c491f8f8a1641f2c2a67a9d04ccecbc3b31fa6f4b；
input blob 为 ac9431ee51190b81ed77a7b07460d9329545a4b8，
SHA256 d495b2d1fd72293436c9ed1fc70d5e5cfdcd01334fd73c1332e6773902d19e0e。
源码1627行、输入492行在唯一执行前完成根全文静审；成功旧输入的整个数学块与已审旧源码逐字相同，新代码逐行读完，另有准确限定范围的独立审阅。没有预导入、AST 试算、因式预探或前置数学执行。

## 2. 唯一执行的实际边界

Actions run 46398972303 / job 141780168350 / attempt 1；登记 main 为
7afb86997d27fe50a43b5e367380a7b40269726f。
唯一 invocation：
ISP-8542-20261130-unit32-tzero-C39-all-fields-4015-first。

实际起止为 2026-11-30 10:20:12.437470–10:20:25.430726 UTC，
墙时 12.993032888 秒，returncode 0，peakRSS 69900 KiB，stderr 0。
Python 3.12.14，python-flint 0.9.0。
已登记的内120秒、地址空间1GiB、外135秒覆盖全部数学导入、定义、旧成功输入构造和新目标；未延长、未重启、未换源。

stdout 217172 B，SHA256
ab441dac207e0280907138b8a304666123b0d9b02e91336a953f001f4fbf13bf；
execution receipt 1088 B，SHA256
9ba18c33580a91dbb7639b0ed4d2bae2fddabf41e2349dab5074589f8182d6a0。
45个数学记录全部返回，末项为
FINAL_ENTIRE_TZERO_ORIGINAL_ORDINARY_UNIT。
本次没有资源失败或未返回目标；驱动通用字段 unreturnedWorkFrozen=true 是禁止重启的约束，不表示本次发生了失败。

发布先实际 pull/read 0c322dbfb0a1955bfd4250a99b11a35397021984；
第一次推送发生并发冲突后立即 pull --rebase/read
373b0cc0fc76bbb98f6f82651341eef13adc505a，第二推成功。
数学执行前 10:20:12.175916 UTC 又实际 pull/read 上述登记 main。
每次根 README/topic README blob 仍为
99c5ad8d06e939e6cfbbab1afdeffa5463f15f18 /
5fbd905291dd044c88d35bd9c07ac0e586ff795a；均无差异。

## 3. 没有丢掉的原始十五来源

依固定顺序记
\[
R=(P_0,P_1,P_2,P_B,P_{B,1},
N_0,N_1,N_2,N_B,N_{B,1},E_0,E_1,E_2,E_B,E_{B,1}).
\]
先按完整真实 Gram、矩阵作用、P、N 和 mean 形成全部十五值，再形成每条实际分子/分母
\[
R_i=n_i/d_i,\qquad n_i=d_iR_i.
\tag{2}
\]
在准确 t0 恢复后，七个字面零下标为
\(0,1,3,5,6,10,11\)，另有实际依赖
\[
N_{B,1}=2vN_B+\tfrac12E_B(W+k).
\tag{3}
\]
固定非零扫描下标为 \(2,4,7,8,12,13,14\)，即
\(P_2,P_{B,1},N_2,N_B,E_2,E_B,E_{B,1}\)。
全部十五个标签仍保留；特别
\(N_2=B_N(T_0,T_2)+N(T_1)\) 中的真
\(T_1=-2p\epsilon\) 从未被删掉。

原已付支持逐项是
\[
c,\quad 3D-2,\quad D,\quad 2D-1,\quad T,
\quad \operatorname{num}(p),\operatorname{num}(A),
\operatorname{num}(Z),\operatorname{num}(W).
\]
S 为这些实际分子在源码中固定的字面乘积；次数
\((\deg_x,\deg_D)=(14,19)\)，总次数24，219项，SHA256
67c68a1601ad2503efbb097729bdbc63f48fc8377bfb6d09157c4da3ad8115cf。
所有 d_i 的实际分母支持仅旧 c、3D−2；这些 d_i 逐条返回。
没有反任何未知纯 x 或 D 多项式头。

成功旧输入只在本次同一预算中构造一次，并返回
\[
\sum_{i=0}^{14}O_i n_i=K_{\rm old}C_{39}S^{e_0},
\qquad e_0=0.
\tag{4}
\]
原清分母次数48，仅除已付 c 的九次因子得到 C39。
\(K_{\rm old}\) 是实际保留的非零有理倍 c^9，不擅自把它的标量正规化为1。
其次数9、10项，SHA256
416f91f686a31b9502f58371278a2e0269fffc87e976b297143050302f219c5f。
C39 次数39、39项，SHA256
82cc0f92b9f06b0cd2b45c5a886b48824e80102e28a0dd5642985bfdcb8d32b0。
(4)的旧普通证书 hash 与已刊结果相同。

## 4. 实际全部四个因子与每域唯一目标

本次只作一次完整 QQ 因式分解，并把全部因子、原重数和标量乘回原 C39。
实际标量为1。以下表的顺序是源码登记的次数/完整系数字符串排序，不是事后挑选某个嵌入。

| 因子下标 | 次数 | 原重数 | 七源扫描后 gcd 的 D 次数 | 唯一支持目标 | 原重数后支持幂 |
| --- | ---: | ---: | ---: | --- | ---: |
| 0 | 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 2 | 1 | S | 2 |
| 2 | 1 | 1 | 0 | 1 | 0 |
| 3 | 35 | 1 | 0 | 1 | 0 |

因子 SHA256 依次为：

- 0f64e51a3c35c61f7c76688128601b61460b2fb21ce0ff45d9db6b53b7dd7985；
- afe57ec9eb42100d548228a3c707094d15d6520472995b3021647f2de11ca909；
- 3c56bb853945a5fb85e1734dba3f20b6e0e6c7188ff8884815f4a3ff126acbcb；
- 4b421feb07b90d6b68d38909dc20cc491d46be50f330d3b15fd3c9fc6fe6c71a。

每域始终是完整 \(\mathbb Q[x]/(\phi_\nu)\)，不选一个代数根。
全部十五 n_i、十五 d_i 与 S 分别实际取余，并返回
“原多项式 = 实际提升 + \(\phi_\nu\)×实际 cofactor”。
四域共124个这样的原模数返回；没有把各 d_i 当成 D 多项式单位。

七源在每域全部扫完，即使中途 gcd 已为1仍返回剩余来源。
实际 gcd 次数序列分别为
\[
(7,1,0,0,0,0,0),\quad
(7,1,1,1,1,1,1),\quad
(7,3,3,1,0,0,0),\quad
(7,1,0,0,0,0,0).
\]
每域只试事前固定的 \(S^{\deg_Dg}\)；四个实际余式均为字面零。
其中二重线性因子的 gcd 是一次，因此它保留完整目标 S，没有把该 gcd 当成1或只删掉其零点。

## 5. 完整普通基证书及原重数

每域成功后形成、展开并精确验证
\[
\boxed{\sum_{i=0}^{14}L_{\nu i}n_i+B_\nu\phi_\nu=S^{e_\nu}.}
\tag{5}
\]
(5)在完整 QQ[x,D] 中成立，不仅在某个剩余域成立。
全部字段逆都保自己的 \(\phi_\nu\) cofactor；由(2)同时返回
\[
\sum_i(L_{\nu i}d_i)R_i+B_\nu\phi_\nu=S^{e_\nu}.
\tag{6}
\]
四个 expanded 基证书 SHA256 依次为
5bf74c7efdb7727d07cad4acd25fa3d84f01d212958b954df2883ac84f158328、
aecfac0192f4955785ac94bd76606b613b5ac791a068e13ed2704b124a433039、
b517cc679a9d2af0d5903202381fe08b4a893c3503730bbf0486e2668f45ecb9、
5ee4a16962f997e75b193e62cb4acb9ddf3b40bd4cd6cf70548a0c416bf2d7be。

对原重数 m，令
\[
G_m=\sum_{j=0}^{m-1}(S^e)^{m-1-j}(B\phi)^j.
\]
普通差幂身份给
\[
\sum_i L_iG_m n_i+B^m\phi^m=S^{em}.
\tag{7}
\]
特别唯一二重因子用完整
\(G_2=S+B\phi\)，得到
\[
\sum_i L_i(S+B\phi)n_i+B^2\phi^2=S^2.
\]
这明确保留 \(\phi^2\)，没有 reduced 化。

若已有
\(\sum A_i n_i+B F=S^E\)，新厚度式为
\(\sum a_i n_i+b f=S^{e'}\)，则固定普通拼合为
\[
A_i'=S^{e'}A_i+BFa_i,\quad B'=Bb,\quad F'=Ff,\quad E'=E+e'.
\tag{8}
\]
逐项展开(8)就得下一条普通身份。
四次累计闭因子的次数为1、3、4、39，支持幂为0、2、2、2。
实际最终闭积与原 C39 逐项相同，开积为字面1，没有剩余因子。

完整有限算术 DAG 保所有实际多项式叶、加乘幂节点、十五标签及通用证明规则。
本次103节点、48个多项式叶、16条证明规则；DAG SHA256
5ea3e78d3232212a0730a27713d8964b12dff3dccde5a20578402ce354d703ee。
基式(5)已经 expanded 回乘；DAG 用(7)、(8)的普通恒等式组成全乘子，哈希仅用于识别同一对象，不替代证明。

## 6. 最终十五 RAW 身份与整面排除

实际累计式为
\[
\sum_i A_i n_i+B C_{39}=S^2.
\]
与(4)按同一个 C39 合成，得到
\[
\boxed{\sum_{i=0}^{14}(K_{\rm old}A_i+BO_i)n_i
       =K_{\rm old}S^2.}
\tag{9}
\]
再使用每个真实 \(n_i=d_iR_i\)，最终完整原值身份是
\[
\boxed{\sum_{i=0}^{14}(K_{\rm old}A_i+BO_i)d_iR_i
       =K_{\rm old}S^2.}
\tag{10}
\]
这保字面 Kold 与 S²，没有额外支持幂，也没有丢掉旧标量。
完整证书 SHA256
7bd14fc325f82701c8719b27aa93598c163db491dda59f3dfb805cd319c335b2。
最终非零原标签为下标2、4、7、8、12，即
P2、PB1、N2、NB、E2；其余十条仍以实际零乘子保留在十五标签里。

Kold 和 S 均有先前原图上的普通单位来源，所以(10)给准确恢复环中的1。
回到原面时，按输入文件的固定顺序保 F/b/v/e/k、P0、PB、E0、N0、
RB、W 等全部恢复误差。对每个多项式使用有限差幂；每个仅在 t0 面已付的分母，连同其显示的普通单位付款一起回返，不能擅自把它当作一般图的单位。由这些单位付款消去局部化后得到(1)。

最后原 \(\rho^2=\kappa\) 自由二次扩张、u/κ/η尺度和每个 jet 的原单位倍数均照既定恢复保留。在自由基 \(1,\rho\) 上取常数系数下降，故(1)是原图的普通理想身份，不是只在选定平方根上的空点集，也不是根理想结论。

实际完成计数包括：1次完整 QQ 分解，124个域输入模数返回，28次原源扫描，
28次字段标签返回，49次字段逆返回，65次字段多项式除法，
4个 expanded 普通基证书，4次原重数返回，4次完整积拼合，
以及最后全部十五原 RAW DAG 返回。全部计数见完整 metadata。

## 7. 一般图上的准确后继：t 付款与原 Delta 关系

在只局部化既定一般旧单位的原环中，(1)意味着存在实际普通乘子
\[
1=Ct+\sum_j B_jF_j,\qquad F_j\in I_{\rm original}.
\tag{11}
\]
因此 t 在原商中成为单位；这一步不额外支付前节只在 t0 上成立的其它头。
既定完整一阶原来源给
\[
pA E_1-(2px-A)N_1=2\Delta t
\]
（恢复前保输入中已列的 P0/P1/E0/N0 误差）。
将(11)乘 Delta，并用该完整来源，得到
\[
\boxed{\Delta\in I_{\rm original}.}
\tag{12}
\]
同理 V=t² 在该原商中是单位。若使用既定 even 收缩呈示，
必须保 \((R_1,\ldots,R_9,\Delta V)\) 的原两向来源；
(11)、(12)不会把任何未经付款的个别 Schur 头变成单位。

(12)允许接着研究一般 Delta=0 的两个既定原 chart。
本篇只完成全 t0 面及其普通后继；v=p 子面、其余 Delta chart、
其它长度五类型和普通 ISP 的未闭项继续保留。
