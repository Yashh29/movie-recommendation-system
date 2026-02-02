🎬 Movie Recommendation System (Content-Based)
📌 Project Overview

This project is a content-based Movie Recommendation System built using Python and Streamlit. It recommends movies similar to a selected movie based on the textual similarity of movie overviews. The system does not require any user history, making it suitable for new or anonymous users.

🎯 Objective

To build an interactive and user-friendly movie recommendation application that suggests similar movies using Natural Language Processing (NLP) techniques and similarity measures.

🧠 How It Works

Movie descriptions are converted into numerical vectors using TF-IDF (Term Frequency–Inverse Document Frequency).

Cosine similarity is calculated between all movie vectors.

When a user selects a movie, the system recommends the top 5 most similar movies based on similarity scores.

Results are displayed through an interactive Streamlit web interface.

🛠️ Technologies Used

Programming Language: Python

Libraries: Pandas, NumPy, Scikit-learn

NLP Technique: TF-IDF Vectorization

Similarity Metric: Cosine Similarity

UI Framework: Streamlit

Dataset: TMDB 5000 Movies Dataset

📁 Project Structure
├── app.py
├── tmdb_5000_movies.csv
├── requirements.txt
├── README.md

▶️ How to Run the Project Locally
1️⃣ Install Dependencies
pip install streamlit pandas numpy scikit-learn

2️⃣ Run the Streamlit App
streamlit run app.py

3️⃣ Open in Browser
http://localhost:8501

🌐 Deployment

The application is deployed using Streamlit Community Cloud by connecting the GitHub repository and configuring dependencies via requirements.txt.

✅ Key Features

Content-based movie recommendations

No user login or history required

Real-time recommendations

Simple and clean UI

Lightweight and fast execution

📊 Final Output

Displays 5 similar movies for the selected movie

Provides a smooth user experience using an interactive dropdown and button

Demonstrates practical use of NLP and similarity-based analytics

🚀 Future Enhancements

Add movie posters using TMDB API

Improve recommendation accuracy using genres and cast

Implement search functionality

Cache similarity matrix for faster performance


👤 Author

Yash Modi

