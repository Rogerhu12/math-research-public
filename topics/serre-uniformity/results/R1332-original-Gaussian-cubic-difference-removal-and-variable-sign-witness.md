# R1332：变化二挠符号时 Gaussian 三次差的消去、真四次 CM 归约与共同奇偶迹

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

设 \(E/\mathbf Q\) 非 CM，\(p>37\) 异常，仅假设模 \(p\) 正规化子商域 \(K=\mathbf Q(i)\)。二挠符号 \(k\) 允许随 \(E\) 变化。令 \(U=\prod_{q\ge5,v_q(j)>0,\ 3\nmid v_q(j)}q\)。若 \(U=1\)，则 R21 的实际三次差 \(\nu^4\) 平凡，存在有理四次扭
\[
                  E[p]\simeq A_t[p],\qquad A_t:y^2=x^3-tx .
 \tag{GQ.1}
\]
对每个 \(p>37\) 都成立，特别补入 \(p\equiv11\bmod12\)。一般若 \(U\) 支集属于固定有限集 \(S\)，则对充分大 \(p\) 必有 \(U=1\)，仍有 (GQ.1)。进一步，在 \(U=1\) 或 \(p\equiv7\bmod12\) 时，真实二挠域 \(H=\mathbf Q(E[2])\) 的群为 \(S_3\)，\(H/k\) 的三次导子整除 \(2\mathcal O_k\)，且对一个绝对 \(\eta>0\) 有
\[
                       |\operatorname{disc}(k)|\gg p^{\,4+\eta}.  \tag{GQ.2}
\]
此处不要求整 \(j\)，也不固定 \(t\)。R116、R232 的小惯性分支用的是不同的 \(p\) 处三次差；R40 对 \(p\equiv7\bmod12\) 的普通与二射线条件给出另外的显式常数及类群商。

## 1. 任意符号域下的真实三次差

固定 \(A:y^2=x^3-x\)。\(p\) 在 \(K\) 惰性，故 \(p\equiv7,11\bmod12\)。在 [R21 Theorem B](R21-twelfth-power-signature-and-cm-twists.md) 的定向下 \(\lambda=\psi\nu,\ \nu^{12}=\nu^{p+1}=1,\ \nu^{c_\infty}=\nu^{-1}\)。\(\chi=\nu^4\) 为反圆分三次特征。若 \(p\equiv7\bmod12\)，因 \(\gcd(12,p+1)=4\)，\(\chi=1\) 对所有 \(j\) 已由 R21 证明。下面允许 \(p\equiv11\bmod12\)。

对 \(q\ge5,\ q\ne p,\ q\nmid U\)，潜在乘法时模 \(p\) 惯性至多为标量号，潜在好时真实惯性阶 \(e=12/\gcd(12,v_q\Delta_{\min})\) 无三因子；否则 \(v_q(j)>0\) 且非三倍数。\(A\) 在此好，所以 \(\chi\) 未分歧。参见 [R1325 §1](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md)。

现设 \(p\nmid U\)。原 \(E\) 潜在超奇异（R15 §6 的普通惯性排除对全部 \(p\) 有效），以上稳定化指数公式在 \(p\ge5\) 以 \(T_2E\) 或好 Weierstrass 缩放读出，故 \(e\mid4\)。取 R21 §§2–4 的同一稳定化惯性 \(I_L\subset I_p\)，指数 \(e\)。原有限平坦端点证明给 \(\lambda|_{I_L}=\omega_2|_{I_L}\) 或 \(\omega_2^p|_{I_L}\)。先取真正相等的参考 CM 支 \(\psi_0\)；则 \((\lambda/\psi_0)|_{I_p}\) 经过阶 \(e\) 的商，于是 \(\lambda^{12}=\psi_0^{12}\) 在**整个** \(I_p\) 成立。两个参考支的十二次幂在全 \(I_p\) 不同，因为 \(\omega_2^{p-1}\) 的阶是 \(p+1>12\)。因此 R21 的全局同向选择正是 \(\psi_0\)，得 \(\nu|_{I_p}\) 阶整除 \(e\mid4\)，\(\chi|_{I_p}=1\)。这里没有用两支十二次幂在 \(I_L\) 上不同；在 \(p=47,e=4\) 时其未取幂之比在 \(I_L\) 上恰可能阶十二。

