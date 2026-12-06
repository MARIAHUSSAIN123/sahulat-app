# Test Results

| # | Test case | Input | Expected result | Observed result | Pass/Fail |
|---|---|---|---|---|---|
| 1 | Valid normal payment | 2000, JazzCash | Prediction + record saved | NOT FLAGGED, score 0.2282, saved as record_id=2 | Pass |
| 2 | Suspicious-looking payment | 150000, Card | Label + score shown | FLAGGED, score 1.0000, saved as record_id=3 | Pass |
| 3 | Negative amount | -5, JazzCash | Validation error, no crash | UI ne submit nahi hone diya, koi record save nahi hua. validate_input ne "Amount 0 se zyada hona chahiye." return kiya. | Pass |
| 4 | Missing required column | missing_method.csv | "Missing columns" error, no crash | "Missing columns: method" error aaya, app crash nahi hui | Pass |
| 5 | Restart persistence | Save, restart app | Old record still visible | Restart ke baad records 2, 3 aur 4 History tab mein dikhe | Pass |

**Note:** Test 2 mein model ne 150000 PKR ko 1.0000 score diya, jabke test set par recall sirf 0.083 tha. Ye demo mein model ki limitation ke taur par batayein.