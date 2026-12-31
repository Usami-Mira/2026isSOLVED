theorem resolution_of_2026 :
    (∃ n : Nat, n > 2026 ∧ n - 2026 = 1) ∧
      (∀ n : Nat, n > 2026 → n - 2026 = 1 → n = 2027) := by
  constructor
  · refine ⟨2027, ?_⟩
    constructor <;> omega
  · intro n hgt hsub
    omega

