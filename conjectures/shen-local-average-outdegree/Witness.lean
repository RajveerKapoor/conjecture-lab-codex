import Std

namespace ShenLocalAverageOutdegree

inductive Vertex where
  | high (block : Fin 4)
  | low (block : Fin 4) (index : Fin 5)
  deriving DecidableEq, Repr

def vertices : List Vertex :=
  (List.finRange 4).map Vertex.high ++
    (List.finRange 4).flatMap (fun i => (List.finRange 5).map (Vertex.low i))

def Arc : Vertex → Vertex → Prop
  | .high i, .low j _ => i ≠ j
  | .low i _, .high j => i = j
  | _, _ => False

instance (u v : Vertex) : Decidable (Arc u v) := by
  cases u <;> cases v <;> unfold Arc <;> infer_instance

def outDegree (v : Vertex) : Nat :=
  vertices.countP (fun u => decide (Arc v u))

theorem indices_complete :
    (∀ i : Fin 4, i ∈ List.finRange 4) ∧
    (∀ j : Fin 5, j ∈ List.finRange 5) := by
  decide

theorem vertices_complete (v : Vertex) : v ∈ vertices := by
  cases v <;> simp [vertices, indices_complete.1, indices_complete.2]

theorem degrees :
    (∀ i : Fin 4, outDegree (.high i) = 15) ∧
    (∀ (i : Fin 4) (j : Fin 5), outDegree (.low i j) = 1) := by
  decide

theorem positive_outDegree (v : Vertex) : 0 < outDegree v := by
  cases v with
  | high i => simp [degrees.1 i]
  | low i j => simp [degrees.2 i j]

theorem local_bound {u v : Vertex} (h : Arc u v) :
    2 * 8 ≤ outDegree u + outDegree v := by
  cases u <;> cases v <;> simp_all [Arc, degrees.1, degrees.2]

theorem no_loop (u : Vertex) : ¬ Arc u u := by
  cases u <;> simp [Arc]

theorem no_digon {u v : Vertex} (h : Arc u v) : ¬ Arc v u := by
  cases u <;> cases v <;> simp_all [Arc, eq_comm]

theorem no_triangle {u v w : Vertex} (huv : Arc u v) (hvw : Arc v w) :
    ¬ Arc w u := by
  cases u <;> cases v <;> cases w <;> simp_all [Arc]

inductive Walk {V : Type} (arc : V → V → Prop) : V → V → Nat → Prop where
  | zero (u : V) : Walk arc u u 0
  | step {u v w : V} {n : Nat} : arc u v → Walk arc v w n → Walk arc u w (n + 1)

theorem no_short_closed_walk (u : Vertex) (n : Nat) (positive : 0 < n)
    (short : n ≤ 3) : ¬ Walk Arc u u n := by
  intro h
  have hn : n = 1 ∨ n = 2 ∨ n = 3 := by omega
  rcases hn with rfl | rfl | rfl
  · cases h with
    | step arc rest =>
      cases rest
      exact no_loop u arc
  · cases h with
    | step arc₁ rest =>
      cases rest with
      | step arc₂ last =>
        cases last
        exact no_digon arc₁ arc₂
  · cases h with
    | step arc₁ rest =>
      cases rest with
      | step arc₂ tail =>
        cases tail with
        | step arc₃ last =>
          cases last
          exact no_triangle arc₁ arc₂ arc₃

theorem witness :
    vertices.Nodup ∧
    (∀ v, v ∈ vertices) ∧
    (∀ v, 0 < outDegree v) ∧
    (∀ u v, Arc u v → 2 * 8 ≤ outDegree u + outDegree v) ∧
    (∀ u v, Arc u v → ¬ Arc v u) ∧
    vertices.length = 24 ∧
    (vertices.length + 8 - 1) / 8 = 3 ∧
    (∀ u n, 0 < n → n ≤ 3 → ¬ Walk Arc u u n) := by
  exact ⟨by decide, vertices_complete, positive_outDegree,
    fun _ _ h => local_bound h, fun _ _ h => no_digon h,
    by decide, by decide, no_short_closed_walk⟩

theorem closed_walk_of_length_four : Walk Arc (.high 0) (.high 0) 4 := by
  have h₁ : Arc (.high 0) (.low 1 0) := by decide
  have h₂ : Arc (.low 1 0) (.high 1) := by decide
  have h₃ : Arc (.high 1) (.low 0 0) := by decide
  have h₄ : Arc (.low 0 0) (.high 0) := by decide
  exact .step h₁ (.step h₂ (.step h₃ (.step h₄ (.zero _))))

/-- A directed cycle would in particular give a positive closed walk of the same length. -/
def LocalAverageOutdegreeConjecture : Prop :=
  ∀ (V : Type) (vs : List V) (arc : V → V → Prop)
    [decArc : ∀ u v, Decidable (arc u v)] (r : Nat),
    let degree := fun u => vs.countP (fun v => @decide (arc u v) (decArc u v))
    vs.Nodup →
    (∀ v, v ∈ vs) →
    (∀ u, ¬ arc u u) →
    0 < r →
    (∀ v, 0 < degree v) →
    (∀ u v, arc u v → 2 * r ≤ degree u + degree v) →
    ∃ u n, 0 < n ∧ n ≤ (vs.length + r - 1) / r ∧ Walk arc u u n

theorem refutation : ¬ LocalAverageOutdegreeConjecture := by
  intro conjecture
  obtain ⟨u, n, hn, hle, hw⟩ :=
    conjecture Vertex vertices Arc 8 witness.1 vertices_complete no_loop (by decide)
      positive_outDegree (fun _ _ h => local_bound h)
  have hceil : (vertices.length + 8 - 1) / 8 = 3 := by decide
  exact no_short_closed_walk u n hn (hceil ▸ hle) hw

#print axioms refutation
#print axioms witness
#print axioms closed_walk_of_length_four

end ShenLocalAverageOutdegree
