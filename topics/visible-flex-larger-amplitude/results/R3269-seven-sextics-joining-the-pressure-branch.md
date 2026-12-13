# R3269. Seven more accurate sextics on R2698

Use R3265's $u=.669087146256279$, $f=.659978756742347$, $b=f+3\cdot 2^{-27}$ (binary64). The accurate arc extends to $[b,3/4+2^{-49}]$ with true error below $.01$ ppb. The marked half-distance decreases by $>.05941$ up to $3/4$. The other accurate intervals, 27 prescribed positions and R3458 full-motion conclusions (price $<2.217$ ppb, reach $>.3307$, both R3082 amplitudes) persist.

Keep the exterior of $[f,u]$. For $k=0,\ldots,6$ and $x=7(u-t)/(u-b)-k\in[0,1]$, use
$$
 Q_{18}+\Phi\left((1-x)W_k+xW_{k+1},\sum_{i=0}^6 L_i(x)Z_{k,i}\right)
$$
with R3225 positions $.697,.622,.703125$ in order, $L_i$ cardinal at $i/6$. Use the dyadic refit of run 49121922354, artifact 16681927506, changing only internal rows on 0 and 6 from R3257. On all seven rows replace the following zero-based $3\times92$ shoulder blocks in archive order.

- Run 49139315363, artifact 16687248524, parts 0 and 1, blocks 158–163.
- Run 49147640537, artifact 16691033847, parts 4 to 6, blocks 91–97, 158–163, 968–973, 1136–1143.

Adjacent ends agree exactly. Neither outer end, seam, disk nor mark changes. At $u$ the value equals $Q_{18}$. On $[f,b]$ R3257's chord to end 7 with $c=2.75$, price $<.971$ and strict marked decrease.

Use R3225's degree-six test on 1278 and 834 cells. $L_i$ has Bernstein coefficients $[z^j]\prod_{m\ne i}(-m+(6-m)z)/(i-m)$ divided by $\binom6j$. Test the degree-twelve Gram products at $10^{11}$ with midpoint splits, both signs and $.00002$ reserve. Keep both $3.02378$ tests with $.000006$ reserve. Runs 49121922677 on 1,2,3 then 4,5, and 49130577101 on 0,6, leave only $1,1,0,0,9,9,2$ open shoulder metric cells. All are covered by the rechecks on every cell meeting modified support (block $j$ uses knots $j-5,j+1$ before padding). The two runs above recheck 8 and 44 cells with margins above $.00002002,.000004587$ after reserve. Stretch and focal margins exceed $.21676,.00000785$ and $.70740,.35989$ in chart order.

Comparing with R2151, R3193's absolute sums at R3225's comparison midpoints give $.000702,.00228,.00268$ on position and derivatives, normal distance $<.0101$ at stretches $.22777,.86250$. R2694 supplies support. Six times consecutive marked Bernstein differences exceed $.00049995$ per part. The half-distance goes from $>.926368673$ to $<.866955700$ by R3265.

SHA-256 of refit and two replacements (zip, report, array), then the three groups of chart reports shoulder first

    c4e611c17fbb8876d6f4d62ce51257ea381fa5f6a10cdb55c9edd07d057b501f
    abbe741d910367b4ca934ec7daa2439f792171d877cb7ded661c6a55cc2992cc
    432dd2e6278adf343f12b0f1a7105d15c99a5501b466b3678ad24130dc4a4475
    1b72ff1fdac812d6318b8f876b467371fd0c1a49e6f520118ca6c7928559ce6d
    fdaad7ec4fe590a5340cfecea9e5e087ad71dbddea9381d98f65c9f5a4a4a9dd
    c98b89699492582ff6be9808084d55d9e3f4eabc7f059af714c14c706bab737e
    827f5f2800895776cb4c1deca808f677e40f975bb64a13f636a9cd947303681c
    7f2a8060d21b0353099f7b740426e3dff328b3b267819755d974449c9622df1f
    134ad41298fc3958daf7667a7c7b3e8fa873be405b58cf819545dcf80ac5fdd9
    53129914d2572ed393f4ba8172b8d7fa74cadb5bc9aa685345102c8c1065b629
    99a1c568b90c4420c5246441d8436c724237def5137d95d512e20b39e0a2fc6f
    ea8963dc7196f4ee993d592b5004ee5cb8900ba393d63fd6377c957992a77b0b
    14d6073f373fff2412dd097fb592d697eded5c80ba230bc19d1792f3f2363988
    3ecb2b93ea1a0e4158f9b3e51ddf28ba6746df7c5f94dd12c5742a0d9db4f02c
    953da7d94f2b781bcdb11cb38eda016f44c353f0aff8fdc9586850c5f876231d
