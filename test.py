import pickle

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

print("Career Guidance Chatbot Ready!")
print("Type 'exit' to stop.\n")

while True:
    user_input = input("Enter your interests: ")

    if user_input.lower() == "exit":
        break

    vector = vectorizer.transform([user_input])
    prediction = model.predict(vector)
    probability = model.predict_proba(vector)

    confidence = max(probability[0]) * 100

    print("Suggested Career:", prediction[0])
    print("Confidence: {:.2f}%".format(confidence))
    print("-" * 40)