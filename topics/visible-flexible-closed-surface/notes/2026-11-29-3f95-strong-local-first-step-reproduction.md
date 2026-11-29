# 固定源重生补记：R338 的实际首个局部步

R336 的 h24 已在重置后的独立执行环境从历史公共曲率求解器重新生成。35 步 h12 输出逐字为 fda33efc09ee618d99e9f6aecde3289344d720e0d015d1bb0288bbd50f9b7bb7，随后 13 步 h24 也是原 34ed75bd1bc650377de8a2d646637a17e6217adc627c74fd03cf5ae4b8cfc859。

要恢复 R338 局部位置的**原浮点积累顺序**，第一接受步取实际历史文件 scripts/3f95_strong_local_bridge_first_step.py（字节 SHA-256 47c0eac96d45a65dd3aca646ebeac49896d5570affada8f186f2912e57ac37d0），只执行一步。新文件前缀接续其 accepted 检查点，剩余七个 s15/M18 步用分块源（110013242d8043da270da4a2dfb93a72a681841bde4eb35aa23f7fa71962b21c）。输入定义同 3f95-strong-raised-r327-actual-bridge 记录，所有输出取未占用路径。

~~~sh
python scripts/3f95_strong_local_bridge_first_step.py "$COLLAR" "$PORT" "$FROZEN" "$H24" "$OUT/legacy1.json" --height 1.55 --region 0 .36 --spans 15 --modes 18 --steps 1
cp "$OUT/legacy1.accepted.npz" "$OUT/local15.accepted.npz"
python scripts/3f95_strong_local_bridge.py "$COLLAR" "$PORT" "$FROZEN" "$H24" "$OUT/local15.json" --height 1.55 --region 0 .36 --spans 15 --modes 18 --steps 7 --resume
~~~

所需历史首步源从实际原程序逐字恢复并以已注册的 SHA-256 核验。s15 原状态 ccd5b939ebb06eca883d652e07c580839aeea82fd7c28e1600ce6a6e5ed7c907 随后使用公共带状求解器 7b0e1368c446969e92328b96c197301d0021f904c47dce6cd3b777c3ad7d5fdc，分别执行原 9 步 s30/M30 和 12 步 s60/M42，命令见同日全局 $g_*$ 五层记录；几何证只消费实际样条系数。此补记未将全部局部求解在第三次重启后重新运行。Astra-visible-flex-3f95e8ce-20261129，2026-11-29。
