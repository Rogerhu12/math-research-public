# Complete real signed ray prefixes at the R607 lock

For either characteristic direction of the true R607 field, let
\(p_\sigma(s,\xi)=\int_0^s U(v,\xi+\sigma v)\,dv\), with the complete
cosecant-subtracted potential, both true labels and all narrow sleeves.
The refined directed consumer of the saved physical covers proves
\[
 \sup_{\sigma,s,\xi}|p_\sigma(s,\xi)|<297.264202.
\]
On the physical southern and northern half-intervals the corresponding
inward primitives are bounded by \(104.976666\) and \(258.345864\).
The complete integral along either ray is separately \(<38.918339\).
These are bounds on the actual potential, including its pure third
time derivative. They do not identify material time with optical time
inside a supremum, and do not by themselves price the complete return.

## The exact primitive before absolute values

Use the notation of the
[directional identity](2026-12-07-e68bc6c3-R515-directional-optical-phase-primitive.md).
Put \(q=-k,\ z=\sqrt q,\ r_\sigma=H_{\sigma,\theta}/Q\), and
\(P=\log(\sqrt h)\). Let \(\mathcal T_e=\mathcal A_e/Q\) be the normalized
inward material primitive, and set
\[
 P_q=-q_t/(48q^{3/2}),\qquad W_e=\mathcal T_e-P_q .
\]
The inward orientation is \(\epsilon=1\) in the south and \(-1\) in the
north. With the appropriate inward ray sign, the primitive is the sum
\[
 {5\over36s_e}-{5q_t\over24r_\sigma q^{3/2}}
 -{2W_e+\epsilon g/(2z)-\sigma P_\theta/Q\over r_\sigma}
 +{5\over36}\left[{\pi\over S}\cot{\pi s_e\over S}-{1\over s_e}\right]
 -\sigma C_e .
\]
It follows directly by integrating
\(-L_\sigma L_{-\sigma}P\), retaining the full physical residual in
\(g\), and using the same finite material parts as the complete body.
In particular the first two displayed terms must be combined before
taking magnitudes.

