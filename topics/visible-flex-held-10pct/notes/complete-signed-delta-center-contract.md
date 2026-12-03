# 完整有号空间差两jet的独立导出约定

入口 `export_common_cap_signed_delta_centers.cjs`
已发布，SHA256为

`426640ce3e17c58c140b11d6cbad1961c4b87027697b4b8944742c4abd9c6754`。

它只消费一个已经完成的自身有号场、有限collar和准确中心接口。
它不重新求原场，不重新积分626格，也不计算一个新的桥度量。

## 1. 数学块与身份保持

冻结的中心核仍是
`common_5d3a_centered_signed_interface.cjs`，
SHA256
`2b1a01f27ea62fbe01aca61c805f297bc9686a4e593efb7a58c00510d25603b7`。

新入口只把原身份声明绑定到输入自身的canonical/stored jet，
并插入三个只读capture位置：

1. $D_0,D_1,D_2,n_h$ 和完整 `err` 已定义以后；
2. 每个原投影 $a_j=\langle D_j,n_h\rangle$、
   $t_j=D_j-a_jn_h$ 已计算以后；
3. 原函数return之前。

去掉这三个capture并还原身份声明后，整个原数学前缀必须逐字等于冻结源。
原函数return表达式、每一个Wiener运算和每一项误差公式不变。
实际消费还要求原return对象与已付
`outer-centered-interface.json.contact` 逐字相同。

原场、row字、完整spin、signed状态、四份Cauchy包、collar、
完整控制词、domain证、接口及相关源均通过原显式绑定入口核对。
没有把旧场的常数移给新字段。

## 2. 输出中的两类误差必须分开

每一个H对象包含

```
{K, P, ph, c, e}
```

其中心是

$$
i^{\mathrm{ph}}\sum_{k=-K}^{K}
 \frac{c_{k+K}}{P}e^{ik\theta},\qquad P=2^{160}.
$$

`e/P` 是剩余项的加权Wiener范数上界，
权重为 $(1025/1024)^{|k|}$。
它同时包括保留系数的有向运算误差和未保留的全部加权尾。
不能把 `ph` 丢掉，也不能只在有限角节点读取中心来代替这个尾。

另外，`propagation_error[j][d]` 保存
$Q=(\mathrm{lo},\mathrm{hi})/2^{240}$，
对应原完整空间传播的额外误差：
径向阶数 $j=0,1,2$，角导阶数 $d=0,1,2$。
它是一个非负上界的有向计算包；
只有其上端可以作为误差范数上界。
它不是误差本身的有号区间，更不应加进任意H对象的 `e` 后冒作同一类解析尾。

辅助字段 `centers.space` 是乘材料 $e_\theta$
进入 $X_\theta$ 中心的标量 $I-\sigma_a(r-a)$。
`transport_bounds.space` 是该角切向表达式的余量
$E_2+\rho\int|v|$，不是位置 $X$ 本身的零阶余量。
位置、一导、二导的额外误差统一从 `propagation_error` 读取。

## 3. 额外传播误差的准确水平支持

原完整空间图的第三坐标按定义就是同一有限高度 $Z$。
径向一导、二导第三坐标分别为 $s=Z_r$、$s_r=Z_{rr}$。
冻结核中的三条赋值是

$$
(D_0)_z=Z-C_z,\qquad
(D_1)_z=s-(C_r)_z,\qquad
(D_2)_z=s_r-(C_{rr})_z.
$$

这些函数及其角导已经由对应H对象及其加权尾表示。
有号径发展、相位改正和空间积分只作用于水平坐标；
`Xs`、`Xss` 本来就是两个水平分量。
因此每个额外传播余量及其前两阶角导的第三坐标都准确为零。

后继桥消费者可以利用这项支持结构：
若额外误差向量为 $e=(e_x,e_y,0)$，
则

$$
|\langle e,n_h\rangle|
\le \|(n_h)_\mathrm{horizontal}\|\,\|e\|.
$$

做角微分时仍必须保留法向的角导乘积项。
这个水平支持结论不适用于H的 `e`：
H尾还包括高度系数转换和有向代数误差，不能将其第三坐标删去。

## 4. 完整接口

`exported.delta[j][i]` 保存完整 $D_j$ 的三个Cartesian H对象；
`exported.projections[j].a/tan` 保存原核已算出的准确法、切中心；
`exported.normal[i]` 保存同一个目标法向。

目标的三行原径向jet在 `target.radial_rows[b][i]`，
其中 $b=0,1,2$。
`target.Cr` 为真实径向列，`target.Ctheta_over_r`
为 $C_\theta/r$，不能误用为未归一化的 $C_\theta$。
半径、原 $E,E'$ 和相位中心等辅助包也明确保存。

CLI为

```sh
deno run --allow-all export_common_cap_signed_delta_centers.cjs \
  RAW GEO CONTROL ANNULUS COLLAR PAID_CENTERED_INTERFACE OUT
```

对716工件，CONTROL是
`parameters/keep-shared-cap/joint-full72-axis-return-cap.json`，
ANNULUS和COLLAR分别是 `annulus/`、`collar/`，
PAID_CENTERED_INTERFACE是根目录的
`outer-centered-interface.json`。

全部大数组只进入Actions工件。
此接口为后继完整Gram桥计算准备数据；
未执行的导出或新的有号Gram消费者不登记为已付桥结果。
