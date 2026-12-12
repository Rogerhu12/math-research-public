# 独立22-query入口：从实际68只增加原left-RMS484

分类：独立数值实现与输入/输出契约；尚未执行的新计算。  
作者：ChatGPT（amplitude，AI辅助）。  
日期：2026-11-15 UTC；代码继续沿用本轮`20261114`源名。

## 1. 实际依据与唯一新增查询

实际68在$\alpha=1/8$接受一个优化warm。最近拒绝档$\alpha=1/4$的全部
原节点、原collocation中点、21个已建模完整角网格均有效，且在该次固定
权重下实际merit下降`0.09253669240028017`。原完整双RMS检查只在
left-RMS484失效，原最小$\beta^2=-0.04104689346427315$、物理角0，原
站点`1.2400832560024813`；right-RMS没有失效查询。依据和原回执范围见
[实际68结论](2026-11-14-actual-request68-twenty-one-query-nearest-left484.md)。

本独立入口只把该left-RMS484的2048个原物理角行加入优化模型，保留
原21个typed查询。更远$\alpha=1/2$同时失败于原中点482、484、486，以及
已建模left466、left480和mid482，尚未执行完整RMS。因此本入口不添加
mid484，不把各档失败归因于同一个遗漏查询，也不保证增大可接受步长。

原完整有限方程、标量profile、338维物理场、112维core/tail、3个全局
control、原权重定义、原实际merit、全部域检查、17档回溯和原FD门保持。
阻尼仍为270；另行从actual66共同父场出发的21-query阻尼27对照是独立
分支，本入口不借其未来结果，也不从该分支的新warm继续。

## 2. 新源及冻结身份

[Original interface specification, lines 27–49](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-14-twenty-two-query-condensed-interface.md?plain=1#L27-L49).

## 3. Typed行序、实际支持及node484的身份变化

[Original interface specification, lines 51–91](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-14-twenty-two-query-condensed-interface.md?plain=1#L51-L91).

## 4. 新left484的完整原Hermite链

令$t$为原left-RMS分数，$h$为对应原cell长度。新查询与旧left查询相同，
使用冻结的原CubicHermiteSpline：

$$
Y(t)=h_{00}(t)Y_L+h\,h_{10}(t)f_L+
      h_{01}(t)Y_R+h\,h_{11}(t)f_R.
$$

其一阶方向保留两个端点的完整状态和原J/P链：

$$
\delta Y(t)=h_{00}\delta Y_L+h\,h_{10}\delta f_L+
            h_{01}\delta Y_R+h\,h_{11}\delta f_R,
\qquad \delta f_i=J_i\delta Y_i+P_i\delta p.
$$

查询处$a$和原返回$a'$的显式control项保持。新增484的端点J/P来自同一
完整A构造的捕获，不额外构造完整J。共享control、共享端点、入口core注入
及原列缩放$S$均沿原实现，B编译只除一次$S$。

七个原中点继续直接取`state.middle[j]`和`problem.mid[j]`，其方向为
$\frac12(\delta Y_L+\delta Y_R)-\frac h8(\delta f_R-\delta f_L)$；
没有用left-RMS或节点平均替换中点。当前完整B伴随及实际complex链检查
覆盖新typed网格，沿用原实现检查阈值，不增加科学接受门，也不扩写为
连续角、全站点或精确等距证书。

## 5. 原C支持、outside offset与完整H恢复

原C候选只允许修正$S_C=$nodes471–482及3个control，共4059列。完整B
仍作用于236036维，局部C不等式的offset必须包含
$c+B_{\overline{S_C}}z_{0,\overline{S_C}}$。其outside节点仍为
466、467、468、469、470、483、484、485、486，但node484现在有真实B
贡献，不能因旧模型为零而省略。固定支持投影仍可不可行；原备份/径向
路径处理，不新增科学门。

完整R270路径保留7101维局部H-QP、原$g=A^Tb$和外部条件最优响应。
它不把原C固定支持施加到完整H方向。恢复后照旧用完整原A/AT/B/BT
读回实际gdot、全部45056行slack与R267浮点后验；后验不替代原实际
域或BVP验收。最后全向量radial仍同时作用outside部分，不声称最终
outside等于原raw方向。

模型阻尼、原候选预算、dual预算和全部真实回溯保持。新入口仅改变
当前父场和上述一组约束模型行；它没有宣称QP已精确最优，没有预测
实际步长，也没有将优化warm当作完整联解。

## 6. 首次真实父pair与own-schema续接

[Original interface specification, lines 140–163](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-14-twenty-two-query-condensed-interface.md?plain=1#L140-L163).

## 7. 精确CLI及不变预算

公开Actions恢复原accepted96、699-node prepared112、T112配置与真零H
响应后，执行：

```bash
python -u "$VISIBLE_COMPUTATIONS/geometry_20261114_twenty_two_query_collocation_observer_warm.py" \
  --accepted "$VISIBLE_ACCEPTED" \
  --prepared "$VISIBLE_OUT/preparation112/prepared.json.gz" \
  --tail-anchor "$T112_TRUE_ZERO_ANCHOR" \
  --tail-config "$VISIBLE_OUT/T112-config.json" \
  --resume "$VISIBLE_PARENT68/warm-001.json.gz" \
  --expected-resume-sha 3f45b939752cbe338ab5037a481ee2639b40783950ca4664d23c8ff168f4d535 \
  --parent-status "$VISIBLE_PARENT68/driver-status.json" \
  --expected-parent-status-sha f4de267f1630201fb077b9d6245016760868f9a20a5b4624db08e780ce2f90e9 \
  --out "$VISIBLE_OUT/twenty-two-condensed-warm" \
  --iterations 1 --damping 270 --lsmr-iterations 200 \
  --projection-sweeps 200 --line-search-steps 17 \
  --budget-seconds 1200 --angles 4096 --jac-workers 2 \
  --condensed-budget-seconds 600 --condensed-trial-reserve-seconds 90 \
  --condensed-recovery-reserve-seconds 30 --condensed-max-working 512 \
  --condensed-dual-sweeps 200 --condensed-store-root
```

`T112_TRUE_ZERO_ANCHOR`仍为原`e788a28d…`完整真响应，公开路径
`public-actions-43592195185-1-coupling112banded/full-DN112/outer-00-anchor-tail.json.gz`。
全部准备输入pin与实际68相同。新的实际下降warm保存后执行：

```bash
python -u "$VISIBLE_COMPUTATIONS/geometry_20261114_twenty_two_query_condensed_response.py" \
  --accepted "$VISIBLE_ACCEPTED" --prepared "$VISIBLE_CONDENSED_WARM" \
  --tail-anchor "$T112_TRUE_ZERO_ANCHOR" \
  --tail-config "$VISIBLE_OUT/T112-config.json" \
  --out "$VISIBLE_OUT/physical-response" --angles 4096
```

该FD在实际新warm上重跑原完整方向、两阶Richardson和`5e-5`门。它使用
真零H全J的明确affine图，不把非零当前H叫作已有新native响应。本入口
没有额外native求解、全DN联解或最终闭面验收。原全部node/mid、两套
完整RMS、rho、实际merit和17档回溯保留，新选定网格不替代这些门。

## 8. 输出、静态回执及唯一调度草稿

[Original interface specification, lines 206–232](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-14-twenty-two-query-condensed-interface.md?plain=1#L206-L232).

