# W/b0：D 正阶完整单 mu 首次原输入

会话 Astra-ISP-8542378f-20261127；日期2026-11-29（Asia/Taipei）；AI-assisted GPT-6 Astra Pro。

唯一新目标：在固定剩余特征1009、已付完整mu/Gram整及P02单位之后，对整个D剩余为零图作一次完整单mu原域覆盖。不是原特征零D非零图的移用，不使用物理秩剩余非零，不重算任一已登记边界。

原推导与所有分母支付见
[完整单mu原参数图](../results/R150-appendix-unit211-W-b0-D-positive-entire-single-mu-original-parameterization.md)。
源码19841 B，Git blob d13bb94b36eb0f61e9cdd07824c54889f092bdfc，SHA256
2f18746c55edcf1b21434ede66d66b4789fdc293cb3d6f1b3c4c4a25c0032cbf。
文件2026-11-29-unit211-W-b0-D-positive-complete-original-mu-fields-8542.py。

固定Python3.12.14、python-flint0.9.0；源码最初时钟120秒、1 GiB地址空间，外135秒；单线程。终端恢复后可在同一固定版本的本地Linux执行首次，也可由已登记Actions驱动唯一执行，二者择一，不双跑。执行时刻、地点、exit、RSS、源SHA、完整小数学记录字节/SHA必须另行真实记录；本地运行不虚构run/job。

## 原同点参数

A=(mu²+4mu+5)/2，B=(mu³+6mu²+12mu+7)/2；
ell=A³/B²，T=A²/B，kappa=A²/(mu B)，u=−A(2mu+3)/(mu B)，e=u−1；
L=(4u−ell)T−u ell mu，Q=−2ueT/L，k=Q/e，Vbar=uk+2，delta=1−Q，m=u−ell，M=delta ell²−m²。
D0/E2/E3/q2/b0原身份先支付mu,A,B,2mu+3,L；旧e单位保全。源码在QQ[mu]只做上述新定义及完整七个原回乘，不执行旧门。

唯一必要输入W=ell*k*Vbar−u*((k+2)²−2ek)的完整普通分子；不剥任何因子。若W模多项式零，整个图保留并停止。若常数非零，按原W单位身份直接排该图。否则唯一完整Fp因式乘回，然后按次数/系数字典序固定遍历全部完整K_phi。

先按完整原推导排mu/A/B/(2mu+3)零，再旧e零，再原QL=−2ueT排L零。其余明确已付单位清单：
e,k,u,Q,delta,Vbar,ell,M,m,k+2,Q−2,Phi,k+4,T0,Ast,J−Q,2u−1,P02。
只有在整个K中某项为零才整域禁止。其余点的原W分母必须非零并完整回乘；每个K逆均返回1，不选一个mu根。

在同一K[f]和整个rho²=delta二次代数中，源码直接构造原四行/dual迹，保真E1的−4d0d1，逐项返回N0、P0、jet和完整值碰撞sigma0。固定十二原顺序：
q2,E2,E3,E1,EBe,EBo,N1,NBe,NBo,PBe,PBo,NV。
即使某些条件恒零，原标签仍在最终十二坐标中保留。一次顺序联合gcd，所有短除乘回，同f Bézout标签全部普通回返；gcd=1后立即停止后续gcd，未用条件留零乘子。若gcd非恒定或全零，保整个剩余gcd而不宣布排空。全嵌入与f的全部重数均不丢弃。

不执行旧A/W八阶、P02五次、JQ投影/环境、旧QQ D0目标，不求第二结式，不作根抽样、rank门或分母范数。资源失败即保实际范围，不增时/换算法/改源码续轮。

仓库仅保存源、定义、run/时间、SHA与小profile/最终统计，不保存系数载荷。最终数学结论只按该唯一实际返回登记。
