def fee_estimate(course, attempts=1, years=3, tuition_per_year=0, materials=0, travel=0,
                 tax_percent=0.0, subscription_per_year=0):
    """Returns ([(line item, INR, type)], total). Each extra attempt adds 15% of the base (assumption)."""
    base = (course["cost_inr_low"] + course["cost_inr_high"]) / 2
    lines = [("Base (mid of illustrative range)", base, "Illustrative")]
    if attempts > 1:
        lines.append(("Extra attempts (15% of base each, assumed)", base * 0.15 * (attempts - 1), "Assumption"))
    for label, value in (("Tuition", tuition_per_year * years), ("Subscriptions", subscription_per_year * years),
                         ("Materials", materials), ("Travel", travel)):
        if value:
            lines.append((label, value, "User entered"))
    if tax_percent:
        # tax applies to user-entered items only; the base range is treated as tax-inclusive
        taxable = sum(v for _, v, t in lines if t == "User entered")
        lines.append((f"Tax {tax_percent:g}% on user-entered items", taxable * tax_percent / 100, "Calculated"))
    return lines, sum(v for _, v, _ in lines)

def convert(amount_inr, inr_per_unit):
    if not inr_per_unit or inr_per_unit <= 0:
        return None
    return amount_inr / inr_per_unit
