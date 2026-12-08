# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1405-4a9bb1999153.md](notes/2026-12-08-handoff-before-R1405-4a9bb1999153.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1405：两原秩二曲线的正型二元比较、完整三处旧投影及27点两轴恒等式

用norm5正型二轴变换比较D×E81与D′×E5625，逐一证明2、3、5三处完整投影非零及相对常数−1/√3；真实逆五进三次角与非零rankzero参考保留。经物理双角投影得到完整27旧点trace和另一轴恒零关系，所有odd–odd项仍在；这些恒等式尚未给出无穷素数原首位不同时为零。[完整证明](results/R1405-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md)。

实际同步：2026-12-08 11:17:27 UTC，Actions run 48048243258 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4a9bb1999153bbf6e7abe358feb034af9fd165dc**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际原生同步：2026-12-08T11:22:35.459737+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **9364d249d4a2b2bcc6e11ea5e4f9548c08fa8f93**，两 README diff 均为空。

R1402已合并任意有限阶居中原函数完整补篇：[正文](results/R1402-simultaneous-integrality-of-the-centered-primitive-on-products-of-the-original-split-cm-rays.md)。整Adams算子消去2至r次项而保留原一次导数，所以原一阶bad已足以给这些真多重整性，不要求原二次导数消失；反侧分母仍为各barπ的k+1次，独立生成元平均给log的r次幂。现有复处界仍不迫整性失效，主目标继续未完成。

实际原生同步：2026-12-08T11:31:58.840771+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **a7b4500751ee11a27fd25862dc5fd8cf3db2d3f9**，两 README diff 均为空。

实际原生同步：2026-12-08T11:32:11.651003+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **9edd75d0bd18ffcc35cf8b7d124d3889ddcb1b34**，两 README diff 均为空。

R1404正文在已登记4a9bb1999153bbf6e7abe358feb034af9fd165dc上合并两个完整补篇：[特征零全对数矩](notes/2026-12-08-the-entire-physical-logarithmic-moment-on-the-first-etale-kernel.md)、[实际曲率覆盖与有限对数非零](notes/2026-12-08-the-ordinary-curvature-cover-and-its-actual-first-layer-residues.md)。全导数仅需原p−1个étale点，余项每j具有至少j−v_p(j)的赋值；固定Euler resolvent无代数解，其模p曲率覆盖恰原V-isogeny，每层残数为原b_Q^p。通过对侧低阶展开与抽象有理乘法模，再在原物理位用Baker–Brumer，得到有限logform𝔅_p对每充分大所选p确实非零，但只知原logγ·H′≡𝔅_p模p²；尚无赋值一或全余项不抵消的无穷素数证明。

实际原生同步：2026-12-08T11:33:59.329974+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **4617a3848007f536ca276f001b5dab564cb7c572**，两 README diff 均为空。

实际原生同步：2026-12-08T11:34:20.485772+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **9767b4494ffa1239fb457785d7a23716885b9ef1**，两 README diff 均为空。

实际原生同步：2026-12-08T11:34:38.742613+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **26f6784453a770a5310a4f63fc9c6f00ea8ed2b9**，两 README diff 均为空。

实际原生同步：2026-12-08T11:34:55.103955+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **d89c8c63da357b393be032eafecf5848768a2a12**，两 README diff 均为空。

实际原生同步：2026-12-08T11:35:11.564041+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **f016ea45bd70ba176f87bae14160557227ccb1d9**，两 README diff 均为空。

实际原生同步：2026-12-08T11:39:21.365651+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **416b602ea997925af2644309db44b115861b6be5**，两 README diff 均为空。

实际原生同步：2026-12-08T11:39:38.107965+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **694e6da4b572982c4574077bb476d04170c99fcb**，两 README diff 均为空。

实际原生同步：2026-12-08T11:39:57.273974+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **acc9ab1bff6ff1e2eb48f60f6278c8c6ee290a22**，两 README diff 均为空。

实际原生同步：2026-12-08T11:40:16.900767+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **ce0f02e32faf9434d1c2276ccf3524e396bac100**，两 README diff 均为空。

实际原生同步：2026-12-08T11:40:59.079199+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **4e58bd1f325cd3319aa80f79cea08208f8b9342a**，两 README diff 均为空。

实际原生同步：2026-12-08T11:41:46.366754+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **12849686ae69e6d4263df8f17b378c897baead14**，两 README diff 均为空。

实际原生同步：2026-12-08T11:42:04.901901+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **14a1c7f8f6f1680065480e6d6666fd625e0d6b89**，两 README diff 均为空。

实际原生同步：2026-12-08T11:42:25.741755+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **5b893e907b470e3acbc71c54a80c49cd709fb33b**，两 README diff 均为空。

实际原生同步：2026-12-08T11:42:48.801743+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **975a68b59fbf918ec082685a03515a0df6b32702**，两 README diff 均为空。

实际原生同步：2026-12-08T11:43:33.757828+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **dc850757693b84b5a6c036106671da3c6a89afcb**，两 README diff 均为空。

实际原生同步：2026-12-08T11:44:17.613818+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **e534feef6b0503dd6d8d54653a1d0f2cec33d7b3**，两 README diff 均为空。

R1404首层曲率与有限logform非零完整补篇正常推送41e7bf32da9c819b960a80da5839af29ce7c267f；磁盘中断留下的仅本会话rebase已恢复，所有空README差异逐次记录。R1405已合并完整H0(L360)双差张量模p²式、全部两six-graph和两个真正rankzero sigma输入：[正文](results/R1405-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md)。其比值r=(x³+4)/(x³−8)，旧三角色由固定connected étale cubic cover class R给出；原两个首位同时零迫指定完整低阶卷积为零。Euler双分母可精确消去，但三个正次数360/90/72不同，未把整个母函数冒充代数函数或固定同一线。

实际原生同步：2026-12-08T11:47:01.141489+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **20cd51cebb7058b08fd22bc0c61d92a4323164b2**，两 README diff 均为空。

R1405再合并[互换三投影的两秩零乘积](notes/2026-12-08-the-complementary-three-adic-projector-and-its-two-rank-zero-cubic-products.md)：保完整2/5谱后恰E−45000×E25与E−450×E2500两项，旧三high-centre逐项为零而首乘积中心确非零，遂后两曲的primitive中央值也非零。该精确两项相消仅校准中心，尚不能把原D的高赋值条件分别传给两项；辅助7须保全部角色与固定族要求。

实际原生同步：2026-12-08T11:51:52.391174+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **48673d314cb21a13340ecd61b7d13d539cc5a5b5**，两 README diff 均为空。
