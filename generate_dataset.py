import pandas as pd
import random

career_data = {
    "Software Developer": [
        "I love coding",
        "I enjoy programming",
        "I like building applications",
        "I enjoy solving coding problems",
        "I am interested in software development",
        "I love working on projects",
        "I enjoy backend development",
        "I like frontend design"
    ],
    "Data Scientist": [
        "I enjoy working with data",
        "I love statistics",
        "I am interested in machine learning",
        "I like analyzing datasets",
        "I enjoy artificial intelligence",
        "I love data visualization",
        "I enjoy predictive modeling",
        "I like data mining"
    ],
    "Doctor": [
        "I want to help sick people",
        "I enjoy biology",
        "I like medical science",
        "I want to treat patients",
        "I love healthcare",
        "I enjoy studying anatomy",
        "I want to save lives",
        "I like hospitals"
    ],
    "Teacher": [
        "I enjoy teaching",
        "I like explaining concepts",
        "I enjoy mentoring students",
        "I love academics",
        "I like guiding children",
        "I enjoy classroom management",
        "I love education",
        "I enjoy helping students"
    ],
    "Mechanical Engineer": [
        "I love machines",
        "I enjoy engines",
        "I like automobiles",
        "I enjoy robotics hardware",
        "I love mechanical systems",
        "I enjoy designing engines",
        "I like tools and machines",
        "I enjoy manufacturing"
    ],
    "Lawyer": [
        "I enjoy debating",
        "I like law",
        "I am interested in legal systems",
        "I want to fight for justice",
        "I enjoy court discussions",
        "I like legal research",
        "I love argumentation",
        "I enjoy solving disputes"
    ],
    "Graphic Designer": [
        "I love creativity",
        "I enjoy drawing",
        "I like digital art",
        "I enjoy visual design",
        "I love designing logos",
        "I enjoy creative projects",
        "I like colors and layouts",
        "I enjoy illustration"
    ],
    "Marketing Manager": [
        "I like business strategy",
        "I enjoy marketing",
        "I love branding",
        "I enjoy sales",
        "I like advertising",
        "I enjoy market research",
        "I love promotions",
        "I enjoy managing campaigns"
    ]
}

data = []

# Generate 800 samples (100 per career approx)
for career, sentences in career_data.items():
    for _ in range(100):
        text = random.choice(sentences)
        data.append([text, career])

df = pd.DataFrame(data, columns=["text", "career"])
df.to_csv("dataset.csv", index=False)

print("Large dataset (800 samples) created successfully!")