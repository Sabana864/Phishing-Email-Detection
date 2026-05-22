Phishing Email Detection

About Project

This project detects whether an email is:

* Phishing
* Safe

It uses Machine Learning (Scikit-learn) to analyze email text.

Tools Used

* Python
* Pandas
* Scikit-learn

Files

* emails.csv = dataset
* model.py   = main code

How to Run

1. Install libraries:

pip install pandas scikit-learn

2. Run program:

python model.py

3. Enter email text when asked
   

 How It Works

* Converts email text into numbers
* Trains a model using data
* Predicts if email is phishing or safe


Example

Input:
Click here to reset your password

Output:
Phishing Email

Result

The model can successfully classify emails as Phishing or Safe.
