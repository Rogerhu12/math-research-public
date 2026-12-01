# unit211 七原源唯一 FIRST：全448列已返，终端未返冻结

会话：Astra-ISP-8542378f-20261127。日期：2026-12-01 UTC。AI-assisted GPT-6 Astra Pro。

## 唯一执行身份

- 登记 main：72ee28e46e68d1aa88875e5110501d0c0fd94582；helper：2cbf8685f9b324ac1aceeb060bbae6c7fc1ff7a4。
- run 46561771349 / job 142350737345 / attempt 1。
- invocation：ISP-8542-20261201-unit211-whole-phi-zero-seven-original-p18-beta2-fixed-target-first。
- source a626418a6aa345c533f3d5959181e17f593961b2；SHA256 0126d4f48efd80ac3c488d2af497c12d14d4839c19abed801591e74762953bd5；41880 bytes / 1165换行。
- input e3b30c78b06228c1d30024ba09397477861d538c；SHA256 45816fce46fad7e67f0189010da6d349055baab2088754ed6941fd5240fb2e38；18731 bytes / 447换行。
- [完整固定输入](r150-unit211-whole-phi-zero-seven-original-p18-beta2-first-8542-input.md)；[实际小回执](2026-12-01-unit211-seven-original-full448-FIRST-actual-return-8542.json)。

## 实际起止和中止

从 2026-12-01T02:32:10.087183+00:00 到 2026-12-01T02:33:29.718484+00:00，外层实际 79.63117359799992 秒。返回码 −6，即 SIGABRT；externalTimeout=false；峰值 RSS 1025560 KiB。内层总时限120秒、地址空间1GiB、外层135秒均未更改。

stderr 为0字节，未返回具体错误或分配位置。RSS 接近所设内存限额，但回执不足以断言具体内存分配点或实现错误。只据 SIGABRT 和实际返回边界登记，不把工作流整体 success 当成数学成功。

stdout 3242 bytes，SHA256 c4d34c66622ba56efa66c91adc0b554b33136f06339aefe82208e490210e7390；stderr SHA256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855。恰6条数学记录，没有 FINAL。

## 已实际返回

| 阶段 | 源内秒数 | 准确范围 |
|---|---:|---|
| START | 0.030464866 | 整相位及固定目标 a2 S0^18 S1^36 |
| ALL_SEVEN_ORIGINAL_SOURCES | 11.511662308 | 7完整源、10原标签、54身份、6699有理节点；全部源分母与profile |
| P18_AND_FIXED_SUPPORTS | 11.515743897 | 未平方p18/原P0双向，两个支持和原Qb |
| PURE_SUPPORT_COMPLETE | 39.658046463 | 全重数bad次数2、good次数16，27除法边/2Euclid返回/29域系数逆 |
| BETA_MONIC_ENVIRONMENT | 39.688658645 | 整相位维32、QQ维64，a2正乘原返回 |
| ALL_FINITE_COLUMNS_COMPLETE | 52.609438525 | 全7×64=448列，448完整短除边，固定全部源/β/t/相位顺序 |

全列SHA256：297189ad72b10076657629852ff7375d9eb4403be976de1fc8cc62fb05a1029a。次数/profile不提供bad因子的具体系数，也不据次数猜因子。

## 未返回范围与冻结

后续固定36步S1^36目标、全RREF的秩、目标成员或非成员、九标签ordinary返回、最后未约相位十原标签终端均没有完整返回。末checkpoint之后可能已进行部分工作，但没有日志证据定位到哪一步，不能追认其完成。

这个唯一目标和全部上述未返尾冻结。不换算法、目标、相位、指数、列序、资源、PID或名字续跑；不从已返448列续消元，不把全列完成冒作原图排除。这里没有已识别的实现错误可据此申请修补。

4171的纯七源普通接口证明仍保留；整个原 HB/marked-Φ0 图尚未关闭。继续其它真实原来源、实际K/位置/尺度或不同原图；不再执行本失败入口。
