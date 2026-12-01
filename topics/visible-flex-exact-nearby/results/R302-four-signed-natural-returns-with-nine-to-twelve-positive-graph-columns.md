# Four signed natural root returns with nine to twelve remaining physical positive columns

Keep the four exact natural columns $j=97,98,99,100$ of R288, their **entire original** real 385-row signed centre $c^{32}_j=\sum_{l=97}^{128}t_{lj}C_l-P_{\le192}h_j^G(a)$, and the same fixed-height R200 mixed root states $C_l$. The true positive responses are $H_l=\mathcal H(e_l)(a)$ in the original selected physical normalization. For these four inputs alone, one may now leave only physical $l=97,\ldots,L$ of the graph error $H_l-C_l$ to be estimated radially. On all original unit right inputs the **additional joint two-primitive/two-mean error** from every other previously retained column $L<l\le128$ is:

| $L$ | Remaining positive unit columns | Joint upper |
|---:|---:|---:|
|104|8|.523|
|105|9|.023|
|106|10|.005056|
|107|11|.0002053|
|108|12|.00001499|
|109|13|.00000578|
|110|14|.000000755|
|112|16|.00000001464|
|116|20|.0000000000101|

The entries leave the original $c^{32}_j$ unchanged on every row. They can thus be used simultaneously with an actual signed propagation of precisely that centre. The R288 remainder for $t_{>128}$, $h^G_{>192}$ and the whole original CG difference's selected height remains below $7.36\,10^{-14}$ once, independently of the table. In particular $-P_Fh^G$ is already in $c^{32}_j$ and is retained with the same sign and input. These estimates do not certify the remaining positive columns, the negative radial residual of the centre or the full normalized high inverse.

## Common stable data in the discarded true and trial states

Fix $j,L$ and $t=P_{L<l\le128}(t_{lj})$, supported as indicated in the full physical stable space. Put $H=\mathcal H(t)(a)$ at fixed independent height zero and $C=\sum_{L<l\le128} t_{lj} C_l$. By linearity the root error in question is exactly $H-C$. Both have zero prescribed low even $1{:}96$. Both have the same actual high stable datum $t=v-M^{1/3}u$, with $M=4l$, including zero data above 128. This is R200's cubed high-port relation for each true algebraically selected odd trial coordinate. The low free odd and the running even mean of $C$ use their full R200 root cube. The true returned mean of $H$ is denoted by $z$.

Let $\zeta=M^{-1/6}t$, $T=\|\zeta\|$, and define $r_y=M^{-1/6}(v_y-t/2)$ for both $y=H,C$. The R179 homogeneous charged identity gives
$$
 E^2+2\|r_H\|^2+|z|^2/2\le T^2/2 .
$$
The low free odd root of the whole solution satisfies $\|u_{H,1:96}\|_{H^{-2/3}}\le A E$, $A=1.938748$, by R162. In the root difference the two identical halves of $t$ cancel. Its two high coordinates are $M^{-1/6}(r_H-r_C),M^{1/6}(r_H-r_C)$. Thus their entire squared physical weak norm uses the diagonal
$$
 d_l=(4l)^{-1/3}(1+16l^2)^{-2/3}+(4l)^{1/3}(1+16l^2)^{-1}
       \le 2(4l)^{-5/3}.
$$
In the orthogonal low-odd, mean and high coordinate space,
$$
 \|H-C\|_{H^{-2/3}\oplus H^{-1}}
 \le \frac{A}{\sqrt2}T+
    \left(\|u_{C,1:96}\|_{H^{-2/3}}^2+|\Pi C_2|^2+
           \sum_{l=97}^{192} d_l |r_{C,l}|^2\right)^{1/2}.                   \tag{1}
$$
Indeed the unknown term has squared norm at most $A^2 E^2+|z|^2+2\,388^{-5/3}\|r_H\|^2\le A^2 T^2/2$, using $A^2>2$. The known vector in (1) uses the same $t$ with its sign before taking absolute bounds. Only this **known** trial half ends at 192. The true $r_H$ extends to infinity.

The interval computation uses the R288 complete signed stable input, with its original R271 shear enclosures, and the two original 394240-byte common R200 root cubes. The exact real even root rows, including the independent mean, come from those matrices. It sums the signed products first to bound each $C$ row, evaluates $r_{C,l}=(4l)^{-1/6}(C_{2,l}-t_l/2)$, and includes every term of (1). Enclosing $C_{2,l}$ and $t_l$ separately here enlarges a valid bound. In particular no small estimate on $H$ alone replaces a charge on the actual trial $C$.

Multiply (1) for each raw $j$ by the full R150 negative joint gain $15.85$ and by $(1+16j^2)^{2/3}$ from the normalized real natural coordinate. Each such coordinate already includes both original Fourier signs and the true $n^{7/6}$ in $t_{lj}$. Sum the four upper squares, take their square root, then use the R277 whole original right norm $1.019$. This requires no orthogonality at the waist and no replacement of the two angles, the earlier projections or the diagonal outer scalar in the true right normalization. Since only the $97{:}128$ fixed-height graph error in R288 was partitioned, one does not insert a new selected-height response for this finite slice or make any change to the signed negative centre.

The directed source `astra-fa7bea82-positive-joined-stable-reduction.py` has SHA256 64104c6caf0d2fb36a066bcb2e673bd8d15ece519e28f2eefc4c35e2796b216b. Its inputs are `positive-input/r288-complete-root.json`, SHA256 cfb04e8352dbf6ea44f1509f594b2dbfd7e76f66fb7e70624d7d928164e1854d, and `waist-input/selected-anchor-cache/anchors` containing R288's two original raw cubes. At 192-bit Arb precision it emitted `positive-input/r292-stable-reduction.jsonl`, 8704 bytes, SHA256 95818e25b350bcd7b1609460a94e2dc7577566f56f1be8d0dc08bd0fe32fb99a. The strict rational receiver `astra-fa7bea82-positive-joined-stable-prices.py` (SHA256 bc52bb56e320d650d634da07200d37c8b82cb1d9bf80401047c8efb157aeff25) compared all twelve exact dyadic limits to the proposed decimal gates, including the three lower cutoffs 100,102,103. Its full 234-byte stdout `positive-input/r302-strict.txt` has SHA256 11e3a0b9c0632c324e0be5f63c263b79b7cd4a66223ba48e2e0d2bbcb8af7388.
