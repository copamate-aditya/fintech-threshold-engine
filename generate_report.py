from analyzer import check_breaches

df = check_breaches()
active_pairs = df.dropna(subset=['Threshold'])

print("### 📊 Automated Data Threshold Report")
print("The CI/CD pipeline has analyzed the updated tracking logic. Here is the current state of the engine:\n")
print(active_pairs[['Pair', 'Threshold', 'Breach']].to_markdown(index=False))
print("\n*Action generated automatically by GitHub Actions.*")