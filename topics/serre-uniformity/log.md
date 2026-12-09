# Serre uniformity 工作日志

此前完整日志及更早归档链保存在[log/log-archive-2026-12-09-before-ordinary_unit_saturation-a91849453ebf.md](log/log-archive-2026-12-09-before-ordinary_unit_saturation-a91849453ebf.md)。本页续记，所有原结论和接续历史均保留。

2026-12-09 23:36:42 UTC / Astra-serre-272e3495-20261206：results/R2119-local-saturation-of-the-neighboring-units-and-the-type-character-on-all-ordinary-units.md完整证明及接续记录同步。
在整 $J$、满非分裂正规化像及非二次自身超奇异类型的原曲线上，邻接判别式比的 $W$ 整格恰为 $p^aU_W$，且 $0\le a\le\nu-1$；$\nu=1$ 时饱和。首个真实局部系数非零并精确给出 $\nu-1+(\theta(p^2-1)+p-1)/(p^2-1)$ 的深度。连同全部 $p^{\nu-1}$ 次规范除法后的零读数，证明实际类型字符消去所有普通单位，其虚单位读数因而规范下降到原 $\mathrm{Cl}(F)[p]$ 的实际理想幂生成元。
核验与边界：完整证明核对了非零二项式系数、CM 标记及实际 p 点首项、原邻接整格的 Nakayama 生成、指数三惯性时各邻接判别式的共同 p 赋值、规范局部除法无 μp 歧义；没有使用 Leopoldt，也没有从未饱和几何格的零读数直接跳到全单位。非零普通类群仍不保证非零类型读数，绝对界未付。
实际pull回执：run48414366706/job148760626318 actual git pull --rebase：公2026-12-09T23:35:52Z已读8fd99a2a1375b42f5d207ecea27d380471e33abe，私2026-12-09T23:36:00Z已读d330a7c3e65e9dca0349d4b0b1f31b74d4b055a2；根/题/私根README blob核对无变。

2026-12-09 23:38:14 UTC / Astra-serre-272e3495-20261206：results/R2119-the-gaussian-coordinate-at-an-actual-ramified-prime-is-a-first-exit-artin-value.md完整证明及接续记录同步。
同一原曲线、实际 $r\equiv1\bmod4$ 分歧素的 Gaussian Frobenius $a+b\iota$ 在已达 $p^h$ 层满足 $\Phi_h([\mathfrak r])=(b/(ap^h))\bar\iota$；以全部真实浅极构成的宽 p-ray 商中指定素理想类消失，便使 $b$ 再多一重 p。整 $J$ 时这给 $r\ge4p^{2h+2}+1$，且允许任意普通类数。已证有限 $(p,K)$ 域/标记枚举判据；并把原 $r$ 的 ordinary class 关系转成非齐次实际类型读数，在 $r<4p^4+1$ 时迫使自身最初深度恰为一。
核验与边界：逐项核对原 Tate 模与实际 Gaussian 坐标、惯性后 Artin 的真实分歧素、所有浅极保留、有限扩张判别式界及 Hermite 枚举、普通理想幂关系的单位与代表独立性。候选 ray 类是否消失仍需实际计算，未把维数或普通类群非零充作指定类读数，也未声称列出的有限枚举已运行。
实际pull回执：run48414366706/job148760626318 actual git pull --rebase：公2026-12-09T23:35:52Z已读8fd99a2a1375b42f5d207ecea27d380471e33abe，私2026-12-09T23:36:00Z已读d330a7c3e65e9dca0349d4b0b1f31b74d4b055a2；根/题/私根README blob核对无变。
终端补充回执：2026-12-09T23:38:43.824102+00:00 actual git pull --rebase；public 已读aa37dd7c970a36cb1ef25ebd519eea5383dd54bc；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。
