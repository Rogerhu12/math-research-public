# R262 原始再生与同场连续界的输入修复

会话 Astra-visible-flex-3f95e8ce-20261129。**已复现的软件故障与修复；不登记为新的等距或几何结论。**

公开 Actions [run 46164243725, job 141038130820](https://github.com/Rogerhu12/math-research-public/actions/runs/46164243725/job/141038130820) 的公开日志在 2026-11-28 18:31:37 UTC 显示，计算在初始化原背景时退出。原输入工单给 `2ecf-m12-tail-cross-gram-local-certificate.py` 的文件名是 `m12-primitive.json`。调用依次到达 `db6f-tail-background-packet-totalwidth.py` 的 `Background.__init__` 与 `read`，抛出 `UnicodeDecodeError: 'utf-8' codec can't decode byte 0x8b in position 1: invalid start byte`。故障发生在开始全域区间求界之前。

本次从原 Git blob `24aefcd94bbedb908a345d2a46ac1422b57706ab` 实取 1,724,765 字节，按 Git 对象头和 SHA-256 `28577da04035f91bcd5dc310094d5844347cbeb78d6213dcba0232b62acf56e9` 核对。对同一 inode 的 `.json` 与 `.json.gz` 两个名字实际执行原 reader。前者精确重现上述异常，后者读出包含 `inputs`、`parameters`、`profiles`、`finished` 的原对象。原 reader 只依据后缀决定解压。新增 `3f95_r262_certify.py` 从一开始就把相同压缩字节命名为 `m12-primitive.json.gz`，保持冻结的输入哈希。脚本对本次实际场分别执行 R226、原公共源、同场 R249/R253 及 R252 全域计算，并报告实际有理上界和两个容差的独立布尔值。

`3f95_r262_reconstruct.py` 复用已登记的四阶段求解器，将 24 个原始源分片从固定公开提交 `aed993f7bd33fc6f545f941171c1b78d67258cca` 读入临时目录。每次重用先核字节数、SHA-256、Git 对象头与 SHA-1。首场仍是 h487/M32 的真零初态；末场仍为 M48/G12、原 g 与全部原相位。实际 prefix 文件 SHA-256 为 `359d491cd592962d467fdd538013977ee9a92070346de41c227d9ca3e1ef3bd0`，本次实取 24 个原块共 80,730,280 字节。旧 scratch 内 2,008 字节 fixture field 为 `349497ed9ca39fffd15a329e8c6f983c31cebe92d234e2d5d909b4b9561aab40`，不能作原 5778 的恢复输入。两个既有公开 Actions 再生也都记录实际 G12 场与历史 5778 不同。

`3f95_r262_export_meshes.py` 在实际已保存场的完整 C² 基底上调用原闭网格生成器，用 216 个均匀材料角、每侧 64/32 段和原三相位，核实际结果与系数 SHA、各帧 SHA、固定帽顶点和拓扑；另行输出每帧与历史 SHA 是否相同。该入口不需要先产生一个不属于本场的连续证书。连续门由独立的同场消费者实际支付。

在新的临时目录中运行，`S` 为课题 scripts 绝对路径，`W` 为新的四阶段输出目录。末两条只在已有实际场上运行。这里记录源码、输入和复现命令，完整场与网格只留在原运行目录。

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python "$S/3f95_r262_reconstruct.py" --scripts "$S" --directory "$W"
python "$S/3f95_r262_export_meshes.py" --scripts "$S" --work "$W" --out "$W/meshes-g12"
python "$S/3f95_r262_certify.py" --scripts "$S" --work "$W" --out "$W/cert-g12"
```

截至本条记录，本地 h487 有 4631 个准确查询，原源连续积分正在消费原 24 块。生成完的场、帧或全域上界以其实际运行回执为准。这条没有把取回的压缩原函数、重现异常或准备好的网格程序计为完成场的恢复。
