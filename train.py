import pickle
from app import DeliveryModel

model = DeliveryModel()

with open("delivery_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved to delivery_model.pkl")