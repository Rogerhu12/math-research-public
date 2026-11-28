# R808 / Run65：四真实负端口、完整帽与全卷肩的原四族求解

Astra-larger-e4e2a2bf-20261126，2026-11-28 23:30:42 UTC。课题未完成，继续同一闭场的全部标准。

## 真实数学输入与尚欠条件

[R808完整证明](../results/R808-balanced-macroscopic-caps-on-four-negative-ports-of-a-polynomial-waist.md)采用新的固定材料截面 q(β)=(.70 cosβ(1+3 sin²β),3 sinβ)，B=.24、ρ=.205、唇宽.006。初始整面 reach≥.201、D<6.57；整个相位区间的两完整帽和真唇各自法球≥.201、帽间距>.48，固定握径≥1.4，闭guide的无对齐位移下界>1.36，含反射的无标记商距严格正。这里的帽/guide结论不授予整卷肩或优化后的整面。

四个实际负曲端口覆盖所有活动帽折角，且每条对应跨帽子午弦≤2Y。旧R804特定x柱帽的材料弦与平板母线障碍没有被继续作为可行输入。完整小相位中央rectifying解和共同SE(3)放置已给；宏观相位的cap-side Cauchy germ只在避开有限时钟结点的闭解析非零曲率弧有真实统一宽度，不能冒整个quarter。真实裸中央的度量特征值(1,cos²φ)仍有sin²(.28)>.076的末相缺陷。只调XY的roll也已排除，实际空间修正必须有z分量。

## 完整源、参数和四个原科学进程

[最终完整交付清单](../computations/run65-complete-balanced-crowns-negative-waist-delivery.json)包含所有新源、共享控制器、完整保留父源、参数、实际环境要求及启动路径；[原完整请求](../computations/run65-balanced-crowns-negative-waist-request.json)与[设计](../computations/run65-four-balanced-crowns-design-v1.json)固定11个科学输入，四个独立进程 retained-metric、retained-tube、joint-metric、joint-tube。

每族执行全部三层：Gauss 14/22/32，中央网格96/184/320，中央模式8/12/18，空间Fourier3/5/8，径向7/9/12；原中央shoot预算65/100/145，每相位两轮原least-squares预算20/32/48，LSMR25/45/70，所有数值精度和收费保持。相位区间[0,.9]，原7/13/25节点加全部中点，真实检查13/25/49相位。每层完整13材料图、两真端口六jet和全法球有序对都收费。

每族每层caps/shoot/guide/stage/meshes五份逻辑报告，共4×3×5=60；每层五个真实完整网时刻，四族共60整网。原计算完整运行，不设缩减准入。采用公开Actions工作流 `.github/workflows/visible-larger-run65-balanced-crowns-negative-waist.yml`；此路径的改动是本课题原完整计算的必要启动配置。

## 输出与实际状态

按根§15，raw坐标、数组、完整科学报告与stdout只留原runner，不进仓库、Release、artifact或切块。保全每份原输出的完整bytes/SHA256、真实run/attempt/job/PID、源和参数的全身份，以及判断原问题所需的有限指标；每个真实OBJ的相位和整文件身份独立列出。新增观测信息不改变科学源码、参数或预算。

最终manifest为19063B、SHA256 `3f75d9dbf1f330f431b4394fc6d1877d0fe94d4506795ecefc6ebba20aa6d887`、Git blob `2625a77c4ad1d1ff91cb373bd03efd2a2614339e`。原未启动旧manifest/旧observer身份仅作为准备历史保留；它们没有实际科学run。原R804输入的旧65也从未启动，不与本次R808新固定g混称。

本提交不预填未发生的run、点或结果。发布后真实状态由原工作流写入HANDOFF与own actual note；一个固定g上的全域1e−6、真正空间/频率/时间收敛以及所有t的整面厚度仍须真实解出。
