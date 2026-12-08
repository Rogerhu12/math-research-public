# 原两曲线的剩余命题

记 $E_d:y^2=x^3-d^2x$，$d=137,219$，$S_d(p)=\Sha(E_d/\mathbf Q)[p^\infty]$，取通常 Kummer 局部条件。**第一目标仍未完成。** 需要对任意有限素数集 $S$，找到 $p\notin S$ 和一个 $d$ 使 $S_d(p)$ 有限。鸽巢原理随后给同一条固定曲线在无穷多个不同 $p$ 成功。辅助素数的个数、固定 $p$ 能达到的精度及已算个例均与此量词不同。

本批至第84篇已逐条登记。原非消失前件仍未证明，两个目标均未完成。

## 两条足够的原始输入

1. **全模周期。** 可以先不指定研究素数。[停工94578025 R39](../Astra-ShaPair-94578025-20261204/results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md)已证明，对每个含固定例外的有限集 $S$，有无穷多 $q\equiv3\pmod8$ 使 $n_q=(q-1)/2$ 的素因子全在 $S$ 外且分裂于 $\mathbf Q(i)$。只需其中一个 $q$ 使原绝对模符号周期 $C_q\in H_1(X_0(32)(\mathbf C),\mathbf Z/n_q)$ 非零。它的两个复共轭正负分量分别是原两旧特征乘 $\binom{\mathrm{ind}_q(a)}2$ 的周期；旧特征为 $\chi_{137},\chi_{-219}$，不是任意权。其任一非零主分量给所需 $p$。这里无需有效下界、预选 $p$ 或两个分量同时非零。另一已付入口是，在无界 $p$ 上使原三支少数扭曲 Kummer 类有正阶；第25、33、57–59篇可把它读在真实四素数有号属周期，给两原通常主部有限。
2. **固定原函数。** 第61–62篇将原两条 $f_d=D\log R_d$ 的截断置于无条件整格 $\mathcal B_H$，$\mathcal M_H$ 是逐 $p$ 只准 $p\nmid N\alpha$ 的高斯单位三次差分局部像的交。足够证明两个实际类在 $\mathcal B_H/\mathcal M_H$ 的非零主分量之并随 $H$ 含无界素数。第62篇扣掉了秩二原本已有的整除，给显式消去整数的对数上界 $\tfrac12 H\log H+O(H)$。第67篇又在每个素数窗口给两种分裂型共用的小算子组，薄例外不耗尽已有加权供给。剩余对象是指定两个类在该商中的像；商的长度与算子组的生成性都已可控。

## 已有缩减与边界

- 第48、50篇付清共同整 theta 尺度。第57–59篇能清除39个其他真实分量，把原周期隔离在一个指定标点，并保留原类已有的全部阶。第63篇在适用的超奇射线上把该标点的研究处读数缩为单个系数。正阶的原类或非零的原系数仍须在无界 $p$ 上取得。第68篇的变导标记可给同旧特征的满阶局部读数；完整回迹是明确的 Hecke 多项式乘原低导读数，原读数为零时仍可全部相消。
- 第64篇将原属周期与类数一 CM 域上的两个真实单曲线因子联接。第65篇在全部3312个同标类上算出 Pell 乘法投影。第66篇证明 usual 原分量与这些单位的全局杯积为零。第69篇得到真一次 Hilbert–90 类，能在 $\mathbf Q(\sqrt3)$ 上的两个 $q$ 处只在一处奇异；同处原椭圆通常条件允许的奇异像是反对角线。系数模及局部条件的区别尚未跨越。第70篇的真 Weil 单位给精确读数；第71篇构造的 Weil–Châtelet 类在原曲线上被 $T_7=8$ 与 $a_7=0$ 消掉。这些完整论证按上方登记进度依序提交，未把参考量非零充作原非零。
- **实际分母已有有限证书。** 1d6e R1（4b71048c4221be8ed1e94a73f3762f7e2458e905）确定同一非零原 Padé 子式、$J=O(L)$ 及其所有复嵌入的上界。9c7e R1（1d6d72c7c77f7b334b2e9ba3e71b71feaa9736bf）给该子式在每一有限处可用的乘积分母、整数 $b$ 特化后的单一共振层剩余行列式，以及合格普通处从二阶到四阶的可扣因子。要由乘积公式产生矛盾，仍需使这同一子式所有未扣的有限处分母总成本严格低于其实际阿基米德收益；现有证书尚未给出此净不等式。另一种非显式证明若能直接排除两实际类仅有有界素数支撑，同样足够。

