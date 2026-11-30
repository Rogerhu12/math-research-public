# The indexed second differential has the same specified double-pole direction

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

沿用固定 E=389a1、充分大超奇异 p、原完整 projective q frame、H-quotient X 和原指标 I。所有 Weil 分支、实际箭和水平 389 旗都保留。以下是原 indexed 源的具体主部结论，尚不是完整 Picard 平均非零。

## The same principal part on the indexed source and its old-orthogonal pairing

Write eta=f_I on the full H-quotient X in characteristic p. The complete source h_I is its primitive and H_I is its corrected second function. The previous integral old-orthogonal result proved ker(i -> d_i^* f on the full q frame)=the line of constants. In particular I is nonconstant and f_I is nonzero. Alternatively, at a Tate cusp with the q-multiplicative line at infinity the q unipotent directions give first coefficients equal to a common unit times zeta_q^a. A relation between all lines is preserved after the affine diagonal permutations of every nonzero frequency, using all Weil components. Additive Fourier inversion in characteristic p, with q invertible, makes all affine coefficients equal. Moving the line at infinity proves they are all equal; conversely their sum vanishes by a_q=0. The full primitive descends through the etale H-torsor with all its pole orders unchanged.

It follows that C Omega(f_I) itself, on X, has a nonzero double pole and the above principal part -2 alpha_x dt/t^2. Its double-pole principal part has a canonical simpler primitive modulo regular functions, namely 2 alpha_x/t. Changing uniformizer alters this primitive only by a regular function; adding a simple-pole term to the differential does not alter the displayed leading primitive. Its boundary in H^1(O_X) is therefore 2 e_F with the same Cech sign convention for the pth roots of the polar parts of h_I as in the old-orthogonal result. In particular the original integral tester s on X has
  < boundary of the primitive of the double-pole part of C Omega(f_I), s >=2 <e_F,s> != 0.
This recovers the actual old-orthogonal pairing from a descended, specified meromorphic differential on the tame quotient. The previously established wild difference (gamma-1)J=-2h_I on the second Igusa layer is a distinct reading. The fixed-level two-dimensional multiplicity statement has not been extended to the varying full q-level generalized Hecke block. In particular no claim that C^2 Omega(f_I) is nonzero on that new block follows just by applying the unmarked-level assertion. The calculation with s requires its proven Serre pairing and does not assert Cs=0.


## Transport of the same fixed coefficient through every actual arrow

Let b_0 be the nonzero coefficient proved in [the native fixed-level calculation](R1084-native-second-differential-corrected-cartier-nonzero.md). Its proof located the entire class of C Omega(f) modulo simple poles in the original Hecke block, not only one projection of that class. Consequently, on the fixed curve,

  C Omega(f)-b_0 Vf belongs to H^0(Omega(S)).

For each genuine q-isogeny arrow the native identity gives

  C Omega(d_i^*f)-d_i^*C Omega(f)=C((j(q)+2K_i)d_i^*f).

The actual [Hasse counterterm](R1084-tame-hasse-counterterm-actual-edges.md) K_i has at most a simple supersingular pole and is regular at cusps; its product with the holomorphic differential has the same bound. Cartier preserves the simple-pole bound. The canonical predecessor V commutes with the genuine prime-to-p pullback, since d_i^*zeta=q zeta and q is in F_p^x. Pullback is etale at fine supersingular points. Thus every actual arrow satisfies

  C Omega(d_i^*f)-b_0 V(d_i^*f) belongs to H^0(Omega(S)).

Summing with the original F_p-valued coefficients I and descending through the etale H-torsor proves

  C Omega(f_I)-b_0 V f_I belongs to H^0(X,Omega(S)),  b_0 !=0.

This is an equality of actual principal parts on the whole indexed curve. It does not use multiplicity one on that varying level. After another Cartier operation, the unspecified simple-pole term can contribute holomorphic terms, so this statement alone does not prove that the original Hecke projection of C^2 Omega(f_I) is nonzero. Likewise it does not turn the old-orthogonal tester into a Cartier-zero differential.

The integral boundary and tester used above are exactly those of [the old-orthogonal construction](R1084-integral-old-orthogonal-differential.md) and [the global Igusa second moment](R1084-global-igusa-second-moment.md). The full corrected marked Picard nonvanishing remains unpaid.
