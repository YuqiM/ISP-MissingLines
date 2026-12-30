import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

namespace ExampleLab
/- A rational slope would give a positive denominator q and a
   nonnegative numerator p after taking the absolute value. -/
theorem descent (q p : ℕ) (hq : 0 < q) : p^2 ≠ 2*q^2 := by
  induction q using Nat.strong_induction_on generalizing p with
  | h q ih =>
    intro he
    have h₁ : q < p := by
      by_contra! hp
      nlinarith [Nat.mul_self_le_mul_self hp]
    have h₂ : p < 2*q := by
      by_contra! hp
      nlinarith [Nat.mul_self_le_mul_self hp]
    apply ih (p-q) (by omega) (2*q-p) (by omega)
    have a : (2*q-p+p)^2 = (2*q)^2 := by rw [Nat.sub_add_cancel h₂.le]
    have b : (p-q+q)^2 = p^2 := by rw [Nat.sub_add_cancel h₁.le]
    have c : (2*q-p+p)*p = 2*q*p := by rw [Nat.sub_add_cancel h₂.le]
    have d : (p-q+q)*q = p*q := by rw [Nat.sub_add_cancel h₁.le]
    nlinarith

theorem eigenline (s : ℝ) (h : s^2 = 2) :
    (s, (2:ℝ)) = (s*1,s*s) := by
  apply Prod.ext <;> simp [← pow_two, h]

def swapDouble (x : ℝ × ℝ) := (x.2,2*x.1)
theorem cycle (a b : ℝ) : swapDouble (swapDouble (a,b)) = (2*a,2*b) := by rfl

theorem solve (s u v : ℝ) (h : 2-s^2 ≠ 0) :
    let a := (2*u-s*v)/(2-s^2)
    let b := (v-s*u)/(2-s^2)
    a+b*s = u ∧ a*s+2*b = v := by
  dsimp
  constructor <;> field_simp <;> ring

theorem forced (a b s : ℝ) (hx : a+b*s = 0) (hy : a*s+2*b = 1) :
    b*(2-s^2) = 1 := by nlinarith [congrArg (fun x => x*s) hx]

theorem update (p q : ℤ) :
    (p+2*q)^2-2*(p+q)^2 = -(p^2-2*q^2) := by ring

theorem gain (p q : ℝ) (hq : q ≠ 0) (h : (p^2-2*q^2)^2 = 1) :
    (2-(p/q)^2)^2 * (q^2)^2 = 1 := by
  rw [← mul_pow]
  have k : (2-(p/q)^2)*q^2 = -(p^2-2*q^2) := by field_simp; ring
  rw [k, neg_sq, h]
end ExampleLab
#print axioms ExampleLab.descent
#print axioms ExampleLab.eigenline
#print axioms ExampleLab.cycle
#print axioms ExampleLab.solve
#print axioms ExampleLab.forced
#print axioms ExampleLab.update
#print axioms ExampleLab.gain