近期清单在“原对象与通常局部条件是否一致”上缩短，在“指定原值对无界研究素数非零”上尚未缩短；后者仍是同一个缺口，不能把新增读取方式的数量当作已获得的非零实例。Bost 的固定代数群 Lie 子代数代数化或 Ogus 满忠实均有额外的固定全Frobenius对象前件；目前的可变局部差分/标点尚未满足它们。

**第二目标须固定同一个 $d$。** 证明 $\Sha(E_d)[p]=0$ 对除有限多个以外的全部 $p$ 成立，并证明余下各个完整 $S_d(p)$ 有限，才得到 $\Sha(E_d/\mathbf Q)$ 有限。即使余有限个 $p$ 都能在两曲中择一消失，也未保证某条固定曲线余有限消失。

[截至69的完整旧清单](notes/gaps-through-the-one-sided-cm-classes-20261208.md)保留旧逐项来源、充分判据及已更正的高斯非单位算子错误。

## 每一有限深度的新全局表示

第72给每H的一张真实A-矩阵：CRT选a,b生成所有p≤H+1的模p²高斯unit群，以步长M=N∏p²取α_j=a+jM；H+1个cube加三混合算子的全局像恰原M_H。小p全部参数为unit，大p由n≤H的根数界像已满。原rank-two基线也在同组一/二/三次矩阵中精确表示，故有限截断上的逐p可变矩阵前件已去掉。所得全局有限多项式原像只有O(H³)高度且算子随H变；未证明跨H相容或原类的无界素支撑，不把这一新有限表示当解析全局tuple。


## 原Robert函数的局部互反与平移类

第73–74的原双角Coleman系统和Wiles互反式保持实际局部类的全部阶。惰性读数是 $(-1)^a(p+1)z_dH(O)$；普通处在原study uniformizer的双角ray上给 $\alpha^{-a}(p-\alpha)z_dH(O)$，étale dual必须配真实unramified norm lift。原mixed coefficient或原local点仍要非零；donor unit只能测量已有类。

第75以同一个原正Robert函数在 $A+T_a$、$A+T_a+W_a$ 处的值，构造真实 $H^1(K,E_d[\pi^a])$ 类。一个study位primitive且非usual，另一处finite；对固定MW点的Tate配对迫有真tame贡献。双轴时可在density-one split study p上逐a选有理MW中心。完整dyadic旧标迫所有贡献q split于Gaussian域；full双轴时Frob模 $p^a$ 是标量，311过滤保原双角读数仅乘固定unit −312。这些q的旧符号与第54/55 reference ray不符，尚无原raised Euler类或原双角非零，不能由relaxed Tate贡献跳到通常Sha结论。


## 两个原角的真正全局边界

第76将真实double-cell乘法H90类降到full division field，再与任意固定原有理非挠点配全局Hilbert互反。原mixed coefficient乘该固定点的非零局部log，等于两个aux处的完整Cartan逆权幂剩余和；ordinary处理全étale primitive shell后保留unit因子。此处已经不必预先给原genus点的局部非零，但必须证明这个指定权和非零。原始某个单位不幂、某个单独conjugate residue非零、或平移构造的其他relaxed类都不等于该条件。


## 同一辅助处的两个真奇异方向

