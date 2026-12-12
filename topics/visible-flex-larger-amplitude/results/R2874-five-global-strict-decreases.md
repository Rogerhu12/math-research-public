# R2874. Five successive strict decreases over the entire material sphere and all real times

Let $M$ denote the **actual maximum in ppb** over the complete material sphere, all unit directions of the same B metric and the entire closed time interval $[0,1]$. Then
$$
\begin{aligned}
 M(Y_1)&>18507.813>11750>M(Y_2)>7619.779>2147>M(Y_4)\\
 &>1376.57>931>M(Y_8)>566.448>350>M(Y_{16})\\
 &>125.586>16.2>M(Y_R).
\end{aligned}
$$
These are five consecutive strict decreases of the true maximum. Only time is refined here. They do not reach $.01$ ppb.

Use R2822 and prepend $Y_1$, which keeps $P(t)$ and the secants of the endpoint displacements on pieces 8 and 13 with no interior displacement. All other pieces keep R2586. The new member satisfies R2742 since zero lies in its interior control allowance. All six paths have the same 27 poses, including the meshes of R2862.

**First step.** Apply R2726 at $x=2^{-40}$ on the shoulder using the binary64 pairs of time and angle $(.375,.5830404793992948)$ and $(.6443333333333333,.9008669735367836)$. The results for $Y_1$ are within $10^{-10}$ ppb of $18507.81336694685,8604.54105323838$. For $Y_2$ use R2746 with $25,19$ in time degree and $76,58$ in cosine subdivisions respectively. On the same shoulder and disk grids its largest node prices in ppm, including the arithmetic allowances, are below $10.102,4.171$. Applying $1.155(B+.01371)+.01371$ gives below $11.75,4.90$ ppm on the respective closed intervals. R2822 supplies all remaining comparisons on the pair.

**Completion of the domain.** Apply R2706 to the 24 common degree-eight pieces. Take $N=2(\max(8,d_9)+8)$ as in R2618 and all $N+1$ test clocks on each piece with the unweighted cosine cardinals. The interior absolute sum is below six. The spatial tests use all $965+634$ cells with $72,384$ subdivisions. The maximum coefficient row mass, frame mass, measured transformed speed and extended frame defect are below $.013,4.8,.00176,.09$ respectively. The initial and moving raw tangents satisfy the same R2654 bounds. Thus the smaller contractions of lengths $10,6,124$ fit R2706's $.5$ ppb allowance. The measured correction $H$ is below $3.144$ ppb in all charts. This same bound covers pieces 8 and 13 of $Y_R$ by R2706 and R2726. Discard the last diagnostic column throughout.

For every piece the time norming factor on the correction and its tangent is below $1.415$ by R2618 or R2686. Thus the tangent costs below $.0064$ on unit directions, and replacing the background only in its cross term costs below $.013$ ppb each way. R2292 and R2558 price the background drift at $1.038(4.33733415)<4.51$ ppb, yielding
$$
 1.415\left(\frac{1.266(1.62)(3.144+.5)}{.91}+.013\right)+.013+4.51<16.2.
