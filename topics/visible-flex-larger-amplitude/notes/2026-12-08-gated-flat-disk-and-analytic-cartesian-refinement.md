# 固定宽度平握门、完整固定度量及实际 Cartesian 微分

Astra-larger-6b811939-20261207，2026-12-08（Asia/Taipei）。这是一个完整可重生的小环输入和三阶实际返回；**整个宏观闭体仍未完成，小环也尚未通过原约 $10^{-11}$ 验收阈值**。它和[前一普通正盘／单轴核](2026-12-08-single-roll-physical-collar-and-endpoint-moment.md)是不同输入，不能把前一普通正帽的高阶证书移给这里的近脐正帽。

## 1. 独立输入与整个度量

依赖闭包为本题公开的 computations/flat_core_6b811939/、south_6b811939/ 和 reverse_6b811939/。此前十一源完整固定恢复点为 fdbbca920f76d3e16dbfc17374e3f91923acdfcf；本次只在原 bridge 加可选行生成器，在原 split-world 加门函数分派，未复制另一套求解器。原无门参数的计算不经过新分派。

原 it2 整个径向度量的字面为
\[
R=1.1602048017001125,\quad p=-.5272256742211793,\quad K=.19013924404163388,
\]
七 Bernstein 权重
\[
(1.336719679932487,1.5955390821368434,2.0852540485768185,
1.8035940837917204,.8649277458647509,.34749915383046737,.2299757553036723).
\]
它们通过 four_roll_receiver.oldPolar 的完整 Bernstein 积分定义全部半径、斜率和曲率，不是只给三条端值。外盘用 n-chart，指定高模
\[
n_4=.3875714094438504,\ n_6=-.16582630050327474,\ n_8=.09134534641605724,\quad
n_{10}=-.0426991338132219,\ n_{12}=.023973188957832802,\ n_{14}=-.0011820270782868293,
\]
其余指定高模为零，首模由真正极点脐条件求出。完整正盘源 four_roll_positive_port 与 south_pole_port 同时给出全部输出 m、均值及实际标架；没有把它们当可独立指定的自由迹。

固定 $\rho=.06$、外口 $.24$、宽度 $S=.18$，$t=(r-\rho)/S$。令 $a=.045,b=.31$，在 $a<t<b$ 取
\[
v=(t-a)/(b-a),\qquad
\gamma(t)=\bigl(1+\exp[1/v-1/(1-v)]\bigr)^{-1}.
\]
在 $t\le a$ 取零，在 $t\ge b$ 取一，全部端阶相合。核心是旧源中 degree 4、cut $.12$ 的非负单轴 Cartesian roll，核心五个曲率系数为未知；不是原强双轴输入。圆盘 $r\le.0681$ 的内在度量严格为 $dr^2+r^2dq^2$。核心只有 $|x|\le.0072$ 的条带保证实际平面，不能把整个欧氏圆盘说成平面。

旧高度为 $z_{\rm old}$、真正可展核心高度为 $z_{\rm core}$，新高度及六个二阶 jet 是
\[
z=z_{\rm core}+\gamma(t)(z_{\rm old}-z_{\rm core}).
\]
源码按全部乘积法则转换，包含 $\gamma'$、$\gamma''$ 项。实际 Cartesian 两端补偿采用
\[
\chi(t)=\gamma(t)t^4(35-84t+70t^2-20t^3).
\]
故没有只补高度而遗漏平面坐标的两端导数。

完整目标 $E_\star(r)$ **由首次 design 字且仅由该字**定义。对其高度 $z$，令
\[
k=z_r,\quad p_q=z_q/r,\quad d=1-p_q^2,\quad B=d+kz_{qq}/r.
\]
以固定 $Q_\star=160$ 首象限中点求积解唯一大于 $\max k^2/d$ 的根
\[
\frac1{Q_\star}\sum_{i=0}^{Q_\star-1}
 \frac{B(q_i)}{d(q_i)\sqrt{E\,d(q_i)-k(q_i)^2}}=1,\qquad
q_i=(i+\tfrac12)\frac{\pi}{2Q_\star}.
\]
记此根为 $\mathcal E[z](r)$。整目标在门内定义为
\[
E_\star=\mathcal E[z]+(1-\chi)(1-\mathcal E[z_{\rm core}])
+\chi\{p_{\rm it2}(r)^{-2}-\mathcal E[z_{\rm cap}]\}.
\]
在 $t\le a$ 源码直接返回一；在外端接原 it2 的整个 g。根是本次数值输入的一部分，不是把离散求积当成连续等距定理。固定输入的后续精化不改变 $Q_\star$、design 字、门宽、外口、全部度量和物理参数。正盘分辨率以及连接的外在未知改变；较新高度的自由周期度量 $\mathcal E[z_{\rm new}]$ 只作诊断，不替换 $E_\star$。

