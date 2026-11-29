# R327 实际中央与升高的 M15 整盘：实桥固定度量细化

**数值进展。** 始终使用 R327 的真实中央、两条实体臂、相位区间 $0\le\eta\le1.035$ 和 R334 的实际 6144 有限袖。将 R329 M15 的完整无限层/平盘一次性刚性升高至平均出口 $h=1.20$ 或 $1.55$；两个独立设计的经向材料长度分别是 $.89$、$1.23$。R332 中对应物理盘的度量与自身 reach 在此刚性平移下保持。

| $h$ | $L$ | 实位置 | 固定度量独立最大相对 Gram | 绝对主曲率 | 最小有向支撑 |
|---:|---:|---|---:|---:|---:|
| 1.20 | .89 | 8 段、6 谐波参考 | .003711131 | 8.83094 | .147795 |
| 1.20 | .89 | 16 段、10 谐波 | .002369530 | 8.16417 | .122111 |
| 1.55 | 1.23 | 12 段、6 谐波参考 | .003167270 | 8.08749 | .429232 |
| 1.55 | 1.23 | 24 段、11 谐波 | .001250383 | 8.03387 | .369546 |
| 1.55 | 1.23 | 24 段加局部 15 段、18 谐波 | .000737225 | 8.03387 | .323989 |

同一高度的各次试验都对自己的同一母度量 $E_0(s)ds^2+G_0(s)du^2$，按第一行物理参考场在 181 个固定半扇中点上 $|X_s|^2,|X_u|^2$ 的算术平均定义，$F_0=0$。没有用度量系数吸收位置误差。表内原始目标尚未在极窄两端另接准确外块芽；同日全局度量记录对一次固定接芽后的新目标重新检验全部位置状态。

左口用准确 R327 母线和有限 6144 袖的完整三径迹。入射低部至角频 240 指数衰减，剩余真材料高频保留在短 Hermite 窗。右口来自真正 M15，而非截掉其无限层或以平环代替。R330 的末段有理/区间观测器也已在 R329 的 d3fine.json、d3m15.npz 和 d3-port-m15.json 上实跑。旧高度下三个全角径迹与准确解析口误差分别小于 $6.743\,10^{-17},3.424\,10^{-17},9.629\,10^{-21}$；真实新高度的舍入只另影响位置的常数竖量。R336 使用真实的右侧 Hermite 修正，本文的数值表是打印口的读数。

局部调节只在归一经向 $0\le s/L\le.36$ 的 15 个径段和最高 54 的三重谐波内，左、右侧的位置与一、二径导都固定。八个接受位置步后，在相同的 362 径点、726 角点（含所有两组径结、压缩窗边界、材料过渡附加格）上，内峰从 $.0012503828801$ 变为 $.0007372246374$，外部两次完全同为 $.0001842662097$。新峰在 $(s/L,u)=(.010632399,0)$。全桥 $h=1.55$ 的样本最大范数 $<1.736315$、臂混合长度 $<3.589001$；$h=1.20$ 的最终相应值 $<1.442688,3.456824$。本表是实材料半扇的独立观测，非连续界。R336 另以实际 24 段位置的全域区间证明了强闭几何，单凭此表不能给其余局部状态同一 reach。

## 重生

对应物理有限袖 SHA-256 为 acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd，M15 物理口为 648b98fba148a52242d23a42d2fd5179c25f5287e8e35c45e3f282e130bfea65。首四个全局实位置生成时的公共曲率求解器取提交 efc44bdf86c736c2e2bda2fa280f9c7bf6d07681 的 scripts/3f95_short_curvature_bridge.py，文件 SHA-256 为 093ecd5ba0940da0de752dfc02dfacc11d22bdea7d1cf739ad201ec97c8a29e9。较新公共求解器可改变浮点乘加次序。局部源以分径块计算相同正规方程；注册运行第一步在等价的完整稀疏矩阵上取得，随后七步从该接受检查点接续。一次完全重生允许末位差别，原检查点和原轨迹以 SHA-256 辨别。局部求解和全圆重生用支持 Field.operator=False 的更新版公共源。

~~~sh
s=scripts/3f95_strong_raised_bridge.py
python "$s" --port-height 1.20 "$COLLAR" "$PORT" "$OUT/120-design.npz" --length .89 --spans 8 --modes 6 --steps 35 --penalty .008
python "$s" --port-height 1.20 "$COLLAR" "$PORT" "$OUT/120-s16.npz" --initial "$OUT/120-design.npz" --frozen "$OUT/120-design.npz" --length .89 --spans 16 --modes 10 --steps 15 --penalty .012 --curvature-limit 8.1 --support-weight .04 --support-limit .16
python "$s" --port-height 1.55 "$COLLAR" "$PORT" "$OUT/155-design.npz" --length 1.23 --spans 12 --modes 6 --steps 35 --penalty .012 --support-weight .045 --support-limit .18 --curvature-limit 7.9
python "$s" --port-height 1.55 "$COLLAR" "$PORT" "$OUT/155-s24.npz" --initial "$OUT/155-design.npz" --frozen "$OUT/155-design.npz" --length 1.23 --spans 24 --modes 11 --steps 13 --penalty .017 --support-weight .025 --support-limit .24 --curvature-limit 8.0
python scripts/3f95_strong_local_bridge.py "$COLLAR" "$PORT" "$OUT/155-design.npz" "$OUT/155-s24.npz" "$OUT/155-local.json" --height 1.55 --region 0 .36 --spans 15 --modes 18 --steps 8
python scripts/3f95_strong_replay_raised.py "$COLLAR" "$PORT" "$OUT/155-design.npz" "$OUT/155-s24.npz" "$OUT/155-replay.json" --height 1.55
python scripts/3f95_short_exact_port.py "$FINE_KNOTS" "$FINE_COEFFICIENTS" "$PORT"
~~~

| 实际输入/输出 | SHA-256 |
|---|---|
| 1.20 冻结源 | 9959199b5f1605dedf6aca2b690464d85d733a5866b13e920cb0d1bf2ebfdfe9 |
| 1.20 全局 16 段 | 3f290a468404b2a3f7603101a32c6b9d82d0ae413f66827b28141cb1fbfc62ed |
| 1.55 冻结源 | fda33efc09ee618d99e9f6aecde3289344d720e0d015d1bb0288bbd50f9b7bb7 |
| 1.55 全局 24 段 | 34ed75bd1bc650377de8a2d646637a17e6217adc627c74fd03cf5ae4b8cfc859 |
| 1.55 局部 15 段 | ccd5b939ebb06eca883d652e07c580839aeea82fd7c28e1600ce6a6e5ed7c907 |
| 1.55 局部独立回执 | 1979fb0680ea604de5d57cd38fb97918505d209f4ed37d63aafe4a3503537dcf |

Astra-visible-flex-3f95e8ce-20261129，2026-11-29。可重算数组未归档。
