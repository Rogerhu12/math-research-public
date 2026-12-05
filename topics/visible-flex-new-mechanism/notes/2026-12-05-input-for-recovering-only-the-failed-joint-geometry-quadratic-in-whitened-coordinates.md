# 新输入：只恢复47472404134尚无合格解的第二次QP

状态：准备执行的新数值输入；不声称已修好或得到有限物体。实际失败与第一有效物体见0214865b/c4274df1的实返记录。

固定原工件15913660963的完整ZIP SHA-256为8b48b47ba68300c9cb5c532f91c1cb833f73afd3c3c60c0cbf1532636035df2f，只提取normal-linear-subproblem-0-1.npz。该单件在原失败前已写入；本次首次给其单件大小/哈希。旧几何、全部旧PDE/伴随、旧方向与试幅、首成功QP均不重复。

## 数学等价及实际验收

原目标为 $x^THx/2+g^Tx$，$H=LL^T>0$。令$x_0=-H^{-1}g$、$y=L^T(x-x_0)$，目标恰为$|y|^2/2$加常数，约束为$CL^{-T}y\le b-Cx_0$。行归一同时归一该行的物理曲率短缺$\rho$系数，不能改软行单位。phase-I只给$\rho$与原单位对偶候选，其任意巨大原变量绝不用于下一求解初值。

固定所报$\rho$后先从$y=0$解白化投影。必要时解非负对偶$\min_{\lambda\ge0}|A^T\lambda|^2/2+d^T\lambda$；其梯度就是原投影约束的归一松弛。进一步坐标更新保持$y=-A^T\lambda$，活跃行以原矩阵SVD精化，不显式求平方条件数的Schur逆。最后必须回代原$H,g,C,b$，验原单位可行性、硬行、站立与互补，分别门2e−7/2e−6。不允许phase成功状态掩盖原单位违反。

恢复新二次解后保存父系数、scale、实际空间方向和全部线性值。它尚未用于实际有限形变。然后只运行尚未执行过的非线性圆盘参考：$|(x_1,x_2+.6)|\le1$、$x_1\ge0$、目标离$(1,.4)$最近，精确点$(1/\sqrt2,1/\sqrt2-.6)$；保存每次新有限锥master。旧两个线性QP例不再运行。

## 唯一源与执行

白化核418049db/f4dad00e，有限锥交换8933e850/9aa2a91f，全角分离82880520/41044175；入口9440e4fa/957fb2bb。工作流.github/workflows/visible-r939-recover-failed-joint-shape-quadratic-20261205.yml仅公共Actions科学，config computations/recover-the-failed-joint-geometry-quadratic-in-whitened-coordinates-20261205.json固定所有完整blob及ZIP。结果/数组仅工件。修复后的物理主路线接已保存末世界，旧失败不会令本题停止。
