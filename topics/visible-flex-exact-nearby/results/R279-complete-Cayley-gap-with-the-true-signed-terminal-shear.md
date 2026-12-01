# R279. A complete Cayley gap for the ordinary reflected model with the true signed terminal shear

Let $P_J$ on the quarter-period circle retain both Fourier signs of all ordinary labels $j\ge J$, $J\ge97$. Use WCS.1–7 and the actual selected $\nu=2\beta_*$, rotation $\Omega=\pi\rho/2$, phases $a,b=a+\Omega$ and $Z=i\Pi_+-i\Pi_-$. Use the real even natural numbers $\gamma_j=t_{B,j}/t_{A,j}$ from R271. Define a specific comparison on the **ordinary angle** by its diagonal $\Gamma e_{\pm j}=\gamma_j e_{\pm j}$. On $X_{b,J}^s=P_J\operatorname{Fix}(-ZR_b)$ take
$$
 M^\Gamma=Q_a(1+\nu I)(1-Z\Gamma),\qquad Q_a=(1+R_a)/2 .
$$
Its output is in $Y_{a,J}^s=P_J\operatorname{Fix}(R_a)$. The model is real. For its original WCS normalized complex basis in each pair of signs, with $n=4j$ and $t=\nu/n$, its scalar is
$$
 q_j^\Gamma=\tfrac12[(1-it)(1-i\gamma_j)
                 +i e^{in\Omega}(1+it)(1+i\gamma_j)] .
$$
Indeed the input is $(e^{inx}+i e^{inb}e^{-inx})/\sqrt2$ and the read basis is $(e^{inx}+e^{ina}e^{-inx})/\sqrt2$. The fixed WCS phase change gives one real scalar on the corresponding two real lines. Before taking absolute value, the sum has phase $e^{in\Omega/2+i\pi/4}$ times a real number. Hence, exactly,
$$
 |q_j^\Gamma|=\sqrt{1+t^2}\,|\sin x_j+\gamma_j\cos x_j|,\qquad
 x_j=\pi j\rho+\arctan t-\pi/4.                                      \tag{1}
$$
The sign on $\gamma$ uses R271's incoming $\sigma=+$ wave, whose phase $\Phi_+$ is $X_-$ and whose factor is $1-i\epsilon\gamma$. The $\sigma=-$ reflected wave has its opposite sign.

**All-mode bounds.** Put $g_j^\Gamma=1/(4j|q_j^\Gamma|)$. On every $j\ge97$ one has
$$
 \sup g_j^\Gamma<1.275676,\quad
 \sup g_j^\Gamma/n<.000593962,\quad
 \sup (g_j^\Gamma)^3/n<.000539119,\quad
 \sup g_j^\Gamma/n^{1/3}<.081389 .                                  \tag{2}
$$
Thus every block is invertible and the inverse has one derivative of loss, with homogeneous one-primitive cost bounded by the first number. The exact maximum of the Bessel $H^{s+1}\to H^s$ inverse multiplier is $\sup 1/(\sqrt{1+n^2}|q_j^\Gamma|)$ and obeys the same upper. In particular $M^\Gamma$ from its graph domain $\{x\in X_{b,J}^s:M^\Gamma x\in Y_{a,J}^{s+1}\}$ onto $Y_{a,J}^{s+1}$ has this bounded inverse in the $H^s$ norm.

| $j$ | Directed interval for $g_j^\Gamma$ |
|---:|---:|
|99|$(.0607224,.0607400)$|
|190|$(.1573936,.1574904)$|
|401|$(.9496910,.9527147)$|
|692|$(.7708116,.7726481)$|
|1314|$(.3419472,.3422846)$|

The certified list containing all labels $97\le j\le2240$ with $g_j^\Gamma>1/32$ is $99,110,150,190,230,321,361,401,441,652,692,732,983,1023,1314,1645,1936$. On the entire tail $j\ge693$, the last three uppers of (2) improve respectively to $.000065123,.000007630,.019687$. On $j\ge2241$ they improve to $.000009200,.000000795,.009261$. These are upper bounds on the indicated norm, including the whole infinite tail.

