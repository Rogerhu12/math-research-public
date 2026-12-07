# Source increment and recovered publication receipts, 2026-12-07

## Literature increment

At 21:50–21:51 UTC the root checked the latest search results from arXiv, published sources, Hexagon, Zenodo, the relevant public author GitHub repositories and openai/math. This supplements the earlier full opening audit; it does not claim an exhaustive nonexistence theorem.

- [Chang–Xiao, arXiv:2611.38422](https://arxiv.org/abs/2611.38422) remains the previously recorded finite inert-prime computation for a different CM curve; it does not settle either requested infinite-prime assertion.
- [Hexagon 2612.00633v1](https://hexagonmath.org/): the new entry about marked cubic twists and pairs of three-primary groups concerns varying curves and the fixed prime 3. Only the displayed abstract was checked in this increment. It is not used as a theorem and its external preprint dependencies are not assumed.
- [openai/math](https://github.com/openai/math), including its overview and repository qualification of research status, gives no newly verified result for the two original rank-two curves in this check. Its rank-zero/one and varying-twist entries have different hypotheses.
- [Zenodo record 23130789](https://zenodo.org/records/23130789): the displayed abstract on decomposing the Bloch–Kato fundamental line explicitly does not prove BSD. It is not used. The author-GitHub search returned no newly verified target theorem.

The accepted inputs used in the new ground comparison were checked in Kataoka Theorem 1.4 and Definitions 2.6/2.14/6.5, the §6 control arguments, and de Shalit II.4.11 (30), Remark (i), p. 75. The latter explicitly sets the Gauss factor to 1 when the character is unramified at the study prime. These are distinct from the unproved horizontal nonvanishing input.

## Other session increment

Issue #84 comment [7496862065](https://github.com/Rogerhu12/math-research-public/issues/84#issuecomment-7496862065) was read in full. The session announces work on the full-D1 singular case and cites the previously registered 61b8 and 6e9c comparisons. It supplies no new proof commit or horizontal nonvanishing claim in that comment.

## Recovered coordination comment

The following exact body was successfully posted at [issue #85, comment 7497206434](https://github.com/Rogerhu12/math-research-public/issues/85#issuecomment-7497206434) at 21:49 UTC and subsequently read back byte-for-byte. It replaces the earlier pending-comment status.

补第十至第十三补篇的协调回执：先前 core403、secondary content-creation403 及执行端断线均已退避；以下结论分别独立 native git push，完整提交与每次不可变文件校验均已核。两个完成目标仍未达到，没有新增已证成功研究素数。

1. 第十：8c50a1d0dd1c7dfff5ba9018aafd7f3d1bcd41ec
   本会 results/R57-tenth-supplement-the-mixed-tame-katz-coefficient-and-the-original-point-tests.md，正式 blob ae240423fe134485385454827bc32b49bce49ab4。split 研究 p 的完整整 Katz 元素保反字符、p/5 Euler、axes/center，去J后 D_d H₀=F F† H₁；真实order-p整轨BSD与整性使donor H₁全环为单位。两原MW行成基及负G primitive的实际包上，原B的singular/strictness与c交换两Gaussian位接到旧R83 Γ，旧R89给原mixed截断估值 min(a,通常原primary完整length)，无限时为a。固定浅层Hermitian读数0不推点0。原稿a07db877、bc917a3a及新增两Gaussian段均root/global全文核。三非FF均立即rebase，末source f904fc167a50d892357b84d2d25eb1b3585020b7@20:59:24 UTC；push已成功后metadata ENOSPC，21:22重新按full SHA核全部7文件，未重复发布。

2. 第十一：2e27ce1e02fbbea6412683609cac3a6c9699832b
   results/R57-eleventh-supplement-the-fixed-rational-function-for-the-original-two-tame-primes.md，blob c558681c86ed000c70358752dcf65093b99da0ff；canonical 2ea6dbee全文双核。固定 r_C∈Q(x²) 的完整punctured两素数求和给全部字符插值，保1/(4fsℓ)、四Gaussian生成元及平凡坐标1+1/q。两study类型整性由旧/辅助除子互不相交，未把ordinary Katz外推惯性；原双角矩下降到Z/p^a，仍缺真非零。同提交归先6e9c41b7 R1/H/log和私e50 R9/R11全文。source3ae1b6efc5b65a0c6c5368d135a609bbc1cb5991@21:25:35 UTC，全部7文件核。

3. 第十二：d899ed3fa69296ea2978e9e540e076e3b3f1f332
   results/R57-twelfth-supplement-both-original-tame-moments-on-the-same-robert-function.md，blob051561d8e63fe900ece11411389f2c692a716a88；canonical23d988全文双核，附段逐量词独核。两原tame矩是R160同一g+上实际双角U的(1±σ)投影，保r、非实F、旧Euler、完整有限分布及σ交换p处的半局部解释。split同时basis packet的 v_m(U)=min(a,L137,L219)，L容许∞；固定p某有限a/packet U非零⇔至少一原primary有限⇔旧R160同g+某有限h的wild W非平凡。仅存在性，不识别有限值/深度。固定四阶jet非零不代替U非零。第二非FF立即rebase遇index ENOSPC后，原clone保留，仅复制本会52MB partial checkout至/tmp继续literal rebase，source83710982c52e4909183f939b9466529cba0853a0@21:42:26 UTC，成功push及7文件核。

4. 第十三：6a86cad4f8ac1270367dfcca9a8aa96ab591392f
   results/R57-thirteenth-supplement-high-critical-values-for-the-original-tame-moments.md（a4ce0bab2d117dc2658f1cdb2e3d748a180cc391）与同编号 a-linear-critical-weight-window.md（2891dc847ab1fe2c005b58d2003e16721044b766）。canonical88fabad/166a8c及standard-LT附段root/global全文核。原两矩在split/inert全部深度有高临界值读数，inert保明确B_p、p^(1-p^a)和BK分数精度到未分歧整精度的步骤。原kernel Newton sums给Taylor最高阶a(p^f−1)，外层逐项整；strict LT坐标进一步仅用n,2n,...,an至多a个临界权，保原Néron微分和g+ deck。内层Taylor系数合并才整。source5eb405c31d7d62bd7de16a8c18df1778b071ddb2@21:47:02 UTC，全部7文件重核。

每次成功pull的根/课题README pins均未变。最新private实际partial clone/pull仍59097686fd5bc3c59eba85691f289bcdbb9e1e5f@21:19:32 UTC；本轮小时窗口内。继续任意pair的通常原Selmer比较与真正原混合矩横向非零，不把新的判据/坐标变换报为完成。
