# ===============================================
# NETFLIX CUSTOMER ANALYZER - MINIPROJECT
# BY Aditi
# ===============================================


def analyze_customer(customer):
    print("=" * 45)
    print("    NETFLIX CUSTOMER ANALYSIS")
    print("=" * 45)
    print("Name:    " + customer["name"])
    print("Plan:    " +customer["subscription"])
    print("Charge:   $" + str(customer["monthly_charge"]))
    print("Watching: " + str(customer["watch_hours"]) + "hrs/week")
    print("Inactive: " + str(customer["days_inactive"]) + "days")
    print("Failed payments: " + str(customer["payment_failures"]))
    print("-" * 45)
    
    risk_score = 0

    if customer["days_inactive"] >14:
        risk_score += 30
        print("Warning: Not logged in for  " + str(customer["days_inactive"]) + "days +30 risk")

    if customer["watch_hours"] < 5:
        risk_score += 20
        print("Warning: Only watching " +str(customer["watch_hours"]) + "hrs/week +25 risk")

    if customer["payment_failures"] > 0:
        risk_score += 20
        print("Warning: " +str(customer["payment_failures"]) + "failed payments +20 risk")

    if customer["subscription"] == "Basic":
        risk_score += 10
        print("Warning: On cheapest plan +10 risk")

    if customer["watch_hours"] > 10:
        risk_score -= 10
        print("Good: High engagement -15 risk")

    if customer["days_inactive"] < 5:
        risk_score -= 10
        print("Good: Recently active -10 risk")

    print("-" * 45)
    print("TOTAL RISK SCORE:" + str(risk_score))

    if  risk_score >= 50:
        print("STATUS: HIGH RISK")
        print("ACTION: Call customer immediately!")
        print("OFFER: 1 month free subscription")
        print("REVENUE AT RISK: $" + str(customer["monthly_charge"])+ "per month")
    elif risk_score >= 25:
        print("STATUS: MEDIUM RISK")
        print("ACTION: send peronalized email")
        print("OFFER: show new content recommendations")
    else:
        print("STATUS: LOW RISK")
        print("ACTION: No action needed")
        print("NOTE: Customer appears happy!")

    print("=" * 45)
    print("")

    
customer1 = {
        "name": "shaku",
        "subscription": "Basic",
        "monthly_charge": 9.99,
        "watch_hours": 2,
        "days_inactive": 20,
        "payment_failures": 1
    }

customer2 = {
        "name": "Varun",
        "subscription": "Premium",
        "monthly_charge": 22.99,
        "watch_hours": 15,
        "days_inactive": 2,
        "payment_failures": 0
    }
    
customer3 = {
        "name": "shetty",
        "subscription": "standard",
        "monthly_charge": 15.49,
        "watch_hours": 4,
        "days_inactive": 16,
        "payment_failures": 0
    }

customer4 = {
        "name": "Aditi",
        "subscription": "premium",
        "monthly_charge": 22.99,
        "watch_hours": 20,
        "days_inactive": 1,
        "payment_failures": 0
    }

customer5 ={
        "name": "vamshi",
        "subscription": "Basic",
        "monthly_charge": 9.99,
        "watch_hours": 1,
        "days_inactive": 35,
        "payment_failures": 2
    }


print("")
print("*" * 45)
print("    NETFLIX CHURN ANALYSIS REPORT")
print("Total Customers Analyzed: 5")
print("*" * 45)
print("")

analyze_customer(customer1)
analyze_customer(customer2)
analyze_customer(customer3)
analyze_customer(customer4)
analyze_customer(customer5)


print("*" * 45)
print("       BUSINESS SUMMARY")
print("*" * 45)

all_customers = [
    customer1, customer2, customer3, 
    customer4, customer5
]

total_revenue = 0
high_risk_customers = []
medium_risk_customers = []
low_risk_customers = []

for c in all_customers:
    total_revenue += c["monthly_charge"]
    score = 0
    if c["days_inactive"] > 14:
        score += 30
    if c["watch_hours"] < 5:
        score += 25
    if c["payment_failures"] > 0:
        score += 20
    if c["subscription"] == "Basic":
        score += 10
    if c["watch_hours"] > 10:
        score -= 15
    if c["days_inactive"] < 5:
        score -= 10
    if score >= 50:
        high_risk_customers.append(c)
    elif score >= 25:
        medium_risk_customers.append(c)
    else:
        low_risk_customers.append(c)

revenue_at_risk =sum(
c["monthly_charge"]
for c in high_risk_customers
)

print("Total customers:  " +str(len(all_customers)))
print("Total Revenue:    $" + str(round(total_revenue, 2)))
print("High risk:         " + str(len(high_risk_customers)))
print("Medium risk:       " + str(len(medium_risk_customers)))
print("Low risk:          " + str(len(low_risk_customers)))
print("Revenue at risk:  $" + str(round(revenue_at_risk, 2)))
print("")
print("HIGH RISK CUSTOMERS:")
for c in high_risk_customers:
    print(" - " + c["name"] + "($" +str(c["monthly_charge"]) + "/month)")
    print("")
    print("RECOMMENDATION:")
    print("Contact high risk customer immediately!")
    print("Offering retention deals could save :")
    print("$" +str(round(revenue_at_risk, 2)) + "in monthly revenue")
    print("*" * 45)