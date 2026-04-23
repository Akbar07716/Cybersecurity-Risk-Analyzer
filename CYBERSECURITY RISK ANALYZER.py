def calculate_risk(likelihood, impact):
    return likelihood * impact

def calculate_residual_risk(risk_score, control_effectiveness):
    return risk_score * (1 - control_effectiveness)

def classify_risk(score):
    if score >= 15:
        return "High"
    elif score >= 8:
        return "Medium"
    else:
        return "Low"

print("\n=== Cybersecurity Risk Analyzer ===\n")

risk_name = input("Enter Risk Name: ")

likelihood = int(input("Enter Likelihood (1-5): "))
impact = int(input("Enter Impact (1-5): "))
control_effectiveness = float(input("Enter Control Effectiveness (0-1): "))

# Calculations
risk_score = calculate_risk(likelihood, impact)
residual_risk = calculate_residual_risk(risk_score, control_effectiveness)

risk_level = classify_risk(risk_score)
residual_level = classify_risk(residual_risk)

# Output
print("\n--- Risk Analysis Report ---")
print(f"Risk: {risk_name}")
print(f"Inherent Risk Score: {risk_score} ({risk_level})")
print(f"Residual Risk Score: {residual_risk:.2f} ({residual_level})")

# Recommendation logic
if residual_risk > 10:
    print("Recommendation: Implement stronger controls immediately.")
elif residual_risk > 5:
    print("Recommendation: Improve existing controls.")
else:
    print("Recommendation: Risk is acceptable.")