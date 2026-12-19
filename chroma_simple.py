import chromadb  

chroma=chromadb.Client()
 
zorvex_collection=chroma.create_collection(
    name="zorvex_technology"
)
zorvex_collection.add(
    ids=["c0","c1","c2","c3"],
    documents=[
        "Leave Policy - Maternity Leave\nMaternity leave is 26 weeks of paid leave for the first two children. ",
        "Medical Policy- Maternity Cover\nHospitalization for childbirth is coveres up to 75,000 rupees.",
        "Travel Expense - Reimbursement\nSubmit expense claims within 30 days of the trip. Approved claims are reimbursed in 5 days",
        "Tech-docs - Deployment Windows\nProduction deployments are allowed on Tuesdays and Thursday between 11am and 4pm"

    ],
)

results= zorvex_collection.query(
    query_text=["When is the production deployment allowed"],
    n_results=1
)
print(results["documents"][0])