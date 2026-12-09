# Source 55 request and the scope of the diagonal-restriction formulas

This note records source55's completed hourly source pulls and a primary-source scope check. The root read the entire decoded job log at 2026-12-09 02:00:47 UTC.

## A comparison which is still missing

Ming-Lun Hsieh and Shunsuke Yamana, *Restriction of Eisenstein series and Stark–Heegner points*, Journal de Théorie des Nombres de Bordeaux 33 (2021), 887–944, [published text](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1182.pdf), Theorem A (= Theorem 7.4), Remark 1.1 and the paragraph introducing Theorem A, pp. 890–891, were read in the indexed primary text by the root. The directly accessible [author preprint arXiv:2002.11858v2](https://arxiv.org/pdf/2002.11858) was also opened.

Their coefficient prime is also a multiplicative-reduction prime of the elliptic curve, inert in the real quadratic field. The weight derivative is a specified scalar times a local Stark–Heegner logarithm and the full cyclotomic p-adic L-function. Nonvanishing of the latter as a function permits extraction of that logarithm from a known derivative; it does not prove that this derivative or logarithm is nonzero. The stated narrow-character version requires a totally positive fundamental unit.

For the present original curves j=1728 is integral at every finite place, so they have potentially good reduction everywhere and no multiplicative-reduction place. A good-prime stabilization is an old form and does not create a Steinberg prime in the conductor. Furthermore
```
1068^2 - 73*125^2 = -1.
```
Thus Q(sqrt(73)) has a unit of negative norm, so the required odd narrow ideal-class character in the quoted version is absent. The already proved R117/R120 families use their actual ramified old character and the tame q-logarithm with q different from the study prime. Relabelling the coefficient prime does not identify those families with the cited weight derivative.

These checks neither assert that every variant of a ramified Eisenstein formula is unavailable nor discard the genuine old families. They identify the comparison that still has to be proved for the entire original product. The two signed factors of R147 cannot be replaced by a different level, different character, or a local point not identified with the original marked values.

## The complete ordinary module used in R148

The root read Hida, *Hecke fields of analytic families of modular forms*, JAMS 24 (2011), [author offprint](https://www.math.ucla.edu/~hida/jamsOffP.pdf), Section 1, (C1)–(C2): finite freeness and integral ordinary specialization, with the author's weight/Teichmüller convention. The root also read Emerton–Pollack–Weston, *Variation of Iwasawa invariants in Hida families*, Annals 163 (2006), [author text](https://www.math.uchicago.edu/~emerton/pdffiles/iwasawa.pdf), Theorem 2.1.1, Propositions 3.1.1 and 3.3.1, (3.1), (3.4)–(3.5), and Section 3.4. R148 fixes the tame and Teichmüller components and translates the coordinate to weight two. Its primitivity of the common path is proved separately using the old rank-zero value and the actual degeneracy map. The free-module statement alone is not a nonvanishing theorem for either quadratic coefficient.

## Publication and recovery

R148 is commit 382b307b205769d80b34e5b1f016e1137a90057b. The attempted issue-85 report at approximately 01:46 UTC met a GitHub secondary content-creation limit; the exact report is retained for a single retry after backoff. Earlier reports through R147 were sent successfully.

A native pwd retry at approximately 01:43 UTC returned “selected environment is unavailable”; the command did not execute. The unchanged existing read-only source workflow remains the actual-pull path. No API head check is counted as a pull.

## Actual pull receipt

The unchanged source workflow ran as run 48208785771, job 147979378799; the trigger commit was 4905dd2bf246412d66892bfff56aa35cffc72026. Both repositories underwent the literal sparse partial clone followed by git pull --ff-only on main. The decoded receipts are:

- Public: 048f57cdf16e5df181779f1ebf63c5ad3257f01f, observed 2026-12-09 01:55:59 UTC.
- Private: 83edef82b0ef8662a8c990e299abfdf3672ef30c, observed 2026-12-09 01:58:00 UTC.
- Public root README: b9484a599d60e395cafa7258690df32bca330fc2.
- Topic README: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b.
- Private root README: f91824ac60d4bc6180e9920d249caacfde83f714.

Both checkouts were clean and all three previously read rule blobs were unchanged. The next actual public/private pulls are due by 2026-12-09 02:55:59 / 02:58:00 UTC. The two original goals remain unproved.

The single issue-comment retry at 01:56 UTC was still secondary-rate-limited. The exact R148 and subsequent reports remain retained; Git object/ref publication and the authorized read-only Actions run succeeded.
