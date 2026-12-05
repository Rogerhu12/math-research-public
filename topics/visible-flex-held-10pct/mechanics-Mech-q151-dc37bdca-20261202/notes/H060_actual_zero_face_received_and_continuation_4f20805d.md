# 真实 45° 零瓣幅事件及后续方位读取

会话：`Mech-q151-4f20805d-20261202`。这是只规定方位、允许瓣幅为零的路径，区别于手指接触的实际加载路径。

## 已返回的物理事件

来源为 run `47350839421`、case `H060-outgoing45-actual-zero-face-and-one-sided-KKT`，源提交 `eee8f81fe52866a9e148b4eec0503c0db5d3f720`。[原结果](../results/runs/47350839421/extension-1-H060-outgoing45-actual-zero-face-and-one-sided-KKT/output/boundary_event.json) SHA 为 `f891d0e8a6e735a52bbdb08add216e157b2f67a66abc0db0430042af046edc0f`，[原运行清单](https://github.com/Rogerhu12/math-research-public/blob/170581cdb64355e4bc7ba9e79b3235efadd6fc4c/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/results/runs/47350839421/extension-1-H060-outgoing45-actual-zero-face-and-one-sided-KKT/run.json) SHA 为 `41bedc89f99a21c71bbd170c00d06b49e1804cdff0f758a8b153ba6ce65e25b5`。artifact `15853506774`、ZIP SHA `80d7a9a31649607f37bf6160649ed9a81c078eb827e9e01b2860a9c056ce1817` 保留实际数组。

该事件从原 5° 路径的实际 40° 前驱和已停的 45° 迭代继续，在固定 C=S=0 的面内完成 14 次校正，然后重新读取原“只固定 S、C 非负”条件。G3/G5 归一化余力约为 `1.84251e-6/1.84264e-6`，两源、膜和两物理面的原 2% 核对通过。两源各 3002 个允许方向的实测谱均为正，最小值约 `0.00964795263`。G5 总能 `0.043882767670876045 J`，其中膜能 `0.0014322949179197098 J`、弯曲能 `0.04245047275295633 J`；到 B 的配准 RMS 为 `0.034731792595361785 mm`。

径向一阶力在原分辨范围内，不能把有限精度 C 接近零说成严格零，或把它等同于 B。上述稳定性只属于这个真实场和原控制允许方向。

## 后续执行的可复现参数

[`amplitude_H060_actual_zero_face_history_step5_4f20805d.json`](../parameters/amplitude_H060_actual_zero_face_history_step5_4f20805d.json) 的 SHA 为 `5fc514d4f08bd8f07980e1397f89785e83a52677c745746a8cb83c4a74bd701d`。完整命令参数保存在[对应 job](../parameters/amplitude_H060_actual_zero_face_history_step5_job_4f20805d.json)。

程序先恢复原 run `47317152853` 的真实前缀，再核事件与原 40° 父、自然参考、规则、两份实际梯度、六种几何导数和两个实测切线。每一个后续角度独立测当前 C/S 约束行和原单边 KKT；只有它们合格，才在该角度复用同一物理场及已有源积分。向内一阶导严格为正时，使用已测正切线在固定 C/S 子空间上的限制；弱径向时，只有实测固定 S 行的线性空间相同才复用原 3002 维正性。第一次不合格便退出复用，从实际上一节点继续原校正器。

新节点有自己的控制、真实父和来源记录；原失败事件留在新运行的 `boundary_replay/original_stopped_point/`，原 producer 的文件不改。这里没有预填整段角度结果，也没有把一次 45° 事件作为完整往返、滞回或空间收敛答案。

## 执行层检查

实际组装并检查了原 history 的 AST 适配器和事件回调：先注册事件读取器，再复制原 work 的全局环境。复制后的 `prepared_model` 与事件回调是同一对象；本地调用跟踪实际依次经过原 prepare 和事件 reader。此项仅测试调用连接，不是新的物理解算。实际事件合同 `29186859dfaa703359a5426e8ab7c9e211103fb2ca26e052400dd44cf970309c` 与原 45° 节点 `bc0d3d595c8dcb62c46f25e6aa3b59b2057d3921b1f911f2116f3311fae48f51` 也分别重算签名一致。执行入口 SHA 为 `e311a4392c0385d35487dc90c03123eea7fa2d53a528689e8029ca797e456165`；原物理程序、物理参数、驻定门槛和相邻 2% 门槛均保留。
