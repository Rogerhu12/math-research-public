# R3358. Bound the complete W13 deformation by 8.572 ppb with all 24 fits

**Proved.** For the **same** R2698 initial surface and induced metric $g'$, use the entire R3174 displacement through all 26 intervals, retaining the specified positions and accurate arcs as described below. The whole movie satisfies
$$
4.03<M<8.572\ {\rm ppb},\quad {\rm reach}>.3307>.1D'_0,\quad
\delta_{\rm mat}>.66289,\qquad \delta_E>.06459.
$$
This gives a third level after the first two R3354 movies, with a true global drop above $303.60$ ppb from the middle one. It also beats the $25.82$ lower witness for the previous joint fine movie of R3218. The comparison with the previous $20.18$ **upper** bound alone does not prove another drop.

### Same map everywhere

Use R3174's $U=Y_R+W+D$ exactly, including the fixed cosine cardinal convention and the 53 original interpolation conditions. Use degrees $h=16$ on pieces 8 and 13 and 8 on the others, in the $(102,69,44)$ space. The reported DYNAMIC_INPUT binary64 arrays coincide in the two charts, the R3314 jet calculation and the following calculations at every common index. Thus each chart tests the same physical deformation. At the original knots the arrays have the common prescribed endpoints.

### Full metric calculation

R3174 covers 21. Here are upper bounds in ppb for the remaining closed pieces in calculation order, the shoulder in the last column. The disks cost less than $.704$ throughout.

Pieces | Shoulder
---|---
8,3,5,9,11,15 | 6.293, 4.255, 5.317, 8.572, 5.447, 1.493
17,19,23,1,6,24 | .780, 5.803, 1.906, .315, 3.108, .857
13,25,4,10,7,12,14 | 7.013, 3.272, 3.973, .691, .749, 1.836, 2.089
16,18,20,22,0,2 | 2.680, 1.082, 1.098, .843, .455, .361

Use the R3179 phase and squared-denominator argument with
$n=2(\max(d,h)+b)$, where $d$ is from R2618 and $b=h$ for the two rational pieces, zero otherwise. Indeed $D$ is polynomial and multiplies the same denominator as the physical background. Its new numerator degree is at most $h+b$. Use $\lceil12n/5\rceil$ subintervals and the checked phase residual below $10^{-6}$. The time factor remains $1.262$.

The 35 or 19 displacement columns include the initial one. In the first run use the **relative** export test on the displacement clock weights, since the absolute mass on 8 exceeds 28.37, above the original cutoff. In the second group the old test suffices. In both groups use mass 29 and combined correction mass $.0161$ per column. With $u=2^{-53}$ the correction contractions cost less than $3(35+6+132)29(.0161)u$. Allow $29\cdot8(.251)\cdot12u$ for exports and addition of at most eight contributions per control as in R3174, and $2(35+8\cdot29)(.0161)u$ for clock and table errors. The sum is below $1.2\cdot10^{-13}$. This fits the R3179 allowances for both charts with raw native masses $3.01,10.01$ and spectral masses $.008,.081$. Use the same bounds $9,27$ on the nonspectral Frobenius norms and $4.82,2.01$ on the preconditioner. Apply R3203 with combined spectral masses below $.03$, and degrees 22 and 32. The cleared degrees are at most $34,278$. Thus $1.62$ covers both spatial norming factors together before the positive disk penalty.

For each cell use the reported maxima $H,K$ of the transformed Gram difference and initial defect. Set $r=1.62$ times the chart penalty $1$ or $1.266$. With the R3179 arithmetic and approximation allowances the table rounds up
$$
 1.262\left[\frac{r(H+1.02\cdot10^{-10})+4\cdot10^{-12}}
 {1-r(K+2\cdot10^{-7})}+2.01\cdot10^{-13}\right]+2.01\cdot10^{-13}
$$
converted to ppb, taking the quotient before maximizing over cells. As in R3179 the spatial result bounds the test lengths by $1.000001$ on unit vectors, and the time result gives this same bound for the substituted polynomial before restoring the original derivative.

### Entire tube and attachments

