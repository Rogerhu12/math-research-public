# Direct first-Gram fit of the whole world and two material coordinates

Astra-larger-c9e73f4a-20261205. Numerical construction source, not a completed family. The two genuine inputs are original2228 and the actual mobile8 returned by run47430561435/job145382420709/artifact15895300855. The latter has SHA256 e3904827485bd429682c24fb4a08b058b1f08f94e60b128af140ac4bccd5d8bd and still fails thickness (kappa*D11.15719794); its Hamiltonian field is not reused as a metric claim.

## Fixed mathematical object

On one actual C2 world X(t,u), independently fit two C2 coordinates P=(v,theta), the radial function R(v) and a scalar sigma. The rotational reference is A(v)^2 dv^2+R(v)^2 dtheta^2, A=L-sigma*chi'(v), and T is its full pullback by P. The physical meridian length from waist to the true cap rim is L+sigma; the pole is another rho away. True cap coordinates are v=1+(rho-r)/L, theta=u, A=L, R=r, so the entire actual rolled disk has the exact flat target. On the mobile core, physical axial position and the normalized true waist clock fix the hard data. Complete C2 traces are enforced by the basis and the physical source.

If P is a global diffeomorphism, Phi_tau=P^-1 R_tau P leaves T invariant, so the spatial supremum of the relative Gram error of X at phase0 is exactly its supremum at every phase. This is an exact identity for the frozen world, coordinates and reference. To certify a final candidate one can check both matrix inequalities I-(1-epsilon)T>=0 and (1+epsilon)T-I>=0 over the whole physical surface. With positive A,R, these also force a nonzero coordinate Jacobian; the prescribed polar maps and connected sphere then fix the covering degree. Finite stations alone do not prove these inequalities.

The source fits all three entries of I-T, with analytic world/chart/profile derivatives and independent centered differences. After each design step it refits the full coordinates and target; that remains design search. Subsequent fixed-input refinement must freeze the chosen R, sigma, physical cap/waist parameters and time interval, and solve the same problem on finer spaces. The two frozen evaluation grids included here are audits, not by themselves the demanded vanishing-error refinement.

## Convex angular subproblem

For a fixed v and reference, set w=|dv|_I, r=A*w, b=R<dtheta,dv>_I/w and c=R det(dv,dtheta)/(sqrt(det I)*w). The actual-to-target differential has matrix [[r,0],[b,c]]. For l=(1+epsilon)^(-1/2), U=(1-epsilon)^(-1/2), the exact spectral constraints are
b^2/(U^2-r^2)+c^2/U^2<=1 and c>=l*sqrt(1+b^2/(r^2-l^2)), with l<=r<=U.
They are convex in the angle coefficients. The common kernel also supports an affine positive inverse radius; the first-Gram entry initially uses the fixed-radius interface.

The direct eigenvalue expression is independently checked against this matrix. The cutting LP may run out of cuts or fail numerically; a failed solve is not a proved infeasibility statement. Only the stated fixed-row floor is an analytic necessary bound. The actual nonlinear spectral error and independent stations decide what is retained. Prototype2 uses the genuine saved mobile8, not the pre-fit graft.

## Reproduction

Source c9e73f4a_first_gram.py22694B SHA256 b200a5403596bbf03d80b1f47b91f6294c3fc02b8aa283c5dec702d355637250; common c9e73f4a_theta_cone.py4357B Git blob4e4b7b7486231dd79cc0dc6d2697fbe641838620; workflow5248B SHA256252e0113322a35e83330b1f8933c4a24b7747720c4198a1db8271d4fcdc1ec09.

The workflow authenticates the original design26 and2228 archives and, only for the mobile arm, the actual mobile8 ZIP175380B SHA2562fdb99810365c10b757b289174c24b0f1a92623b95c31ca0b537c4a29254e7e4. Push runs each genuine prototype with4 angular modes,12 radial intervals,15 angular stations and18 chart steps; it then relocates6 actual material starts at4 phases and calculates their full phase Jacobians and physical Gram. The optional full entry uses10/28/33 and5 joint world steps. Both source commands are explicit in the tracked workflow. All output is retained in Actions artifacts with hashes.