design 与后继的完整确定性程序、初值、阻尼、接受准则均在源码，生成参数无需下载旧 JSON。实际 Node 版本为 v24.22.3。design 取帽 J9/nr20、径向阶5/角阶6、24×24点、38步，首高度零、五 roll 初值均 .0001；局部/物理权重 .02/1400、峰权标度 $9\,10^{-7}$，曲率罚阈2.87/权.04，实际执行至38步。fixed-8 用帽J11/nr23、连接8/8、26×25点、最多40步，实际19步无进一步接受；局部/物理权重 .008/2200、峰权 $2\,10^{-7}$。fixed-11 从该 fixed-8 字出发，用帽J13/nr26、连接11/11、32×30点、最多42步，实际26步停止接受。两次都保同一个完整 $E_\star$。

## 2. 从零重生及固定输入继续

在完整 computations 的 flat_core_6b811939 目录运行；输出目录须为空或明确为本次临时输出：

~~~bash
node four_roll_gated_cold.js design /tmp/larger-gated-near near
node four_roll_gated_cold.js fixed /tmp/larger-gated-near 8
node four_roll_gated_resume.js \
  /tmp/larger-gated-near/target.json /tmp/larger-gated-near/fixed-8.json \
  /tmp/larger-gated-near/fixed-11.json
node four_roll_split_world.js \
  /tmp/larger-gated-near/fixed-8.json /tmp/larger-gated-near/target.json \
  112 48 .00004
node four_roll_analytic_world.js \
  /tmp/larger-gated-near/fixed-11.json /tmp/larger-gated-near/target.json 128 72
~~~

resume 可接显式阶段数组；没有数组时就是上述11阶实际阶段。它始终从原 target 重建 $E_\star$，不会从 warm 字更新 g。正常方程权重与输出过程不改变材料参数。最初11阶 stdout 用 Node 对象排版，新公开的 resume 逐行输出 JSON；科学字段和算法不因此变化，下面保留原实际回执身份。

## 3. 实际物面的独立微分

有独立的五点径向差分读器；新增 four_roll_analytic_world.js 直接微分同一实际 Cartesian period-development，避免径向差分舍入。它不把局部 Darboux 残差直接报成物面 Gram。

令 $u=z_{qq}/r$、$b=(z_{rq}-p_q)/r$、$D=Ed-k^2$。连续周期的径向微分给
\[
T=E_r/2=
\frac{\int D^{-3/2}\{(k+Eu)z_{rr}-E\,r\,b^2\}\,dq}
     {\int D^{-3/2}B\,dq}.
\]
读器对同一分断点 Gauss 规则使用此公式；不是用 $E_\star'$ 冒充新高度周期的导数。令
\[
\psi_q=\frac{B}{d\sqrt D},\qquad
V_q=D^{-3/2}\{(k+Eu)z_{rr}-E\,r\,b^2-TB\},\qquad \psi(0)=V(0)=0.
\]
置 $C=r\sqrt d$、$A=\sqrt{D/d}$、$B_0=-kp_q/\sqrt d$。首象限实际图为
\[
X(q)=\int_q^{\pi/2} C\sin\psi\,d\theta,\qquad
Y(q)=\int_0^q C\cos\psi\,d\theta,\qquad Z=z.
\]
把平面正交标架的径向连接恒等式积分，得
\[
L_x(q)=\int_q^{\pi/2}CV\cos\psi\,d\theta,\quad
L_y(q)=-\int_0^qCV\sin\psi\,d\theta,
\]
\[
F_r=(A\cos\psi-B_0\sin\psi+L_x,\;
 A\sin\psi+B_0\cos\psi+L_y,\;k),\qquad
F_q=(-C\sin\psi,C\cos\psi,z_q).
\]
$L$ 是实际图的非局部径向误差；不能删除它后声称等距。读器把核心和正帽真实 Cartesian 差值分别以 $1-\chi,\chi$ 加回，同时在 $F_r$ 加 $\chi_r(\Delta_{\rm cap}-\Delta_{\rm core})$，在 $F_q$ 加两份真正角导数差。最终 Gram 对冻结的 $E_\star\,dr^2+r^2dq^2$ 计算。

每一固定径圈都在全部 roll 断点分段，段内8点 Gauss，节点内原函数用7次 Lagrange 原函数矩阵；D2给整个角域。分段避免旧均匀角网漏过狭窄 roll 过渡。径向审计含两端，仍是有限网，不自动控制未采样间隙。实际核对过旧普通输入最坏半径 $.066665625$：Q160、五点步长 $.00006$、四个不同行角上，解析 $F_r$ 与独立实际 XYZ 五点差分最大差 $4.89164264649844\,10^{-13}$；此核对验证微分实现，不是全域误差证。

## 4. 完整实际返回与失败范围

