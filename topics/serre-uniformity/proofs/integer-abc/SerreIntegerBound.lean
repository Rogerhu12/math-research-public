import OAI.NumberTheory.ABC.Effective.Main
import OAI.NumberTheory.ABC.Main

/- The numerical specialization used by the elliptic-curve argument.
   The input is the proved solution module, not the statement-only challenge. -/
namespace SerreUniformity

open OAI.NumberTheory.ABC

theorem integer_bound :
    ∃ K : ℝ, ∀ (a b c : ℕ), 0 < a → 0 < b → 0 < c →
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
      (c : ℝ) < K * (↑((a * b * c).primeFactors.prod id) : ℝ) ^ (1 + (1 : ℝ) / 10) := by
  exact abc.variants.lt_constant_mul ((1 : ℝ) / 10) (by norm_num)

#print axioms SerreUniformity.integer_bound

theorem logarithmic_bound :
    ∀ a b c : ℕ, 0 < a → 0 < b → a + b = c → Nat.Coprime a b →
      (Effective.heightThreshold (1 / 8) : ℝ) ≤ Real.log c →
      (1 - 1 / 8) * Real.log c < Real.log ((a * b * c).primeFactors.prod id) := by
  exact Effective.log_radical_bound (1 / 8) (by norm_num) (by norm_num)

#print axioms SerreUniformity.logarithmic_bound

end SerreUniformity
