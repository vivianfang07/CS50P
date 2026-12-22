import random
import math
import csv

def calc_el(prob, claim_amt):
    if (
        not isinstance(prob, (int, float))
        or isinstance(prob, bool)
        or not math.isfinite(prob)
        or prob < 0
        or prob > 1
    ):
        raise ValueError("Probability must be between 0 and 1")

    if (
        not isinstance(claim_amt, (int, float))
        or isinstance(claim_amt, bool)
        or not math.isfinite(claim_amt)
        or claim_amt < 0
    ):
        raise ValueError("Claim amount must be non-negative")

    return prob * claim_amt

def calc_premium(el, loading):
    if (
        not isinstance(el, (int, float))
        or isinstance(el, bool)
        or not math.isfinite(el)
        or el < 0
    ):
        raise ValueError("Expected loss must be non-negative")

    if (
        not isinstance(loading, (int, float))
        or isinstance(loading, bool)
        or not math.isfinite(loading)
        or loading < 0
    ):
        raise ValueError("Loading must be non-negative")

    return el * (1 + loading)

def simulate_claims(prob, claim_amt, num_of_policies):
    calc_el(prob, claim_amt)

    if (
        not isinstance(num_of_policies, int)
        or isinstance(num_of_policies, bool)
        or num_of_policies <= 0
    ):
        raise ValueError("Number of policies must be a positive integer")

    claims = []

    for _ in range(num_of_policies):
        if random.random() < prob:
            claims.append(claim_amt)
        else:
            claims.append(0)

    return claims

def calc_avg_claim(claims):
    if len(claims) == 0:
        return 0

    return sum(claims) / len(claims)

def load_policies(filename="insurance_data.csv"):
    policies=[]

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                policy = {
                    "policy_name": row["policy_name"],
                    "probability": float(row["probability"]),
                    "claim_amount": float(row["claim_amount"]),
                    "loading": float(row["loading"])
                    }

                calc_el(policy["probability"],policy["claim_amount"])
                calc_premium(0,policy["loading"])
                policies.append(policy)

    except FileNotFoundError:
        return []

    return policies

