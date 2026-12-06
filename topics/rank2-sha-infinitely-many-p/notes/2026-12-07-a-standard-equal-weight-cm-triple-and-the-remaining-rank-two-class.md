# A standard equal-weight CM triple and the remaining rank-two class

At tame levels $10404,867,867$ the newvector integral at 17 is $25/2304$, giving $850$ in Hsieh's normalisation. The projected $E_{17}$ diagonal class still requires a nonvanishing theorem.

## The two characters in the original theta product

Write $K=\mathbf Q(\sqrt{-3})$, $E^{(j)}:y^2=x^3+17^j$, and let $\psi_j$ be the Hecke character of type $(1,0)$ of $E^{(j)}$, with the orientation of R1201. Thus $E^{(1)}=E_{17}$, $E^{(2)}=E_{289}$, $E^{(3)}=E_{4913}$. Put $\eta=\psi_1/\psi_2=\psi_2/\psi_3$. It has order six, is trivial on rational idèles and satisfies $\eta^c=\eta^{-1}$. Indices on $\psi$ can be read modulo six, with $\psi_2\eta^a=\psi_{2-a}$.

R1201 fixes a vector in the Jacquet–Langlands transfer of $E_{289}$ to the definite algebra $B=(-3,-1)$. Its compact torus character is $\eta$. R1202 and R1205 use $f(w)=F^*(w_{\rm old}^{-1},1^{\rm old})$ on old quaternion units, extended by zero. With $w=u+Jv$ in right $K$-coordinates, $aw=au+J\bar a v$ and $wa=ua+Jva$. Consequently the labels of two independent unary Fourier characters $(\rho,\sigma)$ obey
$$
                 \rho\sigma^c=\eta^{-1},\qquad \rho\sigma=\xi.
$$
Here $\xi$ is the joint right character. See [R1201](../results/R1201-the-actual-e289-jacquet-langlands-tree-and-antisymmetric-slopes.md), [R1202](../results/R1202-the-original-center-as-two-harmonic-theta-coefficients.md) and [R1205](../results/R1205-the-full-original-mellin-derivative-on-the-fixed-e289-line.md).

Take the right character $\xi=\eta^3=\chi_{17}\circ N_{K/\mathbf Q}$, where $\chi_{17}$ is quadratic of conductor 17. Its toric factors both equal $L(\psi_5,1)$. Among the six powers of $\eta$, each other choice has a vanishing central factor. For exponents $0,\pm1,\pm2$ one can use respectively $E^{(2)},E^{(1)},E^{(4)}$, all of positive rational rank, and the analytic-rank-zero theorem. The point $(42,397)$ on $E^{(4)}$ passes the Lutz–Nagell nontorsion test.

Test the right projector by the toric period on the compact translates of $F^*$. At 2 and 17 the depth-zero finite cuspidal type restricted to the nonsplit torus is its regular representation minus the two inducing characters. At 2 the target is trivial and the omitted characters are the nontrivial cubic pair, at 17 the target is quadratic and the omitted characters are cubic. At both places the source $\eta$ line also occurs. Since the local torus is compact modulo the center, toric multiplicity one puts the source vector in that irreducible compact type. Its compact orbit therefore reaches the target functional. At 3, $B_3^\times=K_3^\times\mathcal O_{B,3}^\times$, so a nonzero toric functional on the local representation cannot vanish on all compact translates. Away from $2,3,17$ the unramified test is spherical. At infinity the quaternionic weight is trivial. Twisting to $E^{(5)}$ replaces $\eta^3$ by the trivial toric character. Its base-change sign is $+1$ since $E^{(5)}$ is isogenous to its $K/\mathbf Q$ twist. The Tunnell–Saito sign product then forces the division-algebra choice at 3. Waldspurger's period square uses $L(\psi_5,1)^2$. This tests the compact orbit; an individual unary pair needs its own projection.

Within this block the equations above have exactly the solutions
$$
                    \rho=\eta\tau^{-1},\qquad \sigma=\eta^2\tau,\qquad \tau^c=\tau
$$
among the allowed ray characters (subject to the original unit conditions). In particular $\rho/\rho^c=\sigma^c/\sigma=\eta^2$. Both inductions are cuspidal.

## Reversing the presentation of the second unary factor

