# R307. True high-output density remainder and analytic removal of low ordinary inputs

On the unchanged natural projection $P_J,\ J=1048577,\ N=4J$, the full error in replacing $IY_C$ by $P R_s I G_\Gamma C$ is $<3.2\,10^{-7}$ after projection. With $K=945804$, the same-sign composition from ordinary $|k|\le K$ to natural $|j|\ge J$ has norm $<10^{-24}$. Applied to R300's complete 2548 infinite volume in R306's seven-axis chart, these give the following joint normalized upper bounds, including the whole pre-$J$ local scalar, two complete inverses in the post-$J$ term, and independent even mean. The two compared columns refer to definite, generally different sets of *ordinary* retained coordinates.

| Additional original axes | New order | Unchanged R306 order |
|---:|---:|---:|
| 0 | 3.997830730 | 3.997830730 |
| 1 | 2.481034603 | 2.481034603 |
| 4 | 1.307409523 | 1.307409523 |
| 8 | 0.904518221 | — |
| 16 | 0.431740455 | 0.431740455 |
| 32 | 0.259760683 | 0.313934413 |
| 64 | 0.126118240 | 0.148947607 |
| 128 | 0.062536441 | 0.079898278 |
| 256 | 0.031669855 | 0.040695879 |
| 490 | 0.018911994 | — |
| 512 | — | 0.020513379 |
| 631 | — | 0.018911994 |

The new order has 490 relevant directions. Its 128-axis separate local and post-$J$ upper bounds are $.062501003,.000035438$; at 490 they are $.018901277,.000010717$. In all cases the independent mean is $<1.216\,10^{-118}$, since its original R300 right factor only decreased. The displayed whole bounds use its full R300 receipt. No output band of either physical row has been dropped.

**The complete restricted density error.** Keep $f=IG_\Gamma C,\ B=1-I\mathcal T_\alpha,\ Z=(ICI^{-1})^{-1}$ in ASQ28 primitive coordinates, where the $C$ inside $Z$ denotes the genuine original density, distinct from the ordinary domain projection in $f$. Let $P=P_{\ge97}$. ASQ28.1 and the defining R281 gauge equation give the exact difference
$
 P_J(IY_C-PR_s f)
 =P_J(Z-R_s)Bf-P_JR_s I\mathcal T_\alpha f-P_J I P M_{F_*}IY_C .
$
In particular the intermediate projected physical multiplier in the last term is retained. With $D_0=S_0-C_0$, ASQ28.2 gives a same-sign compression of $(R-R_s)D_0Z$ for $Z-R_s$, where $R=P_0(v\mapsto v\circ p)$. $D_0$ reverses signs and $Z$ preserves them. The estimate $\|D_0\|<.08,\ \|Z\|<1.11$ continues to cover their whole original homogeneous domains. For the cross-sign block of $P_J R$, the actual lift $p$ is real on the real circle and $|p'-1|<.1$ on the genuine $|\mathop{\rm Im}y|<1/256$ from ASQ28.3. Inside that domain shift by $\sigma=1/512$. Its imaginary increment lies between $.9\sigma$ and $1.1\sigma$ on the upward shift, with corresponding signs on the downward one, by vertical integration of $\mathop{\rm Re}p'$. The two conjugate opposite-sign kernels are therefore bounded by $e^{-4\sigma(j+.9\ell)}$, $j\ge J,\ell\ge1$. Their input and output sign spaces are orthogonal across the two blocks. The full operator is bounded by the single block Hilbert–Schmidt upper
$
 \epsilon_o={e^{-4\sigma(J+.9)}\over
 \sqrt{(1-e^{-8\sigma})(1-e^{-8\sigma(.9)})}}<10^{-100}.
$
The original nonmean projection changes only the zero Fourier coefficient; the mode $j=0$ does not occur in $P_J$.

