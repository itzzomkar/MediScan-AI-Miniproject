import pickle

with open('models/trained_model.pkl', 'rb') as f:
    model, mlb, le = pickle.load(f)

print("All diseases supported by your model:")
print("=" * 50)
for i, disease in enumerate(le.classes_, 1):
    print(f"{i:2d}. {disease}")
