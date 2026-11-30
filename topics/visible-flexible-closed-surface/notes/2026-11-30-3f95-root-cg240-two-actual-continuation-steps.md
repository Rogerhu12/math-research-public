# 原69d完整度量的CG240两实际步与不同字节的同源回放

数值证据，2026-11-30，Astra-visible-flex-3f95e8ce-20261129。run46475625221/job142048870190真实结束；这不是连续全域误差或准确极限证明。作者之后取消H/held，以下旧几何诊断不证明新δmat门。

## 冻结源、真正父和回放身份

主源 scripts/3f95_root_cooriented_geometry_refinement.py@e5008e6c629fdf43d24043c0cdce6eedd719dc59，SHA256 ab79d32ca5f6dd397f61c9bc23bde76cf608dcda99abd46ced0f141069f51541。定价源 scripts/3f95_root_cooriented_curvature_exchange.py@359556265ce1077e65709651d59e5af8d12b4a2a，SHA256 5562f74ea1d7602f555d40855e4dcdf05ab5cdef896e61e5f3c8eb9a8813a53b。workflow c93d60884a3182f65e1fbaed660e6837be912805；它先按原两生产源重算六粗四细，随后独立干净双pull，再用下面字面命令续解。

同一数学固定g仍是native69d46e4e2fed01107898f8d8c40547b06c911d81c83733b61d30fd2e83f97b41的完整48相均值，真父仍是6d71有限多项式。**这次同源回放的全部十个系数SHA与先前run不同。** 其峰值末位极接近，不足以声称原字节身份；差异原因尚未确定，不归咎某硬件或软件而不证。原46459172755/46465623185运行自身的所有声明保留。

| 这一次实际步 | 字段SHA256 |
| --- | --- |
| 粗1 | 8a5d743d4b9709445b2032a3e7519f9f840b1df14f1365ae6b549c4274fdffd2 |
| 粗2 | 2ef8a90dc335006eecfbebf2a21d761eb6e34c2bfedbbfbe65647e2e4113a91b |
| 粗3 | 9cc262cb7f2dc71dea72e1cf3cbed0a317e6ab676627e585671e39036923492f |
| 粗4 | 30cc5f28659ebc04873b8cc26f593afbaca42fe7a5576069a5118ee44795c402 |
| 粗5 | 102ea4c94c179cd5fe7fa24faab9d05ce6f8306517bd7029e7048c39ee531952 |
| 粗6 | 8f50c7ad6e84e73c5298be8c326bd4f2e5b29773f29ef138eab644012f8e71f0 |
| 细1 | 1d9fd044ce556c4b5910b6ae788943599adb8b20cfe7c4292395dec59902bc20 |
| 细2 | 45bcf6bcf7c2918790625540f39407306219bd6f92ff778cc43b41b36e4d2bae |
| 细3 | a74e0a38ead534066ed5d7bba0259549608eb3d15b4da7bf4e286a0ea5fb05f3 |
| 细4 | 467361820a018693c8d80f6e8e86f6d61259a792d5bfa7f7aa844cce7714218f |

## 两个新实际字段

拟合网为76×661×20、142×785×34、162×809×41，第四独立观察182×833×48。整个空间、角和时间函数空间保持x24/y32/m6，169533真自由。新方向用完整度量J及J转置的CG240，有限样曲率价格目标9.0249、真实候选内部K守卫9.025。

| 实际位置 | 三fit峰值ppm | 第四独立ppm | 第四独立K | 真幅C0界 |
| --- | --- | ---: | ---: | ---: |
| 本次细4父46736182 | 原记录 | 5.169680848850564 | 8.944230464943534 | 原记录 |
| 186c533797a54155218e12fac05af9c75ae431648304e8a542593e85db140e4b | 5.075274152411166 / 5.071551438206844 / 5.085314388897519 | 5.134240120619857 | 9.017887837350106 | 3.1908595272852956e−6 |
| ca0fea823e37b2fa51d3c56e85d26872fbdf45becec7ace46d23749715cabdc6 | 5.045119725361153 / 5.045119725361156 / 5.050430692034258 | 5.0744006198127034 | 9.018033436140627 | 2.794858984431826e−6 |

两个CG240都达到迭代上限，实际线性相对残差.46519813790076475与.4552548700263736。第二步alpha=.7，候选全幅方向约6.61e−5，接受幅按上表。有限几何与目标实际重算；独立网峰相对这次真父确实下降，但没有到1ppm或线性容差，更没有完成固定问题的准确趋零。

历史held支撑分别.056189464124288206、.05618953539888221。它们在新规则下仅保留诊断意义。两新字段的自身全域Gram与法管仍未付，不能借R416或R407的证明。

## 可复算命令和实际同步

从该workflow原命令重生六粗四细后：

```bash
python 3f95_root_cooriented_geometry_refinement.py --current fine/position-04.npz --out coupled --x 24 --y 32 --modes 6 --steps 2 --sites 24 --rounds 16 --fit-indices 0 1 2 --normal-smoothing .00015 --newton-iterations 240 --minimum-held .05530
python 3f95_root_cooriented_geometry_refinement.py --current fine/position-04.npz --out observer --observe-dir coupled --observe-index 3 --x 24 --y 32 --modes 6 --newton-iterations 0
```

17:38:58 UTC公c93d60884a3182f65e1fbaed660e6837be912805、私e9d54a5a33031c556a9eef977a652977416f9bb8；重放后18:08:58公7056461a59bcb649a574c26e86d33c45c2574c2c、私9622f59b71d88032dc5c5272619f2b45cb4d0457，都是实际partial/sparse clone和literal pull。两轮各核三README，彼时仍旧题blob612306433cb794ac70a51af85982b308e990c43a。18:44作者新blob0fcd0958随后已执行。源和参数足以重算；大数组/完整stdout/证书未保存进Git。