第77在同一原g及其系数共轭上，固定同一π输出线后再共限制到Q；两个K处的互斥旧标使输出分别落在两条Gaussian线。固定研究位的真类可保持不变而逐q调整有号valuation一格。进一步对每个充分大split p及每个a，同一个q同时给两原曲线各自两固定MW点的单位Tate配对矩阵。新增的是指定原函数的真实局部可读性，其他tame支撑仍在；尚无这些relaxed类与原Euler导数的同一性，更没有通常Sha非零或有限结论。


## 惰性研究位的原双角半长度

第78识别同一个原单aux的Cartan幂剩余与真实weight-one Robert KS，common旧导子相比primitive导子的固定Euler项在大p是单位。对预先读取p-strict MW线的惰aux，实际导数理想为Fitt₁(Y/pᵃ)。若通常Sha主部有限，原两aux packet上的互反给 v_p H(O)=log_p|Sha|，并由原Hermitian平方得到2v_pΓ=log_p|Sha|；无限分支仍Γ=0。它补齐原惯性全长比较，不产生原导数非零或任何新的成功研究p。全目标仍要求至少一条固定原曲线在无界p上进入有限分支。


## 原全局单类与任意双辅助的精确行列式

第79在一个共同放宽的自由Selmer模中固定真实Stark顶楔，先做局部商行的收缩，再计算余子式。原两个MW列为直和因子，故每个原单辅助Robert类本身位于对应MW直线；其系数包含真实strict MW读数及Fitt₁。附加study位的primitive Tate商行后，整个usual双Selmer的Fitt₂给精确式v_a H=min(a,t+2v_a det e)，其中t=log_p|Sha|，无限时t=∞。这是实际全局类身份及所有原pair的读数公式；仍需证明系数在无界研究p上不为零，辅助处行列式可选为单位不能替代这一步。


## 原函数上的两个73-Legendre旧操作

第80在原219 signed Robert函数上做两次实际73-Legendre平移，得到原g3及73、λ、barλ拉回的精确商。原两个角与参考读数之比，在整个cyclic群环为单位乘完整原四colour周期平方；β=−1射线平方首项有精确常数。参考分母unit不迫原分子非零；辅助q处R的约化值反而落order q+1的norm-one组，其p角为零，这与study处微分参考unit是不同读数。原scalar仍须另证。


## 原有限局部坐标与可移动AS分布

第81给真实单aux导数的有限Kummer坐标，而非恒为零的dual exponential：三LT系数的整组合等归一化log(P_Z)/p。逐点Witt整式定义perfect function field上的J，原完整角星在O的值恰此坐标。其old简单极点经AS约化的最大break为p³+p²−1；两原signed divisor独立使任何非零k线性组合都非AS平凡，因而同一primitive Gaussian division marking的移动trace对满值。该分布所量化的是移动x，原系统指定x=O；没有得到原O在无穷研究p非零。统一formal frame的可变性不能未经核对改变原角星。


## 固定四元数theta的完整原第一角

第82将所有old J与原Hurwitz颜色完整放入一个系数函数，rank-one行全部允许。Norm-qt分解按唯一Norm-q左kernel做；所有backtracking项逐深用旧权零和消去，因此全n级数恰j_q(B_q)乘固定E1新形式。其固定Q(√−219)两binary-plane theta实现只声明第一augmentation coefficient；全群环平方另由80给。q处Schwartz test的Fourier自对偶和所有旧cusp系数仍携同一未知scalar，不能由非零固定新形式或self-dual test自动断言scalar非零。


## 普通研究位不全分裂时的同一精度

第83保留真实regular Betti identity向量，在实际无分歧p幂局域域中用primitive p exp*；不经trace故不除扩张度。两study Euler因子在整个角群环是单位，原轴的特征零消失允许混合系数只取其augmentation。BSS共顶楔给全pair共因子h_a；有限t<a时原完整donor packet与已证R89强制h_a为单位，t≥a时Fitting先使全部原读数为零。故79的单类/任意双辅助精确式现在两study型均成立，不增加成功研究p的个数。


## 重复根处原CM角的identity torus读取