**Finite certification.** The source uses the original quadratic irrational $\rho=(5831714953207175+\sqrt5)/21212218271020390$ and the entire original enclosure $18.478324305027005\le\beta_*\le18.478338742519616$. For each $97\le j\le65536$ bound the denominator first by the lower $\sqrt{1+t^2}(|\sin x_j|-G_j|\cos x_j|)$, where $G_j$ is the smallest of the proved R271 zero-, $n^{-4/3}$- and $n^{-2}$-order uppers on that label. When this lower does not certify $g\le1/32$, insert the true signed interval into (1); ten specified labels are always included in the signed calculation. For each of the stored R271 signed labels use its original four real/imaginary pairs with the R271 realness proof. For any other needed label evaluate the R271 short Volterra integral using $k=n^{-2/3}$, $L=1/2000$, $h=L/k$. With $A={\rm Ai}$, $I_l=\int_0^h y^l A(y)^2dy$ and $E=A'(h)^2-hA(h)^2$, use
$$
 I_0=A'(0)^2-E,\qquad 3I_1=A(h)A'(h)-hE-A(0)A'(0),\qquad
 I_2\le\min(hI_1,A(0)^2/[4(-A'(0)/A(0))^3]).
$$
Use the R271 true ratio enclosure
$$
 \beta_n/k^2\in\pi[V I_0+kV'I_1+[-1,1]3830956\,k^2 I_2/2]\,
 {1-[0,\min(276L^2/2,4\cdot276Lk)]\over 1-[0,4\cdot276Lk]} .
$$
Formula R271 (3) with its real $v_0=0$ then gives $\gamma_j$ using the actual WUA constants including $V'$ and $z_0$. Their decimal hulls are the outward root receipts of R265/R271. A positive lower bound on the resulting $|q_j^\Gamma|$ is checked wherever the signed formula is used. This only computes new sheared denominators at the selected finite labels. The former complete unmodified gap certificate enters as an input.

**Passed finite cut and complete infinite tail.** The inequality
$$
 n|q_j^\Gamma|\ge 1/g_j^{\rm old}
                -\sqrt{1+(\nu/n)^2}\,(n^2|\gamma_j|)/n
$$
follows directly from (1). Use $.573$ on $65537\le j\le 2^{20}$ and $157286400/123298349$ on $j\ge 2^{20}+1$ from ASQ15/16, including every original congruence case. The true R271 shear bounds $n^2|\gamma_j|<15182.993$ and $47.341$ apply on these two ranges respectively; the source uses their original stored binary64 outward uppers. On $j\ge2^{34}$ ASQ16 gives the stronger $g_j^{\rm old}\le3/5$. The reciprocal lower bounds on the three ranges are $g_j^\Gamma<.592669,1.275676,.600000001$. The positive majorant decreases with $n$ within each range. Dividing by the least $n$ supplies each primitive and root-weighted bound on the full range. The remaining $j\le65536$ are individually covered.

The physical input $a'=t_A a$ in R278 lives on the natural root angle. Both actual signed branches have the natural shear before their true characteristic densities, $T_F^{-1}$, the two original projections and the common normalization in their specified orders. To use (2) in a new full graph requires bounding the difference to that ordered physical action, including the conjugated shear, every finite crossing, the means and positive response. The numeric coordinate bound R252 is for the original inverse and does not automatically transfer to this comparison.

The directed source is **astra-fa7bea82-physical-cayley-shear.py**, SHA256 **89742e365906e0c41d13cea19540b4f05944af85687f66b887e48ec88fbae8e6**. It reads the complete 4954-byte R271 receipt with its original SHA256 **6e9fb6ddad23c4f8bb86bacdad8fa15269dd4ce3b40cf3fc541886a2c6fea45a**. Python 3.12.14, python-flint 0.9.0, 192-bit Arb. The whole 3529-byte result is SHA256 **2a457577aa77a29337659f693b7bd212293b07ff4a481653a45d82237c7ce4aa**.