二在 Gaussian 域分歧，剩余域 \(\mathbf F_2\)，局部单位无三商；三是未分歧二次位，对数给 \(1+9\mathcal O=(1+3\mathcal O)^3\)。故若 \(U=1\)，\(\chi\) 处处导子整除 \(9\mathcal O_K\)。类数一、单位 \(\mu_4\)、反圆分角色在有理单位上平凡，给 R1328 §1 的阶六商
\[
             (\mathbf Z[i]/9)^\times/\big((\mathbf Z/9)^\times\mu_4\big).
\]
非平凡三次商唯一；\(\pi=1+2i\) 的平方 \(-3+4i\) 在模九的实部、虚部均非零，故不在分母子群。因此若 \(\chi\ne1\)，在范数五的 \((\pi)\) 上取非平凡值。这里测试的是 \(\nu^4\)，没有用到 \(E[2]\) 的符号或置换。

## 2. 五处的全部整数迹及固定支集

取五处算术 Frobenius 提升 \(g\in G_K\)。R2 的分母素数必须满足 \(5\equiv\pm1\bmod p\)，故原 \(E\) 在五潜在好。[R1312 §3](R1312-original-short-Gaussian-norm-place-and-quadratic-two-division-discriminant.md) 在 \(g\) 生成的惯性核商截面上取剩余次数一的好约化域，给同一个 \(g\) 的真整数迹 \(a,\ -4\le a\le4\)。固定 \(A\) 在五好普通，所选 \(\psi(g)\) 由范数五的 Gaussian 数 \(\alpha\) 约化；允许单位及共轭。若 \(\chi(g)\ne1\)，则 \(u=\nu(g)\) 的特征零提升属于 \(\mu_{12}\setminus\mu_4\)。由 \(\nu^{p+1}=1\) 与 CM 共轭，真模 \(p\) 迹要求 \(a\equiv u\alpha+u^{-1}\bar\alpha\bmod\mathfrak p\)。全部可能是 \(\pm1\pm2\sqrt3,\ \pm2\pm\sqrt3\)。对应的非零整数范数 \((a\pm1)^2-12,\ (a\pm2)^2-3\) 的绝对值分别至多十三、三十三，与 \(p>37\) 矛盾。于是 \(U=1\Rightarrow\chi=1\)。

此时同向 \(\nu\) 真取值 \(\mu_4\)。复共轭取逆，可按 R21 §7 延拓为 \(G_{\mathbf Q}\) 的 \(\mu_4\) 值一余循环（在复共轭取一）。Kummer 下降给有理四次扭 \(A_t\)，在 \(G_K\) 上的同向作用等于 \(\lambda\)；两边的复共轭均为范数一标量乘有限域 Frobenius，Hilbert 90 用一个 Cartan 标量共轭对齐，得 (GQ.1)。

若 \(U\) 的素支集在固定 \(S\)，先取 \(p>\max(S\cup\{37\})\)，故 \(p\nmid U\)，§1 的 \(I_p\) 证明仍适用。其余 \(q\in S,\ q\ge5\) 的三次特征最多温和导子一次。于是在固定模 \(9\prod_{q\in S,\ q\ge5}q\) 上只有有限个 \(\chi\)。每个非平凡者因反圆分性给 \(K\) 上循环三次、对 \(\mathbf Q\) 正常，故 Chebotarev 给固定 \(q\ge5\) 在 \(K\) 分裂、\(\chi(\mathfrak q)\ne1\)。对充分大的 \(p>q+1\) 排 Tate，仍有同 \(g\) 的 Hasse 整数迹。若 \(\alpha=m+ni\) 为范数 \(q\) 的 CM Frobenius，则 \(m,n\ne0\)；非四次相位的迹为 \(\pm m\pm n\sqrt3\) 或 \(\pm n\pm m\sqrt3\)。差的二次范数非零、绝对值至多 \(16q\)。故有限名单的所有非平凡 \(\chi\) 都只允许有界 \(p\)。余下有 (GQ.1)。若还有 \(q\mid U\)，它在固定 \(S\) 中，故 \(q\ne p\)。原潜在好惯性 \(e\) 被三整除（\(v_q(j)\) 非三倍数），其三阶部分在 \(E[p]\) 上忠实；而 \(A_t\) 在任何 \(q\ge5\) 由好 \(A\) 经四次扭取得，惯性为二幂。这与 (GQ.1) 矛盾。于是对充分大 \(p\)，实际 \(U=1\)。

## 3. 变化二挠域的全部三轮换素数