第84在同q的split CD special fibre上保原48双旗、四colour与固定degree-zero correction。负号gradient在a_q≡−(q+1)时为真mod-m cycle，integral lift由incidence像饱和给出；节点gluing的完整角恰−j_q(B_q)。算术Frob同时交换两vertex halves，故原值在负投影保留。结果仅在Jacobian的identity torus；旧q≡−1 splitting中的(1−q)逆和Ribet Th6.4的character-module界都不能直接放到这里。若要转入原E[m]，须实际构造整period lift并逐个检查通常局部条件。


## 两个Gaussian地方与原四colour全深值

第85把同一split q的两个不同K地方保留到真实Euler系统修正及所有face二阶矩；单类在原MW平面、empty类为零使交叉Euler项仍正确消失。例外全深处 v_b((j_q B_q)²)=min(b,t+2v_bΔ_q)，t是完整通常Sha长度；同q双倍精度再降回给(j_q B_q)=(Γ_pΔ_q)。惯性study generic z≠±1时用实际ratio域的Ind系数群环、共同core和usual Selmer商给平方值的全长整除。两个结果都保留真实Γ或Sha余因子；可选Δ_q单位不等于原角非零。例外残值−1但不满更深Frobenius同余时，只能在已满足的较浅精度用例外式。


## 原例外角确为通常椭圆类的有限读取

第86在同一原exceptional ray取π=−1+p^a u、u及Tr u均unit，令m=p^a。旧gradient在m²深度为monodromy radical，以z=(Fr_q+q)y给canonical lift；全Galois CH代数使mz=0，period是(q−1)ξ/m。实际模块可含两种长度，不作重复根处multiplicity-one。96单取向CM flags（137保原192 transports）与degree correction给真实全局usual类，polarized读取等unit×原unsquared角。再用两个fresh弱素数的constructive图序列、全球Tate配对和已刊p-parity，任何order p^b非零角使完整usual主部指数≤p^(a−b)。该篇已付从identity torus到原usual类的接口；剩余仍是至少一个原角对无穷研究p非零，不是任意局部Schwartz/移动标点非零。


## 原generic角与一个固定半阿贝尔点

