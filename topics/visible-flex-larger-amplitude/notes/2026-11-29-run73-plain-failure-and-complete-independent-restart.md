# Run73 原 plain 两分支失败与完整独立重启

原首次实际任务源提交为 `084edac41e96896c4fb5451289bd3445dd54b514`，公开 run `46210785423/1`、job `141183793440`，四个原 PID 为3143–3146。原 plain-metric 与 plain-tube 各在第一个报告前退出1，实际有限返回仅给 `AttributeError` 与0/15报告。原控制器把 worker stdout/stderr 留在 runner，未刊具体异常行和堆栈；不能把静态定位当作已观察到的那条栈。其余两个原 prebent 分支自然继续，不取消、不补以另一个 run 的状态。

静态源中原腰模块 `Orbit.__init__` 从 `g.phi` 构造方向，而原 plain Guide 暴露的是 `g.m/g.n`，没有该属性。最小修复把真实两方向改为 `self.u=np.r_[-g.m,0.]`、`self.n=np.r_[g.n,0.]`。这一写法与已有 guide 的实际向量一致，适用于两种原材料，不改原腰时钟、所有两jet、g 或科学预算。旧4600余字的完整源身份以及本次修改身份均在交付表逐一保留。

本次独立重启四个原分支，每支按全部三层、五种原报告及13/25/49相重新求解，合计60报告、60整OBJ；38完整科学输入仍全部绑定。两个旧 prebent 结果只属于旧 run，本次不复用它们的坐标。workflow 只使 concurrency group 包含本次提交号，防止新独立任务与原运行互相取消或无限等待。观察器增加实际异常末行及内层文件/行/函数的有限返回，科学求解参数不变。

本次替换的五件均完整刊：腰模块4605B/Git `b2459e84f3a315f30633b953ed39df6d90c9da04`；观察器4752B/`82d2edf7c0358ea4ca322daa0ba0c1fc75ed7bde`；workflow7424B/`0096de8694386ae7a6d0178d77b45a132e3c2397`；request85775B/`7640859977981073f3cf464a68574833d8bad103`；[完整交付表](../computations/run73-complete-multiaxis-middle-and-true-cap-chords-delivery.json)85359B/`a83a35dfeb6693ef1375e2601565cdbe598b62cf`。全部SHA256、完整原历史和未执行的前两准备版在交付表中保留。本说明发表时新任务尚无实际 run 和子进程；依后续实际返回登记。
