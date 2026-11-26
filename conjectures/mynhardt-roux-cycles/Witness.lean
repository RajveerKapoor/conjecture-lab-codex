import Std

namespace MynhardtRouxCycle

abbrev Vertex := Fin 12

def vertices : List Vertex := List.finRange 12

def nonNeighbors : Vector (List Vertex) 12 :=
  #v[
    [2, 4, 5, 8, 10], [3, 5, 8, 9], [0, 3, 4, 8, 11],
    [1, 2, 5, 9], [0, 2, 6, 7], [0, 1, 3, 6, 11],
    [4, 5, 10], [4, 8, 10], [0, 1, 2, 7],
    [1, 3, 11], [0, 6, 7, 11], [2, 5, 9, 10]
  ]

def hostEdge (u v : Vertex) : Bool :=
  u != v && !(nonNeighbors.get u).contains v

def closed (u v : Vertex) : Bool :=
  u == v || hostEdge u v

def irredundant (selected : List Vertex) : Bool :=
  selected.all fun u =>
    vertices.any fun p =>
      closed u p && selected.all (fun v => v == u || !closed v p)

def slide (source target : List Vertex) : Bool :=
  match source.filter (fun u => !target.contains u),
        target.filter (fun v => !source.contains v) with
  | [u], [v] => hostEdge u v
  | _, _ => false

def cycle : Vector (List Vertex) 15 :=
  #v[
    [0, 1, 2], [0, 2, 4], [0, 2, 8], [2, 8, 9], [8, 9, 10],
    [5, 8, 10], [4, 5, 8], [3, 4, 5], [1, 3, 5], [1, 3, 9],
    [0, 1, 3], [0, 1, 11], [1, 7, 11], [1, 6, 7], [1, 2, 6]
  ]

def subsets {α : Type} : List α → List (List α)
  | [] => [[]]
  | u :: rest =>
    let choices := subsets rest
    choices ++ choices.map (u :: ·)

theorem sublist_mem_subsets {α : Type} {source target : List α}
    (h : source.Sublist target) : source ∈ subsets target := by
  induction h with
  | slnil => simp [subsets]
  | cons _ _ ih => exact List.mem_append_left _ ih
  | cons₂ _ _ ih => exact List.mem_append_right _ (List.mem_map_of_mem ih)

theorem mem_subsets_sublist {α : Type} {source target : List α}
    (h : source ∈ subsets target) : source.Sublist target := by
  induction target generalizing source with
  | nil =>
    have heq : source = [] := by simpa [subsets] using h
    subst source
    exact .slnil
  | cons u rest ih =>
    simp only [subsets, List.mem_append, List.mem_map] at h
    rcases h with h | ⟨tail, htail, rfl⟩
    · exact .cons u (ih h)
    · exact .cons₂ u (ih htail)

theorem host_simple :
    (∀ u : Vertex, hostEdge u u = false) ∧
      (∀ u v : Vertex, hostEdge u v = hostEdge v u) := by decide

def verifySubset (selected : List Vertex) : Bool :=
  (!irredundant selected || selected.length ≤ 3) &&
    (cycle.toList.contains selected == (selected.length == 3 && irredundant selected))

set_option maxRecDepth 32768 in
set_option maxHeartbeats 20000000 in
theorem subsetAudit : (subsets vertices).all verifySubset = true := by native_decide

theorem size_bound {selected : List Vertex} (hs : selected.Sublist vertices)
    (hi : irredundant selected = true) : selected.length ≤ 3 := by
  have audited := List.all_eq_true.mp subsetAudit selected (sublist_mem_subsets hs)
  have left := (Bool.and_eq_true _ _ ▸ audited).1
  simpa [hi] using left

theorem cycle_complete {selected : List Vertex} (hs : selected.Sublist vertices)
    (hlen : selected.length = 3) : cycle.toList.contains selected = irredundant selected := by
  have audited := List.all_eq_true.mp subsetAudit selected (sublist_mem_subsets hs)
  have right := (Bool.and_eq_true _ _ ▸ audited).2
  simpa [hlen] using right

theorem cycle_valid :
    cycle.toList.Nodup ∧
    (∀ i : Fin 15, (subsets vertices).contains (cycle.get i) = true ∧
      (cycle.get i).length = 3 ∧ irredundant (cycle.get i) = true) := by native_decide

theorem cycle_member (i : Fin 15) : (cycle.get i).Sublist vertices :=
  mem_subsets_sublist (List.contains_iff_mem.mp (cycle_valid.2 i).1)

theorem cycle_adjacency :
    ∀ i j : Fin 15, slide (cycle.get i) (cycle.get j) =
      ((i.val + 1) % 15 == j.val || (j.val + 1) % 15 == i.val) := by decide

#print axioms size_bound
#print axioms cycle_complete
#print axioms cycle_valid
#print axioms cycle_adjacency

end MynhardtRouxCycle
