from auth.consent import CampaignAuthorization
import sys

print("=" * 50)
print("  Veilith — Campaign Authorization Generator")
print("=" * 50)

operator = input("Operator name: ")
domain = input("Target domain (e.g. company.com): ")
scope_input = input("Authorized IPs (comma separated): ")
scope = [ip.strip() for ip in scope_input.split(",")]
expiry = int(input("Expiry days (default 30): ") or "30")

auth = CampaignAuthorization()
token = auth.create_authorization(
    operator=operator,
    target_domain=domain,
    scope=scope,
    expiry_days=expiry
)

print("\n JWT Token generated successfully!")
print(f"\n Token:\n{token}")
print(f"\n Scope: {scope}")
print(f" Expires in {expiry} days")
print(f" Operator: {operator}")
print(f" Domain: {domain}")

with open("auth_token.txt", "w") as f:
    f.write(token)
print("\nSaved to auth_token.txt")
