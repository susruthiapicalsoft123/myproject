import smtplib

sender = "susruthi@apicalsoftsolution.com"
receiver = "mohammadrizwan@apicalsoftsolution.com"
password= "vvou tvid nqdp duuv"

server = smtplib.SMTP("smtp.gmail.com", 587)

server.starttls()

server.login(sender, password)

message = "Good Evening!"

server.sendmail(sender, receiver, message)

server.quit()
print("Email sent Succesfully!")

