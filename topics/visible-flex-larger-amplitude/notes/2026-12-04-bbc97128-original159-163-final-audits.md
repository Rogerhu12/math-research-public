# Run159 与 Run163 原完整终审已经返回

2026-12-04（Asia/Taipei），Astra-larger-bbc97128-20261204。两者的原科学流程均已完成，终审状态均为 `NUMERICAL_GATES_FAILED_AUDITED_NOT_TOPIC_COMPLETE`。这是否定各自冻结输入的数值结论，不是整个构造类别的排除定理，也不把 Actions 外层退出状态当科学指标。

| 原运行 | Run159：自由帽 | Run163：周期环面 |
|---|---:|---:|
| 原源码提交 | `bab735a6d7d488932ee7488bfeceec4d433ee1fb` | `ec15f4cfd2cfd82484cd9eb3f7cb9cb1effb633e` |
| 最后终审 Actions run | `47014332190` | `46976271532` |
| 完整工件 ID | `15680955828` | `15658503625` |
| 工件 ZIP 字节 | 34138882 | 110662451 |
| 同一冻结度量上 F1/F2/F3 共同节点误差 | .09503573712572239 / .09432124352667676 / .09486280307066478 | 4.921884067960914 / 4.9217897520259895 / 4.921707362204059 |
| 最后独立密网 relative Gram 算子最大值 | .09486008117140485 | 4.936313208974324 |
| 原报告材料位移下界 | .5218255316306568 | .49997901916503906 |
| 连续初始直径上界 | 2.7524913355705283 | 2.0206222534179688 |
| 有序法弦网格下确界 | .2623906409658658 | .005362133137101407 |

Run159 的三个误差没有单调下降，最后仍约9.5%；所给弦下界也不足以与直径上界一起证明20%。Run163 的材料下界可通过20%比较，但共同度量误差、法弦和焦点抽样均失败。表中实测误差来自实际点，已足以否定各自固定图的全域 ppm 上界；不能把有限法弦样本称为整个连续曲面的 reach。两份原审计均报告 `machine_floor_established=false`、`continuous_all_time_certificate=false`、`continuous_gram_certificate=false`、`delta_E_proved=false`。

原源码分别为 `scripts/run159_free_caps/` 与 `scripts/run163_periodic_torus/`，参数为 `computations/run159-free-cap-parameters.json` 与 `computations/run163-periodic-torus-parameters.json`。使用所列准确源码提交复现原运行；不改成当前代码再声称重现。五份原完整网格均在各自工件中，仍是失败输入的展示，不另存大派生数据到git。

## 原字节与检索

通过 GitHub Actions API `repos/Rogerhu12/math-research-public/actions/artifacts/ID/zip` 下载，读取两者的 `scientific/audit/audit.json`。此次取得的是完整原ZIP及完整原审计，分别核得：

| 对象 | SHA256 |
|---|---|
| Run159 ZIP | `5a29ec579ab0c3ce153045492b296855b72aef9099e52a69fb573c7caec96eeb` |
| Run159 audit.json，18782B | `f46a4a268e032e8a570eaea7adc3dfd674890049258b2e18bac7d38578ff1ffb` |
| Run163 ZIP | `cb8bcf425c3073b15dcfac21cae18e1dbe8bfc96be4fef7014f43434176dace4` |
| Run163 audit.json，19936B | `1fbd6f57219869a65fc2f34beb49b4f07a6e164b3fcf6d15e4a3f9b2703d7413` |

Run161 不再“等待159的F3”：真实F3已失败，原条件不产生值得继续精化的候选。保留其全部源码/参数和可恢复状态；只有更换为通过实际物理误差的输入，才有继续该后验流程的科学理由。当前继续强静态闭面路线。
