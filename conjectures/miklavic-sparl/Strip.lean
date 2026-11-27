import Std.Tactic

namespace MiklavicSparl

/-- Sup-norm distance from zero is at least d. -/
def Far (d x y : Int) : Prop :=
  x ≤ -d ∨ d ≤ x ∨ y ≤ -d ∨ d ≤ y

/-- The two empty squares and three separation inequalities exclude every
    potential covering center for the intervening vertical segment. -/
theorem strip (d a b t u v : Int)
    (hd : 10 ≤ d) (ha : d ≤ a ∧ a ≤ d + 1) (hb : d ≤ b ∧ b ≤ d + 1)
    (ht : 1 ≤ t ∧ t ≤ d)
    (hole₁ : Far d (u - a) (v - a))
    (hole₂ : Far d (u - b) (v + b))
    (sep₁ : Far d u v)
    (sep₂ : Far d (u - (a + b)) (v - (a - b)))
    (sep₃ : Far d (2 * u - (a + b)) (2 * v - (a - b))) :
    Far d (u - a) (v - t) := by
  unfold Far at *
  omega

end MiklavicSparl
