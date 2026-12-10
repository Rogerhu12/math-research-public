# Measured switch energies on the complete eight, nine and ten dimensional tests

Use the real [physical matrices and integer orthant argument](R634-eight-and-nine-physical-directions-with-both-complete-optical-arms.md), including both original inputs, the same drift artifact and the same ordering. The first eight incident pairs are unchanged.

## The same full optical arms with the measured switches

Pass $\texttt{resolved-cap-pressure-heads.json}$ from the indicated drift artifact as the optional third argument. The [switch arm evaluator](../notes/r508_physical_material_integral/r634_physical_switch_arms.mjs) reuses the original root, polar, transport and two-edge continuation. Only its real strong incident estimate and its complete opposite weak test are refined.

| Dimension | $\|B^{-1}\|$ | Northern load through $B^{-1}$ | Southern load through $B^{-t}$ | Real joint return |
|---:|---:|---:|---:|---:|
| 8 | .434066 | 71.056940 | 1.030773 | 142.633208 |
| 9 | .790411 | 106.896388 | 1.652733 | 227.206090 |
| 10 (append south 10 and north 15) | 1.254228 | 164.341468 | 2.735201 | 456.748443 |

The corresponding returns divided by $\sqrt3$ are below 82.350, 131.178 and 263.704. All table entries are upper bounds.

Use the complete angular pressure bands with maxima $m_i=0,1,2,3,4,7,15,\ldots,2^{23}-1$ and minima $l_i$. Write $W_i,T_i$ for their measured weak and strong switch costs. If $\|v_i\|\le x_i$, a simultaneous bound $E(x)$ on $\sqrt{H[v]}$ is the smaller of the whole tent bound $\sqrt{\sum k(m_i)x_i^2}$ and each of
$$
 \sqrt{\sum_{i<L} A_i x_i^2}+\sqrt{\sum_{i\ge L}k(m_i)x_i^2}.
$$
Here $A$ is one of the four joint diagonal majorants of the actual even-mode compression through order 15 or 63. They come from the complete measured pressure matrix using positive weighted row sums. The triangle inequality in the full positive form pays every cross term. The real problem is reflection symmetric; only the even material sector pairs with these launched even waves. All signed optical frequencies remain in the subsequent continuation.

First take an arbitrary curvature test of unit $H^{1/3}$ norm at the opposite turn. Its material pullback has $H^{1/3}$ norm below 1.69 and mass norm below 1.42. For a majorant ending immediately before order $m$ the squared energy factor, before 1.69, is at most
$$
 \max_{i<L}\frac{A_i}{(1+l_i^2)^{1/3}}+
 \frac{R+J(D/l+100l)}{(1+m^2)^{1/3}}+
 \tfrac32JD^{2/3}(9c/6)^{1/3},\qquad l=.00589998.
$$
This uses the original material tent estimate on the complement and Cauchy–Schwarz between the two disjoint Sobolev norms. Denote by $s$ the resulting bound on $\sqrt{H[h]}$. For the positive pressure $p=Hh$, duality gives $\sum_{i}W_i\|p_i\|\le s E(W)$ on the finite bands. Indeed choose $v_i$ aligned with $p_i$ and of norm $W_i$; this invokes positivity for the single complete test $v$. For a unit mass pressure the corresponding bound is $\|W\|_2$. The original infinite dyads contribute at most $t=1.47$ south and $t=.67$ north to these constants, by the unrestricted tail in the original arm evaluator; every tent weight there exceeds one. Subtract the shift $Rh$ and include the pure height wave. This bounds the full weak test by
$$
 s(E(W)+t)+1.42R(\|W\|_2+t)+5.4G_0
 <1500.821\quad(S),\qquad <883.884\quad(N).
$$
These are complete opposite reactions, with the component of zero angular frequency present.

For the named incident take its true pressure minus the 129 retained coefficients. Its actual $r,b$ include the literal tail. For $K=2^{14},2^{15},2^{16}$ set $x_i=T_i$ below $K$, zero otherwise. The same aligned-test argument gives a strong pressure contribution below $K$ at most $rE(x)+b\|x\|_2$. On bands between $K$ and $2^{16}$, the retained pressure is zero, and the complete analytic pressure has mass at most $\Phi\exp(-.0004l_i)$, where $\Phi$ is the original Hardy norm of this incident. Pay the sum of these masses times $T_i$, then pay the original infinite strong tail at $2^{16}$ once. Minimize these complete bounds and the original bound before adding the literal middle field and all distributed forcing. The original two-edge analytic and curvature-to-material estimates now use this strong price and the newly certified opposite weak price in the same real Wronskian. The final integer orthant checks use both returned full arms, with 512 sign representatives in the ten-dimensional case.


## A simultaneous repartition including the new reactions

Repeat [the full exchange comparison](R634-exchanging-actual-magnitudes-in-the-signed-return.md) directly on the same original 37380 roster with charge $83hh^t$ and the new eight-direction bounds above. In the same order take

    3340.87554 2307.9112 1726.84297 1439.99276 824.6004 1006.45046 636.69995 427.32548 122.49133 71.39138 18.37138

All still lie below the initial cuts. For the same rounded lower matrix $A$, with $147$ replaced by $83$, use

|Group|$u$|$v$|
|---|---:|---:|
|0|7140782|317426744|
|1|8132806|355957886|
|2|8567800|374411996|
|3|8629554|376720010|
|4|12554108|547331331|
|5|5376864|234794586|
|6|6771263|295577510|
|7|29360763|1253574956|
|8|53179732|2159266489|
|9|44659100|1766616338|
|10|39912486|1163986853|
|E|1353592410|25395007200|

Direct rational multiplication gives $(A-.02I)u>997770\,\mathbf1$, $Av-10^{11}h>95750\,\mathbf1$. Thus $\eta<.00323319$, $\|A^{-1}h\|<.256236$, $r<.190037$. With the new $X,Y$ the same two-row Frobenius bounds are below **31.88**, **263** and **283** respectively. On the original inputs of run 48539611437 the [roster reader](../notes/r508_physical_material_integral/r634_three_wave_first_return.py) with these cuts and expected length 31782 removes $422,212,150,145,231,38,63,885,3284,119,49$. The retained and eliminated LF lists have SHA-256 5e64076494b6515539946f502a673a9db474473940f78935f18797aa96b972b6 and 02cd04e6f4c5c5d41919f5970fc3ef434afa05a7bac30c48880f133d72afaed3. The dimension with the three controls is now $31782+3-8=31777$. This returns two of the preceding eliminated magnitudes and solves four new ones. This full remainder and its nonlinear use still need a proof.