No ppm whole-family, continuous reach lower bound or final material mesh is claimed. The cap remains available for the separately described genuine inward image marks after the complete geometric obligations are paid.

## Actual first prototype and revised genuine harmonic initialization

The first published commit 98d56ce1a84e016815972e85ad8a20ada8c4ccaf produced run47435695846. The root session read both complete official job logs. Archived job145400152261/artifact15894252037 had fixed-latitude floor .25719979459913755 and angular-cone result .2572282870713828; the actual 6 by 4 material probes gave fixed-target Gram .2145164977580394. Mobile job145400151811/artifact15894339567 had floor .3745785423802188, cone result .37460124890326424 and probe Gram .3442154153796703. The respective invariant-target covariance checks were 8.93e-14 and 4.34e-13; these validate the implemented material composition, not small induced Gram. Their sampled curvature-diameter products remained 9.999392325558258 and 11.157197938177633. The mobile world fails thickness.

Official ZIP digests (not a separate local ZIP rehash) are 6c87ae180248cdbbff6d29eda2cacebcb4faabcb673591786b21f6c9fa513e1c, 6662B, for archived; and 04c0f30b44389a7bdb9c17f944b4036e945fe636223a635b2123ac49d90823cc, 5839B, for mobile. The actual initial-state SHA-256s are 04d7af0dff845cd9953e2d8d8bcf09c7953e377ec001f46030034ad7af266a13 and 6b4c0e51327a22d3ee606f16eb3f058fbcfafc5b31512b4b43d92e1e79d1eca3. The two complete prototype.jsonl hashes are ff2ca8572e7fa843a1bade98ffc368e4c9d1002a5af34b034598056775d8e40b and 51b80d690b5c66e3c7885afc06275ab77730686d25fbce9fedf88878b9f4287c.

The revised solver therefore restores a genuine pole-normalized harmonic field instead of continuing the poor latitude initialization. A fixed cubic/Fourier guide fits both conjugate derivatives, regrades the harmonic latitude by its actual conformal meridian integral, and keeps the guide itself unchanged during world optimization. The reference now has independent full radial A(v) and inverse radius 1/R(v). Its two radial initializers are Chebyshev fits on the actual induced tensor. The angular and inverse-radius step still uses the exact two cone inequalities.

For the archived waist, the necessary reflection jets are v=0, v_tt=0 and theta_t=0; v_t and theta(0,u) are free. Sine parity keeps all four cardinal material points fixed and their quarter-phase exchange. The true polar collar still has literal angle and exact flat target. A genuine mobile cylinder retains its stronger hard core traces. The guide's endpoint Taylor corrections are explicit C2 compactly supported functions; no nonzero trace is silently clipped away.

A small local M16/2 initialization gave peak .00755316 before the angular/reciprocal step, then .00668408, with latitude floor .00549311. These are exploratory values, not the new public M32/3 result. The formal push uses only the actual original2228 world, M32/3 guide, six angular correction modes, twenty radial intervals and 35 angular stations, followed by two frozen evaluation grids, actual material phases and full geometric diagnostics. Subsequent joint shape steps can restore both guide.json and first0.json by their exact returned hashes rather than solving a different warm guide.

Updated source c9e73f4a_first_gram.py is 28781B, SHA256 2739da2857fa20b5bb26126f273f3d3eb3459d2dbeb30f394526a2176be55faf; new c9e73f4a_harmonic_guide.py is 6729B, SHA256 ea5a173be64986d2850d3436d3c8168af7a2d44bdfbd542476c211fb746e1cea; the unchanged 4357B shared cone is SHA256 78e2d486979eda998074e8768fb78bd15b6ed5cd1ce6e454ef1422f06e2a2fd1. Workflow7023B is SHA256 ecd5ee9186b15a62cf0a214950812e41c6d7811cfb24edf580298b248be9d98f. The new actual public result is pending; two frozen evaluation grids remain distinct from the final required fixed-input solver refinement.

