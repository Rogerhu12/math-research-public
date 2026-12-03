# F1.875原采样诊断与两次拒收

原提交 e570780b909fea9cf8ed04b954562b381701ea7c，原段SHA-256 cbde4504ccdad540a29a97c7f7d3eb9aa528f65f4679905c710699ca95d7dac3；相对路径按工程目录解释。保留原字节与当时范围，新增高精度入口尚无物理结果。

新增单个真F5方向的完整余力1.51004e−5在原门内，零次新平衡。后续F1.875的48列原态满秩，原场六jet传递约8.32e−15，但独立采样误差1.61408e−6超过1e−7，故未装配H或生成新物理结果。实际精度诊断把原因定位到源列的近抵消归一化：完整原图、原算术输入逐字一致后，原网、半格、非原网诊断误差分别为3.40e−13、1.20e−8、7.48e−9。实际新入口已执行：旧1404坐标六jet零变化，native采样9.47e−10通过；真实G3/G5及半角格的新增列误差仍为2.17e−7–3.01e−7，超过原1e−7，所以再次在新H/新平衡前停止。第47列的近抵消放大仍须稳定计算，独立诊断较小的误差不能代替这个生产采样器的实测拒收。[原门实回](results/free_shell_H010_registered_F1p875_actual_Gauss_sampler_received_4f20805d.json)[单方向](results/free_shell_H010_K41_single_true_F5_received_4f20805d.json) · [原拒收](results/free_shell_H010_F1p875_representation_received_4f20805d.json) · [诊断与原档实收](results/free_shell_H010_actual_F1p875_sampler_M7_and_a45_K25_received_4f20805d.json)