def save_policy(policy, filename="insurance_data.csv"):
    if not isinstance(policy, dict):
        raise ValueError("Policy must be a dictionary")

    required_fields = [
        "policy_name",
        "probability",
        "claim_amount",
        "loading"
    ]

    if not all(field in policy for field in required_fields):
        raise ValueError("Missing policy information")

    if not isinstance(policy["policy_name"], str) or not policy["policy_name"].strip():
            raise ValueError("Policy name cannot be empty")

    calc_el(policy["probability"], policy["claim_amount"])
    calc_premium(0, policy["loading"])

    try:
        with open(filename, "r", newline="") as file:
            has_content = file.read(1) != ""
    except FileNotFoundError:
        has_content = False

    with open (filename, "a", newline="") as file:
        fieldnames = [
            "policy_name",
            "probability",
            "claim_amount",
            "loading"
            ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not has_content:
            writer.writeheader()

        writer.writerow(policy)

def view_policies():
    policies = load_policies()

    if not policies:
        print("No insurance policies found")
        return

    print("\n--- Insurance Policies ---")

    for policy in policies:
        print(f"\nPolicy: {policy['policy_name']}")
        print(f"Claim Probability: {policy['probability']:.2%}")
        print(f"Average Claim Amount: ${policy['claim_amount']:,.2f}")
        print(f"Loading: {policy['loading']:.2%}")

def generate_report(policy, num_of_policies):
    if not isinstance(policy, dict):
        raise ValueError("Policy must be a dictionary")

    required_fields = [
        "policy_name",
        "probability",
        "claim_amount",
        "loading"
    ]

    if not all(field in policy for field in required_fields):
        raise ValueError("Missing policy information")

    if not isinstance(num_of_policies, int) or isinstance(num_of_policies, bool) or num_of_policies <= 0:
        raise ValueError("Number of policies must be a positive interger")

    if not isinstance(policy["policy_name"], str) or not policy["policy_name"].strip():
                raise ValueError("Policy name cannot be empty")

    prob = policy["probability"]
    claim_amt = policy["claim_amount"]
    loading = policy["loading"]

    el = calc_el(prob, claim_amt)
    premium = calc_premium(el, loading)
    expected_total = el * num_of_policies

    claims = simulate_claims(prob, claim_amt, num_of_policies)

    actual_total = sum(claims)
    claim_count = sum(1 for claim in claims if claim > 0)
    claim_freq = claim_count / num_of_policies
    avg_claim_per_policy = calc_avg_claim(claims)

    difference = actual_total - expected_total

    if expected_total == 0:
        deviation_percentage = 0

    else:
        deviation_percentage = (difference / expected_total) * 100

    return {
        "policy_name": policy["policy_name"],
        "number_of_policies": num_of_policies,
        "expected_loss": el,
        "premium": premium,
        "expected_total_claims": expected_total,
        "actual_total_claims": actual_total,
        "claim_count": claim_count,
        "claim_frequency": claim_freq,
        "average_claim_per_policy": avg_claim_per_policy,
        "difference": difference,
        "deviation_percentage": deviation_percentage
    }

def display_report(report):
    print("\n" + "=" * 40)
    print("        INSURANCE RISK REPORT        ")
    print("=" * 40)

    print(f"Policy: {report['policy_name']}")
    print(f"Number of Policies: {report['number_of_policies']}")

    print("\n--- Premium Analysis ---")
    print(f"Expected Loss per Policy: ${report['expected_loss']:,.2f}")
    print(f"Estimated Premium per Policy: ${report['premium']:,.2f}")

    print("\n--- Claims Analysis ---")
    print(f"Expected Total Claims: ${report['expected_total_claims']:,.2f}")
    print(f"Actual Simulated Claims: ${report['actual_total_claims']:,.2f}")
    print(f"Number of Claims: {report['claim_count']}")
    print(f"Claim Frequency: {report['claim_frequency']:.2%}")
    print(f"Average Claim per Policy: ${report['average_claim_per_policy']:,.2f}")

    print("\n--- Risk Analysis ---")
    print(f"Difference: ${report['difference']:+,.2f}")
    print(f"Deviation: {report['deviation_percentage']:+.2f}%")

    if report["difference"] > 0:
        print("Result: Actual claims are higher than expected.")
    elif report["difference"] < 0:
        print("Result: Actual claims are lower than expected.")
    else:
        print("Result: Actual claims equal expected claims.")

    print("=" * 40)

def return_to_menu():
    while True:
        print("\n--------------------------------")
        print("1. Back to Main Menu            ")
        print("2. Exit                         ")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            return True

        elif choice == "2":
            print("\nThank you for using the system!")
            return False

        else:
            print("\nInvalid choice. Please select 1 or 2.")

def main():
    while True:
        print("================================")
        print("   INSURANCE ACTUARIAL SYSTEM   ")
        print("================================")
        print("1. View Insurance Policies      ")
        print("2. Calculate Expected Loss      ")
        print("3. Calculate Insurance Premium  ")
        print("4. Simulate Insurance Claims    ")
        print("5. Generate Risk Report         ")
        print("6. Exit                         ")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            view_policies()

        elif choice == "2":
            try:
                prob = float(input("Enter claim probability (0-1): "))
                claim_amt = float(input("Enter average claim amount: "))

                el = calc_el(prob, claim_amt)

                print(f"\nExpected Loss: ${el:,.2f}")

            except ValueError as e:
                print(f"\nInvalid input: {e}")

        elif choice == "3":
            try:
                el = float(input("Enter expected loss: "))
                loading = float(input("Enter loading rate (e.g. 0.30): "))

                premium = calc_premium(el, loading)

                print(f"\nEstimated Premium: ${premium:,.2f}")

            except ValueError as e:
                print(f"\nInvalid input: {e}")

        elif choice == "4":
            try:
                prob = float(input("Enter claim probability (0-1): "))
                claim_amt = float(input("Enter average claim amount: "))
                num_of_policies = int(input("Enter number of policies: "))

                claims = simulate_claims(prob, claim_amt, num_of_policies)

                total_claims = sum(claims)
                average_claim = calc_avg_claim(claims)
                claim_count = sum(1 for claim in claims if claim > 0)

                print("\n--- Simulation Results ---")
                print(f"Number of Policies: {num_of_policies}")
                print(f"Policies with Claims: {claim_count}")
                print(f"Total Claims: {total_claims:,.2f}")
                print(f"Average Claim per Policy: {average_claim:,.2f}")

            except ValueError as e:
                print(f"\nInvalid input: {e}")


        elif choice == "5":
            policies = load_policies()

            if not policies:
                print("No insurance policies found")

            else:
                print("\n--- Select an Insurance Policy ---")

                for index, policy in enumerate(policies, start=1):
                    print(f"{index}.{policy['policy_name']}")

                try:
                    selection = int(input("\nChoose a policy: "))

                    if selection < 1 or selection > len(policies):
                        print("Invalid policy selection.")

                    else:
                        num_of_policies = int(input("Enter number of policies to simulate: "))
                        report = generate_report(policies[selection - 1], num_of_policies)
                        display_report(report)

                except ValueError as e:
                    print(f"Invalid input: {e}")

        elif choice == "6":
            print("\nThank you for using the system!")
            break

        else:
            print("\nInvalid choice. Please select 1-6.")
            continue

        if not return_to_menu():
            break


if __name__ == "__main__":
    main()