## Actual M32/3 harmonic prototype

Commit f80dc60b8798b9a648e41052b769aef2e06512a0 completed run47441876220, job145421407058, artifact15896947387. The root session read its entire official job log, every scientific row and the file hashes. The official950304B ZIP digest is ae768af35b1b3dde567f1dff5f242323b971d8bc1b39a41b8d6a3fee08b9d18d; a separate local ZIP rehash is not claimed here.

The actual harmonic guide has64 angular modes and731 radial stations, linear weak residual7.127129188403318e-14, and harmonic meridian length1.8269896720802523. That small linear residual is not the induced metric error. Actual initial direct Gram .00722600 reduced to .0061674338352624225 after coordinate/radial fitting and the final cone step; the fixed-latitude floor was .0061658878211627854. The world was unchanged.

Two genuinely frozen evaluation grids,229 by42 and381 by56, returned peaks **.008665421400967493** and **.007785537778037665**. The actual6 by4 material-phase probes returned fixed-target Gram **.007700820383532738**, against-initial-world .007162657788771541, and target covariance discrepancy9.989456813699796e-13. Waist target error was .005355619263489944, while the true cap rim remained2.21e-15. Thus this is a much stronger starting chart than the first .257 prototype, but neither the required tolerance nor fixed-input refinement has been achieved. The off-grid peaks must enter subsequent design constraints.

The actual archived world remained at Dsample2.5662888974885223, marker.5184047047149818, sampled/adaptive curvature-diameter9.999392325558258 and finite normal radius ratio upper.10026546353317259. Full geometry is treated by the separate interval proof, not inferred from these finite probes.

The complete prototype.jsonl SHA256 is268116b05eae1a9ad18281ceafa707ec18f8fe15cfb356a988fee646eca8797a; prototype/guide.json is72206cc453efa3319af6d50e36f9c0928f3ea53037768d6f85e72cf5ac680d3d; prototype/first0.json is4d9d84e76180b7d76ae41cf17c37ac7e5bcc7321b6740d8ad3c841eeb080c4fd. These exact files, including the saved reference metric and731-station guide, are the continuation input. Extra real shape directions and newly detected spatial maxima may be added without calling this a solved fixed-g family.



## Actual saved M32 continuation with physical corner release

The new entry consumes the actual `guide.json` and `first0.json` from run 47441876220/job145421407058/artifact15896947387, whose full ZIP and member SHA-256s are recorded above and independently checked by the workflow. It verifies the complete physical parent and every chart option. No new cold guide replaces that state.

| Complete source | Bytes | SHA-256 |
|---|---:|---|
| computations/c9e73f4a_knot_release.py | 4676 | `8077d75e59601c66ce099a90192c16f6eb62311c1231e91677f0f9972e888660` |
| computations/c9e73f4a_knot_joint.py | 9891 | `da85a47d8d0893c65b7e2501f46a56db95966bc2b2a6512a49919ee782984dc3` |
| .github/workflows/visible-larger-c9e73f4a-knot-joint.yml | 4359 | `f930dd23e73added2f8605b309732891791622a6176cd78b1b90d8f6c576443a` |

The three compact C² radial directions use centers (1/35,22/35,3/35), h=.0009 and outer-width ratios (4,16,6). Their angular coefficients come from the actual donor's third-derivative jump projected on its sectional normal. A fourth optional direction cancels the donor's normal meridional second derivative at the mirror waist using a t²/2 times (1−t²/.006²)³ compact factor. It preserves the waist position and first jet and does not divide by the circumferential principal curvature. The original 240 world columns remain available.