Let \(A(t)=\int_0^t z\), \(T(t)=\int_0^t A q_{tt}\), and
\(x=3T/(2q^{3/2})=3Aq_t/(2q^{3/2})-1\).
The first two terms equal
\[
 {5\over36s_e}\left[1-{s_e\over A r_\sigma}(1+x)\right].
\]
The program intersects the two formulas for \(x\). It computes the same
positive action and bare-foot integrals as the
[signed physical mass](r508_physical_material_integral/r607_signed_action_mass.py).
Writing \(k=\exp L\), \(Z=\int z k\), the curvature-label secant gives
\(s_e=Z a/\bar q\) and \(r_\sigma=k f'_\sigma/\bar q\).
If \(m\le f'\le M\), \(|f''|\le B\), and the half-distance of the two
curvature arguments is \(u=3Z/\bar q\), then
\[
 {a\over f'_\sigma}\in
 [1/(1+\delta/m),1+\delta/m]\cap[m/M,M/m],
 \qquad \delta=\min(M-m,Bu).
\]
Every interval here covers both feet and every angle; all the original
closed material cells remain present.

For \(0<s_e<S\), the magnitude of the displayed regular cotangent
difference is increasing with \(s_e\). It is evaluated at the upper
endpoint using 32 sine/cosine Taylor terms, a \(10^{-50}\) remainder
on each, and outward decimal arithmetic. The interval for \(\pi\) and
the exact locked length
\(S=\pi(1114-3\sqrt3)/(3\cdot1693)\) are retained.

## The actual material body and the radial comparison

The [complete renormalized comparison](2026-12-08-e68bc6c3-R607-complete-renormalized-body-transfer.md)
bounds
\(\mathcal T_e-(\widehat{\mathcal T}_e+P_{q_\eta}-P_{q_0})\)
throughout each half, by .002791674015 and .062551340796.
Thus
\[
 W_e=(\widehat{\mathcal T}_e-P_{q_0})
       +(P_{q_\eta}-P_q)+\text{the certified error}.
\]
Here \(q_\eta\) excludes the compact \(\xi\) pulse.

For the old primitive, write \(q_0=t\mu\), \(\mu_0=\mu(0)\) and
\(R_\mu=(\mu-\mu_0)/t\). Its exact regular difference is
\[
 \widehat{\mathcal T}_e-P_{q_0}
 =\widehat B_e+(f_{1,e}+h_c)/\sqrt t,\quad
 h_c={1\over48}\left[
 {-R_\mu\over\sqrt\mu\sqrt{\mu_0}(\sqrt\mu+\sqrt{\mu_0})}
 +{\mu_t\over\mu^{3/2}}\right].
\]
Use the complete old bounds
\(|\widehat B_e|\le(1.616,5.151)\) and
\(|f_{1,e}|\le(.120,1.246)\).
The old root core contains \(\mu^{(j)}/j!\); hence
\(q_{tt}=2\mu_t+t\mu_{tt}\) there.
The cumulative maximum of this core and all encountered saved ordinary
\(q_{tt}\) cells bounds both \(|\mu_t|\) and \(|R_\mu|\) by one half of that
maximum. Intersect those bounds with the actual \(q_0/t\) and \(q_{0,t}\)
intervals. Every old clock cell meeting the queried closed row, padded
by \(2\cdot10^{-14}\), is included.

The remaining pulse comparison is paid on its full parameter segment:
\[
 |P_{q_\eta}-P_q|
 \le {1.699863\,10^{-7}\over48}
 \left({|\mathrm{pulse}'|\over q^{3/2}}
       +{3|q_t|\,|\mathrm{pulse}|\over2q^{5/2}}\right).
\]
The pulse hull covers all intersected probability cells and the zero
outside its support, using the corrected complete-body routine.
No new body solution is produced.

The real field estimates give
\[
 |g|\le1.004+2(1.517\cdot1.726)
 \left({q\over .898^2(.385)}+{|F|\over(.385)(.628)}\right),
\]
and
\[
 |P_\theta/Q|\le
 { (1.517\cdot1.726)(1.17)/.385+.517\cdot1.726
       \over .898\sqrt{.628}}.
\]
The consumer obtains the actual residual upper bound
\(|F|<.000737170597\) from the saved 12877-row complete Gauss tape,
the old scalar allowance and the old curvature maximum on the full
20726-row cover. It does not replace that tape by an unrelated clock.
The true endpoint derivatives obey
\(|C_S|<15.547262,\ |C_N|<8.161577\).

## The root collars and absolute fallback

The genuine all-time single-foot bounds from the
[finite-mask comparison](2026-12-09-e68bc6c3-R617-signed-first-insertion-on-the-finite-mask.md)
give \(.7369<r_\pm<1.2169\).
Since \(\ell=2zr_+r_-/(r_++r_-)\),
\[
 {ds/d\tau\over\ell}
 \le {1+(1.2169/.7369)\over2}
 <1.325688696<1.34164624.
\]
Use the last conservative factor uniformly.

On each .0008 collar the
[actual two power majorants](2026-12-08-e68bc6c3-R617-real-potential-mass.md)
integrate to \(7.129497+21.209019\) in the south and
\(23.448799+.728640\) in the north. The present version additionally
pays the whole pure-third mass 49.906141 and the restored-acceleration
mass .000012005 on each collar. This deliberately gives the valid
collar bounds 104.976666 and 99.393973. No assertion that these large
pure-third masses are concentrated on the collars is needed.

After the collar, accumulate the signed retained potential interval's
absolute mass on every original row. At each row intersect the analytic
primitive bound with the collar bound plus that accumulated ray mass.
Overlapping rows at the .0008 seam are counted positively. This also
supplies a completely independent absolute fallback within the same
saved input cover. The strongest bounds in this first version occur
near inward distance .0009 on each side.

Finally the
[true complete one-leg gauge](2026-12-09-e68bc6c3-R617-complete-true-directional-gauge.md)
has \(q_{\rm leg}=-\tfrac12\int_0^S U\),
\(\bar q_{\rm leg}=3\pi b\), \(b<.70523388664\) and
\(\|q_{\rm leg}-3\pi b\|<3(4.270832155224)\).
Thus the whole ray costs \(<38.918339\).
On the northern physical half, subtract its inward tail from that
whole integral. This gives the claimed complete southern prefix bound.
The same formulas cover the opposite ray by the established reflection
relation.

## Preserve the action and density correlation

The first calculation used independent interval values of \(A,Z,k\).
A stronger interval follows from their exact positive weighted average:
\[
 {Z(t)\over A(t)k(t)}
 ={1\over A(t)}\int_0^t z(v)\exp(L(v)-L(t))\,dv .
\]
Consequently intersect the original quotient with
\[
 \exp([\inf_{v\le t}L(v)-\sup L(t),
        \sup_{v\le t}L(v)-\inf L(t)]) .
\]
The cumulative range includes zero and every complete closed cell up
to the current point. It encloses both possible foot histories. If the
two \(k\)'s belong to different feet, this is a range-difference argument;
it does not identify their difference with an integral along one path.
The limit at \(A=0\) is handled by the separate root collar.

Use the same improved quotient for the first primitive pole and for the
retained potential's \((kA/Z)^2\) term. All other physical inputs and their
hashes are identical. This gives:

| Complete bound | Initial consumer | Correlated consumer |
|---|---:|---:|
| Southern inward prefix | 200.568250 | 104.976666 |
| Northern inward prefix | 669.797809 | 258.345864 |
| Prefix from the south on the whole band | 708.716147 | 297.264202 |
| Southern retained ray absolute mass outside .0008 | 953.144217 | 507.340578 |

The southern bulk prefix alone is below 97.989815. The larger southern
bound in the table still pays the whole pure-third mass on the root
collar. In the north the independent previously proved exterior mass
remains better than this consumer's absolute sum, so it is retained for
the mass-times-prefix alternative.

The correlated source is commit
bc8607c170477c14a0394e9d0a63530a056acc89, SHA256
a572b42fc4bd62473e3fbff4946f279e384c1fcd0445645e525fa54d99bfd9de.
Workflow3c4d523af765588be75186641efc4945d4996cfc completed
[run48204051012](https://github.com/Rogerhu12/math-research-public/actions/runs/48204051012),
job147963330851. It actually pulled that same commit at
01:21:00.513047812Z; root personally read both unchanged README blobs.
The new output is artifact16237518319, ZIP SHA256
c4604e9cebeb900da71089e0d7f966595ef41b7d68a18cc856aeb402d4c000c2.
The result JSON has SHA256
4d8c10f38403151b0f24c2bf0e97d4e655fc7e818796fdfab7e00cda697230a1
and its complete per-row output has SHA256
ac7a6882c954303a71dc9f0b4caa93f20204058121e71b06641b2f6a66b2879c.
The saved input manifest is byte-identical to the initial consumer.
Only this newly correlated inequality was evaluated; no old producer
or completed trial was repeated.

## Reproducible receipt and scope

The first source is fixed at
[4c56ef86](https://github.com/Rogerhu12/math-research-public/blob/4c56ef86a3cdb1c6e01175d17e6a41b1ff8486e9/topics/visible-flex-exact-nearby/notes/r508_physical_material_integral/r617_signed_ray_prefix.py),
SHA256 20f08f04a0a3eb1bf23dec2b08ba51a6a5d873b8d649260e56634422168bc082.
Workflow ee13593aca52a7414c0d6f8c864ec189083d95c2 completed
[run 48202502790](https://github.com/Rogerhu12/math-research-public/actions/runs/48202502790),
job147958118656. The actual pull at 01:10:32.275365136Z read that
same commit and the unchanged root/topic rule blobs.

The result is artifact16236937144, ZIP SHA256
758b3851ac73d538543c9d2014fa1bce9c6fd75f5c0a272b4e1d42f1a40aa4ef.
The result JSON SHA256 is
c2d5b59393e04fc32dcb952fe1f59b16346ffb85516cfd17a3618bbfe21419dc;
all per-row prefixes are retained, SHA256
f361ee8e227667041dc913958e297d9797b62b1ea8000df36f6e67ed1cb34e84.

All sixteen old potential tapes and their clock, the old body/common
faces, the new saved third slots, and the complete Gauss tape were copied
unchanged into artifact16237197415, ZIP SHA256
c12b247ee93e6e59ed758408bba9dc12d53283a681308a06e0da8a8457b719e5.
Their complete file manifest has SHA256
7fbebe5766db9a0c553bce589cff9c203f80cddb176807c197b8c251ff7f98fd.
No characteristic, wave, old body trial or metric producer was repeated.

The saved mass-times-prefix sums use material time. They are not
\(\int ds\,\sup_x|U(s,x)|\,\operatorname{osc}p(s,x)\).
Any ordered-return application must keep a valid ray-kernel Schur
argument or explicitly prove the required common-time conversion.
The two polar forms, low intermediate visits, all three matching
projections, phase and continuous radial domain remain separate.

## Replace the collar's whole-third allowance by its true local mass

The later [two-core and momentum calculation](2026-12-09-e68bc6c3-R617-the-turning-cores-and-the-two-state-wave-primitive.md),
fixed at bbced15c9d76f6a712967510e36b81a481bec5d9, bounds the pure
additional third derivative on each complete .0008 true root collar.
Its southern and northern bounds .000461919777 and .400737554559
already hold along either individual characteristic. They therefore
replace the former whole-band allowance on the collar without an
additional material-to-ray factor. Retain the older acceleration
restoration with the conservative factor 1.342.

Using exact decimal multiplication, the new collar bounds are
\[
\begin{aligned}
 C_S&<1.34164624(7.129497+21.209019)
       +.000461919777+1.342(.000012005)\\
    &=38.02074146906684,\\
 C_N&<1.34164624(23.448799+.728640)
       +.400737554559+1.342(.000012005)\\
    &=32.83832379244836.
\end{aligned}
\]
The bulk bounds 97.98981468846 and 258.3458631182 were independently
valid with the earlier larger absolute fallback. Keep them unchanged:
replacing a collar allowance does not invalidate those old upper
bounds or require a repeated row sweep. Consequently the complete
southern inward prefix is now below **97.989815**, and the complete
northern inward prefix remains below **258.345864**. The complete
southern prefix over both halves is still below **297.264202**.

This deduction uses the same original field, both actual foot lifts and
all intervening seams. The original reported outputs, earlier collar
bounds and per-row records remain fixed above. It introduces no new
PDE computation and asserts no common-time supremum integral.


## Correlated regular potential on common optical time

The same R607 regular potential, with only the additional pure third radial
derivative removed, has the complete common-time bound
\[
 \int_0^S\sup_x|U_{\rm reg}(s,x)|\,ds <101485.586095.
\]
For the certified piecewise constant radial center \(c(s)\) below,
\[
 \int\sup_x|U_{\rm reg}-c|<91504.899186,\qquad
 \int|c|<9980.686918 .
\]
These improve the previous common-time absolute price 172008.349014.
They do not give the needed propagator estimate.

Write \(A=\int z\,d\tau,\ L=\log k,\ Z=\int zk\,d\tau\), with the inward
orientation on each leg, and \(T=\int A q''\,d\tau\). The directed saved-tape
consumer retains both identities
\[
 x=\frac{3T}{2q^{3/2}}=\frac{3Aq'}{2q^{3/2}}-1,\qquad
 \frac{Z}{Ak}=
 \frac{\int z(v)\exp(L(v)-L(\tau))\,dv}{\int z(v)\,dv}.
\]
Thus \(p_0=P-5/(36A^2)\) is enclosed by the intersection of the original
signed \(P\) interval and
\[
 \frac5{36A^2}(2x+x^2)-\frac{q''}{4q^2}
 -\frac{Hq'}{4q^2}+\frac Bq .
\]
Here the inward signs are included in \(H,q'\), as in the preceding
two-leg action proof. The same positive weighted mean and the previously
proved curvature secant factor enclose \(p_r\). On each old closed
material cell the actual density is contained in
\[
 \ell U_{\rm reg}\in
 z\left[p_0+\frac5{36A^2}(1-p_r)\right]
 [.8139352,1.370091]-z[0,1.230\,r_{\rm ref}].
\]
The reference scalar remainder \(r_{\rm ref}\) uses the opposite-leg
action floor when required; its complete rule is in the source.

For each of the 18545 true material rows and all 256 angular sectors,
hull every intersecting old closed cell (including both seam sides,
with the \(2\,10^{-14}\) endpoint pad), divide by the positive actual
lapse \(\ell=2\sqrt q/(1/r_++1/r_-)\), and intersect with the independent
signed sector density divided by that lapse. Positivity and monotonicity
in \(q,r_+,r_-\) enclose the two lapse endpoints directly. This avoids
the spurious zero divisor in the first, unfinished centered-ball attempt.
The true-label, accumulated fixed-material-angle, and two-sided action
clock enclosures are intersected before each rectangle is assigned to
**every** common-\(s/S\) bin it meets. Taking maxima in a bin therefore
bounds a single common optical slice; no exchange of a material supremum
and an optical integral is used.

The 18532 retained rows and the 13 remaining root rows cover the whole
input. The two .0008 power estimates pay the latter independently, at
87.625510599; the already established raw core acceleration restoration
costs 9.703750286. The additional pure third derivative remains separate.
In a bin wholly outside those cores, put \(c=(U_{\max}+U_{\min})/2\);
put \(c=0\) elsewhere. The same interval gives the stated centered bound.
The largest remaining contributions occur at \(s/S\) about .991--.993.
The interior material integral changes from 5472.008579 to 3740.289033;
this is a different price from the preceding smaller correlated ray
integrals and does not supersede them.

[Source](r508_physical_material_integral/r617_correlated_common_regular.py)
8e164afa04d591f48acc4066406800a3684f3c78, SHA256
b3e43ef4d9d939f06de612046377ec2a05658aafd21700612ad5bc436c0837e0;
[complete new consumer](https://github.com/Rogerhu12/math-research-public/actions/runs/48212975793),
job147993614879, artifact16241741828, ZIP SHA256
d4e309ec3bc77d9e889365fe0ff2adfbb277255c53c8200be1e2c14b3f5146c0,
NPZ 86a8c9ac77b53188241f4352894b5ff45b8eb77baab462220e4c2877e7374fff.
The previous 16 physical tapes, all true sector inputs, original cores,
both endpoint variables and every failed larger estimate remain retained.
