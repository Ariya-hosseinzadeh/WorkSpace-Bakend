from django.core.mail import send_mail
def send_verification_email(to_email,link):
    subject = 'Verify your email'
    message = f'Hi {to_email},\n' f'Please verify your email address:\n {link}'
    send_mail(subject,message,"noreply@example.com",[to_email])
