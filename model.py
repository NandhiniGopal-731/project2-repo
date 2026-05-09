import pandas as pd
from sklearn.linear_model import LinearRegression

def train_model():
    data = pd.read_csv("data.csv")

    X = data[["SkillLevel", "Experience", "MachineRequiredSkill"]]
    y = data["ProductionDemand"]

    model = LinearRegression()
    model.fit(X, y)

    return model