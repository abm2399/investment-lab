import json

def compute_dcf(inputs):
    rev = inputs["starting_revenue"]
    margin = inputs["ebit_margin"]
    tax = inputs["tax_rate"]
    reinvest = inputs["reinvestment_rate"]
    wacc = inputs["wacc"]
    g = inputs["terminal_growth"]
    growth_rates = inputs["revenue_growth"]
    years = len(growth_rates)

    output = []
    fcf_list = []
    for i in range(years):
        rev *= (1 + growth_rates[i])
        ebit = rev * margin
        nopat = ebit * (1 - tax)
        reinvestment = nopat * reinvest
        fcf = nopat - reinvestment
        discount = (1 + wacc) ** (i + 1)
        discounted_fcf = fcf / discount
        output.append({
            "Year": f"Year {i+1}",
            "Revenue": rev,
            "EBIT": ebit,
            "NOPAT": nopat,
            "Reinvestment": reinvestment,
            "FCF": fcf,
            "Discounted FCF": discounted_fcf
        })
        fcf_list.append(fcf)

    terminal_fcf = fcf_list[-1] * (1 + g)
    terminal_value = terminal_fcf / (wacc - g)
    discounted_terminal = terminal_value / ((1 + wacc) ** years)

    total_ev = sum([row["Discounted FCF"] for row in output]) + discounted_terminal

    return {
        "projections": output,
        "terminal_value": terminal_value,
        "discounted_terminal": discounted_terminal,
        "enterprise_value": total_ev
    }
