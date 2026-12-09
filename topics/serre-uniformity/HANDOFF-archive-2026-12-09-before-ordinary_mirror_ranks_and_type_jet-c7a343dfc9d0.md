# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-09-before-gauss_bessel_fixed_place_boundary-9f9208e9bafa.md](HANDOFF-archive-2026-12-09-before-gauss_bessel_fixed_place_boundary-9f9208e9bafa.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生22:54恢复，现已接回终端git pull/push；断连期间的小文本与实际pull工作流记录留在归档。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：gauss_bessel_fixed_place_boundary

**2026-12-09-gauss-products-and-bessel-translates-at-the-fixed-cartan-place**（已证明）：[完整证明](notes/2026-12-09-gauss-products-and-bessel-translates-at-the-fixed-cartan-place.md)。原固定B(s)=Kχ(Ds²/4)。Gauss反射经Mellin只给Σ_u Kχ(u)Kχ⁻¹(u/t)=p²δt1的全norm卷积逆；Fp²唯一quadratic ηp∘N在同壳为常数，不能产生真正h加权C。h的central-trivial扩张恰p3(4)存在并为quartic，此时C参数order12；p1(4)根本无此扩张。另逐trace-norm计数重证b(a)=−Kχ(−1/a)/p的Fourier=−ψ(3s^(1/3))，包括square shell及重根。Gu新稿的整circulant可逆使用inverse-norm参数，不给原固定place两项的单位，G12保持原问题。

完整finite-field Cardano分三种discriminant并付重根，所有Gauss字符非平凡且α(−1)=1；Mellin inverse的求和变量不偷换。原β/s到新a精确为−4/(Ds²)，q±1(modp)只给±s，矩阵全秩不误作指定项非零。只采用本稿证明的cubic恒等式，不调用Gu未核全分类；不是G12反例或新增原p覆盖。

本次实际同步：run48414366706/job148760626318 actual git pull --rebase：公2026-12-09T23:35:52Z已读8fd99a2a1375b42f5d207ecea27d380471e33abe，私2026-12-09T23:36:00Z已读d330a7c3e65e9dca0349d4b0b1f31b74d4b055a2；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

唯一127诊断已native推19aa1572752c58803a0e57e39e1886b007f8be34；停止固定阈值细化。随后读height全ordinary-unit saturation稿c09de06d7a8994215958c22df33b85afc0407b04及aux Gaussian ram-prime Artin v2稿942f0b547da4f817c7335296ff57c38f68ed2ded；两个新消费者分别把非零源落实到真实Cl[p] lift和指定ram class/Gaussian digit，不以维数替代非零。
终端补充回执：2026-12-09T23:26:46.853519+00:00 actual git pull --rebase；public 已读33ae4518a3613b5ea51b4c6b2bed070462a3f919；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

## 本次完成：ordinary_unit_saturation

**R2119-local-saturation-of-the-neighboring-units-and-the-type-character-on-all-ordinary-units**（已证明）：[完整证明](results/R2119-local-saturation-of-the-neighboring-units-and-the-type-character-on-all-ordinary-units.md)。在整 $J$、满非分裂正规化像及非二次自身超奇异类型的原曲线上，邻接判别式比的 $W$ 整格恰为 $p^aU_W$，且 $0\le a\le\nu-1$；$\nu=1$ 时饱和。首个真实局部系数非零并精确给出 $\nu-1+(\theta(p^2-1)+p-1)/(p^2-1)$ 的深度。连同全部 $p^{\nu-1}$ 次规范除法后的零读数，证明实际类型字符消去所有普通单位，其虚单位读数因而规范下降到原 $\mathrm{Cl}(F)[p]$ 的实际理想幂生成元。

完整证明核对了非零二项式系数、CM 标记及实际 p 点首项、原邻接整格的 Nakayama 生成、指数三惯性时各邻接判别式的共同 p 赋值、规范局部除法无 μp 歧义；没有使用 Leopoldt，也没有从未饱和几何格的零读数直接跳到全单位。非零普通类群仍不保证非零类型读数，绝对界未付。

本次实际同步：run48414366706/job148760626318 actual git pull --rebase：公2026-12-09T23:35:52Z已读8fd99a2a1375b42f5d207ecea27d380471e33abe，私2026-12-09T23:36:00Z已读d330a7c3e65e9dca0349d4b0b1f31b74d4b055a2；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

23:26 UTC 固定 Cartan 位置的 Gauss/Bessel 边界已由终端推送为 8232fc63d858041a4d09344e8e6c37d004b2a935；随后终端再次离线，本条按根规则8继续小文本提交。本条发布前已由既有工作流完成两仓实际 pull --rebase 并核对三份 README；最新回执见上。

## 本次完成：gaussian_ramified_prime_actual_artin

**R2119-the-gaussian-coordinate-at-an-actual-ramified-prime-is-a-first-exit-artin-value**（已证明）：[完整证明](results/R2119-the-gaussian-coordinate-at-an-actual-ramified-prime-is-a-first-exit-artin-value.md)。同一原曲线、实际 $r\equiv1\bmod4$ 分歧素的 Gaussian Frobenius $a+b\iota$ 在已达 $p^h$ 层满足 $\Phi_h([\mathfrak r])=(b/(ap^h))\bar\iota$；以全部真实浅极构成的宽 p-ray 商中指定素理想类消失，便使 $b$ 再多一重 p。整 $J$ 时这给 $r\ge4p^{2h+2}+1$，且允许任意普通类数。已证有限 $(p,K)$ 域/标记枚举判据；并把原 $r$ 的 ordinary class 关系转成非齐次实际类型读数，在 $r<4p^4+1$ 时迫使自身最初深度恰为一。

逐项核对原 Tate 模与实际 Gaussian 坐标、惯性后 Artin 的真实分歧素、所有浅极保留、有限扩张判别式界及 Hermite 枚举、普通理想幂关系的单位与代表独立性。候选 ray 类是否消失仍需实际计算，未把维数或普通类群非零充作指定类读数，也未声称列出的有限枚举已运行。

本次实际同步：run48414366706/job148760626318 actual git pull --rebase：公2026-12-09T23:35:52Z已读8fd99a2a1375b42f5d207ecea27d380471e33abe，私2026-12-09T23:36:00Z已读d330a7c3e65e9dca0349d4b0b1f31b74d4b055a2；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

23:37 UTC 终端恢复；本条已完成文字先写原生工作区，实际 git pull --rebase、README 检查及 git push 回执由终端补入。普通单位饱和已推 dcd9d7fb2566251695ac8868f47adb93d6b9ac72。
终端补充回执：2026-12-09T23:38:43.824102+00:00 actual git pull --rebase；public 已读aa37dd7c970a36cb1ef25ebd519eea5383dd54bc；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。
