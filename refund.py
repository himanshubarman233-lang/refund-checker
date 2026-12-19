"""Simple refund decision helper based on Chai Corner Caf? Refund SOP."""


def get_decision(days_since_purchase: int, has_bill: bool, is_opened: bool, amount: float):
    """Return (decision, reason) for a refund request."""
    # Rules 1-3: eligibility checks
    if days_since_purchase > 7:
        return "Reject", "Refund is allowed only within 7 days of purchase."
    if not has_bill:
        return "Reject", "Customer must show the bill."
    if is_opened:
        return "Reject", "Opened food or drink is not eligible for a refund."

    # Rule 4: manager approval threshold
    if amount > 1500:
        return "Ask manager", "Refunds above ?1,500 need manager approval."

    return "Approve", "All refund conditions are satisfied."


def prompt_yes_no(question: str) -> bool:
    while True:
        answer = input(f"{question} (yes/no): ").strip().lower()
        if answer in {"yes", "y"}:
            return True
        if answer in {"no", "n"}:
            return False
        print("Please enter 'yes' or 'no'.")


def prompt_float(question: str) -> float:
    while True:
        raw = input(f"{question}: ").strip().replace(",", "")
        try:
            value = float(raw)
        except ValueError:
            print("Please enter a valid number.")
            continue
        if value < 0:
            print("Amount cannot be negative.")
            continue
        return value


def prompt_int(question: str) -> int:
    while True:
        raw = input(f"{question}: ").strip()
        try:
            value = int(raw)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if value < 0:
            print("Value cannot be negative.")
            continue
        return value


def main() -> None:
    print("Chai Corner Caf? - Refund Decision")
    print("-" * 35)

    days = prompt_int("Days since purchase")
    has_bill = prompt_yes_no("Customer has the bill?")
    is_opened = prompt_yes_no("Food/drink has been opened?")
    amount = prompt_float("Refund amount (INR)")

    decision, reason = get_decision(days, has_bill, is_opened, amount)

    print("\nResult")
    print(f"Decision: {decision}")
    print(f"Reason: {reason}")
    if decision == "Approve":
        print("Payout: Refund via original payment method (cash/UPI).")
    elif decision == "Ask manager":
        print("Note: If approved by manager, refund via original payment method (cash/UPI).")
    else:
        print("Payout: No refund.")


if __name__ == "__main__":
    main()
