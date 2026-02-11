gross_income=float(input("Gross income: "))

if gross_income <=5999:
    print("Monthly contribution=150.00")

elif gross_income >=6000 and gross_income <8000:
    print("Monthly contribution=300.00")

elif gross_income >=8000 and gross_income <12000:
    print("Monthly contribution=400.00")

elif gross_income >=12000 and gross_income <15000:
    print("Monthly contribution=500.00")

elif gross_income >=15000 and gross_income <20000:
    print("Monthly contribution=600.00")

elif gross_income >=20000 and gross_income <25000:
    print("Monthly contribution=750.00")

elif gross_income >=25000 and gross_income <30000:
    print("Monthly contribution=850.00")

elif gross_income >=30000 and gross_income <50000:
    print("Monthly contribution=1000.00")

elif gross_income >=50000 and gross_income <100000:
    print("Monthly contribution=1500.00")

elif gross_income >=100000:
    print("Monthly contribution=2000.00")

else:
    print("Did not contribute")