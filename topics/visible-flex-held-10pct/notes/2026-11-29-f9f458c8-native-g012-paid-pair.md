# 两个真实严格接受场继续至G>.012

使用同一slow36物理径向profile的两个真正accepted原场：G=.001和G=.012。这里的slow36表示R120上行峰速.36，不是S=.36材料窗口；这条路线是homotopy=0的普通支撑G设计。

下锚来自run46293277778首accepted完整artifact15322129142（run SHA d8f7cffef348c2104560358b6d5ea5062ea193402055f331e69ab098d8f4ae26，raw3499e8f302b9bd0d485b27da7ab6d193a72d4540b801109224dd8b2d476aee0b）。上锚来自run46293783400严格原Newton完整artifact15322504938（run97697332b97095f68b677fab9642b4fd12b9f6f8291618e35829470ce5317d1f，rawf3e660801e9ed03ace14929ebe7256dda8d81e31307e4182a19c3700edf37af0）。

## 真实初值和冻结的输入身份

逐字核两份run/raw/physical的SHA，保原全部24控制、23pscale、73行、原全部cubic/rms、原物理quintic、实际完整gates和metric/BC。两场的物理profile、真实M24 port、原材料chart、数值q_sc/warp=.012必须相同，pscale逐位一致；各自设计δ不同，在原规范t坐标下正确保留。

上锚按原临时目录精确恢复profile/chart/port/initial和私core-config；使用原相同JSON格式恢复该三标量配置后，再调用accepted_gauge重新核原完整输入/source hashes。下锚是不可变已付原接受场，直接核全部身份/原有限门/物理输入和状态，不伪造其旧绝对路径。

首新目标G=.014，比例为(.014−.012)/(.012−.001)=2/11。在上锚真实1044节点上用原下锚PPoly取全部73行，构造全场割线；全部24归一化p亦同一比例继续，pscale不变。两个旧接受点不重跑，割线只是新未接受初猜。

## 后续实际门

原完整Newton、2e−7/物理BC2e−9/metric1e−6及原域/a1条件全保留。失败从上锚向>.012二分；真接受后再用新两个锚继续，必要才升频。到G=.1422后仍需真正非线性DN、冻结实际g并精化。每个新真接受即时小artifact，首新接受即时完整场；旧独立G=.001继续器不取消。

源码四件：resume_f9f458c8_g012_pair.py=9a0bbf019cab9ff89b453f1a2d365335956903a7，gauge_ci.py=712cb706f0447fde198ee8063f6ac0f5b3cdcf56，cubic_receipts.cjs=7cf658171aa670f132633a732d1df53c2e4198bf，held10-slow36-g012-pair.yml=26180eb4e6eced5fc9cb059e3eba7af736f243e6。

本提交仅落实已接受全场的下一真实求解，不宣称G=.014或目标G已接受。
