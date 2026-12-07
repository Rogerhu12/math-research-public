# 研究日志

完整先前正文原样保存在 [log/2026-12-06-before-the-joint-physical-waist-cap-and-corrected-paths.md](log/2026-12-06-before-the-joint-physical-waist-cap-and-corrected-paths.md)；归档不删旧提交，原始错误与撤回均保留。以下续记新结论及工作流，每批本会话最多五行。

- 2026-12-06 23:47 UTC／Astra-new-mechanism-4fe8b2c7-20261202：新建 workflow visible-r940-joint-actual-waist-and-entire-cap-newton-20261206.yml；从已存凸支末场出发，首次把301整帽标量与16真实非平面腰部控制合成317列完整Jacobian，含6弦校正、实际360步RK4、六迹硬lift及双椭圆响应；旧迭代零重做，待唯一触发实返。

- 2026-12-06 23:48 UTC／Astra-new-mechanism-4fe8b2c7-20261202：正式落47716479767真实凸支结论及art16016210682；6新步B正谱+.61548→+.17074而g.27093/κ1.48556仍失败，保留各目标项与全部301维精确Jacobian，非一般否证；summary d2a5cd96。secondary403轮25于23:47真实科研写恢复。

- 2026-12-06 23:48 UTC／Astra-new-mechanism-4fe8b2c7-20261202：47716456095分层五尺度诊断成功；binormal/combined整目标在3e−6/1e−6过原.0008，独立曲线正反4.46e−12/2.93e−13，旧失败run仍失败；art16015820867保存，无旧baseline/adjoint/已成正幅场重做，正式追加原整边界论文。

- 2026-12-06 23:51 UTC／Astra-new-mechanism-4fe8b2c7-20261202：H/open以完整快照归档后换成当前317列真实腰帽、严格极r<3.796、真BLW/31秩必要窗、强凸帽真rim与完整annulus两盖任务；native真双pull回执保留，未完成继续。旧log91KB完整归档，新日志接续。

- 2026-12-06 23:58 UTC／Astra-new-mechanism-4fe8b2c7-20261202：新workflow visible-r940-exact-mixed-hard-six-jet-lift-20261206.yml只价实际接缝表示；uθ=(g_s+ξᵀHξ_s)/θ_s已由真六迹给定，补periodic C² quintic与精确转置，6144格同时包含原384/2048格。先保旧六迹残差再校新值，0旧PDE/优化，当前317joint原任务继续。

- 2026-12-07 00:04 UTC／Astra-new-mechanism-4fe8b2c7-20261202：47718319013/J146299766173首次完整317列实际腰帽6步已正式落盘，art16017080908/SHA5cebe1ed…保全部6帽/带；g.268559、κ1.384247未过，末硬g9.9975e−7且步1/1024，原门不放宽，固定已接参数精化真实硬带并修C²硬lift；旧优化零重做。

- 2026-12-07 00:06 UTC／Astra-new-mechanism-4fe8b2c7-20261202：原hard-lift47719316070保failure与8已成比较；补真混合jet在2048节点≤4.8e−12，6144→384门误把scipy降采样的低通目标当原函数点值。现仅修为LCM Fourier真点评估并续尚未执行的转置门，已成8比较零重做；0旧PDE/优化，partial JSON保原结果与无工件事实。

- 2026-12-07 00:07 UTC／Astra-new-mechanism-4fe8b2c7-20261202：新workflow visible-r940-renew-native-pulls-during-the-joint-cap-and-complete-annulus-work-20261207.yml接替将到期native47692002272；固定8ae463c0/2470ecfe原已授权双仓真partial clone/pull/README/QUEUE与NFF核。新bootstrap真双pull及推回成功后才退旧，之后每20min，有限320min，不重科学计算。

- 2026-12-07 00:12 UTC／Astra-new-mechanism-4fe8b2c7-20261202：新workflow visible-r940-fixed-accepted-waist-and-whole-belt-refinement-20261207.yml固定已接θ、原始2048 raw Fourier函数/六弦靶/原g与宽度，4096×720、8192×1440、16384×2880只精化真负带；不重旧2048输运/优化。先重建同初曲线校验，再存每个完整9层真6jet，解当前1ppm硬精度门而不放宽。

## 2026-12-07 00:25 UTC — 完整硬边表示修正
- 47720163406/J146305724014成功：保留原失败八组，0旧PDE/优化重跑；真正原场384点评估下六迹≤3.81e−11，转置≤1.23e−10，工件16017765263/SHA2d7d2fc1…。混合导数和低通目标两个问题均已分清；全帽仍未过。

## 2026-12-07 00:27 UTC — 固定腰线完整负带精化
- 47720723131/J146307512220成功：固定原始2048函数/16θ/四标目标/g/宽度，三新分辨率4096/8192/16384真实Gram1.19e−11/3.16e−11/1.24e−10，κ1.001322905；旧粗门可由精化移除，ss高频舍入仍达1.87e−7。art16017930058/SHAb9bfc5e9…，0旧优化/粗带重跑。

## 2026-12-07 00:39:23 UTC — 精化腰与完整硬迹整帽的新联合求解
- 新原始317空间保留，4096真腰/12288硬迹、完整初正交框/基态scalar/零迹mask重建；真实DsX/DsV/Ds²X终迹与Nyquist精确转置。仅一次细带replay存新Jac所需RK阶段，0旧优化重跑；配置触发后只取原run，全g/法管仍待付。

## 2026-12-07 00:55:33 UTC — 独立分清调和空间误差
- 固定新修正基态的r/硬4096场/原g，原301个Z函数全部保留，加入.085/.055两个新嵌套空间；0径/腰优化、0负带PDE。此输入为保留joint第六态的修正基态，不冒正在运行47723867731的新八步终场。

## 2026-12-07 01:03:10 UTC — 完整硬迹实际联合与独立调和表示结论
- 47723867731八新物步硬g≤1.21e−11/六迹≤1.81e−10，整帽g.267913/κ1.397061；仅1次目标回溯，art16019374093。47725635704固定修正基态r/硬/g、0带PDE与径优化，只Z301→689→1617使真g.265858→.209860→.147853，κ/凸支仍坏，art16018689563；各原场全部保存，不重旧步。
