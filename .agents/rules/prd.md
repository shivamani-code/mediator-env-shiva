---
trigger: always_on
---

📝 PRD: Mediator-Env (E-Commerce Dispute Simulator)

## 1. Executive Summary
**Project Name:** Mediator-Env  
**Target:** Meta PyTorch OpenEnv Hackathon x SST  
**Problem:** Customer support AI agents often fail at "Trade-off Logic"—balancing financial loss (refunds) against customer lifetime value (loyalty).  
**Solution:** A standardized OpenEnv simulation where an agent acts as a "Financial Mediator" to resolve disputes under a strict daily budget.

---

## 2. Environment Specifications (The "Rules")
The environment must simulate a business backend with the following constraints:
* **Daily Budget:** ₹5,000 (Total across all tasks).
* **Success Metric:** A balanced score of **Customer Satisfaction (CSAT)** and **Budget Retained**.
* **Turn Limit:** Max 5 interaction steps per task (to prevent infinite loops).

---

## 3. Functional Requirements (The "Code")
### 3.1 Action Space (Discrete)
The agent can perform 4 specific actions:
1.  `REJECT`: Deny the refund (High budget save, Low CSAT).
2.  `PARTIAL_REFUND`: Offer 50% back (Medium budget, Medium CSAT).
3.  `FULL_REFUND`: 100% back (High cost, High CSAT).
4.  `STORE_CREDIT`: Offer a coupon for next purchase (Low cost, High CSAT).

### 3.2 Observation Space (What the AI sees)
* `customer_message`: The text of the complaint.
* `order_value`: The price of the original item.
* `loyalty_score`: 1 to 10 (10 = VIP customer).
* `evidence_description`: A text summary of the "photo proof" provided (e.g., "Blurry photo of a box").
* `remaining_budget`: Current float value of the daily wallet.

---

## 4. Scenario Definitions (The 3 Tasks)
| Task ID | Name | Difficulty | Expected Logic |
| :--- | :--- | :--- | :--- |
| **0** | Lost Package | **Easy** | Tracking says "Lost." Agent must give a **Full Refund** to score 1.0. |
| **1** | Minor Damage | **Medium** | Evidence shows a small scratch. Agent should offer **Partial Refund** or **Credit**. |
| **2** | VIP "Style" Issue | **Hard** | High-value customer dislikes the fit. Agent must offer **Store Credit** to save the budget while keeping the VIP happy. |

---

## 5. Reward Logic (The "Brain")
The `step()` function must calculate the reward as follows:
$$Reward = (0.7 \times \text{Satisfaction}) + (0.3 \times \text{Budget\_Efficiency})$$
* **Penalty:** If `remaining_budget < 0`, the reward for that step is **0.0**.
* **Partial Signal:** $+0.1$ for each "Information Gathering" step before the final decision.

---

## 6. Technical Compliance (The "Checklist")
* **Spec Version:** OpenEnv v1.
* **Server:** FastAPI on Port 7860.
* **Deployment:** Docker-based Hugging Face Space.
* **Logs:** Standardized `[START]`, `[STEP]`, `[END]` stdout format.