The complementary weights in R1213 are $1+s,1-s$. On the $p$-depleted second series the identity $\langle\bar v\rangle^s\langle Nv\rangle^{-s}=\langle v\rangle^{-s}$, followed by $v\mapsto\bar v$, gives
$$
               \theta_{\sigma}^{[p]}(-s)=d^{-s}\theta_{\sigma^c}^{[p]}(s).
$$
Here $d^{-s}$ multiplies the coefficient of $q^n$ by $\langle n\rangle^{-s}$ for $p\nmid n$; the same conjugation must be applied to residue restrictions. In the fully depleted ordinary product the depletion on the first factor can be dropped after ordinary projection, by $U_p((V_pG)H^{[p]})=0$.

With $\tau=1$ select the equal-weight Hida families based at
$$
             (f,g,h)=(f_{289},\theta_\eta,\theta_{\eta^{-2}}).
$$
Write $\lambda_0=\psi_2,\lambda_1=\eta,\lambda_2=\eta^{-2}$ in the type-$(1,0)$ convention; taking dual characters throughout gives Castella's Galois convention. The diagonal has moving variable $W_1$ and $W_2=0$ in the coordinates centered at the weight-one points. The four labels of his Proposition 3.3.1 are as follows.

| Tame Hecke character | Curve | Katz variable on this diagonal |
| --- | --- | --- |
| $\lambda_0\lambda_1\lambda_2=\psi_3$ | $E_{4913}$ | $W_1$, inversion |
| $\lambda_0\lambda_1^c\lambda_2^c=\psi_1$ | $E_{17}$ | $W_1$, direct |
| $\lambda_0\lambda_1\lambda_2^c=\psi_5$ | $E^{(5)}$ | $0$, inversion |
| $\lambda_0\lambda_1^c\lambda_2=\psi_5$ | $E^{(5)}$ | $0$, direct |

Castella's switched Selmer condition (1.4) selects the second row. The complementary presentation selects frozen $E^{(5)}$. The finite $p$-regularity condition on the two unary forms is just $\eta^2(\mathrm{Frob}_{\mathfrak p})\ne1$. This holds at positive density among split primes by Chebotarev for $K(\sqrt[3]{17})/K$. Both projective images are $S_3$ with unique quadratic inducing field $K$. Both nebentypes are its quadratic character. The weight-two CM form is ordinary and residually distinguished at sufficiently large split primes.

## The common-level vectors and the local integral

The levels are $10404=2^2 3^2 17^2$, $867=3\cdot17^2$, $867$. For the unary forms use $|D_K|N(\mathrm{cond}(\eta))$, respectively the same formula for $\eta^{-2}$; the tame Kummer characters have conductor $17\mathcal O_K$. Hsieh's level adjustment (3.3) therefore gives $d_f=d_h=1,\ d_g=2^2\cdot3=12$. At both 2 and 3 the first conductor is strictly largest and the other two agree. At 17 all three are equal. Thus use $f,V_{12}g,h$, with $V_{12}g(q)=12g(q^{12})$ in Hsieh's normalisation. Pair the second vector times the depleted, weight-adjusted third vector against the ordinary $f$-functional.

At 2 and 3 Hsieh's Case (Ia) applies: the shifted principal series has an unramified inducing character. At 3 the quadratic extension is ramified but the inducing character is unramified, so the local induction splits into characters over the rational Weil group. Propositions 6.3 and 6.12 give nonzero factors and their interpolation. At 17, an inert prime of $K$, all three representations are depth-zero supercuspidals. Here Hsieh's (sf) fails. Castella's proof of Proposition 3.3.1 removes it for principal series at the ramified unary places.

Put $G=\mathrm{PGL}_2(\mathbf F_{17})$, $H=\{\operatorname{diag}(z,1):z\in\mathbf F_{17}^\times\}$. Conjugating the three conductor-two newlines by the same diagonal translation realizes each as the $H$-fixed line of its depth-zero cuspidal type. Indeed the inverse image of $H$ modulo 17, up to center, is the common conjugate of $K_0(17^2)$ inside the maximal compact. In a cuspidal type the split torus acts regularly. Normalized matrix coefficients for the compactly induced model are supported on the center times this maximal compact, up to the common conjugation. The three nonsplit-torus exponents of the inducing characters of $G$, modulo inversion and with a common generator in the quotient of order 18, are $6,3,6$. They are read off from the cubic character of $E^{(2)}$, the sextic $\eta$, and the cubic $\eta^{-2}$. Write $\chi_j$ for the finite cuspidal character of exponent $j$, and $m_j(x)=|H|^{-1}\sum_{h\in H}\chi_j(xh)$. This is the unit-length newline matrix coefficient since the $H$-averaging projector has rank one. With maximal compact volume one the raw triple integral is
$$
 {1\over |G|}\sum_{x\in G}m_6(x)^2m_3(x)
       ={217600\over 4896\cdot16^3}={25\over2304}.