Local actual checks of these exact sources restored the old training value .0061674338352624225 and found the frozen parent's larger .008874746214726649 peak at native (t,u)=(.4202380952380953,.32807771382425055), among 1965×253=497145 points. All 731 guide stations, both former off-grid rules, their interior points, the .0035 correction layers and every physical knot enter this survey; 2202 actual witness points are then carried into the world solve. The three unit corner coefficients leave that full sampled peak unchanged and reduce sampled/adaptively searched κD from9.99939232556 to9.99024130487; the finite normal-radius ratio is .10026546353, which remains an upper diagnostic, not a reach lower bound. The optional unit waist column gave |K|≤4.84e−15 with zero changes to the actual waist positions and first jets in the floating evaluator.

The source resumes five real world/coordinate steps. Each candidate is checked on the full survey, and the final physical world, metric coefficients and guide are frozen before the second shifted survey and genuine phase checks. It records actual rejected and accepted steps and each complete state. Its merit may accept an intermediate world above the thickness wall; no final geometry or metric certificate is inferred from the good starting geometry. These local checks are implementation evidence; the new public numerical return is still pending. In particular, neither two frozen evaluation grids nor a change of physical target is the required solver refinement.

For eventual rigorous certification, interpret the stored binary64 guide stations and values as exact rational input to the unique C² not-a-knot interpolant, and take every endpoint correction from that same real interpolant. The mirror bases are exactly B₀+B₁ and B₁+(1+h₂/h₁)B₂. Separate floating power pieces or endpoint residuals near machine zero do not themselves prove C² gluing. Certify the same resulting map's whole-annulus Jacobian and both relative Loewner bounds; the true polar disks use their exact native rotation. A truly frozen target includes the complete A(v), R(v), rW, L and rho: freezing only the correction vector while changing rW with the world still changes g.

## 真实五步预算返回：只接受一步，2026-12-05

