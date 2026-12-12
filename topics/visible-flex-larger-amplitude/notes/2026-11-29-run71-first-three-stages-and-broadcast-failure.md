# Run71 首次公开执行：三个混合核起点的返回与帽加权起点的异常

2026-11-29。原 [run 46207270813](https://github.com/Rogerhu12/math-research-public/actions/runs/46207270813)、attempt 1、job 141172731615 对应源提交 `f263e083564d5b7222c4678bf722d13d2d5e0205`。科学 PID 2716 于 2026-11-29T00:37:59Z 以 1 退出，任务于 00:38:04 UTC 以 failure 自然结束。原 R780 任务 46199294994 的制品 15284672601 在本 runner 开始与科学退出后同为 106371761 字节，SHA-256 `2d55cb1780e49c40b1d51605518f69d3ccd919505d0cc7d50bba3633c22de155`。

三个 mixed-kernels 粗层原报告均记 complete。各九个实际材料相位上的最大整度量误差分别对固定初场和径向设计测量。最后一列前的 D 为报告的 Darboux 算子残差，无长度直径含义。

阶段|设计|相位数|初场 Gram|径向设计 Gram|Darboux D|整份原报告 SHA-256
-:|-|-:|-:|-:|-:|-
0|seed-81701|9|0.4284091555|0.2073800345|3.00849451|`a8924bf00ddd961c2f21a850ef0d80e45dc6abdd3948c82d756d23a35028ad2d`
1|seed-81731|9|0.4284075196|0.2073797019|3.00849702|`4cab31364013f9d7c4fa7ea572f0ced90751b0a202da73de94fad04e6c79f64e`
2|seed-81761|9|0.4284056845|0.2073793292|3.00849985|`d52f17da6bee989305be648b25edb1c233728465f5308b683892364314ccee7b`

随后第一个 cap-weighted 设计在建立真实径向试空间时中止。其二阶权重解析值是常数 0.90/(B−A)²；旧 `darboux_height_development.py` 第 43 行试图以 `dd[:,None]` 对标量取数组切片，产生 `TypeError: 'float' object is not subscriptable`。剩余 15 个原阶段、三家冷冻场加密、三个 69 相整闭面与 21 个终网的数值返回均未产生。

原公开[终态观察](run71-darboux-finite-shell-46207270813-1.json) 15220 字节，SHA-256 `311725b3619851be418657b750deac2e2857f83a9eb5167fe48cdd75ad8c59cc`，Git `2f860887b5863f57ff5c8f8e083c47d1aff7ede5`。原科学 stdout/stderr 7174 字节，SHA-256 `f89128f3e480c249158267f6cf843b20bae1670d4659e1f6a17726326a8e46a8`。原 runner 八件索引 961 字节，SHA-256 `9efeee76dc57be0dab2966c3c74a906d07bf267992d7ca3312471777cf93d76f`；点与场在公开记录中仅有完整身份。修复以相同解析常数填充整条实际径向数组。后继独立公共任务必须重新建立自己的三个粗起点，再继续完成原 18 阶段及三家全部终测。