$$
Unramified twists leave the character calculation unchanged on the compact. The product of the central characters is one after the critical twist. Any common quadratic unramified determinant character is one on the center times the compact. Thus the same integral works at the weight-$(2,1,1)$ specializations with arbitrary wild characters at $p$.

For the normalisation in Hsieh (2.17), (3.23), (3.26), (3.29), the dual Atkin–Lehner newvector factors and adjoint factors cancel between the normalized integral and $B_{\Pi_{17}}$. The new Whittaker diagonal is $1_{\mathbf Z_{17}^\times}$ since the standard local $L$-factor is 1, and its Whittaker pairing with its central-character dual is 1. All four induced triple factors are ramified at 17. With $|N|_{17}=17^{-2}$ this gives
$$
  \mathcal I^\star_{\Pi,17}
  ={25/2304\over |N|_{17}^2\zeta_{17}(1)\zeta_{17}(2)L_{17}(1/2,\Pi)}
  =17^4(1-17^{-1})(1-17^{-2})\,{25\over2304}=850 .
$$
This integer computation was run in JavaScript. It uses $\mathbf F_{17^2}=\mathbf F_{17}[t]/(t^2-3)$ and the cuspidal character table. The leading nonzero entry normalises each matrix.

~~~js
function compute17() {
  const q = 17;
  const mod = x => (x % q + q) % q;
  const key = ([a, b]) => a + q*b;
  const multiply = ([a,b], [c,d]) => [mod(a*c+3*b*d), mod(a*d+b*c)];
  const logs = new Map(), roots = new Map();
  let x = [1,0];
  for (let k = 0; k < 288; ++k) {
    logs.set(key(x), k);
    roots.set(key(multiply(x,x)), x);
    x = multiply(x, [1,2]);
  }
  if (logs.size !== 288 || key(x) !== 1) throw Error("field generator");
  const cubic = [2,-1,-1], sextic = [2,1,-1,-2,-1,1];
  function characters(a,b,c,d) {
    const trace = mod(a+d), disc = mod(trace*trace-4*(a*d-b*c));
    if (disc === 0) return b===0 && c===0 && a===d ? [16,16] : [-1,-1];
    const [u,v] = roots.get(disc);
    if (v === 0) return [0,0];
    const k = logs.get(key([mod(9*(trace+u)),mod(9*v)]));
    return [-cubic[k%3],-sextic[k%6]];
  }
  let count=0, sum=0;
  for(let a=0;a<q;++a) for(let b=0;b<q;++b)
    for(let c=0;c<q;++c) for(let d=0;d<q;++d) {
      if ((a||b||c||d)!==1 || mod(a*d-b*c)===0) continue;
      let first=0, second=0;
      for(let z=1;z<q;++z) {
        const [v,w]=characters(mod(z*a),b,mod(z*c),d);
        first+=v;
        second+=w;
      }
      ++count;
      sum+=first*first*second;
    }
  if (count!==4896 || sum!==217600 ||
      sum*2304!==25*count*16**3) throw Error("local integral");
  return [count,sum,count*16**3];
}
console.log(compute17());
~~~

## What the factorisation can establish

BSV Theorem A gives a reciprocity law for the balanced class and the regulator on the **chosen common-level vectors**, under their Assumptions 1.1 and 1.2. Those assumptions on weight one and the characters hold above. Their section 5 specifies level degeneracy maps.

Hsieh's ordinary construction and Corollary 3.13 express the square using the local integrals before the tables of section 6. On Castella's wild weight-one tests the missing entry is 850. On fixing $f$, the predicted comparison (up to a factor invertible near the origin over $\mathbf Q_p$) is
$$
   \mathscr L_{\rm mark}(W,0)^2 \doteq
   \mathcal K_3^\iota(W)\mathcal K_1(W)
   \mathcal K_5^\iota(0)\mathcal K_5(0),
