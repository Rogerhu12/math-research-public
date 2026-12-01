# Certifying a frozen-discovery parent plus a fixed-metric physical correction

A fixed refinement following the R447 discovery has three physical contributions. They are the R452 native surface, the entire time-dependent discovery correction, and the new time-dependent correction selected after freezing the metric. The fixed target remains the initial first form of the discovery family. This reader reconstructs that physical sum from the two actual coefficient archives. A future execution on a nonzero fixed refinement is required for any geometric claim about it.

For a periodic cardinal quintic with $n$ radial spans, the coefficient $c_i$ multiplies $B_5(nq+5-i)$ with periodic translates understood. For an integer expansion factor $m$, define
$$
 a_k=[z^k](1+z+\cdots+z^{m-1})^6 .
$$
Convolving the indicator of the unit interval six times gives the refinement identity
$$
 B_5(t)=m^{-5}\sum_k a_k B_5(mt-k).
$$
Thus $c_i$ contributes $a_k c_i/m^5$ to fine index $mi+k-5(m-1)$ modulo $mn$. The two input grids can have arbitrary finite span counts. Their least common multiple supplies a common grid on which addition is exact. In angle, zero-pad cosine and sine slots separately, since the first sine slot moves when the degree changes. Legendre layers already have a common lower-degree basis and higher slots are zero-padded. The two corrections share the material $q$, the same phase coordinate and the same rate-one rotation. These identities preserve positions and both orders of spatial derivatives at every original and new knot, on both sides of the periodic seam, at all angles and all phases.

The reader validates that the new fixed archive uses the discovery archive as both its registered physical input and its metric archive. It also checks the actual induced metric, discovery physical identity, all six original factory-input digests in order, factory and angular-frame source, phase domain, periodicity, material knots and array shape. The exact sum uses rational numerators and denominators throughout. The new complete coefficient hash covers the common shape followed by the canonical signed numerator and positive denominator of each entry in C order. The new physical identifier binds the native physical family, rotation, exact coefficient hash and common basis. The receipt reports the discovery coefficients and archive, the fixed increment hash and archive, and the fixed target separately.

The updated diameter, material registration, and full space-time normal-tube readers accept this explicitly identified sum. The initial diameter evaluates all Legendre layers with $P_\ell(-1)=(-1)^\ell$. The material reader evaluates both endpoints and six genuine labels, including the derivative allowance for the mathematical/binary phase endpoints. The normal reader accepts its own positive radius and tests both shape-operator signs and all offsets on its own adaptive partition. All accepted geometric quantities apply only to the named complete field. Each original one-field entry point and the R453 science tree remain available.

An independent integer calculation checked the basis identity and both radial derivatives 14,361 times on original span counts 3, 4, 12 and 24 and expansion factors 4, 3, 2 and 2. The Python fixture separately compares the whole exact sum of unequal time, angular and radial spaces against truncated powers, including interior coordinates and both sides of all knots. To execute the fixture and a subsequent real field from the topic directory, use

```sh
python scripts/3f95_r262_fixed_waist_exact_sum.py --fixture
python scripts/3f95_r262_fixed_waist_certify.py \
  --factory scripts/3f95_root_r447_complete_family.py \
  --exterior "$native" --reference "$reference" \
  --discovery "$frozen_parent" --fixed "$fixed_child" \
  --part all --cap 3.67 --radius .367 \
  --rad 1000 --angles 192 --time 4 --arc 16000 --levels 5
```

For separate passes the `--part` choices are `material`, `diameter` and `tube`. The actual size and tube checks must support the chosen ratio on that new initial image. The fixed-sum source is `b60991bd7d31d802f6b8563c151617a796464ca4`. The combined scientific entry point and its three optional readers are present together at `8d7e6d0475687570d7189396ba080b725825f003`. No additional fitted family or numerical acceptance is asserted by the algebraic conversion.
