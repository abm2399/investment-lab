import json
from dcf_model import compute_dcf

with open("example_input.json", "r") as f:
    inputs = json.load(f)

results = compute_dcf(inputs)
for year in results["projections"]:
    print(year)
print(f"Terminal Value: {results['terminal_value']:.2f}")
print(f"Discounted Terminal Value: {results['discounted_terminal']:.2f}")
print(f"Enterprise Value: {results['enterprise_value']:.2f}")