| 阶段 | 完整目标 | 实际读法 | 最大相对 Gram |
|---|---|---|---|
| design | 尚在设计，末字随后冻结 | 优化器非局部 held 网 | $6.436751135004582\,10^{-11}$ |
| fixed-8 | 同一 $E_\star$ | 独立分断点实际 XYZ，Q112/N48，五点步长 .00004 | $9.139835755310002\,10^{-11}$ |
| fixed-11 | 同一 $E_\star$ | 独立实际 Cartesian 解析微分，Q128/N72 | $4.704581169079347\,10^{-11}$ |

fixed-8 最大点 $(r,q)=(.2263875,0)$，归一三个分量 $(9.139822232384631\,10^{-11},-1.1064165457524077\,10^{-13},8.737455203799982\,10^{-13})$；实际差分曲率采样最大2.1990593621900603，Cartesian补偿最大 $1.4746522518955138\,10^{-13}$，新高度自由周期与目标最大差 $5.7975846345925675\,10^{-12}$。这些是有限审计，未证明全点曲率界。

fixed-11 最坏点 $(.235,\pi/2)$，分量 $(-4.704581169079347\,10^{-11},7.304152516335179\,10^{-25},-7.8026474170656\,10^{-13})$；三个全采样分量峰为 $(4.704581169079347\,10^{-11},4.4779717619517654\,10^{-12},8.612000002017339\,10^{-13})$。角周期差 $3.552713678800501\,10^{-15}$、连接周期差 $3.2130172262350327\,10^{-16}$、最小归一 Gram 行列式 .9999999999521739、最大补偿 $1.0086376178719547\,10^{-13}$、自由周期与目标差 $3.7703173916270316\,10^{-13}$。优化器局部 Gauss 峰仍 $1.551711422440572\,10^{-8}$；形式形算子峰2.1996114237924047不是本解析读器的全物面曲率认证。

最初 fixed-11 的 Q160/N72 五点物面审计被137终止，输出零字节，**没有返回**；随后上述解析审计真实完成。下一14/14阶、39×36、帽15/30、38步首次计算被137终止；改低堆192MB、35×32、30步第二次也被137终止，均未产出新末字。这两次不算科学失败或已跑完的加密预算，继续拆分计算。14阶参数与已完成11阶不能混报。

本输入也不因数值小而自动满足精确端点相容。若门外非圆项与可展核心在指数平端有不同主阶，有限误差可以很小而固定内禀缺陷仍在。须检验全部端阶/遗漏角尾，或选另一个完整度量并重新冻结；不得靠继续减小 roll、缩门、改 $E_\star$ 或把低于1ppm当成原容差验收。当前只说明一个固定输入有实际 $9.14\to4.70$ 的 $10^{-11}$ 级下降。尚未支付完整近脐外帽精化、与强北的全口/单姿焊接、宏观材料商、像变轨迹及全时法管。

## 5. 原始回执身份与源闭包

生成数组和日志保留在运行临时区，不写Git。完整生成链无需依赖临时区；SHA辨识本次实际完成的字，不补写缺失的未来返回。

| 实际文件 | 字节 | SHA-256 |
|---|---:|---|
| target.json | 1375 | 225ce65a4e7cc45a632db3e9eea0074153e4f9e5e6ae6595588a5f460d7b2377 |
| fixed-8.json | 2268 | 84e72e1c765798d9be1a4438fe900e8d9fd49b9089c688fb3addd97fe37e6db6 |
| fixed-11.json | 3601 | 50c846f8994fabbf19194e7b0ac7b7f00adf57aef8871769c56cdb6fcb8f75e7 |
| fixed-8-world112.json | 370 | 40f46e11f2efddcd116fdb1705d161aa36ec9a3a5cc15c5ce49cb124fd819dea |
| fixed-11-analytic128.json | 526 | 15b9334938c8b28d73cd5b9ce82b9eafa98cef2b9c0d198c141a641b33cfc89a |
| 原11阶 stdout | 873 | b1f33b266b374299b838d9f37e1a42d8901961e1746c9e0d3e31a79151702cad |

本次新增／修改的纯源：

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| four_roll_flat_gate.js | 501 | daad45bb6f2cf96257d4cc312cf18313bf8455f09a719f89e0122d7f8109f2ae |
| four_roll_gated.js | 2642 | 39ed3430f2f4c8a03266c39b74d3aa4189e7da085798fa6be5cc3509baac590f |
| four_roll_gated_cold.js | 2007 | 63591405d57b0b9338fbba5efffda26f49d7c38a05c700516747727e3607760d |
| four_roll_gated_resume.js | 1503 | 8f8cb2d33fc382df44dfa0981c73f9ca2686737316cbfc6310fb0e65d38377b0 |
| four_roll_analytic_world.js | 6810 | e5723954c31e0a1f799528ebfef6b7aa656ee9b07d6481dd717ef85b410a1f0b |
| four_roll_bridge.js | 10421 | 91e31cc4d04df08761b43a227967bdd63440ad51619f667926575fe317ee59d9 |
| four_roll_split_world.js | 6675 | 157b85a940a0d539ca59468c3ade2b7b1e71b465e4a90e292327dede495809f9 |



