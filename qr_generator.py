import qrcode
#taking UPI ID as a input
upi_id = input("Enter your UPI Id : ")

#upi://pay?pa=UPI_ID&pn=NAME&am=Amount&cu=CURRENCY&tn=MESSAGE
#Defining the payment URL based on the UPI ID and the payment app.

phonepe_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
google_pay_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
patym_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'

#creating qr for each payment app
phonepe_qr = qrcode.make(phonepe_url)
patym_qr = qrcode.make(patym_url)
google_pay_qr = qrcode.make(google_pay_url)

#saving the qr in the gallary folder (optional)
phonepe_qr.save('phonepe_qr.png')
patym_qr.save('patym_qr.png')
google_pay_qr.save('google_pay_qr.png')

#Display the qr
phonepe_qr.show()
patym_qr.show()
google_pay_qr.show()