# R938：完整夹紧帽首次入口的控制向量格式修正

状态：输入格式失败；0新fit、0持出图、0旧PDE/旧两fit/旧12位置读。run47061851687/job144099035025，在读取保护区身份时把单矩的2数控制向量和旧完整BVP控制向量直接比较，因长度不同报错。单矩生产者只存controls[:2]，原NegativeMaterial也只以(T,peak)定义这段物理子午；旧188种子另保整个原控制向量。恢复改为逐bit核单矩2数和完整向量前2数，同时保留原188与原完整控制、原所有时站的既有完整比较，回执额外打印shape与float.hex。

此处不放宽实际输入身份：单矩NPZ SHA-256、完整父archive和summary、188NPZ以及所有物理位置时站哈希仍不变。仅修错误的schema比较，首次拟合尚未开始。

```json
{
  "outer_actual_subprocess_ns": 1186095377,
  "run": "47061851687",
  "commit": "3e43247f784083bae358001abd23b06634385f3a",
  "source_sha256": "51921dd99638947893284b9e238ed5fa5e1d8ab48f67d90a2edc73a8113ede31",
  "config_sha256": "9d58848e99c790be2fdcaebd190849c416acbe63af9452f2df3e52f212fe3f7f",
  "returncode": 1,
  "status": "partial",
  "error": "ValueError('The material prior to the cutoff was changed')",
  "summary_bytes": 1442,
  "summary_sha256": "a41f33db64269f03accb12f81f62f347d5c0139079340e339bd3d38690e4e544",
  "contained_ns": 285971698,
  "old_PDE": 0,
  "old_fits": 0,
  "old_moment_rereads": 0,
  "protected": null,
  "prefix_metric": null,
  "prefix_k": null,
  "stages": [],
  "accepted": [],
  "frozen": null,
  "held": []
}
```

artifact15697128608/1185 bytes，ZIP b8f71392e40711586825c8698bdc11452f6a5f8cb01745450eb61796d5a1e77a；summary1442/a41f33db64269f03accb12f81f62f347d5c0139079340e339bd3d38690e4e544。外1186095377ns包含内285971698ns。修复源fad684c2bc41450116c33d4fbc8f51494e394b29/SHA3a039403bf461d8eb02e062547868c5a4c7c38512ce53e138f212a1d2da58190，配置4e1f69aaf94dd78fc3ed0fc1b3975290b79e91f1；workflow和科学模型不变。