第87把实际Poincaré扩张和积分点降到Q上固定norm-one环面扩张B及有理点y。原Ind core的一阶杯积、全局二cocycle及两Gaussian地方给精确式 v_b((j_q B_q)^2)=min(b,t+2v_b j_q([#E(F_q)]ȳ))；double depth降回保原Γ。额外ordinary study splitting与坏处积分均已核。真实中心commutator可在每个固定p深度使右端读数满阶；原Γ非零仍未给。该固定对象目前仅在比较式右端，不能直接用两个固定点的support定理。


## 不同generic q之间的唯一标量

第88以同一预选inert基packet在每个actual core作精确行替换，先在ground usual读数定向；Euler norm给唯一Nd/q因子。结合原R55字面−4C0/(72²N1)领先系数，(Nd/N1)(jB)²=𝔠_p(jY)²在同一study p所有generic q、所有深度成立。真中心Kummer单位读数使𝔠_p唯一且兼容，原CM norm关系使其为Z_p平方。此标量仍可能为零，且依赖固定lift与MW帧；不能以数值样本直接断言𝔠_p=144或所有p非零。


## 原219的固定整基与具体Miller值

第89从原48标的三种无序绝对坐标给P=(-144,1980)、Q=(507,10296)，并以2-descent及全陪集高度界+完整有界枚举证明E219(Q)=E219[2]⊕ZP⊕ZQ。它消除这对具体点的任何未知积分指数。以±iP为模、Q−O为section的固定广义Jacobian和相容双模版本已用于寻找原B_q的精确身份；有限q样本的十二次幂等式仍未证明对无穷q或正密度q成立，不能用它宣称无穷研究p成功。


## 固定Miller身份只需正上密度

第90在固定1-motive上核Serre B/PST与全部独立性条件。每个坏split研究p排除真实事件比例(p−3)/(p(p−1))，有限Chebotarev先取极限再有限乘积给严格upperdensity界。因此若精确原B^b=Y^{±12(a−1)}在正上密度旧ray q成立，则坏split p倒数和有限，成功p有相对Dirichlet密度1。此降低待证identity的q量词，但没有证明任何正上密度；有限Miller样本不能填入此前件。


## 同一原点上的两种配对图除子

第91：同一明确genus2曲线上的Z=(13/5,396/125)同时给原P,Q；两个degree2商、CM旋转的2挠平移及两种Poincaré图差的真实Cartier除子全部显式。基于W的函数为(r+1)/(r−1)、(r+i)/(r−i)，规范常数保留；未声称完整B=C^12。 原未平移图差另给(2r−1)/(2r+1)与1；基于W后函数在Z的值为9/4、(13+5i)/(13−5i)。它们在r=∞取1的刚性化已经写明，不能把这一步等同于规范Néron/Poincaré平凡化。下一步仍是全部原β的真实norm与Miller值比较。


## 第92补篇的已付接口

第92：原规范β在固定genus2 Jacobian上的实际degree8比较同源、全2挠shear与三个odd-theta交换符号均已付；四个Sym²有理函数的完整除子明确。全部q+1个β沿原Z弧特化，含唯一杀首切的二阶补偿，值严格为原B_q²；尚未等同Miller值。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第93补篇的已付接口

第93：在原(1,2) Hurwitz面上构造48个实际theta行列式；J≡1 mod2O的对称符号证明刚性化无需开平方，四个固定有理函数的起首严格为原R_h。固定曲线先取特征零值后约化得到整个B_q；q≡5mod8时原genus2曲线上B与(P,Q)的真实tame互反式也已给出。Miller比较仍待证。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第94补篇的已付接口

第94：原完整Miller值C_q在同一genus2曲线上等于规范图差函数H_α(13/5)^−1，α=(q−1)−2bi；(r−13/5)/(r−1)在实际graph差上的交积严格为C_q^−2。另给完整Lattès固定点乘子积，保重复fixed点及∞补重数；未证明原B=C^12。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第95补篇的已付接口

第95：原theta铅笔有完整section加法式；L²奇部分由t1ζ2、ζ1t2显式给出，γ*L=L²严格刚性化。48个J各裂成两条真norm55整同源，乘γ后为原E²上的整Gaussian矩阵M±；D_J=iD(M+Z,M−Z)全函数成立，常数已定，全部β末端可在同一P,Q模中计算。总Miller值仍待比较。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第96补篇的已付接口

第96：实际p*Theta由t+(U)+t−(V)=0给出，原P,Q有同Q√73的明确物理half-lift；η=γD读全四色，NγD的额外2挠修正保留。完整Mumford母函数等同单一明确Kummer二次式的48个resultant，且C(P,Q)=g_i(Z)^(-2b)C(2A,2B)严格定标。原Hecke总值比较仍缺。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第97补篇的已付接口

第97：原四Mumford函数合成Q上单一norm-one母H；全部原q（含q≡5的必要平移）在同一物理half-lift上成为等权Hecke完整乘积c0^(2a)B_q²。给出固定正密度子射线使整个punctured barπ核及其2挠平移避全部真实theta除子，并付推前范数与拉回乘积的完整网格修正。尚未等同C_q^24；同一函数在实际共轭lift与barπ弧的正则比值三次方精确为B_q^(-8)，含(c0/cj)^(6a)常数。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第98补篇的已付接口

第98：完整未平方Brandt函数与原Miller值已在同一标准四输入elliptic net S=(P,iP,Q,iQ)内逐项表达。四色二阶矩的全部校正为(4xPxQ)^Kq，原C为−363^(−2b)乘两个指定net值之比；两实际标记间的等式仍未证明。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第99补篇的已付接口

第99：固定norm-one母函数严格等于四个双线性theta比的完整乘积（常数+1）；全部非轴及两轴étale线范数已用真实2q纤维的椭圆1/y函数计算。所有常数再消为单一Lattès resultant的二挠交叉比，真实Miller correction完整保留；原B与C比较仍缺。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第100补篇的已付接口

第100：原全部q+1行的S4自由轨及三类短轨给显式24次根；真实四个旧标轨的固定二次域恒等再付完整48/96次幂。原C由真half及Weil互反为8次幂。所有旧射线均覆盖，但这些固定2、3幂不提供大奇study p的原非消失。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第101补篇的已付接口

第101：完整原Hecke函数及全部移动除子真正降到原E219/Fq，真实两标为O、−P；又有保B^8的非平凡字符降到固定P¹，标值v=±73/11，逐β对为固定genus1的真二次范数。实际half-Lang Hecke式、全Cartier/resultant与规范Miller商均明确；末端原值比较仍未证明。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第102补篇的已付接口

第102：原完整Hecke两标读数在单一Gaussian椭圆线原始乘积L_q上严格保留，逐Theta交次数2q、全有效交次数O(q²)，不含half-Lang或额外网格。共同有向k、四角CH0零等价及其规范level24模单位都显式；原值比较尚缺。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第103补篇的已付接口

第103：原四个椭圆边界点给明确closed CH²(E²,1)链；其全椭圆投影范数比较严格经NS分解，四个Gaussian方向常数及全部(u,v)公式已付。原Theta特殊交的局部角仍须保留，不能从一般proper交常数推出原非消失。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第104补篇的已付接口

第104：实际旧标记的每条primitive Gaussian椭圆纤维，非平凡二挠字符下全部非二挠移动点由Weil互反和受限Euclidean下降严格消去；保留的显式因子正是原Gaussian行斜率k+t l。16处tame leading常数和固定轴归一完整，尚未给Miller比较。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第105补篇的已付接口

第105：同一实际循环群环内两个nonsplit CM环面给K219·P73²=[3]⁻¹K73·P219²；刊版TYZ/Tunnell及真实dyadic格精确定出C0=9，故z≠1（含−1）有−N1[X²]K219=(jB/12)²。另证π≡1 mod m时jB²=0 mod m。原Robert/MW全局系数及Miller等式仍待证明。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第106补篇的已付接口

第106：完整J(Fq)上的真实四阶字符、原标D及全部原Hecke行有精确2a谱；两Lang四度cover和包含原标的固定E⁺显式，唯一坏行的固定角校正完整保留。ζ_q给两个固定quotient及old中心Z_R−Fr Z_R；原B保留为固定4-Weil函数对真实moving norm除子的读数，Miller比较仍缺。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第107补篇的已付接口

第107：固定genJac的真Φ覆盖[2L]、torus[L²]；逐素整性与μ4给[N]y=Y0^{L²}完整有限域式，故(jB/12)²=γ_p^mark·jC²，γ=L⁴c_p/144为规范平方。共同BF/Euler消去后γ·d_PQ=−H_sℓ，且单Robert实际H¹类有同γ的有序P,Q公式；无限p非零仍缺。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第108补篇的已付接口

第108：真实普通研究处以trace-one integral normal basis取得free A-row，Poincaré connected splitting给实际toric单位，双division余链逐项校正并消两处extra cup；因此107规范γ的完整B/C比较去掉研究处分裂附加条件，仍未付无穷p非零。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第109补篇的已付接口

第109：给完整原B的精确有限S幂检测等价式；平方因子及Gaussian±1例外阶在密度上tight。完整阶在正上密度上逃逸即可给无穷p通常主部为零；更弱X/log^(3/2)个原q上ord B>log^6 X已足够。尚未证明这些完整阶输入。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第110补篇的已付接口

第110：两个真实nonsplit CM环面给F=Q(√3)的两coherent genus平均；完整dyadic与73耦合轨道精确算出原jB/12。于是w_b=χ8(qb)(1+1_{73|b})Σ_{e|(3(73q)²−b²)/2}(−292/e)、Σw=0，完整Fq×中B^64=(∏b^{3w})^64；原无限阶供给仍缺。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第111补篇的已付接口

第111：原ζ_*Theta在固定degree16覆盖加法面有两真Fr图与全部exceptional反对角；原颜色投影把其例外系数精确化为固定非CM E*:y²=x(x−1)(x+2)之a_q。真β基变保64/128全角，独立Cheb可令该例外为m次幂；两剩余图的原chord全式与相撞leading保留，仍缺总值非零。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第112补篇的已付接口

第112：两Fr图连同例外项有同一固定非CM椭圆上的显式双变量Miller函数，真512层给2048q保角读数；全部β的mod3四线算子经level576/界192严格认证。原Y=ψ(P,Q)两正则3标之比u_Y由48色resultants证非扭，并对每个充分大split p可供给非零；零3轨道的原B仍未获此供给。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第113补篇的已付接口

第113：原Hilbert全部指数来自固定有理序列V_n；原B对应同一积分theta/全纯Shimura系列的真q系数，固定a1由73V73在5处赋值−3供给全深Kummer非零。Uq传递尚未证明，不能把a1单位算原B非零。 仍须证明原完整乘积的Miller比较在正上密度辅助q成立，或另给无穷研究p的真实非零；本补篇不替代此前件。


## 第114补篇的已付接口

第114：在χ3=−1、χ73=+1射线，两真nonsplit环面给F=Q(√73)两genus及完整mod32/3局部表；Σu_b=0且原B^96=(∏b^{6u_b})^96。原绝对−N1[X²]K=(jB/12)²逐假设延伸，q9mod16时原全部奇部可读；非零供给仍缺。 实际Uq−λ的特征值项和原B奇部的非零仍须证明；固定首系数或有限个q的非平凡读数不替代此项。


## 第115补篇的已付接口

第115：同一固定覆盖保全部原β及inseparable行，四个3标单位在2473有−4I4估值阵；g(div F)^3=u^{12n}B^−64V^{96a}。单一Q源h=ψ3/3给原moving divisor、真[3]推前核及四固定flex线读数，逐有效交次数384+408q；共同原jB仍未排零。 已保实际g/h与全moving divisor，四固定单位的独立供给只给三个差；须算共同intersection或用其他原包供给通常Sha的无限p非零。辅助q inert的79/83已登记控制直接引用，不重做。


## 第116补篇的已付接口

第116：四个真norm3商全为E+×E−，三次投影及实际弦显式，四branch逐β重排保全部九点；同一固定源给(x+d)(div G)^3=uInv^{24n}B^−64V^{96a}，每有效旧弦次数864+888q。坐标barπ范数有完整Miller式；一般β行与原二挠点交数仍保留。 完整范数不是两支比值；不可按二挠点的阶擅消移动交数。下一项是在原±P、±Q上对实际范数函数作除子与框架比较。


## 第117补篇的已付接口

第117：F=Q(√73)的真实norm-type Hilbert族在level Nq，完整Λ常数由两Bernoulli和及固定整对应付清；全trace(qt)给(Uq−1)D=(jB/2)η4²η8²。固定79单位供给primitive a1，同时构造实际D满p^a而jB=0的正密度射线；故不能把首系数当原非零。 完整族的非零可真实停在Uq−1核，故单用首项或Uq可逆不能传到原B。需计算实际原像的核分量，或证明另一个已标原包的非零。


## 第118补篇的已付接口

第118：generic Gaussian ray上CH²(E²,1)/p^a由四NS单位完整给出，原闭循环坐标为(2^−1,(2d)^−2,2d²,2d²)。四实际吹起函数有唯一常数及二阶接触证明；同一固定旧闭链族的规范平方根g_R=(k+rl)/(k−(1+i)l)逐颜色读出完整B，无平方或阶损失。其绝对类仍不消真实方向权重。 绝对有限系数群的分解已完整证明，不能将它当作消去exceptional cross-ratio。完整原B已用逐方向规范函数读出，下一步需对其有色全乘积与原C作真实比较；原题仍未完成。


## 第119补篇的已付接口

第119：同一固定八层源给原E上两个真范数，±P、±Q的联合首项为uInv^{96n}B^−256V^{384a}，相撞亦用同一参数。全部dyadic四弦交比在原E²二次cover显式，根的平移由两条真实Miller割线及精确−8号确定；全β旧纤维与R94仍待比较。 全部单行的两个根取向已有原E上割线控制；仍须计算完整旧纤维积，不能仅凭其Abel和或原点首项作识别。原Miller一般/正密度身份与无限研究p非零尚未证明。


## 第120补篇的已付接口

第120：旧ray上F=Q(√73)惰q的完整族保两条split−3右闭腿及全部q-adic壳，双轮转定标给(Uq+1)D=(jB/2)f1。以真广义Jac除点扭子的p′ Frobenius和79独立Kummer构造generic π=i、D满p^a而jB=0的正密度原q；首项非零不传原角。 原角可零而族有完整阶，即使两个旧Satake残数皆regular；这既不证明Sha无限，也不给任何研究p的缺失非零。新的转移必须保真实原E1投影，或完整计算121中的有色二维局部项。


## 第121补篇的已付接口

第121：原E_t×E_X上的真degree16双参范数以纯2t位移保Q、iQ；(Q,P)的两实际旗/可分与Fr图读数比为Lq^−8，三方B^−64V^{96a}。两层exceptional函数全算，一级全Fq积A(e)^4，二级保Lq及唯一β*；未把局部图差当完整Miller比较。 真实局部图旗已精确，仍须对实际Miller主对应及div M支付全部相交点，不能用一条局部Gersten关系替全局值。另两原曲线的joint denominator预算继续，已有Bachmann密度供给不替通常Sha比较。


## 第122补篇的已付接口

第122：原Miller母函数的完整曲面除子含所有scheme竖项；分开±P后竖项严格相消，J(O,O)=Cq。五真图给完整Weil交积T(Q)=Lq^−16(q−a−b)，另一真αℓ图组给T(Q)=Lq^−16及三方B^−128V^192a。逐行统一界保Fr图全部norm首项；其余全局交点尚未支付。 J在一点的值与J对另一主除子的交积是不同的实际读数，尚须计算连接它们的全部全局交项。两个原目标仍未完成。


## 第123补篇的已付接口

第123：两原Robert函数进入同一固定整dilation矩阵；所有整数倍含p倍使真实ordinary平凡支恰为两raw Mellin像之和，规范e与两κ resolvent整饱和消去。双无限只付一次T⁴，普通cofinite净下界4MlogM；完整inert与arch账及另一Gaussian矩阵的1/2 M²logM上界均已付，仍未超过预算，未获原非零。 大素数处保真实两列的共同导数因子；其大小尚未得到目标所需上界。不能把整数矩阵的inert剥离再扣到Gaussian矩阵，也不将已有模p shell公式重登为新。


## 第124补篇的已付接口

第124：原q核在S/F4的真实Vélu第八jet给原四色；三个符号在同一属2 Artin盖上读取，connected S[4]精确保旧c(M)，S[4q]同时给完整未平方Weil指数乘积。全48转移由固定3/73表逐项给出，全部2333664态独立核出每条q线反号数8至40；完整配对保所有scalar，正传输余积仍待算。 真全行乘积中仍有正传输Weil读数和原scalar；有限状态逐行的上下界没有提供其无穷p非零，也不能将μq中相乘替代Fq中指数相乘。


## 第125补篇的已付接口

第125：逐原β的F9各向同性测试及真实九点范数避撞，经一个完整固定证人给正密度q上T(O)=1；原D=divT的全交积与C同由h=f_N,Q读取。全部sep/Fr图在同一固定Z归一，先字面消a(q−1)旧项，余仅两真Lang-shift norm、i图和constant leg；尚未识别原固定iP除子。 h(3D+3072b([iP]−[−iP]))尚待计算；T(O)=1已支付，但它不令T(t)为常数。两个目标仍未完成。
