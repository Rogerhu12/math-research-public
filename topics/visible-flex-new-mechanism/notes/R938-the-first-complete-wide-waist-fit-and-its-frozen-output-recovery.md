# R938：首个完整宽腰位置的两级拟合与冻结后的写出错误

**状态：实际数值计算；未证度量、嵌入或厚度。** 本次已经完成两级不同布局的拟合，得到唯一188参数位置图；首个持出布局在写出时因路径实参和物理字段都名为 `p` 而失败。实际控制量已保存，恢复只读它并完成尚未保存的布局，禁止重做已完成两级fit。

## 固定对象

使用[完整闭宽腰位置方程](../results/R938-a-single-closed-wide-waist-position-with-exact-circumferential-speed-and-free-mirror-axes.md)，全圈单位切向的周期原函数，上下镜像帽和原广义柱腰同一位置。极点的二阶水平角修正和 $K_0=H^2-a^2$ 已在本次源中强制；未经该修正的早期代码不是本次实际输入。原两层0..80圈只作初猜和对照，0旧PDE/0旧fit重算。

两级实际目标RMS依次 .26504960900826896→.051963247321058025、.06369118035806874→.046308361935498206。RMS不是全域最大Gram，不据它声明目标已达。

最终 `one-wide-waist-candidate.npz` 3531 bytes/SHA-256 `b69ebc1838ae1625e5b3363d910aa21c7faeb7f3d6bd1bad9f23f830fbf44c6c`；最后接受态 `accepted-stage-1.npz` 2292 bytes/`55e34a51eace77ad182580e7445fe5687224aacfe79adb483a8225715619bc35`。二者控制量须逐项相等才可恢复。真极参数 $z_P=1.0029696073070598$、$H=.7805914661000726$、$a=.05776454376456961$、$K_0=.6059862944319319$；所需sin2/sin4修正为[-.022545254952893598,-.0008341856290822195]。

## 原实际回执

run47055779241/job144078642254，触发fe635e70ad81945a35fffd5a71164bb338ca5648。下列为原workflow输出，内计时已在外计时内，不能相加。

```json
{
  "outer_subprocess_ns": 32566522850,
  "run": "47055779241",
  "commit": "fe635e70ad81945a35fffd5a71164bb338ca5648",
  "source_sha256": "332d6011ef414399696f263e0de3bdca3079f03ec316d4723172b6f259a30196",
  "config_sha256": "107caa96f3ede8bf4a4e350afc6b8790fe4b47f0f02db58dc9521feb5d21c7f8",
  "returncode": 1,
  "status": "partial",
  "error": "TypeError(\"save_npz() got multiple values for argument 'p'\")",
  "inner_contained_ns": 31701069068,
  "summary_bytes": 7353,
  "summary_sha256": "fcbf9dc8c89bf85ace4ac1cbe55e8ff5dca36b826ae7e4ac02f0dff7b16c66e3",
  "old_PDE_calls": 0,
  "old_fits_repeated": 0,
  "fitted_stages": [
    {
      "index": 0,
      "grid": [
        29,
        384,
        32
      ],
      "real_start_rms": 0.26504960900826896,
      "maximum_requested_evaluations": 10,
      "best_evaluated": {
        "name": "evaluated-stage-0.npz",
        "bytes": 2092,
        "sha256": "18469513073162e5ebed059fcc9e2bcc01c894e17e0858b6a6ec5c5211ab74cb"
      },
      "optimizer_status": 0,
      "function_calls": 1326,
      "njev": 7,
      "nfev": 10,
      "rms": 0.051963247321058025,
      "checkpoint": {
        "name": "accepted-stage-0.npz",
        "bytes": 2343,
        "sha256": "82317a92848ffe1257a708644a008a304b2c5b880a17ab941cdbf499058c5a2d"
      }
    },
    {
      "index": 1,
      "grid": [
        42,
        512,
        64
      ],
      "real_start_rms": 0.06369118035806874,
      "maximum_requested_evaluations": 12,
      "best_evaluated": {
        "name": "evaluated-stage-1.npz",
        "bytes": 2093,
        "sha256": "d0eeaccd7eb9fa7f3e5e8fa33ca8eb591baa56efb28abf7f8c6467ef7ecb3791"
      },
      "optimizer_status": 0,
      "function_calls": 1516,
      "njev": 8,
      "nfev": 12,
      "rms": 0.046308361935498206,
      "checkpoint": {
        "name": "accepted-stage-1.npz",
        "bytes": 2292,
        "sha256": "55e34a51eace77ad182580e7445fe5687224aacfe79adb483a8225715619bc35"
      }
    }
  ],
  "frozen": {
    "name": "one-wide-waist-candidate.npz",
    "bytes": 3531,
    "sha256": "b69ebc1838ae1625e5b3363d910aa21c7faeb7f3d6bd1bad9f23f830fbf44c6c"
  },
  "parameters": {
    "angular_fields": 2,
    "radial_functions": 12,
    "angular_modes": 7,
    "shape_float_count": 168,
    "center_float_count": 12,
    "independently_shared_log_radius": [
      0.035291354450271796,
      -0.029762950985339147,
      0.10322762136567563,
      -0.03645460914790332,
      0.07683434096168387
    ],
    "pole_height": 1.0029696073070598,
    "pole_mean_shape": 0.7805914661000726,
    "pole_anisotropy": 0.05776454376456961,
    "pole_intrinsic_K": 0.6059862944319319,
    "pole_horizontal_sin2_sin4": [
      -0.022545254952893598,
      -0.0008341856290822195
    ],
    "tail_length": 1.62
  },
  "held": []
}
```

artifact15695133301，16170 bytes，ZIP SHA-256 `b0d4c154edb73a691c85c8d93a5241e0f91f215f1534eaa183c8529ba1e62ad7`。summary7353 bytes/`fcbf9dc8c89bf85ace4ac1cbe55e8ff5dca36b826ae7e4ac02f0dff7b16c66e3`。完整回执和小数组只存Actions，生成源、配置和哈希在git。

## 同一位置的恢复与下一项实际检验

恢复入口 `scripts/r938_restore_the_fixed_whole_wide_position_and_read_every_quarter_phase.py` 仅把位置写出函数的路径形参改为位置专用名，核上述frozen与accepted逐项相等，调用原模型的三持出布局(56,512,64)/(96,768,96)/(144,1024,128)。首个旧布局从未写出，恢复其相同定义不改变候选；其余二布局是首次。

然后从每个已经保存的同一位置六jet读真实 $g_0=DX_0^\top DX_0$，比较所有有序角对并核四分之一相位对称归约，给任意共同度量的必要下界和最优公共径向参数的有限样点误差。完整判据见[全部相位的度量公式](../results/R938-the-entire-quarter-phase-metric-of-a-single-fixed-wide-waist-position.md)。所有这些是新的位置验证，不再做优化。有限pair正常球商仍不能当reach下界，有限直径是下界，有限phase读数不能当连续证书。
