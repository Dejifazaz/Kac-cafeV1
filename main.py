from fastapi import FastAPI

import counter

app = FastAPI(title="KAC Cafe")


@app.get("/kitchen-summary")
def kitchen_summary():
    return counter.kitchen_summary()


@app.get("/weekly-report")
def weekly_report():
    return counter.weekly_report()