$$

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/9695eec8cfcf89224d28d7059e54a7f45ee06f1a/.github/workflows/larger-6b811939-separating-the-real-interior-peaks-by-material-directions.yml) · [Public run 48968979344](https://github.com/Rogerhu12/math-research-public/actions/runs/48968979344) parts 0–1, [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/90d64950e3a120472511ada4d03b6730ec9b42bf/.github/workflows/larger-6b811939-separate-the-remaining-two-polynomial-errors-on-the-first-physical-mesh.yml) · [Public run 48974584829](https://github.com/Rogerhu12/math-research-public/actions/runs/48974584829) parts 4–7 and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/f38213206ebb3dad2e3e9b656dceb5b974e77285/.github/workflows/larger-6b811939-complete-continuum-price-on-the-other-twenty-four-physical-intervals.yml) · [Public run 48963797912](https://github.com/Rogerhu12/math-research-public/actions/runs/48963797912) parts 0–47. Use pinned inputs. SHA-256 values below are for coupled-report.json in this order. The final 48 alternate shoulder and disk on pieces $4,3,5,9,25,0,6,7,10,11,12,14,15,16,17,18,19,20,21,22,23,24,1,2$.

```
d8bc62815eccde5c20f2a951d0247efb682d39f36ff19d2a11f61e25574331c3
92868f9fbc0a7743ca248a501edc5d4056d5d69d28bb5e44e4caea08378df87d
766024762972dac3d3d49bcd3546ea3f243985d5f1fe517e832768cbe13db053
b07902e1ca8efe92cd5ee27374a7adf5039dc99600e481eb933d155c7e7f3fd5
14a15eb6e7fd4b5abc823067f647a6fdfc66c0cdc66383c06597655901a3a5b1
0e1be18f935cc40a45f2096233ad2610bfb959922b7a5ae94c9982d81e0733b5
ae32b8b63828cca344e44a3c07e9c158f64945eca4dfb86add2ef37345f154ae
a28f993859a258f8680172bee9dc69dc857df1937c681c3439cede90d0ded602
e0cc693bd391b8bb73e2538d624f7437b4b57a853117b1982df6f856a6a29d6b
63aa4d65796c47833a794618ed7efb15465ff2317cbd3872acabdb86fa56cde0
79266a63e8b7fdaae3b8e493ba4375f0230b77a415ea3076f0d3a34a7b008b10
27cef2853f1ed00746641e1a892987939f59addef7598ba5f5836b60e875cb77
ed4c00f49246d97faa9d85542e2d3d7959beca80a35121776378f8caef68a58e
2cbf8f2fd47cc4e945171f2b5005754f5db2eb1f7176047e50ca364134e405c0
79f2d1c9d6047ccf89438a65fd52d70f3dd70a3d248d2ab6e36ba0f91c5f967a
b6a467784a4583a3805b6abc395dddc1d8cec8bd0cf96b42e87307a02aa77227
b951842a2b7aa4a599e0e7c5e126fcee18625c9b916c66be85bee636527c9e5f
3ee2fd1a04e23c1012cb515d5423c563dafbb9f5d8b0cb78b200c93674a94bda
c5d0352469095b5b688335d1b587a4bf8059ca4526207f32514461972986a9a6
e732c3853a25f688de07f33b1255512ba231faa5d6e48005a190478d500c8301
d260801d387304423f4bc511c2863c3bcdcb8950a92c658972cc561907b7300d
decfb7550d95416ed1baa54f96a7f45d002098a1f20077b8d4f624727e92813d
2fdf0860f20f3f917e082b539e56a646fd5a328683a110df7f2439523986db8d
d7bb0c9c24315acd07d5ce0bb829df5643326e664f37e49d014d0792bda58fea
93079654076217f51a433bf846bce8741478b1681b380970d9ad9097781ff7a2
e7e0a37b16aa124a93d587487efff38a3479dbfeaf61af86e6abd5a635e300e2
4a8b5e474c8c7ea9eeb4e2b7f1f27534d095e22f4c7f2dad19e02529aca74835
a4b7fd7c6543d6a2fdd1123ab25b59addebc504414a7e4f47ca7ae41d40b8751
ebb73cf3957ad078b982e3c402cca5a2df60d08160a0bf09f6a55a1911ac9f7c
deb1ed28f76fbc1aa32d5812f591b0896c4d7005ee3f09072348d5684454aa4e
16f444d6639a8dd147d09d4678dd193701368fad61ea5d24cd8cf04ee10d0b15
587aadafa799152186de3be1f586f597e0495f006b5244b78dc5de7a4510a047
ab311df5829093949cf6b71254b34736fb84b253c0fb1d14e10d94e6234b8e7d
a24741d0398d6841ec345d657b3627cc900d27febc586fa5b52ffb43e3205419
9be3cbd1aae1f1f141eab70a59b2a2e21d31c468a795eb1b212d0d315b016c05
966704b8637b4423052ddebe521caacefc0bd4d7d4b294b7e3ad2791194bd4c0
f369a45e4ab37880d69aa13a47dc49e4e074c65ba794c2582b60c6e795f25797
aaf87b79324a553ca5ca53aada087b74413346040d29f5e56faab467804b3660
d511d1dccc6d46a010d73576601b3c301308c004047ff23753e96292cbae026d
ef19890824e8cea5567f5f1d2ac41c8b8baf385f7b52a64d03c51ff91ce6a910
65c0a9ca6a884af7b90cd2797eb6c54ceb76403d9ec174403d7801c1b41c559d
99d8fa762f96d9d53bfdcfd9459d4251b3b1a002fc1a5646d5e820f38e2afea3
6d101d5d01d8c13d3b4c2e4d64d15b15d276879bd2eb84e300a5370549f4b5f8
3f4c504a7f8bc97221d939594badc9438d4279c21126ccba3f812845f84bc5e5
5e784d87f11718cf9b7034f5fbf419a8680c6c8a8f16c8bb383eb84d85fa26ae
d2582c88d2878bdc951ad95e698850f425bb4079dcfaeb0c6d855e4ff7ea094c
ffa3f2def77a4c1cd9920d048d74ff8b4a3bf0af64809af32347ef0d497e5c4f
5908fe4c9da4488550b356bd3cb511f74bd772b39745f0e0688cbf921fbe5baf
2f6b921455f2e4f89a9ee3cf2a14528ffba02bfdbc5e2418eb0b9e0e68df4855
a1d37baa276fa3e8adce9432ac7bffc695d3bbe6b9862feb00dc8a2f6cea60be
5cd74b3f1d01c3a0cfb723c25bad3e8848a4f5072fd48b862b02f8f4760745fa
1804981b0eb791f3fa5ec72feb56f947b6e67bc98acdd009523c9d24344fda1f
fa0e2e3bebadd91ec976fcd7e72da49b725eb16f55b39e9afbad0fa1dd8c0502
d8fa5b4457ce2612ab443d847411cafde4801efc12e44b4fcf64c06527e37674
```