现在假设 \(U=1\) 或 \(p\equiv7\bmod12\)。在后一种情形 R1271 已证 \(H\) 为 \(S_3\)、\(H/k\) 三次导子整除二。对前者，在每个奇 \(q\ne p\)，若潜在好，(GQ.1) 给原有限惯性在 \(E[p]\) 上忠实且为二幂，因为 \(A_t\) 由 \(A\) 四次扭、\(A\) 在所有奇处好；忠实性包括 \(q=3\) 的可能野三（有限自同构群阶仅含二、三，与 \(p\) 互素）。若潜在乘法，Tate 模二惯性至多换位。\(q=p\) 的真实 prime-to-\(p\) 有限惯性阶 \(e\mid4\) 已由 §1 证明。因而二挠惯性在每个奇处无三部分。Lemos 排有理二同源，故在三个非零二挠点上传递。若 \(H/\mathbf Q\) 循环三次，则仅可能在二分歧，由 Kronecker–Weber 及 \((\mathbf Z/2^a)^\times\) 为二群而矛盾。故 \(H/\mathbf Q\) 为 \(S_3\)，\(k\) 为非平凡二次域，\(H/k\) 在全部奇处未分歧。在二的任一位三次特征至多温和，导子指数至多一。若 \(k\) 实，三次扩张亦不在无穷位分歧。

任取 \(q\ge5\) 在 \(H\) 未分歧、Frobenius 为三轮换。先排潜在乘法，因其二挠像上三角，不含三轮换。若 \(q=p\)，R1312 §3 在 \(T_2E\) 取保持同一 Frobenius 提升 \(g\) 且剩余次数一的好模型，超奇异 \(\mathbf F_p\) 纤维的整数迹为零，与模二三轮换的奇迹矛盾。故 \(q\ne p\)。两条曲线 \(E,A_t\) 都潜在好。以两个 \(T_2\) 上惯性核的交代替单一核，商中有限惯性及 \(g\) 生成的截面仍给一个共同的剩余次数一好域，其上两真实迹 \(a_E,a_t\) 各有绝对值 \(\le2\sqrt q\)。前者为奇数；后者为偶数，因为 \(A_t\) 总有非零有理二挠点 \((0,0)\)，包括原 \(A_t\) 在 \(q\) 加性坏的情形。由 (GQ.1)，两迹模 \(p\) 相同。因此
\[
                   p\le |a_E-a_t|\le4\sqrt q .                    \tag{GQ.3}
\]
这不需要 \(q\) 在 \(K\) 的任一预定分裂型。

## 4. 原二次判别式

写 \(D=|\operatorname{disc}(k)|\)，\(s\) 为其二次特征，\(\tau=\operatorname{Ind}_{G_k}^{G_{\mathbf Q}}\theta\) 为原 \(S_3\) 的二维标准特征。由 §3 的导子及诱导的导子判别式公式，\(Q(s)=D,\ Q(\tau)=D\,N\mathfrak f(\theta)\le4D\)。取 \(V_+=1\oplus s,V_-=\tau\)：两侧维数二，虚迹在恒等、换位分别为零，仅在三轮换非零；补集在取幂下稳定，故非三轮换处的整 Euler 因子完全相同。

在 [R1325 §§2–3](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) 的 Mellin 平滑证明中，\(V_+\) 的函数为 \(\zeta_k\)，极残数 \(\gg_\epsilon D^{-\epsilon}\) 由正常二次域的 Brauer–Siegel 直接给出。\(L(s,\tau)\) 是非平凡三次反圆分角色的二面体尖点 \(L\)，实二次底域时亦由 Hecke 自守诱导给同一 \(\mathrm{GL}_2/\mathbf Q\) 尖点表示，两无穷型范围固定。取 R1325 已核的 Petrow–Young 对 \(s\) 的 \(1/6\) 指数及 Michel–Venkatesh 对 \(\tau\) 的 \(1/4-\delta\) 指数，令 \(\delta_0=\min(\delta,1/12)>0\)。临界线上两侧均 \(\ll_\epsilon D^{1/4-\delta_0+\epsilon}(1+|\Im z|)^C\)；\(\zeta(z)\) 的竖向代价已含入。删去 \(2,3\) 和 \(H\) 的全部分歧素数，素数乘积 \(\ll D\)。临界线上逆 Euler 因子至多 \(O_\epsilon(D^\epsilon)\)，在一处残数只损 \(D^\epsilon\)，与 R1325 的逐因子估计相同。不需删除 \(E,A_t\) 的变化坏素数，因 (GQ.3) 对每个未分歧三轮换有效。

取固定非负光滑权、支集于 \((0,1)\)，两系数和按 R1325 移线，主项仅正侧，为 \(\gg_\epsilon X D^{-\epsilon}\)，总误差 \(\ll_\epsilon \sqrt X D^{1/4-\delta_0+\epsilon}\)。若没有 \(q\le X\) 的未删三轮换，两和按乘性逐项相等，矛盾。故对任意 \(\epsilon>0\) 有真正 \(q\ll_\epsilon D^{1/2-2\delta_0+\epsilon}\)。与 (GQ.3) 合并，并固定一个充分小的 \(\epsilon\)，即给 (GQ.2)。常数承接二次域残数下界，未给有效数值。对任意增长的 \(U\) 以及全部原 Serre 问题，本文均未给绝对素数界。本文未运行数学程序。