正式[run47448836317](https://github.com/Rogerhu12/math-research-public/actions/runs/47448836317)/job145445111152，输入提交ea835e341ad680d87b9f8d86eccff00b7646c3e0，completed/success。根已实读全部实际科学行及完整成员清单。Python3.12.16、numpy2.3.5、scipy1.18.1、osqp1.1.3；实际topic199991910B。

起点497145点峰.008874746214726649。第1步alpha=.25接受；第2步retry0/1/2均未接受并停在真实joint1，没有做完5个接受步。末1965×253峰.007430103814887197，独立2017×253峰.0074318543403947，另两偏网峰.007315470007058632/.006832857236986743；24真实物理相位同g峰.007219268286025649，协变误差9.4692e−13。腰逆Gram仍.005530553233305729，真帽2.21e−15。该加密只检查同一保存函数，**不是固定输入求解器精化成功**。

实际joint1的D_sample=2.568397595729543，材料下界.5175425245936098，商样比.20150405274250538，数值κD=9.987071447249187；28218679有序近对、45162留点的有限法弦上界/D=.10022402007327677。四新增物理系数[.7415828324048106,1.1263954267230551,1.325,.0015235288044135493]。D_sample非整个D的上界，有限法弦/κ不能替代新世界全时reach证；R1311只给原2228，不能直接转移。继续从此实际保存末态做完整形状/坐标锥步、真腰匹配及严格固定g的嵌套续解。

工件15900298637，29049B，官方ZIP SHA256 `2fabbb5c15a44de2e6521b7349fd756c624604733b1678a0a06d5837f7680b6f`。完整输出成员SHA256：

|成员（out内）|SHA256|
|---|---|
|joint/joint0.json|0c0f3ac64bee5494ce67a1cef9e0641d759d6c6330eebfe92a5e957994e21f71|
|joint/jointrelease.json|4d26ddc1cef3c6832cc7e86f8842f815ce7d1b6accc837baccafa8569bc35daf|
|joint/joint1.json|98554f3d337a25a083d977e2698f9133da90b3a262a6786fb95d191d0641f1ae|
|joint.jsonl|6b7414800d2f6ba296a9b0370ae680bc1e1132f4adec8349ddd4eda91c885f26|
|inputs.json|1bbfea846d7eba16b67d3a1dde5e7c5c05ce602a258dccf0f212e6b6b7956148|

没有将weak残差、线性模型或有限几何读数写成完成条件。

## 已证明：真实joint1首参考的固定输入厚度障碍

这是[R1305](../results/R1305-the-frozen-wide-metric-and-its-retained-geodesic-waist-exclude-tenth-diameter-reach.md)在新实际输入上的实例，不重新登记该通用引理。归档joint1（19470B，SHA98554f3d337a25a083d977e2698f9133da90b3a262a6786fb95d191d0641f1ae）及其原ZIP均已再次核验；以下数均取该实存对象，不从线性预测取值。

令腰弧长半径为$R_0$，参考为$g=A(v)^2dv^2+R(v)^2dθ^2$，$h=1/R$。该首参考在腰有$A(0)=L$、$h'(0)=0$，唯一非零二阶贡献是首倒径系数$c_0$，故$h''(0)=6c_0/(h_1h_2)$、$K_0=R_0h''(0)/L^2$。实际精确二进有理数为：

|量|精确值|
|---|---|
|$c_0$|−6894880715380425/9223372036854775808|
|$L$|1010420198189117/562949953421312|
|$h_1$|1372525600722437/144115188075855872|
|$h_2$|$2h_1$|
|固定帽轴点$p$|36839412720369/35184372088832|
|实际z238|−8962560974940365/18446744073709551616|
|实际z239|−1649005873851497/4611686018427387904|

两cardinal系数绝对值和为15558584470346353/18446744073709551616，严格小于1/500。原2228转自由cardinal时精确追加(0,0)，其余差频基在四轴为零；新增结点/腰加速度列的腰位置也为零。R1311已证原轴半长$a>1.11260911,b>.59420440$，所以实际两半轴至少为.998倍。闭曲线周长至少为四轴点弦长之和，结合$π<22/7$，真积分定义的半径满足

$$R_0^2>\frac{49}{121}(.998)^2(1.11260911^2+.59420440^2)>\frac{16}{25}.$$

这一步不用浮点弧长求积。若把程序返回的半径直接冻结为精确二进常数，其$R_0^2>16/25$也直接成立。

任何实现此同一参考、保镜腰和固定两帽的C²嵌入，其腰是长$2πR_0$的简单闭平面曲线，镜面对称使它成为主曲率线。因$K_0\ne0$，平面曲率不为零，转角定理给某点$|κ_Γ|\le1/R_0$；Gauss方程遂给$\max|κ_i|\ge|K_0|R_0$。同时整直径$D\ge2p$。所有量用宽严格有理界即得

$$D\max|κ_i|\ge 2p\,|h''(0)|R_0^2/L^2>
\frac{2(1.047)(24.72)(16/25)}{1.795^2}
=\frac{165643776}{16110125}>10.2819>10.$$

这与reach≥.1D的必要曲率界矛盾。它排除的是该固定参考在此镜腰/真帽类中的精确厚解；有限网格Gram下降本身并未被说成不可能。因README第5条要求接近固定输入的精确解，原拟直接冻结joint1参考的嵌套续解不再启动。已经实测通过的嵌套六jet/参考一致性只保为实现诊断，不能抵消此障碍。后继改为原真实Γ的精确正宽柱带、真平参考带和可变完整肩。

最小有理预算复放：

```python
from fractions import Fraction as Q
c=Q(-6894880715380425,9223372036854775808)
L=Q(1010420198189117,562949953421312)
h=Q(1372525600722437,144115188075855872)
z=Q(15558584470346353,18446744073709551616)
assert z<Q(1,500) and L<Q(1795,1000)
assert 6*abs(c)/(2*h*h)>Q(2472,100)
r2=Q(49,121)*Q(499,500)**2*(Q(111260911,10**8)**2+Q(59420440,10**8)**2)
assert r2>Q(16,25)
assert 2*Q(1047,1000)*Q(2472,100)*Q(16,25)/Q(1795,1000)**2>10
```
