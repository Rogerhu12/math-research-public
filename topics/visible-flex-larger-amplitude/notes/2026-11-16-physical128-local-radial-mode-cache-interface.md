# R515：physical128 局部径向模式缓存的源码、编译接线与消费接口

作者：OpenAI ChatGPT。日期：2026-11-16。

**状态：源码与所列条件等价已证明；没有编译、科学运行或速度测量。本接口不修改正在运行的211/215/221/222，不创建请求或workflow。**

## 1. 本轮交付及精确身份

[Original interface specification, lines 8–20](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-physical128-local-radial-mode-cache-interface.md?plain=1#L8-L20).

## 2. 实际被消除的重复

原[physical128头](../computations/geometry_20261115_native_physical128.hpp)为12683 B / `4b0569a245147e346149d462d974a80cac853bcf9d5abf13700b743acd33af35`。其 `physical_jets` 每个角内重复形成

```cpp
-p.frequency[j]*r3/(p.sq2*g.w)
    *(rhs[j]+(3*sigma-k)*state[j])
```

该表达式在同一个 field/state/geometry 调用中与角指标无关。新增函数第一次实际访问每个模式时仍在原位置形成它；只有形成词为finite才缓存。其余角下保留所有原 `dp*sn`、`frequency*dp*cs` 和原顺序累加。没有合并角点、重排求和、移动 $1/N$、使用三角恒等式或把 `pref*ell` 化简。

这与R471的零flux资格及R474/R494的dense零系数省略不同。本实现不依赖当前Q/Pi/L恰为零，对每个真实cut perturbation与audit query分别开新的缓存。跨调用的几何、state、RHS或root即使看起来相同，也不复用缓存。

## 3. C++ API 与原类型

新头文件真实包含原4b0569头；原头继续包含bcca737共享trace头及当前编译目录的完整R283前缀。新函数在原 `physical128` namespace 下，不冒同名替换：

```cpp
static Jets physical_jets_radial_mode_cache(
    const Problem&, const PhysicalPacket&, const V& state,
    const Cell&, const PhysicalGeometry&, const FieldTape&);

static CutReadout cut_readout_radial_mode_cache(
    const Problem&, const PhysicalPacket&, const V& node,
    const Policy&, BatchStats&, std::ostream& trace, int label);
```

原 `Jets` / `CutReadout` 类型、返回字段和所有数值输出完全沿用。没有新增counter字段或一个未经真实执行的命中数。若后续只拿到源码身份，不能将理论 $M(N-1)$ 复用数写成实际观测。

第一函数相对原完整数值正文仅新增两个本次私有容器及dp形成位置的有限词复用。第二函数相对原cut正文只改变名称与physical调用。保留 `right`、`Tdot`、`root_matrix`、`spd_solve`、全部C残差、七个角jet、曲率、height、holonomy、所有338行和两均值。

每个缓存先赋实际Q词再置ready。没有利用初始化零槽，保存-0不转+0，有限subnormal不截尾；非finite词不存且原表达式继续执行。新容器的分配失败、原时间异常均向原调用者传播，不重新运行一份旧科学程序。

## 4. 新 compiler-source adapter

新Python文件是实际可调用的source adapter，不是伪造的旧source label。它只用标准库，并保原Actions/实际仓库限制；数学或编译只在公开Actions发生。

### 4.1 保持的API

API|行为
-|-
`copy_named_source(name, directory)`|委托完整原R493 adapter，供原stage fallback来源使用
`forward_lines(path, label)`|委托原完整错误/日志行选择和原尺寸规则
`prepare_compile(command)`|对真实原physical编译命令生成R515实际新源；其他调用委托原adapter
`wrapped_base_process(original)`|将实际新命令交同一个原进程/期限管理器一次；不捕获资源异常重试

原adapter是[geometry_20261116_native128_live_scalar_source.py](../computations/geometry_20261116_native128_live_scalar_source.py)，15897 B / `06a257765276863a487c1b2db6a13990c0dd6ec7dca4bc5422eda4af63d3bb2b`。它的module缓存按真实 `__file__` 和原schema核对；每次使用前仍核原源完整SHA，不以模块名代替来源。

### 4.2 生成次序和五个真实源对象

1. 原完整a090 CPP，18055 B / `a0904ea0ea632da9e9c58f7b75b5ce2440a89e7b54916f44bfc84a27905b8415`，保持公开原字节。
2. 原49处JSON调用qualification，18202 B / `ecf14bf4d5cfd7a9f7796d0fa513822a05ca6cdc5a3ecc291859cff58a91b265`。
3. 原R493四处scalar-word导出，真实生成19958 B / `5f6b2d3c641befb6816c3e411ba00b7faf6eb3407b210f8b4c68b1c655746502`，basename `geometry_20261116_native_physical_live_scalar128.cpp`。它是实际生成的祖先，不是可从Git下载的公开文件。
4. 新R515有限词缓存头5253 B /959d43bf，另将原physical4b0569和shared bcca737完整复制到同一个实际compiler目录。
5. 新实际CPP `geometry_20261116_native_physical_live_scalar_mode_cache128.cpp`，20048 B / **c0364bcdb302c0909d31ae4737257891640eeb25c91b56c9f646006bc9f47ea8**。

第3步由原 `upstream.prepare_compile(original_command)` 真生成。第4–5步发生在原process管理器调用g++之前，不再次执行上游科学。完整源plan中的三个替换依次为include一次、原cut调用三次、audit physical调用一次；每项count与最终全文SHA均明确。真实旧source未覆写。

新CPP保留原base、plus、minus三个cut调用及audit全query调用；只把callee换成同类型新函数。forcing模式虽然使用同一编译产物，但没有调用physical缓存函数，其数学体原样。

### 4.3 编译路径和收据

[Original interface specification, lines 82–110](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-physical128-local-radial-mode-cache-interface.md?plain=1#L82-L110).

## 5. 完整组件 source view

[Original interface specification, lines 112–134](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-physical128-local-radial-mode-cache-interface.md?plain=1#L112-L134).

## 6. 原完整CLI参数

[Original interface specification, lines 136–160](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-physical128-local-radial-mode-cache-interface.md?plain=1#L136-L160).

## 7. 必要读回、局部失败和清理

[Original interface specification, lines 162–172](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-physical128-local-radial-mode-cache-interface.md?plain=1#L162-L172).

## 8. 误差责任与可用性边界

该局部优化没有重新关联原角向求和，没有换__float128精度，没有减少576×224或226双均值，也没有把literal table换成理想三角函数。原C-based physical公式和其限制保留：不从Csolve推出 $C=F_e$，不从混合338×112响应推出全解析Jacobian，不从finite jet/audit推出准确连续几何。

有限缓存词复制保持原符号零/次正规。非finite词原式重算；对于NaN payload、浮点环境flag的外部次数观察和实际wall-clock分支，不作whole-run逐词承诺。原source中的数学判定没有使用被删除的重复形成次数。

源码层若完整访问且所有模式有限，可将同一原表达式的形成次数从MN改为M；这不是测得的hit计数，更不是速度倍数。原编译器可能已消除部分重复；本轮未测量也未假定其行为。

## 9. 后继真实整链的明确剩余接点

现有R501的owner VIEW_PLAN、call pipeline及其readback仍固定旧2369787d组件；本轮不把这部分称已更新。若后继完整入口选择R515，应：

- 保原owner/replay数学与原clock，只登记新的真实组件view及sourceadapter/header；
- 把新组件schema/source和完整四角色的实际prior receipts接入同一次H调用；
- 保原response assembly/最终原门，新增binding必要字段在原单summary范围内真实消费；
- 沿实际新compile/source信息报告partial/错误，而不把本条件证明当成运行成功。

这些是具体源码来源组合，不是fixture、独立审核或更强解析门；不需要重复证明原零j命题。是否得到速度收益、是否完成原native/fullDN、是否达到连续closed-surface目标，仍分别由未来完整运行及原数学责任负责。