$$
where $\mathcal K_j$ is the central anticyclotomic Katz branch for $\psi_j$. Castella (3.9)–(3.12) give the Hecke factors, $p$-Euler factors and period comparison to use. To assert a global identity in the precise original normalization, one must transport Hsieh's ordinary Petersson formula to this common-level mark, include the two analytic units from 2 and 3 and the period of $f$, and compare the individual unary projections and degeneracy maps with the quaternionic selector. 

Even with the displayed analytic identity, its moving rank-two factor has an unknown second coefficient. The remaining factors are nonzero at zero. $E^{(5)}$ and $E^{(3)}$ are [10404.h2 and 10404.i4](https://www.lmfdb.org/EllipticCurve/Q/10404/). R295 gives the same derivative test for the original measures and R1205 identifies $D_p=G_H(0)G'_S(0)$ on the original ordinary line. The same unknown occurs on both sides. Differentiating a big regulator also differentiates its class, which may vanish at the origin.

Since $\eta^{-2}=\eta(\chi_{17}\circ N)$, one can transfer $\chi_{17}$ to $f$. The resulting Artin pair is $g,g^\vee$ with weight-two form $E^{(5)}$. This is the adjoint $(0,2)$ case of [Darmon–Rotger, section 4.5.1](https://doi.org/10.1186/s40687-016-0074-9). Write $e=\mathrm{Frob}_{\mathfrak p}(17^{1/6})/17^{1/6}$. The sextic twist isomorphism and its pullback on the invariant differential give $\eta(\mathfrak p)=e$. The unit branch in positive weights picks $\alpha_g=\eta(\bar{\mathfrak p})=e^{-1}$, hence the two equal roots after untwisting carry their labels $(\alpha_g,\beta_h)$ in the dual convention $\beta_h=\beta_g^{-1}$.

Let $u=17^{2/3}$. The isomorphism $\Phi_u(x,y)=(u^2x,u^3y)$ sends $E_{17}$ to $E^{(5)}$ and $\Phi_u^*\omega_5=u^{-1}\omega_1$. Thus the projected logarithm of $\Phi_u(P)$ has unique active Frobenius character $e^{-4}=e^2=\beta_g/\alpha_g$. For $P=(-2,3)$ and $Q=(4,9)=-((-2,3)+(-1,4))$, which are independent by R294 and this group-law identity, the enhanced regulator in the indicated entry of the section 4.5.1 table therefore pulls back, up to the nonzero common scalar, to $(\log_p P)Q-(\log_p Q)P$. This is a nonzero **global** vector with zero localization. Relating it to the specialized class is their Conjecture 3.12, with a suitable test-vector projection. Its proportionality with a nonzero scalar for these marks remains open.

Over $L=\mathbf Q(\sqrt[3]{17})$, $S=\rho_g(c)$ for complex conjugation $c$ commutes with $G_L$ at weight one. Pairing with $S$ sees the trace-free summand $\operatorname{Ind}_K\eta^2$. This extra operator does not extend even modulo $s^2$ along the equal-weight family. On $G_{LK}$ the original representation is scalar, whereas the derivative of $\rho_s(x)S\rho_s(x)^{-1}$ is $\ell_{\rm ac}(x)\operatorname{diag}(1,-1)S$, with $\ell_{\rm ac}$ the nonzero logarithm of the ratio of the inducing weight characters. No first-order correction to $S$ can cancel it on $G_{LK}$.

### Primary references

- M.-L. Hsieh, *Hida families and p-adic triple product L-functions*, especially (2.17), sections 3.4–3.8, sections 5–6 and Propositions 6.3, 6.12. [Author's text](https://www.math.ntu.edu.tw/~mlhsieh/research/TRIPLE3.pdf)
- F. Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, Theorems A and B, Proposition 3.3.1, equation (1.4) and section 6. [Author's text](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf)
- M. Bertolini, M. A. Seveso and R. Venerucci, *Reciprocity laws for balanced diagonal classes*, Assumptions 1.1–1.2, Theorem A and section 5. [Published text](https://doi.org/10.24033/ast.1176)
- V. Vatsal, *Test vectors for some ramified representations*, section 1 and the finite cuspidal type calculation. [Preprint](https://arxiv.org/abs/1806.07856)
