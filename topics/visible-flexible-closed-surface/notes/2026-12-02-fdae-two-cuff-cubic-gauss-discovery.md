# 双非圆柱腰的三次迹与全非线性高斯方程

**已证明（局部必要条件）**。在正则单位角函数 $\theta'(u)>0$、常速圆周同胚 $C'=iR e^{i\theta(u)}$ 的直柱端，以向壳内的材料坐标 $t$ 写实际位置
$$
 X=C+(H+Lt)e_z+t^3A_3+O(t^4).
$$
假设三阶以上足够光滑以微分余项。若 $E,G$ 仅依赖 $t$ 且 $F=0$，则 $A_{3,z}$ 为常数，$A_{3,xy}=\lambda \nu(u)/\theta'(u)$，其中 $\nu=e^{i\theta}$，$\lambda$ 为常数。事实上 $E=L^2+6LA_{3,z}t^2+O(t^3)$，$F=3(A_{3,xy}\cdot C')t^2+O(t^3)$。写 $A_{3,xy}=a\nu$ 后，$G=R^2+2R a\theta' t^3+O(t^4)$。选取 $A_{3,z}=0$ 和上式水平分量能准确消去上述各首项的非轴依赖，但不单独决定后续系数或全度量。

令两个端的三阶差量分别是 $D_i,D_o$，则可将具体物理壳改为 $X+y^3(1-y)^8D_i+y^8(1-y)^3D_o$。将所有后继空间自由量改成 $256 y^4(1-y)^4P_j(2y-1)$ 乘原角谐波，可准确保护两个新三阶迹。直柱两侧 $C^2$ 接缝仍完全匹配。这不是要求处处 $C^3$ 的粘接。

**采用既有的完整自由度量恒等式**（见[角平均Gauss与物理赤道修复](2026-12-02-2f975-structure-gauss-and-physical-equator-repair.md)，不重报为新结论）。对周期光滑物理壳定义 $e=\langle X_y\cdot X_y\rangle,g=\langle X_u\cdot X_u\rangle$，角平均混合项为零。真实世界坐标满足
$$
 e'=2\langle X_y\cdot X_{yy}\rangle,\quad g'=2\langle X_u\cdot X_{yu}\rangle,\quad
 g''=2\langle |X_{yu}|^2-X_{uu}\cdot X_{yy}\rangle.
$$
最后一个式子由角向周期分部积分消去三阶导。内禀 $K_g=-g''/(2eg)+g'^2/(4eg^2)+e'g'/(4e^2g)$，外禀曲率为 $K_X=(A C-B^2)/\det I$，$A,B,C$ 为实际法向与 $X_{yy},X_{yu},X_{uu}$ 的三个内积。因此完整非线性差 $K_X-K_g$ 及对全部XYZ系数的导数只需物理二阶迹。它可与三个真的 Gram 方程联解。完整二阶曲率一致是精确解中的必要条件，在有限阶处并不代替全空间的三个 Gram 方程。

**第一次实际新输入的有限回执。** 非圆外柱用镜像双圆弧、$b_o=.02$。先用原母线和自由两端二阶夹持发现，32、66个系数的独网 Gram 峰 .02950882、.02654648，后者 SHA 8ab59b466bfad1f592ec093a02ad3a756e77d40eb26a642fad72a8480ac957ab，独网有51个正 $K_g$ 圈、14个有方向 II 混号。66系数的正向恢复实际将混号减至3/56，同时 Gram 升至 .04216210，SHA e86359197f13636b5f48c3980bde956b7cb9962f7c96c77502b0b04a4bb17e8a。这是非圆双腰试算，不是R9002原固定度量的进展。

第二种真实母线 $\phi=\pi y^2(3-2y)-4\pi y^2\chi(y/.08)+4\pi(1-y)^2\chi((1-y)/.08)$，$\chi$ 在 $[0,.5]$ 等于1、在 $[1,\infty)$ 等于0，中间是五次零二迹 smoothstep。由端点三次径量取内端 $\lambda=-L\pi/3$、外端 $+L\pi/3$，保留非圆外柱与旧非圆内柱。$L=1.9$ 两个实际层32/66的 JVP 相对核对 $1.93\cdot10^{-9}$、$3.46\cdot10^{-10}$。101×67独网 Gram .02912351→.02605564，$|K_X-K_g|$ .72954→.63762，但正 $K_g$ 混号6/51→8/50，末采样 $|\kappa|=2.93997$，SHA 05a3e2bea14504f4e973554d05c873f88c67fbcd366bac31c60b368326f34394。随后正负高斯曲率冲突恢复把混号减至4/48，同时 Gram 回升 .03595026，系数 8c4fbdcaf425d7a521235a6145f5c669cf24dc7750f517688c8f2bc6336ec0db。另将完整几何换成 $L=2.2$，相同径角未知66，实际28次评价至 74d6d3e3d278f9eff2b9270301e9e4017e4e7c35827264abbd14330fdd39c957。独立 Gram .03228851、$|\kappa|=2.67565$、$2\max |X|$ 采样3.67398，3/48混号。各场用自身角平均度量，不能串成固定 $g$ 收敛，管证另欠。真实204未知加密启动后终端被替换，未读到接受回执，不记完成。复原的新计算以自己的终行和哈希为准。


## 恢复后的完整生产源与新实际66层

四个生产文件均在 [two-cuff](../Astra-visible-flex-fdae9923-20261202/two-cuff/) 目录，相邻导入。曲线源与替换前逐字同hash；新的physical/forms/solve模块以当前给定源码为独立身份。真实随机方向的全通道Jacobian核对为1.52e−9，相同输入的204控制端口实际角速度分别为.7和1.76519711998、两端径向加速度为零。

恢复后的L=2.2、w=.08、外b=.02、66控制冷起点真实8次非线性均方接受，独立101×67网给Gram .0227566700183、Gaussian残差 .5042861454、最大绝对主曲率2.65099025，50条正Kg纬圈中仍有4条采样II符号冲突。系数SHA为 `eb59105b3de722ce799f5436790c9dce22b8ced68b31212ad82bb70132a0314c`。这条实际链不接作丢失的204未知运行的后继，也不是固定g链；目标、均方接受和独网最大误差各自区分。其自己的完整法管与完整Gram仍待。

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python two_cuff_physical.py
python two_cuff_forms.py
python two_cuff_solve.py --steps 8 --output e66.npz
```

| 文件 | SHA-256 |
|---|---|
| two_arc_outer_cuff.py | `c63f151cb052937a33797c216f576e2877c77d79fc21a8a74d19788d315df4cf` |
| two_cuff_physical.py | `51401446abf200dbfe9169f669f4ae6a7a30dad91ddbaed991fc9f1631f7e0d1` |
| two_cuff_forms.py | `fbc08e52f9a1bbb053a6c68ada66b45636fe0a790f30c3ed2ba575cbfb93cf0b` |
| two_cuff_solve.py | `abb1d6c5b27822992392aa1d5cc30a524cc9389449c62c98873f02427d227eb1` |
