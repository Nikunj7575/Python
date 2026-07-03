# H1 Spam Detector

blacklist = ["spam@gmail.com",
             "offer@yahoo.com",
             "fake@abc.com",
             "hacker@gmail.com"]

email = input("Enter sender email: ")

spam = False

for sender in blacklist:
    if sender == email:
        spam = True
        break

if spam:
    print("Spam Email Detected.")
else:
    print("Safe Email.")