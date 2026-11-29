# 原ExactLift下的完整可求值初场与原Newton接续

状态：**数值证据，尚未通过完整BVP**。2026-11-29 UTC，Astra-held10-f9f458c8-20261129。

## 实际输入和执行

[Actions run46280859629](https://github.com/Rogerhu12/math-research-public/actions/runs/46280859629)，job141402470040正常返回；源head95fdfd3413434c413a493f5b29f6d5229c045b60。复用真实415节点/73状态/24控制场及原chart、port，G=.1422、slow36、δ=.0645、angular768。原模型和所有物理参数不变；原窗χ仍在prefix_end的[.5,.9]之间退去，保留全部原高频ExactLift。

设原入口状态为Y0、a为原半径函数，全部水平低模取Y(s)=a(s)μ(s)Y0，非恒定竖直模为0；μ=χ[.6+.4W(s;.01,T)]。W是两端C²五次淡出函数。T=.06与.18均为改变初值，不是改g、截断物理高度或改变边界方程。另行隔离进程检测短参考窗，只作备份。

真实小标量回执及原生physical_inlet_modes见同名JSON；完整raw和逐格诊断仅保3天artifact15318176381。下面只报告原五点与97BC的实测，不作连续域或BVP收敛声明。

## 全部414格与97BC

| 初值 | 原参考窗 | 定义域失败格 | 全最大RMS | 最坏格 |
|---|---|---:|---:|---:|
|μ=χ|保持|58|null|—|
|μ=χ[.6+.4W(s;.01,.06)]|保持|0|79.09594915402305|101|
|μ=χ[.6+.4W(s;.01,.18)]|保持|0|79.09594915402305|101|
|μ=χ，χ在物理.01至.04退去|改变|0|646.1973067258215|8|

所有97BC均真计算：入口∞=0，加权出口∞=1.2617754830368794e−14，物理出口∞=2.523550966073759e−16。原模型T=.06/.18在全部节点、中点及两侧Gauss点通过；实测全域最小Frenet margin约.004073067033399776出现在后段圆旋转背景，不应和数学前六段的更大余量混为一谈。79.0959是原归一RMS，远未原2e−7门；cell101配点∞残差.003180689580673807。

## 直接采用一份完整场继续原求解

选较平缓的T=.18，保持原参考窗和物理问题：
`e62cf967d85d70106995ce3f20604ab1b380d4f3277ae0bf4ecba8c88eda981c`。

新完整执行入口held10-slow36-leaf-bvp.yml只取此run的original-middle60_s18完整raw/原生回执，并逐项核对SHA、chart/port、全部p/pscale和原参考窗。共同driver新增--original-leaf；其余原Newton、完整RMS、物理BC、metric、必要升频、真正非线性DN及冻结实际g后的首层精化均保持原门。新入口失败时保存该真实Newton最新状态，不再重复另外仍在运行的Gwarm后备路线。现在仅有可求值初场，不宣称设计/尾/闭族已经接受。

本次runner真正pull并核双README的头为95fdfd3413434c413a493f5b29f6d5229c045b60、0b8d599b30225f050626bffe48d8cd6a56dc6ab3。宿主失联期间的本地pull缺口仍如H所记，不能以API读头冒充。

## 首次接续的实际工程返回与字面图修复

run46281207002/job141403559329在2026-11-29 15:57:33 UTC、Newton之前被身份门拒绝。此次fresh bootstrap的端口SHA55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2与原场一致；新生成chart SHA69a3e8eb38463644119f22beec88824429ec8c480e812e7fc97a9fdbdcdde3f5不同于原场dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93。这是文件身份失败，没有Newton科学返回；尚不能凭哈希差判断内容中哪一项不同。

修复从run46279038895的实际artifact同时恢复字面的原chart.json，--leaf-chart先核原初场回执中的完整SHA，再作为adopted-leaf-chart.json贯穿BVP、真DN和首固定g记录；fresh与active的两SHA分别保留。原端口及所有物理/数值验收不变，不以近似图代替，不再生成旧冷场。新的workflow只接同一份原s18 raw。

## 精确原图接续的真实完整返回

run46281569432/job141404721777，source8812e9718fa45143b86a94f1e84a5f2c423c4901，于16:06:56 UTC完成原求解：rc=0、error=null、solver_success=false、accepted=false，原415初网自适应到3727节点，最大原RMS=163.63302192375988；完整物理BC和metric验收没有产出，记null。该次确实使用原完整s18 raw和字面chart，不能再归为上一轮的身份异常，也不能称收敛。

实际参数核中cut给r=.3、w=.08000000000000027、w_r=−1.866666666666673、E=1.0064、E′=−.2986666666666687。原阶段输出、原求解run及可用最新完整Newton指针保3天artifact15318353752（14,852,804字节；ZIP SHA-256 17c9e10a8c4a061d50a6c2defa99c67b4faf9073664c2c7fcabb86cb88ddeb90）。receipt SHA-256为44e5a5ccc1a40375c4f10094ae5447db024087c7a4e6556c7bdaedbd013aae1f。只读原run.status/message/迭代与标量后再决定如何利用具体未接受场，不能由一个RMS数字猜测网格容量、Jacobian奇异或定义域错误。

已有独立的slow36自身小幅共振线性根约.074912604577，可保原base=.0645而取加性p0≈.010412604577；下一新初值必须实际调用这一p0的原flow、chart和全段backward_line，不能只改旧场参数。高幅失败场保存，不冒已验收warm。

## 保存原返回的只读细节已补齐

只读run46282798377/job141408567173读取上述artifact内原run/raw及事件，没有再调用求解器。原status=1，message为“The maximum number of mesh nodes is exceeded.”；节点415→1243→3727，实际8次Jacobian组装/完整QR返回（前6次在415节点，第7次1243，第8次3727）。事件不含每次α或cost，不据此推算迭代细节。

最终原RMS最坏cell922，计算坐标区间[.23861111111111113,.2388888888889]；真实δ=.06451740702469237，a1=.12383147573071726。完整返回raw SHA-256为4c25fe60cd30b4362b1b4b0700d10f890d426f99179eeaf805707f17f690c3fd；第8次Jacobian前完整nodal SHA为6ab1274a9113a2fccff3a85b4e274b617bcd66b928ac6affdaf196d4f7399d30；run.json SHA为027bcfb2c30cacad70398c68c5ad5ac218100fb800fe91864bf6f021d0f1949b。两个节点场用途不同，不混同为接受场。

这些实际细节排除了把本次失败泛称为“可能是图身份异常”或“还未进入原Newton”的描述。它们不证明加大maxNodes即可成功，也不证明该物理设计无解。当前保留未接受场，推进已启动的真实低G共振支路；原定2e−7 RMS及完整物理出口/metric门保持不变。