Use the signed test of R3314 on $1109+731$ cells per piece at $k=3.02378$. In R2850's time expansion include $W$ in the constant term and add the $h+1$ cosine columns of $D$ to the two endpoint and $h-1$ interior columns. On pieces 8 and 13 compare with the polynomial interpolant of the rational correction by R2826. The positive Bernstein denominators and row sums below 75 apply to the original fifteen columns alone. The additional $D$ cancels out of this difference. Use the actual local derivative bounds of the sum in computing the loss. The ordinary polynomial jet norms are below 40 and 300 in the scaled frame. With at most 34 input columns of component mass below 100, absolute transform column sums at most two and absolute matrix export errors below $2^{-52}$, the new contraction error is less than
$$
6800(3\cdot34+6)2^{-53}+17\cdot3400\cdot2^{-52}<10^{-10}.
$$
Hence the R3179 final errors, enlarged to $4.1\cdot10^{-10}$ and $4.1\cdot10^{-8}$, fit the $6\cdot10^{-6}$ signed reserve even at stretch $.19$ and Hessian 301. The hull correction carries its own R2826 inflation. On both signs every cell passes. Before subtracting the rational perturbations the lower stretch tests exceed $.207$ on the shoulder and $.817$ on the disk. The additional rational changes in the first jets are below $.01$, leaving more than $.19$. The R3314 comparison applies in ordinary coordinates, since the extra squared polar factor is below $1.266$ and the hull Hessian fees are below $.01$, giving $H<400$.

Use R3314's full interface, with the following precise choices. Keep R3126, the R3185 short arc and the R3217 long arc starting at $t_9$ through the last R3217 stencil and the retained right extension. Take just the left exterior time for $j=9$ of R3181. Omit any now interior attachments. At $t_7=.731015625$ use only the right $j=7$ exterior time of R3169. Its endpoint price is below $1/180$ ppb, so on its first $2^{-34}$ the extra cost is bounded by $18\cdot 2^{-16}$ ppb. This retains the whole R3217 accuracy interval. All remaining attachments obey the same $p,q$ comparisons there. On 21 use R3314's specific construction, including its surviving interior lower witness. On the other chords, with $m=8.572$ and fraction $a$ toward the precise fit, the R3314 bound
$$
 \frac{(1-a)m+.010002a+8a(1-a)}{1-8\cdot10^{-9}a(1-a)}
$$
is below $m$ for $a>0$, since $m-.010002>8+8m\cdot10^{-9}$. At zero use the strict bound on the unmodified movie. The left $2^{-51}$ at $t_9$ still passes by R3181's center reserve and $1-a\le2^{-30}$, since the extra price is below $18(1-a)$ ppb. The R3314 signed loss and normal comparison then give the asserted geometry. All twenty-four positive positions persist with strict accurate neighborhoods. The initial and final maps are unchanged and the chords meet as maps, giving strong continuity in spatial $C^2$.

