# G=.001三阶路线的原生准备与首个连续接受锚

原生run46293277778的prepare job141441458291已真实完成。原415节点/414格RMS为5.6489894125692066e−5；同一物理三阶场只细分45父格成为542点/541格，全部原五点重评RMS1.8429540833609862e−7，原97边界最大6.279440403677999e−12、物理24端行1.2558880807356e−13，所有入口行零。真实原始场SHA4060b922736c64c3e7da1ab5f243149806a8809515ad3d707d5600fceb00bcb4，自适应raw SHAaa8afd056f9c8549bfc048419cc7fccea3fe62fe5b4249c9b53cb61e86d73aa4。详见[原生完整小回执](2026-11-29-f9f458c8-numeric-cubic-start-g001-native.json)。prepare是初值评价，Newton次数零，不自行授予BVP接受。

## 运行中已保存的真实接受点

随后原完整solve job141441783304已保存至少三个真实accepted，索引见[首三个原生接受锚](2026-11-29-f9f458c8-numeric-cubic-first-three-native-anchors.json)。根已用官方artifact API独立核前两份名字/原SHA，数值如下为名字中显式保留的精度：

| G | 点数 | 原RMS约 | 物理BC约 | 独立metric约 | 官方小artifact |
|---:|---:|---:|---:|---:|---:|
| .001 | 542 | 1.832e−7 | 1.506e−19 | 8.980e−10 | 15322782418 |
| .0014 | 559 | 1.997e−7 | 6.832e−17 | 1.257e−9 | 15322294327 |
| .00194 | 578 | 1.984e−7 | 2.109e−19 | 1.742e−9 | 15322879150 |

首个真正接受的原run SHA为d8f7cffef348c2104560358b6d5ea5062ea193402055f331e69ab098d8f4ae26，raw SHA3499e8f302b9bd0d485b27da7ab6d193a72d4540b801109224dd8b2d476aee0b；首完整场已即时保存artifact15322129142（3,577,399字节），不必等待长作业结束。每个小artifact含完整run.json/acceptance.json，包含所有24物理a、所有p/scale及原solver/audit门，是真accepted_gauge执行后的输出。

新增零求解只读入口held10-slow36-read-g001.yml，从正在运行的主任务仅下载已完成小artifact。它逐份核字节SHA、原original_finite_checks、原physical/raw身份、全物理a与p/scale、G/δ/metric/RMS/BC，然后输出全精度。它不下载大数组、不修改引用、不重复任何Newton。全精度回执将据实际只读日志记录，不用截断名字替代。主继续器不停，已有两个真锚后采用完整场/p割线。

这些是不同G的有限前缀设计接受，尚未满足目标G、真正DN、同g全时闭图/reach及最终加密，课题继续。