In the middle term differentiate the *true same-sign* $R_s I h$, where $h=\mathcal T_\alpha f$. By change of variables the two signed $H^1$ chain costs are at most $H_+=\sqrt{\sup p'}<1.013$ on the nonmean part. Constants removed by $P_0$ vanish on differentiating, and the sign compressions commute with that derivative. The left $P_J$ supplies $1/N$ only at this point. The last term similarly has $\|P_J I\|=1/N$. Hence the displayed error is bounded by
$
 e_J=\epsilon_o(.08)(1.11)(1+.839/4)g+
       {1.013(.839)g+.153033 r_1\over N}<3.2\,10^{-7},
 \qquad g=1.275676,\quad r_1<1.419623 .
$
The R281 **numerical supplier upper** actually used for $r_1$ in R300 is also $>1.4196$: its two original positive recipes are $1.11(1.275676)(1+.839/388)$ followed by division by $1-.153033/388$, with outward serialization. The lower bound here is only on that explicit scalar used in the proved upper, and is not a lower bound on any physical norm.

**Ordinary-to-natural leakage before the physical receiver.** On the same-sign block $\ell\le K=\lfloor10(J-8192)/11\rfloor$, shift in the sign which gives $e^{-4\sigma(j-1.1\ell)}$. The true $p$, true width and exact same-sign compression used here are as above. Its entire double square sum costs
$
 \epsilon_s={e^{-4\sigma(J-1.1K)}\over
 \sqrt{(1-e^{-8\sigma})(1-e^{-8\sigma(1.1)})}}<10^{-24}
$
in operator norm. These pole-free contour inequalities can be checked with $1-e^{-x}\ge x/(1+x)$, each displayed denominator $>1/100$, $J-1.1K\ge8192$, and $e>2.7$. Thus the low ordinary part of $N^{1/3}|D|^{-1/3}P_J IY_C$, after the preceding density replacement, costs at most $g\epsilon_s$. Every frequency over $K$ remains in the separate true $R_s$ chain.

Set $a=1/3$. The R293 homogeneous interpolation constant at $a$ is $H_-<1.023$; the exact comparison after cubing and squaring is $1.023^6m^5>1.013^4(m+.162/388)^2$, $m=.9749$. On $\ell>K$ use this same full composition to bound
$
 N^{1/3}\||D|^{-1/3}P_J IY_C\|\le e_J+g\epsilon_s+
 1.023\, \sup_{\ell>K,\ \ell\notin{\cal F}}g_\ell(J/\ell)^{1/3}.
$
All changed quantities affect the natural input of the R300 supplier before either true physical output. Its $\Lambda_+^{-1}$ commutes with this natural diagonal only, and its paired reference multiplier and two terminal weights are retained as before. The full incoming coordinate gauge, both actual means and original 96 constraints continue to exist on the unreduced square. Each additional ordinary retained axis must join all original finite and high couplings in both directions as specified in R293.

**Consumption of the completed sieve.** Read R306's whole original 631-axis receipt by its full compressed and uncompressed identities, without a new small-divisor evaluation. If $K<\ell<J$ multiply its existing upper by $(J/\ell)^{4/3}$; for $\ell\ge J$ take it unchanged. The 490 admitted possible directions above $K$ are reordered by these new outward scores; alternatively keep the exact old R306 prefixes and test their complements. Original unlisted axes have the common paid upper $(1/1000)(J/(K+1))^{4/3}$. For each prefix take the larger of that floor and all surviving listed uppers. Insert the resulting bound in the formula above. Multiply each of R300's three original complete numerical source uppers by the resulting positive upper over $1.4196$, including the separate mean; using the unchanged original mean upper improves its display. This division uses the original explicit scalar just proved $>1.4196$. It does not divide or subtract independent geometric norm estimates.

The exact calculator uses the R306 stdout (2827 B, SHA256 `2f3ff273a4dd085621dceaa9dd3dfb15d2f405da45df737f0af85b9c8eab7ed2`), the R300 infinite stdout (764 B, `aa30598741d19ba5571faadbee6d276b33702e08ae8465b78e5fa42c3ccf6560`) and R306's full 8896-byte ordered gzip (`8bc68145b29e154ffaacbfbe4464501607d069d3efc6caffcb8028484ce17451`, original JSON `acc4ae7d0313b36f2a597618775bf6e5d62635a65c56577576b6f879b5ad20ee`). Binary64 outward inputs are decoded from their actual IEEE significands and exponents. Products are rounded upward on the positive $10^{-24}$ lattice. For rational $x>0$, the $x^{4/3}$ upper is obtained by an integer binary search on the cubed upper endpoint. The six-place-or-finer table entries returned by the calculator are positive decimal ceilings. The execution used the exact integer ECMAScript function `price` on those original inputs in the active tool runtime; the portable file adds only input-SHA checks and Node byte I/O. Source **astra-fa7bea82-physical-localized-high-density.mjs**, 3887 bytes, SHA256 `c61ec9fc84019827cacb66996fdfbf234ae41a077eb3d4b747b1cb9a9cd1c985`. Invocation: `node SOURCE R306.log R300-infinite.log R306-ordered-axes.json.gz`. The complete stored returned JSON and its newline are 6406 bytes, SHA256 `ca83bd1d3db27f207a33fc643548e90e4385b541e7e09c354e6ae3bdb612eec1`, including the full new order and both prefix tables.