## Reproduction
Use SURFACE_SLAB from [Run 49088015306 source](https://github.com/Rogerhu12/math-research-public/commit/eb6abd7d2c906e3c6d1db6614bf926baa21cd331) parts 0 and 1 and [Run 49068405693 source](https://github.com/Rogerhu12/math-research-public/commit/e1522d13342639fbb83d0649ca79fe0e8e4f7552) parts 2 and 3. Use HULL_FOCAL from [Run 49068568599 source](https://github.com/Rogerhu12/math-research-public/commit/f912f8264da90bbc1dd8c3622fd139ababf53ed3) parts 0 through 3. Use the indicated section numbers with the default inputs in each linked workflow. Below are the SHA-256 values of the JSON reports in printed order, one pair per line, shoulder first and disk second. The first integer is the piece.
```
SURFACE_SLAB 49088015306 0 1
8 a31d91c054f570817c5fa4694c23e84aab531ffa92a95dbdd4c1de5bb7f9bf91 cceea854e42f26c924a21c3faa75f8a973db62e4dff74e362fd00d016f123e94
3 319a7507b4e544a8b39970855478f9e8fb20709c53418f63d6064444f2c664dd 209c65db921592dbcf24a31f6c224180f9736dabe10f7474fb11e89cbf8bf1e5
5 c29d7c24f75df52ebfa6e7333691bfc1bc7df9d46bbe07cc306b2e317d46b54a 95bd140f1410a9239795753e2fea3faeae32a0438479e7398ef19aac347bc622
9 05683d31349d67a09084cfb176e3ef8e7aa16721456e7fbe40b975c23a79ab0b a18d9040932c818c67384fc9eb993e14c390d25be81ae8b55ffdc08b5d1a600b
11 3a59cc621d986921c983cdd7367afd9fcfc0bd2df385483ce0ca4633f0a897eb 4feadb201ac684bffd0bd87a6227853a422d8c35ec1ed7f789fac77f599d6b94
15 644a3e9ed4e7f4e854e750712abeec05a597133bf5ca95e67bf17188cb065795 e326d5d1abf03ef0ecc74e28b55092ede90e6b6cd626b575db852e81ebb650e5
17 c9b93452706c21613745e1121c38686e3e3589ed77a23d5fef69704482de2802 efdeab9cfc077f96162d2a82ed59e719d10b4fa0ae8ca684f33713de41f56e2e
19 eb863c24d79ead73dbc35c36300e323c55d49a9526dc70829b7b71f3f5c5a4b0 82fcd24b1271f1e8ca180d3fa72abf6de150060e58ce41389b8c42217277e8e7
23 1e3113905a0c6595540c9486da81c310bc54dc0d6c1c4188eefe6fcfd06bfb30 7eac8f5e68b480315764c2915b8e3a4aec3db42bb584f0116f6cb6823aa1cf68
1 a50911d2ec1c0354e9dd33a7cfe4d78fcdce1c2995de1f1b23a473b4a4d1b385 404128bc19fe14e374a71eac0c850b2f25ab496c785012c013ca01091c3baddb
6 7ecb6925b96c79fcf0bf5a444cddde652f8675a7a6d87021090442df28469fab d9eefe4f5ca6eece7e1b7c2c1598bf1d4f80bde41de54ba174699d631adfde81
24 fc61ad272edd64075286d5566b3c3230afc4c5bd0ca5d6a79db53b1fe74cb9d6 26eb144617d274f41c993779d3f1838eaa35a5d2a589279dd235ce4c40d06249
SURFACE_SLAB 49068405693 2 3
13 9cb3814969c74261bf8c082bea0222674763832eee505980e06d23eff940f17f 84472be765f8010f41fb3c30cd616688cbd84712096c0beb9603c1288e3cc0c6
25 57cf1e25c7eb4c3cf45bdd96cbf578747458c3c1f5f68fed216c653ec834d687 f705059358d7fc98388640327de33f7a918a03fae7424e4c1ffe7ca2d2f42ab4
4 8c6bd9c9f3a1bded43ea2111ecd0a8357f9ea94a90b5ec480e115ddaab31408f 7a92e7279e47a3646c510e3be01c1f89a12f50b47933fb294a60c53af507ed30
10 f854e72c13b1a2bbe091d52d80cab6af19f4133d1b84a028bb858a1217e3d93b 54cdb238955730496e8008d7f186e43fc89d7bbd87276946bb5151b47a1df774
7 c47564aee651a47ab8caad0e430ce44fcd8ed639eb25fa6be1229004733b62ee c07c7b59a7605012eef2b533b38d719baa8a318737224e6a4eea2d2cbfe83656
12 e5874d69f83919ca45169dfc877d725890f9a42f8f974f532d05186df3501497 9fbac923895ab3c0736f090b23d68ecfc358fe0591cf83bde315e1d9a246edae
14 ae6bd3d51176ee33fbaab030313eb24085214a0990f6788969abfd6b642bc071 9293c2ace0a00c545144697b25b0daac6f01afd9e9694c2cdfc667e38420180a
16 c19c48f935777d5614b40cbd0aff81a0dd2fe0cd7355bda896c289ffdc0f202b 36c8b058d2f232d546b4fa089c556b4b71ac920b114f496982e06d59dcec7c57
18 f925be6f23b4d6c4aeddcd6973e1396216de9bfac12f2d2991b2d71615fffd24 90f7c16a4cf86cf47bfd318f8071b6d4c967892d8bc9a15ebec8429a30ef14fe
20 cfc998041c25157afd5adfd9dde3dde9850dd40562ef254ef79d41f0a4648223 4529686d8213da49812055a8454d79a6cd64b174a1e7eac99aa855e7c2a4b8a5
22 da13a6e93184fd6ea51cc51051aeea6c37ae7b415e945d7dae4bec360879fd8d e5c5bee44ecf9b8c804813a928a2da7997934590aacdd95a1c4a60970a8912c3
0 cf273e84d074fc70ae5d30100969b32cbef520c7f09677ac642abe1de480eea6 360f7bf122fc5e77704e725d6dbb350278f1748647fec1d8a2cad0db8da0d59a
2 48a834de5cdd018067a19c4f5bed192fd1ca42ec660f6e291263e42ab1793239 926c4e7ed5d0a487c93e3253f7c932077bab9506c5066e9bd5c8fb303749137b
HULL_FOCAL 49068568599 0 1
21 74ac1ea0e42237f5ac8e99b9b8ad5e07c443bc01cf624cd407de814238970fd7 a88c6874e870168e67a9b99f816b8cc011dadd0ee31ee893b2f39c6302c25dbb
8 8a4c040fea55b82f875e5b821544d5eb74327cae5b3c0760cbccc9bc11737ad8 6da50fbb7132ffcf07e53c808df487c1b7fe9dc02c04780acce6fe0f1d61143b
3 5d96507c020ca273088f3e810e979c828e194ab5b0fd4a6cc526d39fa0f23e40 c41d5890619456c7b10b16b5beebac98ebefb1da0809c93fb237b97e823b2646
5 06fd061ee8d7e78d144feb1a45026b8e013fd7a107bf368dcec063522df61147 39a4c0f2b87eec8f667d7ccfc104149caa5a1bf76e1406a7272c3cc7369eb8b9
9 48056d0889c944061eb2efaf4188fb88fd3e9f490e7d4124a0273b482dd46dfd 780c955aef7ec417183535d6c48578bc1f2aee10a550bd9030557ac8482690ab
11 ac2042b88510b128cd93c84ad3ead84420e09877a01df4fade800c451e8d04ca 85bff54714987dc4d071a27eb56de1375e83ae20e7e9fbee67fccefe51cce9ca
15 b6947a35d4fb12eb924e3b31d1080695cd54c69ca9d7c78459bbe27b5575f02c 4f502c301f61cfc5279c6ee2221d9af403f8d6445b68d5318ba0c67bdefe1b9f
17 4ce337b40362656b78396805ff7eda7b8418c9ad0f38675e4a673fd59cb76014 2af7d1eb1fd7557932d19dac3296b9a7f21e4c9a3abf55f3057ef05b77d8527f
19 2a9f8d5fc3b6ce0a6f65b625109cf5f97668716dfbc35021edca305bf9dfda45 ec253f9fcf77ed7ab1efa12e6d10a646c081045417f2ce723012f9af8e4ccb76
23 c458a641ed6bea2338c1eff410f0a3a83b66048e607f3e456c8dd42eec6a0606 4ae1f4455bb8b14b3d59a9bedc7500d55afc23092eac03b1b7fe1999c126c689
1 d84dbcade8c5dae37789c6226f4357cd49edc054c24ff6a20a9531b1baac2613 0f6a344db4f10c8de1bf590a99fea9ed90df50019a33a0e549f99c838834ba23
6 fe6b7600c624108a2294f75aa6f9d860b3cfde3f2c5a5cdc9bc14e52065caa42 b392204b379c2088f8d24aedb6191b77981b5e993be7c5d4f76ea3187529684c
24 8a3e58f7fd43cfb98a030f5d793332bea03627ededd4f3e180ab41b32a23842b 525ad45616dcc6033d157ad1ae0862bea83ade9e3e78c1e59d5e4dac63caf073
HULL_FOCAL 49068568599 2 3
13 f029c002f58ae14efab885ee2f9e41b4acc0217bbe082c0f6f170329cce16e61 aad16b0cb69df49451cf2e063f91f76ae75012bf035e330ab331c2d4cf40dc95
25 647d06da12f2a686688b13e1443abfe144279f6d554f1b26565c2aa8ef68d8e7 1d8e8c8aa9fefcd12d954709c2e3896ae01946263bd692d277d61b0ff7d805b6
4 affd62b901bc491dce79e08aca1f62c68fbc3cd571eb92d5a01df4a87d51d874 1102de22e75c535f39c537bab903dc09cf8ccc791a39a199773331ffef17cb83
10 32035fc6465eb36a21f8367ad571b70078c9dfdc61ece4d4d8052b9d129fc1a7 35f8f39cbd0f978861274bdc14a69f407c885f906442a1fb7a31334de4d22aa6
7 c70c3564601755fc30089874bad8083d1fbcecea1149a04914d7d436447d7fed 3a7a5ea6b834aecb5105c93cc26ad6c148d054c7e98958faf1f2f72496f5f317
12 bbd98f1531c01a49628adc363cd816c2504871eaa51910c6208514378e75621c 8e5b783d3ad98d21f5dba28257eb8c37852159a7184015a5bb4ae3f07fab4ec6
14 5689491096504f6baae150cdac2fa8b5fd538f3d2885ab223a6bce8a72c52748 54918f2bf61b554308622ab267c24a7bf62334e55ff2d5b946e1c62fb60c039f
16 008d84463911d1ce230fbf847fee73b0560edbc51ead0569c5cfacd9ea604feb f770c63d10e1f24962280c783a22b54faf06af4b77a160485d1dae65225c1f5a
18 e401a094400622b6cef17321ea3437c15b524a33e91feb657a4566bb2df5d9c0 149bf4b75caff05f8753e193a14f01b8775d1f84869c2efb613a17c3fa68c00e
20 a0586f051398dd08e95e951181801ca1599da96a3da4b812eb954064bec9fdc4 b39f18b059c434a6559c4c31d418685150f3eebe1150bcd7344e11d95d4517d9
22 4b58f75ebf3381eec3571b1eeaf3871efcf92286911839949c690dbd44ffca59 bb1b949ade8a09e20d075c07392297049683040ec5193bd1eb51863cd709fe30
0 8944467e44e713d35b687b5e8b6f5df1e55e9ebf0387715bcb80b30427839d25 31c621bca2032d29e4b4199c345fa858b63500030e68a029f7a9ffb362b78778
2 7d645c315ddef7834380f811bc0aa01a32ec61d3298cf8989c95dd2832f25e9a e29bdb43900aef749d671bfc868920b8bdec5494aa01a9fec1ca5ca279b0827f
```
