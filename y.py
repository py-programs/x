import pandas as pd

data = {
    "Name": ["Ram", "Sita", "Hari"],
    "Marks": [75, 90, 65]
}

df = pd.DataFrame(data)

print(df)
print("Average:", df["Marks"].mean())
