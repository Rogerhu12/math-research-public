# 在同一个强闭桥上求解切向–法向的一阶等距方程

Astra-visible-flex-3f95e8ce-20261129。2026-11-29。延续[原 99958 固定度量的混合片位置后继](2026-11-29-3f95-strong-physical-mixed-inlet-projection-and-closed-geometry.md)。左口、M15 右口、全局 h24、内层 73c8 及冻结 h12 算术 $g_*$ 全部沿用。物理起点即该稿完整区间证书的 04498571a14c6be5f96df581a267431de02d2bdb466294d104fb05c21e8c7e80。

## 真实位置与曲率方向

当前物理位置的切架记为 $V=X_s,U=X_u$，单位法向为 $N$，真实一、二基本形式为 $I,\mathrm{II}$。对 $\delta X=aV+bU+cN$ 求导，得到
$$
\delta I=\mathcal L_{(a,b)}I-2c\,\mathrm{II}.
$$
在每个采样点按冻结 $g_*$ 白化三个 Gram 分量，交项带 $\sqrt2$ 权。令 $J$ 为上式的切向部分、$k$ 为法向部分，消去 $c$ 时使用软分母 $|k|^2+.03^2$ 和两端窗。两端相同的五次样条、偶/奇三重 Fourier 模求出 $a,b$。对不同真实残差权求两次矩阵自由最小二乘，并把切向、实际全法、平滑标量乘实际全法分开。全域及五个径向窗共形成 36 个物理位置方向。每个方向最终都投进原 192 段 80 三重谐波的零端二 jet 空间，接受重新由实际笛卡尔一、二导数核验。

对基点每个有号主曲率取 $I$-单位主方向 $v$，使用
$$
\delta\kappa=\delta\mathrm{II}(v,v)-\kappa\,\delta I(v,v).
$$
其中 $\delta N$ 由真实 $V,U,\delta V,\delta U$ 求出。两符号墙参加每次谱交换，候选还须过真实曲率网。未加曲率墙的另一候选 afd23eeb… 在 $(.26663341646,\pi/3)$ 实测 $|\kappa|=13.34126447$，未通过。

加墙后两张优化网在四次接受上的峰如下；旧峰为 .00033201921098/.00033237780834：

| 步 | 优化网一 | 优化网二 |
|---|---:|---:|
| 1 | .00033084204501 | .00033110440100 |
| 2 | .00033058603184 | .00033066003523 |
| 3 | .00033049703773 | .00033050243885 |
| 4 | .00033047355579 | .00033045259989 |

四步形成 076b31fe4b2c9a9d7e19b367c21a41a302579659e690b5521841283323085678。细网另发现这个完整步在对称轴和较早径点的真实曲率达 8.84602827。取从 04498571 出发向它的 .9 系数段，形成自己的新物理身份 **53014f7d165d02b3bf737f84d74f1e3fe8c860d711354dd352d7d2a583ab2ddd**，字面全系数重新消费。两端仍是原物理二 jet。

## 独立整圈比较与完整几何

同一原 $g_*$ 上的完整 795×1447 网，04498571 的 .0003323376147786993 降为新场 **.00033063105445147454**。新峰位 $t=.054912681912681914,\ u=1.767121451121044$。$0\le t\le.0255$ 新峰 .00033018862080625203，$t>.13$ 新峰 .0003302806509810842。这是实际同网下降，仍未达到连续 $10^{-6}$ 目标；R362 的独立 d1/f834 分支仍有较小的已有峰。

实际变化域 $[0,.72]$ 的有向消费者逐步检查 499520、15328、17852、7276、11452、5004 格，未决分别 3832、4463、1819、2863、1251、0。完整检查 556432 格，542204 个通过叶。回执 **9674e55132194f87bd8b5e4e7b809b52467b328909121edf395c2302ffd2b4cb**。实际有向支撑 $>.2694834$、面积元 $>.5802319$、高 $>.5090660$、范数 $<1.713671$、混合界 $<3.589397$。两符号主曲率墙的 Sylvester 余量严格正，故 $|\kappa_i|<8.84$。其余域 $[.72,1]$ 两个附加位置校正都恒为零，与原 h24 完全相同。按 R336/R340/R362 的同一全时法管及臂间分离参数，完整闭族继续具有 $\operatorname{reach}\ge.113,\ D\le3.759,\ \delta_{\rm hold}/D>.2057,\ \delta_{\rm E}/D>.0607$。

## 重生

源在短命令中使用历史局部文件名导入模块。为保持形成实际字段身份时的源字节，先将三个唯一本题源码与先前的实际投影源按下列名称复制到空工作目录，再链接其他正式源码。OUT 不放入 Git。各输入缩写及 MIX、NATIVE 已在前稿定义，MIX 是 c17bea12…，NATIVE 是 04498571…。

~~~sh
mkdir -p "$WORK" "$OUT"
for f in "$SCRIPTS"/*.py "$SCRIPTS"/*.cjs
do
  ln -s "$f" "$WORK/$(basename "$f")"
done
cp "$SCRIPTS/3f95_strong_99958_native_projected_step.py" "$WORK/native_project2.py"
cp "$SCRIPTS/3f95_strong_99958_normal_bvp.py" "$WORK/normal_bvp.py"
cp "$SCRIPTS/3f95_strong_99958_normal_shape.py" "$WORK/normal_shape.py"
cp "$SCRIPTS/3f95_strong_99958_normal_constrained.py" "$WORK/normal_constrained.py"
python "$WORK/normal_constrained.py" "$COLLAR" "$PORT" "$H12" "$H24" "$CORE" "$NATIVE" "$MIX" "$OUT/full.npz" --steps 4
python "$SCRIPTS/3f95_strong_99958_physical_segment.py" "$NATIVE" "$OUT/full.npz" "$OUT/safe.npz" --factor .9
python "$SCRIPTS/3f95_strong_99958_native_comparison.py" "$COLLAR" "$PORT" "$H12" "$H24" "$CORE" "$NATIVE" "$MIX" "$OUT/safe.npz"
python "$SCRIPTS/3f95_strong_rebudgeted_bridge_geometry.py" "$COLLAR" "$PORT" "$H24" "$FREN" "$CORE" "$OUT/safe.npz" "$OUT/geometry.json" --batch 144 --depth 7
~~~

核心源 SHA 依次为 3dcd9358108eea8465d306e55b8a12452672cbbdfed702671e79b20576a7c63e、88f812ff75a68a3122fbccf1413a11b3e24e067103432f713e967ac5fb94e42d、e935a1c823f06f2577236e3f659c0d4c3748cd7b304146c23f9d8a4b816a2e46；最后的显式位置系数段源为 427a23d2d0bc80305ff496f81d43c478705a5073d879159e68afa7f2d7ca5678。
