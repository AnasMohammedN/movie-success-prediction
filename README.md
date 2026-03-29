 # Movie Success Prediction
 ## STREAMLIT :http://localhost:8501/

#### This project focuses on predicting the success of movies using Machine Learning models based on key numerical features such as ratings, votes, and revenue.

 ## Problem Statement

#### The goal of this project is to predict whether a movie will be successful based on its attributes like year, runtime, ratings, votes, revenue, and metascore.

## Dataset

#### The dataset contains information about movies with multiple features such as:

#### *Rank
#### *Title
#### *Genre
#### *Description
#### *Director
#### *Actors
#### *Year
#### *Runtime (Minutes)
#### *Rating
#### *Votes
#### *Revenue (Millions)
#### *Metascore
## Data Preprocessing

#### To improve model performance and remove unnecessary noise, the following columns were dropped:


## Final Features Used:
#### *Year
#### *Runtime (Minutes)
#### *Rating
#### *Votes
#### *Revenue (Millions)
#### *Metascore
## Models Used:
### 1. K-Nearest Neighbors (KNN Classifier)
#### *Algorithm: KNN
#### *Accuracy: 92%
### 2. Support Vector Classifier (SVC)
#### *Algorithm: SVM (SVC)
#### *Accuracy: 93%
## Training Process:
#### 1.Data Cleaning
#### 2.Feature Selection
#### 3.Splitting dataset into training and testing sets
#### 4.Model training using KNN and SVC
#### 5.Model evaluation using accuracy score
## Results:
### Model	Accuracy
#### 1.KNN Classifier	92%
#### 2.SVC	93%

#### SVC performed slightly better than KNN in this project.

## Technologies Used:
#### *Python
#### *Pandas
#### *NumPy
#### *Scikit-learn
#### *Matplotlib 
## Conclusion:

#### This project demonstrates how machine learning models like KNN and SVC can effectively predict movie success based on key numerical features. SVC achieved the highest accuracy of 93%, making it the best model for this dataset.
