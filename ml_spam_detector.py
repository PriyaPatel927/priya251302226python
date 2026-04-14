
# Advanced Spam Email Detection using Machine Learning

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

# -------------------------------
# Step 1: Dataset
# -------------------------------
data = {
    "email": [
        "Win money now",
        "Limited time offer",
        "Congratulations you won prize",
        "Click here to claim reward",
        "Free lottery available",
        "Urgent! claim now",
        "Hello how are you",
        "Let's meet tomorrow",
        "Project meeting at 5 pm",
        "Are you coming to class",
        "Dinner tonight?",
        "See you soon"
    ],
    "label": [
        "spam","spam","spam","spam","spam","spam",
        "ham","ham","ham","ham","ham","ham"
    ]
}

df = pd.DataFrame(data)

# -------------------------------
# Step 2: Convert text → numbers
# -------------------------------
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df["email"])
y = df["label"]

# -------------------------------
# Step 3: Train-Test Split
# -------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# -------------------------------
# Step 4: Train Model
# -------------------------------
model = MultinomialNB()
model.fit(X_train, y_train)

# -------------------------------
# Step 5: Accuracy Check
# -------------------------------
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"\n📊 Model Accuracy: {accuracy*100:.2f}%")

# -------------------------------
# Step 6: User Input
# -------------------------------
user_email = input("\nEnter email message:\n")

# -------------------------------
# Step 7: Prediction
# -------------------------------
user_data = vectorizer.transform([user_email])
prediction = model.predict(user_data)
probability = model.predict_proba(user_data)

# -------------------------------
# Step 8: Output
# -------------------------------
print("\n🔍 RESULT:")
print("The email is:", prediction[0].upper())

print("\n📈 Confidence:")
print("Spam probability:", round(probability[0][1]*100, 2), "%")
print("Not Spam probability:", round(probability[0][0]*100, 2), "%")