## 6. 14阶完整返回：释放稠密求解状态后继续同一输入

上文两次137后，单独J15/nr30正帽真实求解返回，末RSS约218MB。新cap-word程序只保存该实际y字，再按原Lobatto基点、相同背景和相同重心插值式重建coeff，去掉求值不需要的Newton矩阵及response闭包。9/20和15/30各在全部65径点逐分量与原求帽coeff比较，浮点差严格零；代数表达式也相同。生成字可从零重算，不把数组提交Git。

完整冷命令接§2已经完成的11阶，cap与连接分进程：

~~~bash
node --expose-gc --max-old-space-size=160 four_roll_cap_word.js near 9 20 /tmp/larger-gated-near/cap-9-20.json
node --expose-gc --max-old-space-size=160 four_roll_cap_word.js near 15 30 /tmp/larger-gated-near/cap-15-30.json
node --expose-gc --max-old-space-size=160 four_roll_gated_stage.js /tmp/larger-gated-near/target.json /tmp/larger-gated-near/fixed-11.json /tmp/larger-gated-near /tmp/larger-gated-near/fixed-14.json '[{"m":14,"j":14,"nr":39,"nq":36,"steps":38,"capJ":15,"capNr":30,"localWeight":0.004,"worldWeight":3000,"peakScale":8e-8}]'
~~~

目标E★仍严格取原target。14阶实际至25步无进一步接受而停止，优化器独立G由4.550071489308972e−11至4.241747580237882e−11；随后真正Cartesian解析微分Q160/N96给 **4.5907833090552685e−11**，位置(r,q)=(.234375,π/2)。三个分量峰为(4.5907833090552685e−11,4.271335063033511e−12,1.0001999228848035e−12)，最大补偿1.1740608485411124e−13，角/连接闭合4.66294e−15/4.86126e−16，最小归一行列式.9999999999531848，自由周期与原目标差3.8702374638432957e−13。实际roll为(0,0,0,5.7355781315918966e−9,9.15048385534537e−9)。

因此本输入三阶物面G为9.14e−11→4.70e−11→4.59e−11，未达原阈值，下降已明显放缓。优化器的局部Gauss独立峰仍1.4087883213587698e−8，不能把小G外推为精确可积。另完整同g近脐正帽J15/nr30在Q96、1800径步的真实Cartesian审计给G9.548686788719746e−9、C1.495540374401985、角框差4.671994346949759e−9，尚未到原精度。这里的正帽是近脐chart=0，不是原普通正盘。

轻量字的实际审计调用完整如下，保持相同求值程序：

~~~javascript
const fs=require('fs'),C=require('./four_roll_cap_word'),F=require('./four_roll_gated'),I=require('./four_roll_receiver'),A=require('./four_roll_analytic_world');
const read=p=>JSON.parse(fs.readFileSync(p)),dir='/tmp/larger-gated-near';
const v=read(dir+'/target.json'),w=read(dir+'/fixed-14.json'),ref=C.restore(read(dir+'/cap-9-20.json')),cap=C.restore(read(dir+'/cap-15-30.json'));
const inp={...I.INPUT,a:v.p.cut,span:v.p.span,kx:0,ky:0},E=F.canonical(ref,inp,v.x,v.m,v.j,v.p,160);
console.log(JSON.stringify(A.audit(cap,inp,w,E,160,96)));
console.log(JSON.stringify(require('./four_roll_cap_audit').audit(cap,96,1800)));
~~~

实际末14字5393B/SHA256 eb3fcc631c134084b8a483b3bd1e1d95860593582ee451c438c1fbd791e72172；stage stdout1081B/cde49d890c90f9b2fd02edc83d5ebd821a6825f82cde8da9f13403cef35f3ad2；实际环审544B/66fae12033eea3d0fc72c9098bb605c1d4577f96ff8e14a681ecbafd38bccadb；全帽审282B/cf60e456069fdda1ae019a3ad554f153426f05392e10d03c834879083fbfcb0a。全帽原JSON的N=1800是审计径步，帽配点为nr30；原定义与这里的命令一致。临时cap字13398B/32534B分别为9/20和15/30独立求帽输出。

新增纯源：

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| four_roll_cap_word.js | 2376 | be53bf07641155852ce34d1edffc60fdd619a095fff8fa1369621bcca44b01dd |
| four_roll_gated_stage.js | 1548 | c7f903240bcc49c1e3eb9c91ed303186c8010b8f4a2ef1ffb5963bbcc5b1cec2 |
